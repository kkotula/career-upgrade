# Performance lessons
> Untimed theory lessons for this subject (planned Oct 2026). Topic files link here.

Theory for `subjects/systems-performance/roadmap.md`. Same format as lessons (`subjects/java-concurrency/lessons.md`): cold questions → teach + predict-then-run experiments → the same questions again → your own note. ✅ when you answer the questions right on a different day.

| # | Lesson | Stage | Block | Status |
|---|---|---|---|---|
| PL1 | Methodology | P1 | Wed 45 | ⏳ |
| PL2 | Queueing and napkin maths | P2 | Sat 90 | ⏳ |
| PL3 | CPU and scheduling, from the OS side | P3 | Sat 90 | ⏳ |
| PL4 | Memory: virtual memory, caches, locality | P4 | Sat 90 | ⏳ |
| PL5 | Storage and durability | P5 | Wed 45 | ⏳ |
| PL6 | Networks, TCP and I/O models | P6 | Sat 90 | ⏳ |
| PL7 | Tracing: perf and eBPF | P7 | Wed 45 | ⏳ |
| PL8 | Containers: cgroups and the JVM in a pod | P8 | Wed 45 | ⏳ |
| PL9 | Load testing that tells the truth | P9 | Wed 45 | ⏳ |
| PL10 | Overload, cascading failure and resilience | P10 | Sat 90 | ⏳ |
| PL11 | Databases and caches | P11 | Sat 90 | ⏳ |
| PL12 | Observability: metrics, traces, SLOs | P12 | Sat 90 | ⏳ |
| PL13 | Debugging live systems | P13 | Wed 45 | ⏳ |

---

## PL1 · Methodology
**You'll be able to answer**
1. Define latency, throughput, utilization, saturation and errors. Which two get confused most?
2. What is the USE method, and why does it start from resources instead of symptoms?
3. RED and the four golden signals: what are they for?
4. What's workload characterization, and why do it before tuning?
5. Name the anti-methods. Why are they so common?

**Outline**
- A performance problem is a gap between what's expected and what happens. Start by stating both, with numbers.
- **USE:** for every resource (CPUs, memory, disks, network interfaces, and software resources such as pools and locks), check Utilization, Saturation (queued work), Errors. It's a checklist, so it finds the problem you didn't think of.
- **RED** (Rate, Errors, Duration) for each service; the **golden signals** add saturation. USE for resources, RED for services.
- **Workload characterization:** who is calling, why, what, and how it changes over time. Often the fix is "stop doing that", not "do it faster".
- **Drill-down:** from the top-level symptom to the component, one level at a time.
- **Anti-methods:** the streetlight (using the tools you know, not the ones that answer the question), random change, blaming another team. Each feels productive.
- Gregg's 60-second checklist as the first move on any Linux box.

**Read:** Gregg, *Systems Performance* 2nd ed., ch. 1–2. Gregg's pages on the USE method and *Linux Performance Analysis in 60,000 Milliseconds* (Netflix tech blog).

---

## PL2 · Queueing and napkin maths
**You'll be able to answer**
1. Little's law, and three places you'll use it.
2. Why response time grows like `1 / (1 − utilization)`, and what that means at 80, 90, 95%.
3. What does variance do to queues (Kingman's formula, in words)?
4. Why does the tail matter more at scale (*The Tail at Scale*)?
5. How do you combine percentiles from several sources correctly?
6. How do you estimate a system's capacity in 5 minutes?

**Outline**
- Little's law: L = λW. In-flight requests, pool sizes, queue lengths.
- M/M/1: response time R = S / (1 − ρ). At ρ = 0.5 you wait 2× the service time, at 0.9 10×, at 0.99 100×. That's why "60% CPU" is often the target, and why systems look fine until they fall off a cliff.
- Variance: bursty arrivals and uneven service times make queues longer at the same utilization. Smoothing either helps.
- Several servers sharing one queue beat the same servers with separate queues (one long line at the bank).
- Tail at scale: if a request touches N servers, it's as slow as the slowest. 1% slow per server is 63% slow at N = 100. Hedged requests and tied requests reduce it.
- Percentiles don't add or average. Keep histograms and merge them.
- Napkin maths: latency numbers, powers of two, requests per day ↔ per second (~100 000 s in a day), with the working written down.
- Amdahl and USL (from Java L10) with real numbers.

**Read:** Dean & Barroso, *The Tail at Scale* (2013). Gregg ch. 2 (queueing). Simon Eskildsen's *Napkin Math* project. Optional: Harchol-Balter, *Performance Modeling and Design of Computer Systems*, the first chapters.

---

## PL3 · CPU and scheduling, from the OS side
**You'll be able to answer**
1. User, system, iowait, steal, idle: what is each, and which one is misread most?
2. What exactly does Linux load average count?
3. How does the Linux scheduler (CFS/EEVDF) share CPUs? What is run queue latency?
4. Voluntary vs involuntary context switches.
5. What are IPC and stall cycles, and why is "CPU 100%" sometimes memory-bound?
6. On-CPU vs off-CPU analysis.

**Outline**
- CPU time states. `iowait` is idle time with I/O outstanding, not "busy doing I/O". `steal` = a VM waiting for the host.
- Linux load average includes tasks in uninterruptible sleep (usually disk I/O), so it isn't CPU demand.
- The scheduler gives runnable threads fair shares; when there are more runnable threads than CPUs, they wait in run queues. That wait is invisible in CPU %.
- A "busy" CPU may be stalled waiting for memory most of the time (low IPC). Faster code then means better memory access, not fewer instructions.
- Branch prediction, pipelines, SIMD: why data layout and predictable branches matter.
- Frequency scaling and turbo make benchmarks noisy.
- Profiling: sampling on-CPU stacks → flame graph. Off-CPU: where threads block, and for how long.
- Java needs frame pointers or a perf map to show up properly in `perf` (or use async-profiler).

**Read:** Gregg ch. 6. Gregg's *CPU Utilization is Wrong*. Brendan Gregg's flame graph and off-CPU pages.

---

## PL4 · Memory: virtual memory, caches, locality
**You'll be able to answer**
1. Virtual vs physical memory, pages, page tables, the TLB.
2. VSZ vs RSS vs PSS. Why does `free` show so little "free"?
3. Minor vs major faults.
4. What is the page cache, and when does it get evicted?
5. Swapping vs the OOM killer: what triggers each?
6. Why does layout matter: cache lines, prefetching, arrays vs pointers?
7. What is NUMA, and why does it matter on big servers?

**Outline**
- Each process sees its own address space; the kernel maps pages on first touch (a minor fault). A major fault reads from disk.
- RSS counts shared pages for each process; PSS splits them. "Available" in `free` is the real number, because page cache can be dropped.
- Memory pressure: reclaim page cache → swap anonymous pages → OOM killer (with `oom_score_adj`, which Kubernetes sets from the QoS class).
- The memory hierarchy (from Java L2), from the software side: sequential access lets the prefetcher hide latency; pointer chasing can't be prefetched.
- TLB reach is small with 4 KB pages; huge pages help big, randomly accessed heaps (and Transparent Huge Pages can cause latency spikes).
- Memory bandwidth is a shared resource: past some thread count, more threads just wait for memory.
- NUMA: on multi-socket servers, local memory is faster than remote; the JVM has `-XX:+UseNUMA`.

**Read:** Gregg ch. 7. Ulrich Drepper, *What Every Programmer Should Know About Memory* (free, long: sections 3 and 6 first).

---

## PL5 · Storage and durability
**You'll be able to answer**
1. IOPS, throughput and latency: how do they relate, and which one does your app care about?
2. HDD vs SSD vs NVMe: what changed, and what still holds?
3. What does `write()` guarantee, and what does `fsync()` add?
4. Why group commit, and why write-ahead logs?
5. Why are append-only designs (logs, LSM trees) fast for writes, and what do they pay for it?
6. How do you read `iostat -x` without being fooled?

**Outline**
- Throughput = IOPS × I/O size. Small random I/O is limited by IOPS and latency; big sequential I/O by bandwidth.
- SSDs: no seek, lots of internal parallelism, so `%util` (time with ≥1 request in flight) stops meaning saturation. Look at latency (`await`) and queue size.
- Write path: app buffer → page cache (dirty) → background write-back → device cache → media. `write()` returns after the page cache. `fsync()` waits for the device. Losing power loses everything not synced.
- Databases batch many commits into one `fsync` (group commit).
- Append-only: sequential writes, compaction later (LSM trees: write amplification, read amplification). Kafka relies on sequential I/O and the page cache.
- Files deleted while still open keep their space until closed.

**Read:** Gregg ch. 8–9. Kleppmann, *Designing Data-Intensive Applications*, ch. 3 (optional purchase).

---

## PL6 · Networks, TCP and I/O models
**You'll be able to answer**
1. Latency vs bandwidth. What is the bandwidth-delay product?
2. What happens in a TCP handshake, slow start and congestion avoidance?
3. Why do Nagle's algorithm and delayed ACKs cause 40 ms stalls?
4. Why do connection pools and keep-alive matter so much?
5. What is `TIME_WAIT`, and how do ephemeral ports run out?
6. What are the SYN queue and the accept queue?
7. Blocking, non-blocking, `epoll`, `io_uring`, virtual threads: how do they compare?
8. Why is DNS often the hidden latency?

**Outline**
- Latency is set by distance (light in fibre: ~5 µs per km, so Warsaw–Frankfurt ~1 000 km ≈ 10 ms RTT at best). Bandwidth by the link. A single TCP flow is limited to window / RTT.
- A new connection: TCP handshake (1 RTT) + TLS 1.3 (1 RTT) + the request (1 RTT). Slow start: the window starts small and grows each RTT, so short connections never reach full speed. Hence keep-alive and pooling.
- Nagle holds small writes until earlier data is ACKed; delayed ACK holds the ACK up to ~40 ms. Together: stalls. `TCP_NODELAY` is common for request/response protocols.
- The side that closes first keeps `TIME_WAIT` for a while; many short client connections to one destination use up the ephemeral port range.
- The listen backlog: a full accept queue drops or delays connections, and clients see timeouts, not errors.
- Packet loss: retransmits, smaller windows, and a fat tail in latency.
- I/O models: thread per connection (simple, memory-heavy), event loop with `epoll` (scales, but never block in it), virtual threads (blocking style, event-loop cost).
- DNS: caching, TTLs, search domains (Kubernetes `ndots: 5` → several lookups for external names).
- HTTP/1.1 vs HTTP/2 multiplexing and head-of-line blocking. Serialization cost.

**Read:** Ilya Grigorik, *High Performance Browser Networking*, ch. 1–4 and 9–12 (free online). Gregg ch. 10. Dan Kegel, *The C10K problem* (history).

---

## PL7 · Tracing: perf and eBPF
**You'll be able to answer**
1. Sampling vs tracing: trade-offs.
2. Tracepoints, kprobes, uprobes, USDT: what is each?
3. What is eBPF, and why is it safe enough to run in production?
4. Why does `strace` slow programs down so much?
5. Which bcc tool answers which question?

**Outline**
- Profilers sample (cheap, statistical); tracers record events (precise, can be expensive at high event rates).
- Event sources: stable tracepoints, dynamic kprobes (kernel functions) and uprobes (user functions), USDT probes in apps (the JVM has some).
- eBPF: small verified programs in the kernel that summarize data there (histograms, counts) instead of copying every event out.
- `strace` uses ptrace: two context switches per syscall, so 10–100× slowdowns on syscall-heavy code.
- The tool map: `execsnoop` (short-lived processes), `opensnoop` (file opens), `biolatency`/`biosnoop` (disk), `tcpconnect`/`tcpretrans` (network), `runqlat` (scheduler), `offcputime` (blocking), `profile` (CPU), `funclatency` (any function).

**Read:** Gregg, *BPF Performance Tools*, ch. 1–4 (optional purchase), or Gregg's website and the bcc tutorial (free). The `bpftrace` one-liner tutorial.

---

## PL8 · Containers: cgroups and the JVM in a pod
**You'll be able to answer**
1. What are cgroups and namespaces? Which one limits resources?
2. How does CFS bandwidth control enforce a CPU limit (quota per period)?
3. Why does a multi-threaded app get throttled below its average limit?
4. What counts against a container's memory limit (including page cache)?
5. How does the JVM size its heap and thread pools inside a container?
6. Requests vs limits: what each does at scheduling time and at runtime.

**Outline**
- Namespaces isolate what you see; cgroups limit what you use.
- CPU limit = quota per period (default 100 ms). 8 threads × 12.5 ms uses a 100 ms quota of 1 CPU in 12.5 ms of wall time, then the container waits ~87 ms. Average usage looks low, p99 latency is awful. Check `nr_throttled` and `throttled_usec`.
- CPU requests set the weight (share under contention). Many teams set requests and no CPU limit.
- Memory: the cgroup counts anonymous memory and page cache; going over the limit → OOM kill inside the cgroup (exit 137), not a Java exception.
- The JVM reads cgroup limits: `availableProcessors()` from the CPU limit (rounded up), the heap from `MaxRAMPercentage` (default 25%). Thread pool sizes and GC threads follow from those.
- JIT warm-up: a fresh pod is slow for its first seconds; readiness should wait for it.
- From CKAD: QoS classes set `oom_score_adj` (see QoS classes).

**Read:** the Linux kernel docs on CFS bandwidth control (`sched-bwc`) and cgroup v2. Gregg ch. 11. Kubernetes docs: *Resource Management for Pods and Containers*.

---

## PL9 · Load testing that tells the truth
**You'll be able to answer**
1. Open vs closed workload models: which describes your users?
2. What is coordinated omission, and how much can it hide?
3. Concurrency vs arrival rate as a load parameter.
4. Kinds of tests: load, stress, step, spike, soak.
5. Five ways a load test lies.

**Outline**
- Closed: N users, each sends the next request after the previous one returns, so a slow server gets less load. Open: requests arrive on a schedule, whatever the server does. Most public traffic is open.
- Coordinated omission: a closed generator stops sending while the server stalls, so it records one slow request instead of hundreds. wrk2 and k6's arrival-rate executors measure from the intended send time.
- Ramp to find the knee, step to see the curve, spike for autoscaling, soak for leaks.
- Lies: a data set that fits in cache, a saturated generator, testing over loopback, no warm-up, a different environment, averages instead of percentiles.

**Read:** Schroeder, Wierman, Harchol-Balter, *Open Versus Closed: A Cautionary Tale* (2006). Gil Tene, *How NOT to Measure Latency* (talk). The wrk2 README. The k6 docs on executors.

---

## PL10 · Overload, cascading failure and resilience
**You'll be able to answer**
1. Why must every remote call have a timeout, and how do you pick it?
2. How do retries multiply load through layers, and how do budgets and jitter stop it?
3. What does a circuit breaker do, and what does it cost?
4. Load shedding vs backpressure.
5. What is goodput, and why does it collapse under overload?
6. What is a metastable failure?
7. When are hedged requests worth it?

**Outline**
- Without timeouts, a slow dependency takes all your threads (Little's law: W grows, so L grows until the pool is full).
- Timeouts from the deadline: each hop gets what's left of the caller's budget.
- Retries: each layer multiplies. Exponential backoff spreads them in time, jitter spreads them across clients, a retry budget (e.g. ≤ 10% extra) caps them.
- Circuit breakers fail fast while the dependency is down, and probe it before closing again.
- Overload: past capacity, queues grow, every request times out after being half served. Goodput drops to zero. Reject early (bounded queues, admission control, LIFO under overload, priority) so the rest succeed.
- Metastable failure: a trigger (a cache flush, a spike) pushes the system into a state that keeps itself overloaded (retries, cold caches) even after the trigger is gone.
- Hedging: a second request after the p95 delay, cancel the loser. Cuts the tail for a few % extra load.

**Read:** AWS Builders' Library: *Timeouts, retries, and backoff with jitter* and *Using load shedding to avoid overload* (free). Google *SRE book*, ch. 21–22 (free). Bronson et al., *Metastable Failures in Distributed Systems* (2021). Optional: Nygard, *Release It!*.

---

## PL11 · Databases and caches
**You'll be able to answer**
1. How does a B-tree index find a row? When does the planner ignore an index?
2. Why does column order in a composite index matter?
3. How do you read `EXPLAIN ANALYZE`?
4. Why are N+1 queries so expensive, in numbers?
5. How big should a connection pool be?
6. Row locks, deadlocks and long transactions in the database.
7. Caching patterns, hit-ratio maths, invalidation, stampedes.
8. Hot keys and hot partitions.

**Outline**
- B-tree: a few page reads to find a key; range scans in order. The planner estimates costs from statistics; stale statistics → bad plans.
- Composite index (a, b): useful for `a = ?` and `a = ? AND b = ?`, not for `b = ?` alone.
- `EXPLAIN ANALYZE`: estimated vs actual rows (a big gap means bad statistics), seq scan vs index scan, nested loop vs hash join, where time goes.
- N+1: N round trips × (network + parse + plan). 500 rows × 1 ms = 0.5 s before any work.
- Pool size: the DB has a few cores and disks; beyond that, more connections only add contention. A small pool + a queue in the app usually wins (HikariCP's pool sizing article; the PostgreSQL rule of thumb ≈ cores × 2 + disks).
- Locks: transactions hold row locks until commit; a long transaction blocks everyone behind it. Lock in a consistent order (as in Java).
- Caching: cache-aside, write-through, TTLs. Effective latency = h × T_cache + (1 − h) × T_db, so 90% → 99% hit ratio often cuts the load on the DB 10×. Stampedes: single-flight (Java J8.C).
- Hot keys: replicate, split the key, cache it closer, or batch writes.
- Batching and `COPY` for bulk writes.

**Read:** Markus Winand, *Use The Index, Luke* (free). HikariCP wiki: *About Pool Sizing*. PostgreSQL docs: *Using EXPLAIN*. DDIA ch. 3 and 7 (optional purchase).

---

## PL12 · Observability: metrics, traces, SLOs
**You'll be able to answer**
1. Counter, gauge, histogram, summary: when to use each?
2. How does `histogram_quantile` work, and what do bucket choices do to accuracy?
3. What is cardinality, and how does it kill a metrics system?
4. Logs vs metrics vs traces: what each is good at.
5. How do you find the critical path in a trace?
6. SLI, SLO, error budget, burn rate.
7. Symptom vs cause alerts.

**Outline**
- Counters only go up (use `rate()`), gauges go up and down, histograms count into buckets (mergeable across pods), summaries compute quantiles locally (not mergeable).
- Quantiles from buckets are interpolated: put bucket edges near your SLO.
- Every label value combination is a time series. User IDs, request IDs and raw URLs as labels → millions of series.
- Metrics: cheap, aggregated, for alerting. Logs: details for one event. Traces: one request across services, with timing.
- Critical path: the chain of spans that sets the total time. Shortening anything else doesn't help.
- SLO = target for an SLI over a window (99.9% of requests under 300 ms over 28 days). Error budget = the allowed failures. Burn-rate alerts fire when you'd use the budget too fast, using two windows (fast and slow) to avoid noise.
- Alert on symptoms users feel; use cause metrics on dashboards for diagnosis.
- Continuous profiling (JFR always on) gives you a profile from **before** the incident.

**Read:** Google *SRE book*, ch. 4 and 6; *SRE workbook*, ch. *Alerting on SLOs* (free). Prometheus docs: *Histograms and summaries*. OpenTelemetry docs (Java agent).

---

## PL13 · Debugging live systems
**You'll be able to answer**
1. Why mitigate before you find the root cause?
2. Which mitigations are almost always safe (rollback, drain, scale, shed, feature flag)?
3. Which tools are safe on a production box, and which are risky? (Thread dump vs heap dump vs `strace` vs `perf` vs eBPF.)
4. What's the observer effect, and how do you keep it small?
5. What makes a good postmortem?

**Outline**
- Order: stop the bleeding → understand → fix → prevent. A rollback that ends the incident in 2 minutes beats a root cause in 40.
- Change is the most common cause: check what was deployed or changed in the last hour first.
- Tool cost: a thread dump is cheap (a safepoint, milliseconds). A heap dump stops the JVM for seconds and writes GBs: take it from one instance out of rotation. `strace` can slow a process by 10×+. `perf` and eBPF are usually fine; check the event rate.
- Capture evidence before you restart (dumps, `jcmd`, metrics screenshots). A restart destroys it.
- Hypotheses written down, one change at a time, communicate status on a schedule.
- Blameless postmortem: impact, timeline, root cause **and** contributing factors, what went well, action items with owners.

**Read:** Google *SRE book*, ch. 12–15 (free). Gregg ch. 2.5 (methodologies) again, now with practice behind it.

# Systems performance: roadmap
> Baseline frozen 2026-10-27 (the plan as written 25–27 Oct 2026, imported 2026-12-10). 14 stages; review pending before the subject opens.

The stage topics are in `topics/` (id = stage, e.g. `p01-methodology`); drills in `drills/` (status `draft` until their stage opens).

## Baseline (frozen 2026-10-27, do not edit)

## Systems performance: zero to hero

> **Warning: Parked track**
> Written 25 Oct 2026 as the companion to `subjects/java-concurrency/roadmap.md`. Same gate as Java: nothing here starts until the gate in `AGENTS.md` § Gate for new subjects opens, and CKAD stays first until the exam.

Files for this track:
- **Roadmap** (this file): stages, environment, the combined order with the Java track
- drills (`subjects/systems-performance/drills/`): drills, labs and game days
- lessons (`subjects/systems-performance/lessons.md`): theory lessons PL1–PL13
- Weak spots (in each topic file)
- Adopted 27 Oct as the middle leg between `subjects/java-concurrency/roadmap.md` (one JVM) and `subjects/distributed-systems/roadmap.md` (many machines). Why: `reference/market-requirements.md`

### Why a second track
Java teaches you to **write** correct, fast concurrent code. That's one process on one machine. Real performance problems usually sit somewhere else: in the CPU scheduler, the page cache, a TCP setting, a container's CPU quota, a database index, a retry policy, or the way a load test was run. This track covers everything around your code, in any language.

**The goal, as a checklist.** At the end you can:
1. Take a "the system is slow" report and, **with a method instead of guesses**, find the resource or component that's the bottleneck in minutes.
2. Estimate before you measure: capacity, latency, cost, using napkin maths and queueing theory, and be roughly right.
3. Read the OS: CPU, memory, disk, network, using `perf`, eBPF and the standard Linux tools.
4. Explain why a system that's fine at 60% load falls over at 90%, and design it so it doesn't (timeouts, backpressure, load shedding).
5. Run a load test that tells the truth.
6. Debug safely in a live environment: mitigate first, find the cause second, and write the postmortem.
7. Defend a design's performance in a system design interview with numbers.

### How this track works
The same system as Java and CKAD: decided before the session, timed drills, one log line.
The proof ladder from `subjects/java-concurrency/roadmap.md` § The proof ladder applies, with one extra rung for this track:

| Rung | Tag | What it means here |
|---|---|---|
| 0. Estimate | **N** | Napkin maths **before** measuring: write the number and how you got it. Within 2× of the measurement counts as right |
| 1. Predict | **P** | What will the metric or graph look like? Which resource saturates first? |
| 2. Reproduce | **R** | Make the problem happen on demand in the lab |
| 3. Explain | **E** | Name the mechanism (queueing, cache, quota, retransmit…) |
| 4. Fix | **F** | The smallest change, and what it trades away |
| 5. Prove | **V** | Before/after numbers under the same load |
| 6. Measure | **M** | Benchmark or profile, with the method written down |

Also **T** = tool drill, **B** = build, **G** = game day (live incident).

#### Labs
Most drills start with Claude setting up a **mystery**: a process, a pod or a service with a hidden problem. You get the symptom only. Rules:
- Don't read the lab source before you have evidence from tools.
- Write the hypothesis **before** each command, the same way you predict in drills.
- The answer must include the evidence: the command and the line of output that proves it.

### Environment
All free.

| Piece | What for | Notes |
|---|---|---|
| **Lima** VM `perf-lab` (Ubuntu 24.04, 4 CPU, 4 GB) | Linux tools: `sysstat`, `perf`, `bpftrace`, `bpfcc-tools`, `fio`, `iperf3`, `stress-ng`, `tc` | The Mac's kernel isn't Linux, so the OS stages run here. A VM may not expose hardware counters to `perf`; software events and eBPF work. When a drill needs real counters, it says so |
| **k3s** (Rancher Desktop, already installed) | Containers, cgroups, CPU throttling, the game days | Reuses your CKAD cluster |
| **Postgres** in a container | Data layer stage | — |
| **k6** and **wrk2** | Load testing (open model) | — |
| **Prometheus + Grafana + OpenTelemetry** | Observability stage and game days | Installed on k3s with Helm |
| Java services from the Java track | The system under test | Reused, so the two tracks feed each other |

### Progress map
```mermaid
flowchart TD
  classDef todo fill:#eee,stroke:#999,color:#333
  classDef now fill:#fde68a,stroke:#b45309,color:#111
  classDef done fill:#86efac,stroke:#15803d,color:#111

  subgraph A["Level A · Method and numbers"]
    P1["P1 · Methodology: USE, RED, the 60-second check"]:::todo --> P2["P2 · Numbers and queueing"]:::todo
  end
  subgraph B["Level B · One machine"]
    P3["P3 · CPU and scheduling"]:::todo --> P4["P4 · Memory"]:::todo --> P5["P5 · Disk and filesystems"]:::todo
    P5 --> P6["P6 · Network and I/O models"]:::todo --> P7["P7 · perf and eBPF"]:::todo
  end
  subgraph C["Level C · Containers"]
    P8["P8 · cgroups, Kubernetes, the JVM in a container"]:::todo
  end
  subgraph D["Level D · Services and distributed systems"]
    P9["P9 · Load testing and capacity"]:::todo --> P10["P10 · Overload and resilience"]:::todo
    P10 --> P11["P11 · Data layer"]:::todo --> P12["P12 · Observability in production"]:::todo
  end
  subgraph E["Level E · Live"]
    P13["P13 · Game days"]:::todo --> P14["P14 · Final boss"]:::todo
  end
  P2 --> P3
  P7 --> P8 --> P9
  P12 --> P13
```

### Stages at a glance

| Stage | Focus | Lesson | Main tools | Sessions | Status |
|---|---|---|---|---|---|
| P1 | Methodology: vocabulary, USE, RED, golden signals, anti-methods, the 60-second checklist | PL1 | `uptime`, `vmstat`, `mpstat`, `pidstat`, `iostat`, `sar`, `top` | 3 | ⏳ |
| P2 | Numbers and queueing: latency numbers, napkin maths, Little's law, utilization vs latency, percentiles, fan-out, USL | PL2 | a simulator you write, a spreadsheet | 4 | ⏳ |
| P3 | CPU: user/sys, load average, run queue, context switches, IPC, branches, flame graphs, off-CPU | PL3 | `perf`, `pidstat -w`, `runqlat`, FlameGraph | 5 | ⏳ |
| P4 | Memory: virtual memory, RSS, page faults, page cache, locality, TLB, swap, OOM killer, bandwidth | PL4 | `free`, `/proc`, `pmap`, `perf stat` | 5 | ⏳ |
| P5 | Disk: IOPS vs throughput vs latency, `fsync`, write-back, append-only logs, disk full | PL5 | `fio`, `iostat -x`, `biolatency`, `lsof` | 4 | ⏳ |
| P6 | Network and I/O models: RTT, bandwidth-delay product, TCP, Nagle, keep-alive, ports, backlog, DNS, TLS, epoll | PL6 | `ss`, `tc netem`, `curl -w`, `tcpdump`, `iperf3` | 6 | ⏳ |
| P7 | Advanced tracing: perf in depth, eBPF tools, `bpftrace` | PL7 | bcc, `bpftrace`, `perf trace` | 4 | ⏳ |
| P8 | Containers: cgroups v2, CPU throttling, memory limits, the JVM in a pod, noisy neighbours, warm-up | PL8 | `cpu.stat`, `kubectl top`, JVM flags | 4 | ⏳ |
| P9 | Load testing and capacity: open vs closed models, coordinated omission, the knee, soak tests | PL9 | k6, wrk2, HdrHistogram | 4 | ⏳ |
| P10 | Overload and resilience: timeouts, retries + jitter, retry storms, circuit breakers, load shedding, metastable failures | PL10 | your own code + k6 | 5 | ⏳ |
| P11 | Data layer: query plans, indexes, N+1, pool sizing, DB locks, caching, hot keys, batching | PL11 | `EXPLAIN ANALYZE`, `pg_stat_*` | 5 | ⏳ |
| P12 | Observability: metric types, histograms, cardinality, tracing, SLOs, alerts | PL12 | Prometheus, Grafana, OpenTelemetry | 4 | ⏳ |
| P13 | Game days: live incidents on the lab system | PL13 | everything | 8 | ⏳ |
| P14 | Final boss: design + prediction vs reality, performance interview, your playbook | — | — | 3 | ⏳ |
| | | **13 lessons** | | **~64** | |

### The stages

#### P1 · Methodology
**Goal:** never start with a random guess again.
**Concepts:** latency, throughput, utilization, saturation, errors; the USE method (every resource: Utilization, Saturation, Errors); RED for services (Rate, Errors, Duration); Google's four golden signals; workload characterization; drill-down analysis; anti-methods (streetlight, random change, blame someone else).
**Exit check:**
1. Utilization vs saturation: why can a resource at 70% average utilization be the bottleneck?
2. Run the 60-second checklist from memory and say what you look for in each command.
3. USE for a **software** resource: a thread pool, a connection pool, a lock.
4. When do you use USE and when RED?
5. Name 3 anti-methods and a time you've seen one at work.

#### P2 · Numbers and queueing
**Goal:** estimate first, measure second. Understand why latency explodes.
**Concepts:** latency numbers, napkin maths, Little's law, utilization and response time (M/M/1), variance (Kingman), percentiles and why you can't average them, tail latency and fan-out, Amdahl and USL, capacity planning with headroom.
**Exit check:**
1. At 90% utilization, roughly how much longer does a request wait than at 50%? Why?
2. Little's law applied to a thread pool and to a connection pool.
3. Why is averaging p99s across servers wrong, and what do you do instead?
4. 100 parallel backend calls, each with a 1% chance of being slow: what fraction of user requests are slow?
5. Walk through your capacity plan (P2.C) and defend each number.

#### P3 · CPU and scheduling
**Goal:** know where CPU time goes, and where time goes when it's **not** on the CPU.
**Concepts:** user vs system time, Linux load average (includes uninterruptible sleep), run queue latency, voluntary vs involuntary context switches, IPC and stall cycles, branch prediction, CPU frequency, on-CPU and off-CPU flame graphs.
**Exit check:**
1. Load average is 16 on an 8-core box and CPU is 30%. What's going on?
2. What does low IPC tell you, and what doesn't it?
3. Voluntary vs involuntary context switches: which points to locks or I/O, which to CPU contention?
4. Why do you need off-CPU analysis, and how do you do it?
5. How do you get readable Java frames in `perf`?

#### P4 · Memory
**Goal:** read memory numbers without being fooled, and write code that the memory system likes.
**Concepts:** virtual memory, VSZ vs RSS, minor and major page faults, page cache (and why "free" memory is small), cache locality, the TLB and huge pages, swapping, the OOM killer, memory bandwidth, NUMA (theory only on a Mac).
**Exit check:**
1. A box shows 200 MB free out of 16 GB. Is that a problem? How do you tell?
2. Why is traversing a linked list slower than an array with the same data?
3. Minor vs major faults: which one hurts, and when does each happen?
4. What decides which process the OOM killer picks? How did Kubernetes QoS set that? (Link: QoS classes.)
5. When does adding threads stop helping a memory-bound loop?

#### P5 · Disk and filesystems
**Goal:** understand storage latency, durability and why some designs write so fast.
**Concepts:** IOPS vs throughput vs latency, random vs sequential, page cache and write-back, `fsync` and group commit, `%util` on SSDs, append-only logs and LSM trees, deleted-but-open files.
**Exit check:**
1. Why does writing with `fsync` per record cost so much, and how do databases get around it?
2. `iostat` shows `%util` 100% on an NVMe drive. Saturated?
3. Why are Kafka and LSM-tree databases fast at writes?
4. `df` says the disk is full, `du` finds nothing big. What happened?
5. What does `write()` returning successfully guarantee?

#### P6 · Network and I/O models
**Goal:** see a network call as RTTs, windows and queues, and know the classic traps.
**Concepts:** RTT and bandwidth, the bandwidth-delay product, TCP handshake, slow start and congestion control, Nagle + delayed ACK, keep-alive and connection pools, `TIME_WAIT` and ephemeral ports, listen backlog, retransmits, DNS (and Kubernetes `ndots`), TLS handshake cost, HTTP/1.1 vs HTTP/2, blocking vs `epoll` vs virtual threads, serialization cost.
**Exit check:**
1. How many round trips before the first byte of a new HTTPS request? How does keep-alive change it?
2. Why can a single TCP connection get 10 Mbit/s on a 1 Gbit/s link?
3. Explain the 40 ms Nagle + delayed ACK stall.
4. Why do short-lived connections run out of ports, and what fixes it?
5. Why can a pod's DNS lookup cost 5 queries?

#### P7 · perf and eBPF
**Goal:** answer any "what is this process doing?" question at the kernel level, safely.
**Concepts:** tracepoints, kprobes, uprobes, `perf` record/report/trace, the bcc tools, `bpftrace` one-liners, overhead of tracing (`strace` vs eBPF).
**Exit check:**
1. Why is `strace` risky in production and eBPF usually not?
2. Name 6 bcc tools and the question each answers.
3. Write a `bpftrace` one-liner from memory: syscall counts by process.
4. kprobe vs tracepoint: what's the trade-off?
5. Investigate an unknown binary out loud: which tools, in which order?

#### P8 · Containers
**Goal:** know what Kubernetes resource settings do to latency, and what the JVM sees inside a pod.
**Concepts:** cgroups v2, CFS bandwidth control (quota, period, throttling), requests vs limits at runtime, memory limits and OOMKill, page cache in the memory cgroup, JVM container ergonomics (`availableProcessors`, `MaxRAMPercentage`), noisy neighbours, JIT warm-up and readiness, autoscaling lag.
**Exit check:**
1. Why can a pod using 30% of its CPU limit on average still get throttled?
2. Java `OutOfMemoryError` vs `OOMKilled`: what's the difference, and how do you get each?
3. What does the JVM pick for heap size and CPU count in a pod with `limits.memory=1Gi`, `limits.cpu=1500m`?
4. Why do latency spikes follow a rollout, and how do readiness and warm-up fix it?
5. When are CPU limits a bad idea?

#### P9 · Load testing and capacity
**Goal:** run load tests that tell the truth, and answer "how much traffic can we take?".
**Concepts:** closed vs open workload models, coordinated omission, arrival rate vs concurrency, ramp/step/soak/spike tests, finding the knee, a saturated load generator, test environment parity, test plans.
**Exit check:**
1. Closed vs open model: which one hides latency, and why?
2. What is coordinated omission, and which tools avoid it?
3. How do you know the load generator isn't the bottleneck?
4. Show your knee graph: what saturated at the knee?
5. What does a soak test find that a 5-minute test doesn't?

#### P10 · Overload and resilience
**Goal:** systems that degrade instead of collapsing.
**Concepts:** timeouts and deadline propagation, retries with exponential backoff and jitter, retry budgets, retry storms, the thundering herd, circuit breakers, bulkheads, load shedding and admission control, goodput, hedged requests, metastable failures, cache stampedes.
**Exit check:**
1. Three layers each retry 3 times: what happens at the bottom when it slows down?
2. Why add jitter? Draw the load with and without it.
3. Why does an overloaded service without load shedding serve **fewer** good requests than its capacity?
4. What is a metastable failure, and why doesn't removing the trigger end it?
5. Hedged requests: what do they cost, and when are they worth it?

#### P11 · Data layer
**Goal:** the database is the usual bottleneck. Know how to find and fix it.
**Concepts:** B-tree indexes, composite index order, `EXPLAIN ANALYZE`, N+1 queries, connection pool sizing, row locks and DB deadlocks, long transactions, caching patterns and hit-ratio maths, hot keys and partitions, batching.
**Exit check:**
1. Read a query plan out loud: what's slow and why?
2. Why does a **smaller** connection pool often give higher throughput?
3. N+1 with 1 ms network latency and 500 rows: how long? And with a join?
4. A cache with a 90% hit ratio: effective latency? And at 99%?
5. One key gets half the traffic. Three options.

#### P12 · Observability in production
**Goal:** see problems before users report them, and find the cause from dashboards and traces.
**Concepts:** counters, gauges, histograms (buckets, `histogram_quantile`), summaries, cardinality, logs vs metrics vs traces, OpenTelemetry, critical path, SLIs, SLOs, error budgets, burn-rate alerts, symptom vs cause alerts, continuous profiling.
**Exit check:**
1. Why can't you aggregate summaries across instances, and what do histograms trade off?
2. What causes a cardinality explosion?
3. Find the critical path in a trace.
4. Define an SLO and a burn-rate alert for the lab service.
5. Which of your alerts would you delete, and why?

#### P13 · Game days
**Goal:** live incidents under time pressure, on a system you didn't break yourself.
Claude breaks the lab system while load is running; you get only a "pager" message. **Mitigate first** (target: 10 min), then **find the root cause** (target: 30 min), then a **postmortem** (10 lines). Each game day logs time-to-mitigate and time-to-root-cause. See the game day list (`subjects/systems-performance/drills/`, topic `p13-game-days`).

#### P14 · Final boss
1. **Prediction vs reality:** design a small system on paper with capacity estimates, a predicted bottleneck and SLOs. Build a minimal version, load-test it, and compare with your predictions.
2. **Performance interview:** 45 min: estimation, then "the service is slow, go", with Claude playing the system and answering only the commands you run.
3. **Your playbook:** write `Performance playbook.md`, your own checklist for live incidents. It's the real output of this track.

### Combined order with the Java track
> **Warning: Superseded 27 Oct**
> The order of all three tracks now lives in `subjects/distributed-systems/roadmap.md` § Combined order (all three tracks). This table is kept for reference; Java's old S13/S14 are now S18/S19.

The two tracks share theory (hardware, queueing, measurement), so they're interleaved. Do them in this order. Each row is one stage.

| # | Stage | Why here |
|---|---|---|
| 1 | Java S0 · Harness | — |
| 2 | Java S1 · Threads 101 | — |
| 3 | Java S2 · Shared state breaks | — |
| 4 | **P1 · Methodology** | Light. Gives you vocabulary for everything after |
| 5 | **P2 · Numbers and queueing** | Needed before thread pools and hardware |
| 6 | Java S3 · Hardware and JMM | Builds on P2's latency numbers |
| 7 | **P3 · CPU** | Same hardware topic from the OS side |
| 8 | **P4 · Memory** | Caches and locality, right after L2 |
| 9 | Java S4 · Monitors | — |
| 10 | Java S5 · Locks and synchronizers | — |
| 11 | Java S6 · Atomics | — |
| 12 | Java S7 · Executors | Uses Little's law from P2 |
| 13 | **P9 · Load testing** | You now have services worth testing |
| 14 | Java S8 · Collections | — |
| 15 | Java S9 · CompletableFuture | — |
| 16 | Java S10 · Virtual threads | — |
| 17 | **P6 · Network and I/O models** | Right after virtual threads: same I/O topic from the OS side |
| 18 | **P5 · Disk** | — |
| 19 | Java S11 · JVM diagnostics | — |
| 20 | **P7 · perf and eBPF** | The OS-level partner of S11 |
| 21 | **P8 · Containers** | Uses your CKAD resource knowledge |
| 22 | Java S12 · Performance engineering | — |
| 23 | **P10 · Overload and resilience** | — |
| 24 | **P11 · Data layer** | — |
| 25 | **P12 · Observability** | Set up before the game days |
| 26 | Java S18 + **P13 game days** | Alternate: one Java capstone, one game day |
| 27 | Java S19 + **P14** | One final week: interview, teach-back, playbook |

**Size, honestly:** ~78 Java sessions + ~64 here ≈ **140 sessions** and 23 lessons. As the main track at 4 sessions a week, that's about **8–9 months**. As a side block it's well over a year. That's fine, because the milestones below are useful on their own and nothing is lost by stopping at one.

#### Milestones
| Milestone | After | You can… |
|---|---|---|
| **M1 · Reasoning** | row 8 | explain concurrency bugs with happens-before, estimate with napkin maths, read CPU and memory on a box |
| **M2 · Single-machine expert** | row 20 | write and debug concurrent Java, profile it, and trace the OS under it |
| **M3 · Production** | row 25 | load-test honestly, design for overload, fix the data layer, run observability |
| **M4 · Hero** | row 27 | handle live incidents and defend designs with numbers in interviews |

### Reading spine
Core book: **Brendan Gregg, *Systems Performance*, 2nd ed.** (one-time purchase). The rest is free online unless marked: Google *SRE book* and *SRE workbook*, *High Performance Browser Networking* (Grigorik), *Use The Index, Luke* (Winand), Ulrich Drepper's *What Every Programmer Should Know About Memory*, the AWS Builders' Library, Gregg's website (USE method, flame graphs, the 60-second checklist). Optional purchases: *Designing Data-Intensive Applications* (Kleppmann), *Release It!* (Nygard), *BPF Performance Tools* (Gregg).

### Open questions
- [ ] Lima VM vs Rancher Desktop's own VM for the Linux stages. Decide at P1 (proposal: a separate Lima VM, so experiments can't break the CKAD cluster)
- [ ] Where `Performance playbook.md` lives once it exists (proposal: this folder)


## Changes
- 2026-12-10: imported (roadmap, 112 drills as drafts, lessons). The plan text is unchanged except that links now point to repo paths. Review pending: decide what stays, goes or gets added before the subject opens.

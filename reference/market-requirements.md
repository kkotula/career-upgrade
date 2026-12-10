# Market requirements: high-performance JVM and distributed systems
> Job offers analysed 2026-10-27 (RTB House, trading, London low-latency): what the market asks for.

What companies doing **hard** JVM work actually ask for, taken from real offers (Oct 2026). This note is the "why" behind three parked tracks: `subjects/java-concurrency/roadmap.md`, `subjects/systems-performance/roadmap.md` and `subjects/distributed-systems/roadmap.md`. It changes no goal and opens no gate (see `AGENTS.md` § Gate for new subjects).

## Sources
| Offer | Flavour | Pay (B2B, net) | Link |
|---|---|---|---|
| RTB House, Senior SE / Tech Lead (Bidding Platform) | 📡 scale | 240–300 PLN/h | [justjoin](https://justjoin.it/job-offer/rtb-house-senior-software-engineer-tech-lead-warszawa-java) |
| Vistulo, Senior Java Backend (Core Java, Trading), NA bank | 💹 latency | 220–240 PLN/h | [justjoin](https://justjoin.it/job-offer/vistulo-senior-java-backend-engineer-core-java-trading-systems--krakow-java-e717d186) |
| Vistulo, Senior Java Trading Systems Engineer (equities/FX, order routing) | 💹 latency | 270–300 PLN/h | [justjoin](https://justjoin.it/job-offer/vistulo-senior-java-trading-systems-engineer-krakow-java) |
| JUXT, Java Engineer – Low Latency (London) | 💹 | — | [juxt.pro](https://www.juxt.pro/careers/java-engineer-low-latency/) |
| Luxoft, Senior Java (Low-Latency & JVM Performance) (London) | 💹 | — | [freehire](https://freehire.me/jobs/senior-java-developer-low-latency-jvm-performance-luxoft-ybbzelmd) |
| Grid Dynamics, Senior Low-Latency Java Engineer (FX, London) | 💹 | — | [freehire](https://freehire.me/jobs/senior-low-latency-java-engineer-grid-dynamics-uvixiwkc) |

Reference architectures read alongside: the **LMAX exchange** talk ([QCon slides](https://qconlondon.com/london-2017/system/files/presentation-slides/lmax-architecture.pdf)), an **RTB system design** walkthrough ([techinterview.org](https://techinterview.org/system-design-realtime-bidding/)) and the **Aerospike AdTech reference architecture** ([whitepaper](https://aerospike.com/files/white-papers/adtech-reference-architecture-whitepaper.pdf)).

## Two flavours, one core
| | 📡 Scale (AdTech / RTB) | 💹 Latency (trading) |
|---|---|---|
| The number | 20M+ requests/s, 90+ countries; a DSP answers in ~50 ms incl. network | p50 ~80 µs, p99.99 ~500 µs (LMAX, end to end) |
| Where the hard part lives | **Between** machines: fan-out, caches, geo, tail latency, capacity | **Inside** one JVM: threads, allocation, GC, jitter, one hot path |
| Typical design | Stateless bidders + in-memory KV (Aerospike, Memcached) + Kafka → ClickHouse/BigQuery | Single-threaded business logic, ring buffers, event sourcing, in-memory state, hot standby |
| Interview | Systems breadth, protocols, capacity estimates, leading designs | "Master" Java, Collections internals, verbal algorithms + live coding |

**The shared core:** a JVM engineer who reasons from the hardware up, **measures instead of guessing**, and can debug production. Spring/CRUD barely appears. Kubernetes is infrastructure, not the job.

## Domains, tools and where each is learned
Legend: 🟢 already covered by a track · 🟡 added on 27 Oct · 💹/📡 who asks for it.

### D1 · Concurrency and the memory model 💹📡
Threads, locks, CAS, `j.u.c` internals, false sharing, the single-writer principle.
→ 🟢 Java S1–S10.

### D2 · Low-latency JVM 💹 (asked by all four trading offers)
Zero-allocation / low-GC code, GC choice (ZGC, Shenandoah, large heap), JIT warm-up and deoptimisation, primitive collections, off-heap memory (`DirectByteBuffer`, `MemorySegment`, memory-mapped files), `Unsafe`/`VarHandle`/JNI awareness.
Tools named in offers: **LMAX Disruptor, Chronicle Queue/Map/Wire, Aeron, Agrona, JCTools, OpenHFT**.
→ 🟡 Java **S14–S16** (new).

### D3 · Measuring and diagnosing performance 💹📡
JMH, async-profiler, JFR/JMC, HdrHistogram, coordinated omission, flame graphs; from "estimating theoretical capacity to finding production bottlenecks" (RTB House).
→ 🟢 Java S11–S12, Performance P1–P2, P7, P9. 🟡 latency harness for µs systems in Java S14.

### D4 · Linux and hardware 💹📡
CPU caches, NUMA, memory-mapped files, page cache, TCP/UDP, CPU pinning/affinity, `isolcpus`, kernel bypass (awareness).
→ 🟢 Performance P3–P7. 🟡 thread affinity and jitter in Java S15.

### D5 · Networking and protocols 📡💹
DNS, HTTP/1.1 vs HTTP/2, gRPC, cookies (RTB House), TCP vs UDP, multicast, FIX, binary encoding (SBE).
→ 🟢 Performance P6 (OS side). 🟡 Java S16 (NIO/Netty/Aeron/SBE from Java), Distributed **D1**.

### D6 · Event-driven and messaging architecture 💹📡
Message queues, Kafka internals, ordering, idempotency, backpressure, event sourcing, sequencers, deterministic replay.
→ 🟡 Java S15 (in-process), Distributed **D7, D10**.

### D7 · Distributed systems, "from threads to geo-distributed clusters" 📡
Replication, partitioning, consistency, consensus, caching, failure, HA, multi-region.
→ 🟡 Distributed **D2–D9**. Overload/resilience is 🟢 Performance P10.

### D8 · Data stores 📡
Aerospike, Memcached, PostgreSQL, ClickHouse, Elasticsearch, MinIO, BigQuery: how each stores data and why it was picked.
→ 🟢 Performance P11 (operating a DB). 🟡 Distributed **D8** (storage engines), D6 (caches).

### D9 · Observability and production 📡💹
Prometheus, Graphite, Grafana, RUM, root-cause analysis, "support production issues".
→ 🟢 Performance P12–P13.

### D10 · DSA and Collections internals 💹 (interview gate)
"Strong grasp of algorithms, complexity and data structures", "Java Collections framework", verbal algorithms + live coding.
→ 🟡 Java **S13** (new). DSA track (parked, `DSA/`).

### D11 · Business domain 💹📡
Trading: order book, matching, OMS, smart order routing, market data, FIX. AdTech: OpenRTB, auctions, budget pacing, frequency capping, attribution.
Learnable on the job, but **one domain capstone** is a strong interview story.
→ 🟡 Java **S17** (matching engine, bidder), Distributed **D11** designs.

### D12 · Tech-lead skills 📡
Design docs, leading cross-team projects, code review, explaining trade-offs clearly.
→ Every final boss (S19, P14, D12) is spoken and defended out loud.

## What this means for the plan
1. **The Java track was generic; now it has a direction.** Five stages added for low latency (S13–S17). See the roadmap's *Market lens*.
2. **Performance track adopted** as the box-and-network leg (27 Oct; written 25 Oct, now `subjects/systems-performance/`).
3. **New Distributed systems track** for the many-machines leg and the system design interview.
4. Order and milestones across all three: `subjects/distributed-systems/roadmap.md` § Combined order (all three tracks).
5. **Nothing here starts before the gate opens.** CKAD first until the exam.

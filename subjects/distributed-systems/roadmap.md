# Distributed systems: roadmap
> Baseline frozen 2026-10-27 (the plan as written 25–27 Oct 2026, imported 2026-12-10). 13 stages; review pending before the subject opens.

The stage topics are in `topics/` (id = stage, e.g. `d00-foundations-and-estimation`); drills in `drills/` (status `draft` until their stage opens).

## Baseline (frozen 2026-10-27, do not edit)

## Distributed systems: from threads to geo-distributed clusters

> **Warning: Parked track**
> Written 27 Oct 2026. Like `subjects/java-concurrency/roadmap.md` and `subjects/systems-performance/roadmap.md`, this file does **not** open the gate in `AGENTS.md` § Gate for new subjects. It belongs to the parked *System design* track. CKAD stays first until the exam. This is the map, not the work.

Files for this track:
- **Roadmap** (this file): stages, reading, the combined order of all three tracks
- drills (`subjects/distributed-systems/drills/`): labs, estimation drills, design drills
- Weak spots (in each topic file)
- Why it exists: `reference/market-requirements.md`. The phrase comes from RTB House's offer: "concurrent programming and distributed systems, **from threads to geo-distributed clusters**".

### The three legs
| Track | Scope | Question it answers |
|---|---|---|
| Java (`subjects/java-concurrency/roadmap.md`) | One JVM | Is my code correct and fast with many threads? |
| Performance (`subjects/systems-performance/roadmap.md`) | One box + the network around it | Where does the time go, and why does it fall over at 90%? |
| **Distributed** (this) | Many machines, many regions | What happens when machines fail, clocks drift and the network lies? How do I design it? |

Topics that live in Performance are **linked, not repeated** here: queueing (P2), TCP/HTTP internals (P6), load testing (P9), timeouts/retries/load shedding (P10), databases and caches in operation (P11), observability (P12).

**The goal, as a checklist.** At the end you can:
1. Explain replication, consistency, consensus and partitioning with concrete failure scenarios, not definitions.
2. Build small distributed systems in Java and **have a checker prove them wrong** (Maelstrom/Jepsen), then fix them.
3. Implement Raft from the paper.
4. Pick and defend data stores the way the offers do (Aerospike vs Memcached vs Postgres vs ClickHouse vs Kafka).
5. Design an RTB bidder, an exchange and an ad analytics pipeline under interview conditions, with numbers.
6. Pass a 45–60 minute system design interview at a senior level.

### How this track works
Same system as everything else: decided before the session, timed where it makes sense, one log line in the log (`data/log.jsonl`).
Here the bottleneck is **reasoning under failure**. A design isn't done when it works on the happy path; it's done when you've said what happens when each piece dies, slows down or gets partitioned.

#### Drill types
The proof ladder from `subjects/java-concurrency/roadmap.md` § The proof ladder applies, plus the estimate rung from Performance. Tags:

| Tag | Type | What it means here |
|---|---|---|
| **N** | Estimate | Napkin maths before anything else: QPS, storage, bandwidth, nodes. Written down |
| **P** | Predict | Before running the checker: which anomaly will it find, under which fault? |
| **B** | Build | A Maelstrom node or a small service in Java |
| **V** | Verify | The checker (Maelstrom/Jepsen) passes under partitions, crashes and latency |
| **E** | Explain | Out loud: the failure scenario, step by step, with a timeline drawing |
| **R** | Read | A paper or chapter, then 5 questions from Claude, no notes |
| **D** | Design | A timed design (45 min) with Claude as the interviewer, graded on the rubric in the design rubric (`subjects/distributed-systems/subject.md` § Design rubric) |

#### Session format
Same block: 2 × 25 min, hard stop, 1 pomodoro is the minimum.
1. **Warm-up, 10 min:** one estimation drill (N) or explain one failure timeline from a previous stage.
2. **The day's drill.** Labs and designs are timed; reading is done in learning blocks, not in the morning block.

#### When a concept counts as owned
Same as Java: a **P** right first try, a **B/V** clean, and an **E** Claude can't poke a hole in, on two different days.

### Environment
| Piece | What for | Notes |
|---|---|---|
| JDK 25 + the drill repo | All labs, in Java | Same repo as the Java track (S0) |
| **Maelstrom** | The test bench for every lab. It runs your nodes, routes messages, injects partitions and checks consistency (built on Jepsen) | Needs a JDK, Graphviz and gnuplot (`brew install graphviz gnuplot`). Nodes talk JSON over stdin/stdout, so Java works fine. You write a small Java node library at D0 |
| **Gossip Glomers** (fly.io) | Six graded challenges on Maelstrom: echo, unique IDs, broadcast, grow-only counter, Kafka-style log, transactions | The docs use Go; you do them in Java |
| k3s (Rancher Desktop) | Kafka, ClickHouse, Postgres for D7–D8 | Reuses the CKAD cluster, installed with Helm |

### Progress map
```mermaid
flowchart TD
  classDef todo fill:#eee,stroke:#999,color:#333
  classDef now fill:#fde68a,stroke:#b45309,color:#111
  classDef done fill:#86efac,stroke:#15803d,color:#111

  subgraph A["Level A · Ground rules"]
    D0["D0 · Foundations and estimation"]:::todo --> D1["D1 · Networks, RPC and protocols"]:::todo --> D2["D2 · Time, order and clocks"]:::todo
  end
  subgraph B["Level B · Copies of data"]
    D3["D3 · Replication"]:::todo --> D4["D4 · Consistency models"]:::todo --> D5["D5 · Consensus and coordination"]:::todo
  end
  subgraph C["Level C · Scale"]
    D6["D6 · Partitioning and caching"]:::todo --> D7["D7 · Logs, messaging and streaming"]:::todo --> D8["D8 · Storage engines and data stores"]:::todo
  end
  subgraph Dg["Level D · The real world"]
    D9["D9 · Geo-distribution and HA"]:::todo --> D10["D10 · Transactions across services"]:::todo
  end
  subgraph E["Level E · Design"]
    D11["D11 · Design studio: the market's systems"]:::todo --> D12["D12 · Final boss: system design interviews"]:::todo
  end
  D2 --> D3
  D5 --> D6
  D8 --> D9
  D10 --> D11
```

### Stages at a glance
💹 = trading asks for it, 📡 = AdTech/scale asks for it. ★ = interview core.

| Stage | Focus | Lab / tool | Main reading | Sessions | Status |
|---|---|---|---|---|---|
| ★ D0 | Foundations: partial failure, system models, estimation, availability maths | Maelstrom echo, Java node lib | DDIA ch. 1–2, Kleppmann lectures 1–2 | 3 | ⏳ |
| ★ D1 | Networks, RPC and protocols: RPC semantics, idempotency, DNS, load balancing, HTTP/2, gRPC, cookies 📡 | Glomers: unique IDs | UDS part I, DDIA ch. 5 | 4 | ⏳ |
| ★ D2 | Time, order, clocks: skew, Lamport, vector clocks, HLC, leases, fencing | clock simulator | DDIA ch. 9, Lamport 1978 | 4 | ⏳ |
| ★ D3 | Replication: leader/follower, multi-leader, leaderless, quorums, gossip, CRDTs 📡 | Glomers: broadcast, g-counter | DDIA ch. 6, Dynamo paper | 6 | ⏳ |
| ★ D4 | Consistency models: linearizable → eventual, session guarantees, CAP, PACELC | Maelstrom checkers | DDIA ch. 10 (part 1), Jepsen's consistency map | 4 | ⏳ |
| ★ D5 | Consensus: Raft, leader election, leases, ZooKeeper/etcd, Aeron Cluster, KRaft 💹📡 | **Raft in Java** on Maelstrom `lin-kv` | Raft paper, MIT 6.5840 notes | 8 | ⏳ |
| ★ D6 | Partitioning and caching: consistent hashing, rebalancing, hot keys, cache patterns, Aerospike/Memcached 📡 | hash ring + hot-key sim | DDIA ch. 7, *Scaling Memcache at Facebook* | 4 | ⏳ |
| ★ D7 | Logs, messaging, streaming: Kafka internals, delivery semantics, ordering, event sourcing, windows 📡💹 | Glomers: Kafka-style log; Kafka on k3s | DDIA ch. 12–13, *The Log* (Kreps) | 6 | ⏳ |
| D8 | Storage engines: B-tree vs LSM, WAL, columnar (ClickHouse, BigQuery), inverted index, object storage 📡 | a tiny LSM store | DDIA ch. 4, *Database Internals* part I | 5 | ⏳ |
| D9 | Geo-distribution and HA: multi-region, GeoDNS/anycast, failover, cells, tail at scale 📡 | 3-region sim in Maelstrom | *The Tail at Scale*, AWS Builders' Library | 4 | ⏳ |
| D10 | Transactions across services: isolation anomalies, 2PC, sagas, outbox, exactly-once effects, deterministic DBs 💹📡 | Glomers: transactions | DDIA ch. 8, Calvin paper | 5 | ⏳ |
| ★ D11 | Design studio: RTB, exchange, ad analytics, market data, plus the classics 💹📡 | 45-min design drills | *System Design Interview* vol. 1–2 (Xu) | 8 | ⏳ |
| ★ D12 | Final boss: three full mock interviews + your own cheat sheet | — | your notes | 3 | ⏳ |
| | | | | **~64** | |

### The stages

#### D0 · Foundations and estimation
**Goal:** think in partial failures and numbers from day one.
**Concepts:** what makes a system distributed (partial failure, no global clock, unreliable network); the fallacies of distributed computing; system models: crash-stop vs crash-recovery vs Byzantine, synchronous vs asynchronous vs partially synchronous; the two generals problem; safety vs liveness; availability maths (nines, components in series and in parallel); estimation (QPS, storage, bandwidth, number of machines), building on P2 (`subjects/systems-performance/topics/p02-numbers-and-queueing.md`).
**Lab:** set up Maelstrom, write a small Java node library (read JSON from stdin, reply on stdout, message ids), pass Glomers *echo*.
**Exit check:**
1. A request to another node timed out. List everything that might have happened, and what you can and can't conclude.
2. Safety vs liveness: one example of each from a system you know.
3. Two services at 99.9% each, called in series. Availability? And with two replicas of each in parallel?
4. RTB House: 20M requests/s, average bid request 1 KB. Inbound bandwidth? Machines, if one does 20k req/s at 50% CPU?
5. Why does the asynchronous model make some problems impossible, and why do real systems still work?

#### D1 · Networks, RPC and protocols
**Goal:** know what one network call really promises, and the protocols RTB House lists by name.
**Concepts:** RPC vs local calls; at-most-once, at-least-once and "exactly-once" (an effect, not a delivery); idempotency keys and deduplication; timeouts and retries (deep dive in P10 (`subjects/systems-performance/topics/p10-overload-and-resilience.md`)); DNS: TTLs, caching, GeoDNS, anycast; load balancing: L4 vs L7, round robin vs least-requests vs power of two choices, consistent client-side balancing; HTTP/1.1 vs HTTP/2 vs HTTP/3 (what each fixes); gRPC: deadlines, streaming, keep-alive; service discovery; cookies, third-party cookies and cookie syncing in AdTech; encoding and schema evolution (Avro, protobuf, SBE: compatibility rules). TCP internals stay in P6 (`subjects/systems-performance/topics/p06-network-and-i-o-models.md`).
**Lab:** Glomers *unique IDs*, then a Snowflake-style ID generator and its failure modes (clock going backwards).
**Exit check:**
1. A payment request times out. Is it safe to retry? Make it safe.
2. Why does "power of two random choices" balance load almost as well as least-loaded, at a fraction of the cost?
3. How does GeoDNS send a user to the nearest region, and why does failover through DNS take minutes?
4. What does HTTP/2 fix over HTTP/1.1, and what does it **not** fix (head-of-line blocking in TCP)?
5. Add a field to a message read by 50 services deployed at different times. What are the compatibility rules?

#### D2 · Time, order and clocks
**Goal:** stop trusting wall clocks, and know what to use instead. This is happens-before again (Java S3), across machines.
**Concepts:** physical clocks, NTP and skew, monotonic vs time-of-day clocks; Lamport clocks; vector clocks; hybrid logical clocks; causality and concurrent events; total order broadcast; leases and why a paused process breaks them (GC pause!); fencing tokens; TrueTime (Spanner) as the "pay for a bounded clock" option.
**Lab:** a simulator of 3 nodes with skewed clocks: last-write-wins loses a write; then Lamport and vector clocks detect what really happened.
**Exit check:**
1. Why is "last write wins" with wall clocks dangerous? Show a lost write on a timeline.
2. Lamport vs vector clocks: what can each tell you?
3. A lock holder has a 10 s lease and a 15 s GC pause. Draw what happens, then fix it with a fencing token.
4. How is distributed happens-before like the JMM's, and how is it different?
5. What does Spanner buy with TrueTime, and what does it cost?

#### D3 · Replication
**Goal:** know every way to keep copies, and exactly how each loses data.
**Concepts:** leader/follower (sync vs async, replication lag, failover, split brain); read-your-writes, monotonic reads, consistent prefix; multi-leader and conflict resolution; leaderless (Dynamo): quorums (w + r > n), sloppy quorums and hinted handoff, read repair, anti-entropy with Merkle trees; gossip protocols; CRDTs (G-counter, PN-counter, OR-set).
**Labs:** Glomers *broadcast* (all parts, including efficiency targets under partitions) and *grow-only counter*.
**Market lens:** Aerospike and Cassandra-style stores in AdTech; hot standby replication at LMAX. 📡💹
**Exit check:**
1. Async replication, leader dies. Which writes are lost, and what can go wrong when the old leader comes back?
2. w + r > n: why does it still not give you linearizability?
3. Your broadcast solution: messages per operation and latency under a partition. Defend the topology.
4. Two users edit offline in a multi-leader setup. Three ways to resolve the conflict.
5. How does a G-counter converge without coordination?

#### D4 · Consistency models
**Goal:** name the guarantee a system gives, and how a checker proves it doesn't.
**Concepts:** linearizability, sequential consistency, serializability (and strict serializability), causal consistency, eventual consistency, session guarantees; CAP stated correctly; PACELC; why linearizability is expensive (and when you need it: locks, leader election, uniqueness); how Jepsen/Knossos/Elle check histories.
**Lab:** break your own D3 store on purpose until Maelstrom's checker reports a linearizability violation, and read its output.
**Exit check:**
1. Linearizable vs serializable: one example that is one and not the other.
2. Explain CAP without the "pick two" slogan.
3. What does PACELC add that CAP misses?
4. Read a checker's failing history out loud: which operation made it impossible?
5. Which parts of an RTB system need strong consistency, and which can be eventual?

#### D5 · Consensus and coordination
**Goal:** implement Raft and know what it costs. The biggest stage.
**Concepts:** why consensus (leader election, atomic commit, total order); FLP in one sentence; Paxos in one page; Raft in depth: terms, elections, log replication, commit index, safety argument, membership changes, snapshots; read paths (leader leases vs read index); ZooKeeper/etcd as coordination services (locks, leader election, config); Kafka's KRaft; Aeron Cluster (Raft for low-latency trading, links to Java S16).
**Lab:** Raft in Java on Maelstrom's `lin-kv` workload (the Maelstrom guide has a Raft chapter), step by step: election → replication → commit → linearizable reads, all under partitions.
**Exit check:**
1. Why does Raft need a majority, and why can two leaders exist at once without breaking safety?
2. Walk through a log conflict after a leader change, and how Raft repairs it.
3. Why isn't reading from the leader automatically linearizable?
4. When would you use ZooKeeper/etcd instead of running your own consensus?
5. Raft adds a network round trip per write. How does a trading system with Aeron Cluster still get low latency?

#### D6 · Partitioning and caching
**Goal:** spread data and load, and survive the key that gets half the traffic.
**Concepts:** key-range vs hash partitioning; consistent hashing, virtual nodes, rendezvous hashing; rebalancing; request routing; local vs global secondary indexes; hot keys and skew (splitting, salting, replicas for reads); cache patterns (cache-aside, read/write-through, write-behind); invalidation; cache stampede, leases and early refresh (your H5 single-flight cache); Memcached at scale; Aerospike's hybrid memory (index in RAM, data on SSD); probabilistic structures: Bloom filters, Count-Min Sketch, HyperLogLog (frequency caps, unique users).
**Lab:** a consistent-hash ring with virtual nodes: add and remove nodes, measure moved keys and load spread; then a hot-key simulation and two mitigations.
**Exit check:**
1. Why does `hash(key) % n` hurt when n changes, and how does consistent hashing fix it?
2. A celebrity key gets 50% of reads. Three options and their costs.
3. Cache-aside vs write-through: what goes stale, and when?
4. Explain a cache stampede and two fixes.
5. Frequency capping for 1B users: exact vs Count-Min Sketch. What error do you accept?

#### D7 · Logs, messaging and streaming
**Goal:** know Kafka inside out, and when a log is the right backbone.
**Concepts:** the log as a data structure; Kafka internals: partitions, segments, replication, ISR, `acks`, `min.insync.replicas`, idempotent producer, transactions, consumer groups, rebalancing, offsets, log compaction; ordering (per partition only); delivery semantics end to end; backpressure; event sourcing and CQRS; stream processing: event time vs processing time, windows, watermarks, late data, state stores; queues vs logs (RabbitMQ vs Kafka); Aeron vs Kafka.
**Labs:** Glomers *Kafka-style log*; then Kafka on k3s: kill a broker under load with different `acks` settings and count lost or duplicated messages.
**Market lens:** RTB House runs Kafka; trading systems use sequenced logs (the LMAX journal, Chronicle Queue). 📡💹
**Exit check:**
1. `acks=1` vs `acks=all` with `min.insync.replicas=2`: which failures lose data?
2. How does Kafka give "exactly-once", and where does that promise end?
3. Why does Kafka only guarantee order per partition, and how do you choose a key?
4. A consumer rebalance in the middle of processing: what can happen, and how do you make it safe?
5. Counting ad clicks per minute with late events: windows, watermarks, and what you do with a click that arrives 10 minutes late.

#### D8 · Storage engines and data stores
**Goal:** know how each store in the offers stores bytes, so you can say why it was picked.
**Concepts:** B-trees vs LSM trees (memtable, SSTables, compaction, write and read amplification, Bloom filters); the write-ahead log; row vs column storage, compression and vectorised execution (ClickHouse, BigQuery); inverted indexes (Elasticsearch); object storage (S3, MinIO); in-memory + SSD stores (Aerospike); choosing a store from access patterns. Operating them (indexes, pools, query plans) is P11 (`subjects/systems-performance/topics/p11-data-layer.md`).
**Lab:** a tiny LSM key-value store in Java: WAL, memtable, flush to sorted files, Bloom filter, one compaction strategy, crash recovery (reuses your J16.2 journal).
**Exit check:**
1. Why are LSM trees fast at writes, and what do they pay on reads?
2. Why is ClickHouse fast for "clicks per campaign per hour" and slow for single-row updates?
3. What does Aerospike keep in RAM and what on SSD, and why does that fit AdTech?
4. Pick stores for user profiles, budgets, impression logs and reporting in a bidder. Defend each.
5. What does the WAL protect, and what does `fsync` cost (see P5)?

#### D9 · Geo-distribution and high availability
**Goal:** run in many regions and lose one without users noticing.
**Concepts:** single-region vs active-passive vs active-active; data locality and data residency; routing users (GeoDNS, anycast, latency-based); cross-region replication and conflicts; failover, RTO and RPO; static stability; cell-based architecture and blast radius; shuffle sharding; tail latency at fan-out and hedged requests (the mechanics are in P10 (`subjects/systems-performance/topics/p10-overload-and-resilience.md`)); graceful degradation (a bidder that bids less instead of failing); safe deployments across regions.
**Lab:** a 3-region simulation in Maelstrom (high latency between groups): measure what each replication choice from D3 costs in latency and in lost writes during a region partition.
**Exit check:**
1. Active-active vs active-passive for a bidder vs for an exchange. Why different?
2. Define RTO and RPO for a system you've built, and what sets each.
3. A region goes dark. Walk through the next 5 minutes of your design.
4. Why does fan-out to 100 servers make p99 the common case, and what do you do about it?
5. What is a cell-based architecture, and what does it cost you?

#### D10 · Transactions across services
**Goal:** keep data correct when one operation touches many services.
**Concepts:** ACID; isolation levels and their anomalies (dirty read, lost update, write skew, phantoms); snapshot isolation; serializable via 2PL vs SSI; two-phase commit and why it blocks; sagas and compensation; the transactional outbox; idempotent consumers; "exactly-once" effects end to end; deterministic databases (Calvin) and how they mirror the LMAX sequencer.
**Labs:** Glomers *totally-available transactions*; then a saga (reserve budget → place bid → confirm) with failure injection.
**Exit check:**
1. Show write skew with a concrete example, and which isolation level prevents it.
2. Why does 2PC block, and what happens if the coordinator dies after "prepare"?
3. Saga vs 2PC: when each?
4. Why do you need an outbox to publish an event after a DB write?
5. How does a deterministic sequencer (LMAX, Calvin) avoid distributed transactions?

#### D11 · Design studio: the market's systems
**Goal:** design the systems from the offers, timed, with numbers. 8 sessions = about 12 designs.
**Format:** 45 min, Claude as the interviewer, graded with the rubric (`subjects/distributed-systems/subject.md` § Design rubric). Each design ends with a one-page note in `subjects/distributed-systems/labs/`.
**The list** (order decided at the time; 📡💹 first):
1. RTB bidder (DSP) at 1M bid requests/s in 3 regions, 50 ms budget 📡
2. Ad impression and click aggregation (Kafka → ClickHouse), counts users can bill on 📡
3. Budget pacing and frequency capping across regions 📡
4. Real User Monitoring ingestion (RTB House's nice-to-have) 📡
5. A stock exchange: matching engine with a hot standby 💹
6. Market data distribution to 10 000 clients 💹
7. Smart order router 💹
8. Distributed rate limiter
9. Distributed key-value store (Dynamo/Aerospike-like)
10. Unique ID generator
11. Kafka-like distributed log
12. Notification / fan-out system, or a distributed job scheduler

**Exit check:** the D12 mocks.

#### D12 · Final boss: system design interviews
1. **Three full mocks** (60 min each): AdTech-style (Claude picks from the 📡 list, with a capacity deep dive), trading-style (💹, with a latency and failover deep dive), and a generic big-tech one you haven't practised.
2. **Cheat sheet:** write `Distributed systems cheat sheet.md` from memory: numbers, patterns, failure modes, trade-offs. Claude reviews it like an interviewer.
3. Shared with Java's J19.4 (`subjects/java-concurrency/drills/`, topic `s19-final-boss`) market mocks: one week, two kinds of interviews.

### Reading spine
**Core (buy):**
- **Kleppmann & Riccomini, *Designing Data-Intensive Applications*, 2nd ed. (O'Reilly, March 2026).** The backbone. Chapter map: 1–2 → D0, 3 → D8, 4 → D8, 5 → D1, 6 → D3, 7 → D6, 8 → D10, 9 → D2, 10 → D4–D5, 11 → D7 (batch), 12–13 → D7, 14 → read for pleasure.
- **Alex Xu, *System Design Interview* vol. 1 and 2.** Vol. 2 has *Ad Click Event Aggregation* and *Stock Exchange* chapters, which are D11 #2 and #5.

**Free:**
- Martin Kleppmann's Cambridge *Distributed Systems* lecture series (videos + lecture notes). Short, precise, the best first pass for D0–D5.
- MIT 6.5840 (Spring 2026): lecture notes and the paper list. The labs are in Go; here Raft is done in Java on Maelstrom instead.
- Gossip Glomers (fly.io) and the Maelstrom guide.
- Papers: Lamport, *Time, Clocks, and the Ordering of Events* (D2); *Dynamo* (D3); *In Search of an Understandable Consensus Algorithm* (Raft, D5); *ZooKeeper* (D5); *Scaling Memcache at Facebook* (D6); *Kafka* + Jay Kreps' *The Log* (D7); *Bigtable* (D8); *The Tail at Scale* and *Spanner* (D9); *Calvin* (D10).
- Jepsen's analyses and consistency map (D4).
- AWS Builders' Library (D9, also in the Performance track).

**Optional:** Vitillo, *Understanding Distributed Systems* (2nd ed.), the gentlest overview. Petrov, *Database Internals* (D8). Narkhede et al., *Kafka: The Definitive Guide* (2nd ed., D7).

### Combined order (all three tracks)
The three tracks share theory (happens-before, queueing, failure), so they're interleaved. One row = one stage. This table replaces the one in `subjects/systems-performance/roadmap.md` § Combined order with the Java track.

#### Phase 1 · Foundations → M1 *Interview-viable*
| # | Stage | Why here |
|---|---|---|
| 1 | Java S0 · Harness | — |
| 2 | Java S1 · Threads 101 | — |
| 3 | Java S2 · Shared state breaks | — |
| 4 | P1 · Methodology | Vocabulary for everything after |
| 5 | P2 · Numbers and queueing | Estimation for every later stage |
| 6 | D0 · Foundations and estimation | Same numbers, many machines |
| 7 | Java S3 · Hardware and JMM | — |
| 8 | D2 · Time, order and clocks | Happens-before, across machines, while S3 is fresh |
| 9 | Java S4 · Monitors | — |
| 10 | Java S5 · Locks and synchronizers | — |
| 11 | Java S6 · Atomics | — |
| 12 | D1 · Networks, RPC and protocols | — |
| 13 | D3 · Replication | — |
| 14 | Java S7 · Executors | Little's law from P2 |
| 15 | Java S8 · Concurrent collections | — |
| 16 | Java S13 · Collections internals ★ | Straight after S8 |
| 17 | D4 · Consistency models | — |
| 18 | D11 · Designs 8–10 (rate limiter, KV store, IDs) | First timed designs |

#### Phase 2 · One machine, fast → M2 *Low-latency credible* 💹
| # | Stage | Why here |
|---|---|---|
| 19 | P3 · CPU | — |
| 20 | P4 · Memory | — |
| 21 | Java S9 · CompletableFuture | — |
| 22 | Java S10 · Virtual threads | — |
| 23 | P6 · Network and I/O models | Same I/O topic from the OS side |
| 24 | P5 · Disk | Before journals in S16 |
| 25 | Java S11 · Diagnostics | — |
| 26 | P7 · perf and eBPF | OS partner of S11 |
| 27 | Java S12 · Performance engineering | — |
| 28 | Java S14 · Allocation, GC, JIT | — |
| 29 | Java S15 · Inter-thread messaging | — |
| 30 | Java S16 · Off-heap and I/O | — |
| 31 | P9 · Load testing | Needed for the S17 numbers |
| 32 | Java S17 · Exchange half (J17.1–J17.3, J17.5) | First interview story |

#### Phase 3 · Many machines → M3 *Scale credible* 📡
| # | Stage | Why here |
|---|---|---|
| 33 | D5 · Consensus (Raft) | — |
| 34 | D6 · Partitioning and caching | — |
| 35 | D8 · Storage engines | Reuses the S16 journal |
| 36 | D7 · Logs and streaming | — |
| 37 | D10 · Transactions across services | — |
| 38 | P8 · Containers | — |
| 39 | P10 · Overload and resilience | — |
| 40 | P11 · Data layer | — |
| 41 | D9 · Geo-distribution and HA | Needs D3–D7 and P10 |
| 42 | P12 · Observability | Before the game days |
| 43 | Java S17 · Bidder half (J17.4, J17.C) | Second interview story |
| 44 | D11 · The other designs | — |

#### Phase 4 · Hero → M4
| # | Stage | Why here |
|---|---|---|
| 45 | Java S18 + P13 game days | Alternate: one capstone, one game day |
| 46 | Java S19 + P14 + D12 | One final stretch: all the mocks |

#### Size, honestly
| Phase | Sessions | As the main track (4/week) | Milestone: you can… |
|---|---|---|---|
| 1 | ~80 | ~20 weeks | **M1 Interview-viable:** explain concurrency with happens-before, estimate, reason about replication and consistency, do basic designs. Start applying to strong senior backend roles |
| 2 | ~72 | ~18 weeks | **M2 Low-latency credible:** zero-garbage hot paths, Disruptor-style pipelines, profile anything, a matching engine with numbers. Apply to trading roles |
| 3 | ~58 | ~15 weeks | **M3 Scale credible:** Raft, Kafka, storage engines, multi-region designs, a bidder with numbers. Apply to AdTech/scale roles |
| 4 | ~26 | ~7 weeks | **M4 Hero:** live incidents, mocks passed |
| **All** | **~236** | **~60 weeks** | |

That's over a year of mornings **after** CKAD. That's fine:
- **Every milestone is useful on its own.** You don't need M4 to change jobs; M1 or M2 is enough to start interviewing.
- **Nothing is lost by stopping** at a milestone, or by a bad week. The weekly review shrinks the plan, never "catches up".
- **DSA isn't in these numbers.** Live coding is a gate for the trading offers, so DSA probably has to run alongside from about M1. That's a decision for a weekly review, not for this file (see open questions).

### Open questions
- [ ] When the track starts. Decided by the gate in `AGENTS.md`, not by this file
- [ ] When DSA joins, and in what dose (proposal: from M1, 1 session a week of timed problems). Decide at a weekly review
- [ ] Where design notes live: proposal `subjects/distributed-systems/labs/`, one note per design


## Changes
- 2026-12-10: imported (roadmap, 69 drills as drafts). The plan text is unchanged except that links now point to repo paths. Review pending: decide what stays, goes or gets added before the subject opens.

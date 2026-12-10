# Java concurrency: roadmap
> Baseline frozen 2026-10-27 (the plan as written 25–27 Oct 2026, imported 2026-12-10). 20 stages; review pending before the subject opens.

The stage topics are in `topics/` (id = stage, e.g. `s00-harness-and-tools`); drills in `drills/` (status `draft` until their stage opens).

## Baseline (frozen 2026-10-27, do not edit)

## Java concurrency: zero to hero

> **Warning: Parked track**
> Written 25 Oct 2026. This file does **not** open the gate in `AGENTS.md` § Gate for new subjects. Java sessions start only at a weekly review where the gate opens (≥ 4/5 for two weeks in a row; the earliest possible is the 8 Nov review), and CKAD stays the main block until the exam. Until then this is the map, not the work.

Files for this track:
- **Roadmap** (this file): the stages, the rules, the progress map
- Drill bank (`subjects/java-concurrency/drills/`): every drill, with target times and results
- lessons (`subjects/java-concurrency/lessons.md`): the untimed lessons (memory model, hardware, locks, GC…)
- Weak spots: mistakes that keep coming back
- Companion tracks: `subjects/systems-performance/roadmap.md` (OS, network, containers, load testing, production) and `subjects/distributed-systems/roadmap.md` (many machines, system design). The order of all three lives in `subjects/distributed-systems/roadmap.md` § Combined order (all three tracks)
- Why the market cares: `reference/market-requirements.md` (27 Oct)
- Old notes, kept as reference: `subjects/java-concurrency/reference/old-notes/concurrency.md`, `subjects/java-concurrency/reference/old-notes/java-concurrency-abstractions.md`, `subjects/java-concurrency/reference/old-notes/java-memory-model.md`. They'll be rewritten in your own words at the end (drill J19.3). Some corrections are already listed in lessons (`subjects/java-concurrency/lessons.md` § Corrections to the existing notes)

### How this track works
Same system as CKAD: the task is decided before the session, every drill has a target time, and one line goes into the log (`data/log.jsonl`).
One big difference: in CKAD the bottleneck is **speed**. Here it's **understanding**. A concurrency bug can pass every test and still be there. So a drill isn't done when the code runs. It's done when you can predict it, reproduce it, explain it and prove the fix.

#### The proof ladder
Every drill is tagged with the rungs it trains.

| Rung | Tag | What it means |
|---|---|---|
| 1. Predict | **P** | Before running, write down **every** possible outcome, not only the likely one. Run it after |
| 2. Reproduce | **R** | Make the bug happen on demand: stress loop, jcstress, or a thread dump that shows it |
| 3. Explain | **E** | Name the mechanism out loud: the missing happens-before edge, the thread state, the rule |
| 4. Fix | **F** | The smallest change that fixes it, plus the edge or invariant that change adds |
| 5. Prove | **V** | A test that failed before and passes after. Also say why a passing test isn't proof |
| 6. Measure | **M** | When the fix has a cost: JMH or profiler numbers, not feelings |

Other tags: **B** = build from a spec, **T** = tool drill, **C** = capstone.

##### When a concept counts as owned
A concept gets ✅ only after all three, on **two different days**:
1. a **P** right on the first try,
2. a **B** or **F** drill clean within the target,
3. an **E** out loud, without notes, that Claude can't poke a hole in.

Same idea as Weak spots (in each topic file) in CKAD: an item leaves the list after 2 clean reps on different days.

#### Session format
Same block as CKAD: 2 × 25 min, hard stop, 1 pomodoro is the minimum.
1. **Warm-up, 10 min:** type one idiom from `subjects/java-concurrency/roadmap.md` § Idioms to type from memory in vim, from memory. Run it with `java X.java`.
2. **Refresh rep, ~5 min:** an older drill, or one explain question from an earlier exit check (Claude asks, you answer out loud).
3. **The day's drill, timed.** Allowed: javadoc, the JLS, `--help` of the tools. Not allowed: Google, Stack Overflow, AI. Think out loud before asking for a hint.

**Learning blocks** (untimed, understanding first) take the lessons from lessons (`subjects/java-concurrency/lessons.md`).
**Every stage** ends with a capstone and an **exit check**. The next stage opens after the exit check.

##### Rules for predict drills
- Write the prediction **in the log line or a comment** before running. A prediction you didn't write down doesn't count.
- "It prints 2 000 000" is not a prediction. "Anything from 2 to 2 000 000, most often around X, because…" is.
- Racy code runs **many times** (the `Repeat` helper from J0.4, or jcstress), never once.
- Your Mac is **Apple Silicon (ARM)**. ARM reorders more than x86, so some bugs show up here that a laptop with Intel would hide. That's good for learning. Write down which machine a result came from.

### Market lens
Added 27 Oct from real offers (RTB House, trading roles at banks, London low-latency shops). Full analysis: `reference/market-requirements.md`.
Until then this track was generic concurrency. The offers show what concurrency **means at work**: a hot path measured in microseconds (💹 trading) or 20M requests/s across many machines (📡 AdTech). Two changes follow:
1. **Five new stages, S13–S17** (Level 6 below): Collections internals, allocation/GC/JIT for latency, inter-thread messaging (Disruptor), off-heap and low-latency I/O, and two domain capstones (an exchange and a bidder). The old S13/S14 are now **S18/S19**.
2. **A "Market lens" line** in the existing stages, saying what the offers ask for there.

**★ Interview core.** Stages marked ★ are what the offers test directly. If time runs short, finish the ★ stages first and treat the rest as depth.

| Market ask (from the offers) | Where it's trained |
|---|---|
| "Multi-threading, concurrency, memory management" | S1–S10 |
| "Java standard library breadth **and internals**", "Java Collections framework" | **S13** |
| "Zero-GC / low-allocation design", "JVM tuning and GC" | **S14** |
| LMAX Disruptor, JCTools, "event-driven", "single writer" | S6, **S15** |
| Chronicle, Aeron, off-heap, memory-mapped files, TCP/UDP | **S16** (+ P6 (`subjects/systems-performance/topics/p06-network-and-i-o-models.md`)) |
| "Diagnosing production performance issues measured in microseconds" | S11, S12, S14 |
| "Order management / routing", "estimating theoretical capacity" | **S17** |
| Verbal algorithms + live coding | S13, S19 (+ DSA track) |

### Progress map
Claude marks a finished stage by changing `:::todo` to `:::done` (and `:::now` for the current one).

```mermaid
flowchart TD
  classDef todo fill:#eee,stroke:#999,color:#333
  classDef now fill:#fde68a,stroke:#b45309,color:#111
  classDef done fill:#86efac,stroke:#15803d,color:#111

  subgraph L1["Level 1 · Foundations"]
    S0["S0 · Harness and tools"]:::todo --> S1["S1 · Threads 101"]:::todo --> S2["S2 · Shared state breaks"]:::todo
  end
  subgraph L2["Level 2 · Under the hood"]
    S3["S3 · Hardware and the Java Memory Model"]:::todo
  end
  subgraph L3["Level 3 · The toolbox"]
    S4["S4 · Monitors, wait/notify, deadlock"]:::todo --> S5["S5 · Locks and synchronizers"]:::todo --> S6["S6 · Atomics, CAS, lock-free"]:::todo
    S6 --> S7["S7 · Executors and thread pools"]:::todo --> S8["S8 · Concurrent collections"]:::todo
    S8 --> S9["S9 · CompletableFuture, ForkJoin, streams"]:::todo --> S10["S10 · Virtual threads, structured concurrency"]:::todo
  end
  subgraph L4["Level 4 · Seeing inside the JVM"]
    S11["S11 · Diagnostics: dumps, JFR, profilers, heap"]:::todo --> S12["S12 · Performance engineering"]:::todo
  end
  subgraph L6["Level 6 · Low latency (market, added 27 Oct)"]
    S13["S13 · Collections and JDK internals"]:::todo
    S14["S14 · Allocation, GC and JIT for latency"]:::todo --> S15["S15 · Inter-thread messaging, Disruptor"]:::todo
    S15 --> S16["S16 · Off-heap, journals, low-latency I/O"]:::todo --> S17["S17 · Domain capstones: exchange + bidder"]:::todo
  end
  subgraph L5["Level 7 · Hero"]
    S18["S18 · Mixed capstones and incident sims"]:::todo --> S19["S19 · Final boss: interview + teach-back"]:::todo
  end
  S2 --> S3 --> S4
  S8 --> S13
  S10 --> S11
  S12 --> S14
  S13 --> S17
  S17 --> S18
```

### Stages at a glance
Sessions = one 2 × 25-min block. Estimates, not promises.

★ = interview core (see `subjects/java-concurrency/roadmap.md` § Market lens). 💹 = trading asks for it, 📡 = AdTech/scale asks for it.

| Stage | Focus | Lesson | Tool of the stage | Sessions | Status | Exit check |
|---|---|---|---|---|---|---|
| S0 | Harness: JDK, single-file runs, jcstress + JMH projects, `Repeat` helper | — | `jps`, `jcmd`, `jshell` | 2 | ⏳ | — |
| ★ S1 | Threads 101: start/join, states, daemon, interrupt, uncaught exceptions | — | `jcmd Thread.print` | 4 | ⏳ | — |
| ★ S2 | Shared state breaks: lost updates, check-then-act, visibility, escaping `this` | L1 | `javap -c`, `Repeat` | 5 | ⏳ | — |
| ★ S3 | Hardware and JMM: caches, store buffers, reordering, happens-before, safe publication | L2, L3, L4 | **jcstress** | 6 | ⏳ | — |
| ★ S4 | Monitors: `synchronized`, `wait`/`notify`, deadlock and how to detect it | L5 | thread dumps, `ThreadMXBean`, JOL | 5 | ⏳ | — |
| ★ S5 | `java.util.concurrent` locks and synchronizers | L5 | **JFR** (`jdk.ThreadPark`) | 6 | ⏳ | — |
| ★ S6 | Atomics, CAS, lock-free, false sharing, `VarHandle` | L6 | **JMH**, JOL | 6 | ⏳ | — |
| ★ S7 | Executors and thread pools | L7 | JFR, `jcmd GC.heap_info` | 6 | ⏳ | — |
| ★ S8 | Concurrent collections and blocking queues | — | stress tests | 4 | ⏳ | — |
| S9 | `CompletableFuture`, ForkJoin, parallel streams | L8 | async-profiler (`wall`) | 5 | ⏳ | — |
| S10 | Virtual threads, scoped values, structured concurrency | L8 | `jcmd Thread.dump_to_file`, JFR pinning | 5 | ⏳ | — |
| ★ S11 | Diagnostics: dumps, JFR/JMC, async-profiler, heap dumps, GC logs | L9 | **JMC, async-profiler, Eclipse MAT** | 7 | ⏳ | — |
| ★ S12 | Performance engineering: contention, scaling, latency | L10 | JMH profilers, HdrHistogram | 6 | ⏳ | — |
| ★ S13 | Collections and JDK internals: `HashMap`/CHM inside, object layout, boxing, primitive collections 💹 | L11 | **JOL**, JMH | 5 | ⏳ | — |
| S14 | Allocation, GC and JIT for latency: zero-garbage hot paths, GC choice, warm-up, deopt 💹 | L12 | async-profiler `alloc`, `-prof gc`, Epsilon, jHiccup | 6 | ⏳ | — |
| S15 | Inter-thread messaging: single writer, SPSC rings, padding, wait strategies, **Disruptor** 💹📡 | L13 | JCTools, Disruptor, HdrHistogram | 6 | ⏳ | — |
| S16 | Off-heap, journals and low-latency I/O: `MemorySegment`, mmap, SBE, NIO/Netty, **Aeron** 💹📡 | L14 | Netty, Aeron, SBE, Chronicle Queue | 6 | ⏳ | — |
| ★ S17 | Domain capstones: matching engine + bidder, with numbers 💹📡 | — | everything | 6 | ⏳ | — |
| S18 | Mixed capstones and incident simulations | — | everything | 8 | ⏳ | — |
| ★ S19 | Final boss: mock interviews (incl. market-style), teach-back, notes rewrite | — | — | 4 | ⏳ | — |
| | | **14 lessons** | | **~108** | | |

#### Pacing
- **As the second block** (after the gate opens, CKAD still first): ~2 sessions a week → about a year. Fine. There's no deadline on this track.
- **As the main track** (after the CKAD exam, ~Feb 2027): 4 of 5 mornings → about 27 weeks, plus one lesson a week in the learning blocks.
- **★ core only** (S0–S8, S11–S13, S17, S19): ~67 sessions, about 17 weeks as the main track.
- With the companion tracks, the whole path is much bigger. The combined order, milestones and an honest size live in `subjects/distributed-systems/roadmap.md` § Combined order (all three tracks).
- Weekly review rule still applies: a bad week shrinks the plan. Never "catch up".

### The stages

#### S0 · Harness and tools
**Goal:** run any drill in under a minute: a single file, a jcstress test or a JMH benchmark.
- JDK **25 (LTS)** or newer via SDKMAN (`sdk install java 25-tem`). Check `java -version`.
- Single-file programs: `java Drill.java` (no `javac`, no build tool). Most drills use this.
- Two small Maven projects from archetypes: **jcstress** (concurrency tests) and **JMH** (benchmarks). Kept in a separate repo, not in this repo (see `subjects/java-concurrency/roadmap.md` § Open questions).
- `Repeat` helper: runs a racy snippet N times and counts each distinct outcome.
- First look at a running JVM: `jps -l`, `jcmd <pid> help`, `jcmd <pid> Thread.print`.

#### S1 · Threads 101
**Goal:** a thread's whole life, with no surprises.
**Concepts:** `Thread`, `Runnable`, `start()` vs `run()`, `join()`, `sleep()`, names, daemon vs user threads, the 6 thread states, interruption as a *request* (cooperative cancellation), uncaught exception handlers, `ThreadLocal`, the `Thread.Builder` API.
**Gotchas you'll hit on purpose:** calling `run()` instead of `start()`; starting a thread twice; the JVM not exiting because of a user thread; catching `InterruptedException` and carrying on; a thread dying silently; assuming threads run in the order they were started.
**Exit check (explain out loud):**
1. What exactly happens between `new Thread(r)` and the first line of `r` running?
2. Which thread states can a thread be in while it waits for something, and what's the difference?
3. What is an interrupt, what isn't it, and what are the two ways a thread finds out about one?
4. Why does catching `InterruptedException` without re-interrupting break callers?
5. When does the JVM exit?

#### S2 · Shared state breaks
**Goal:** see each class of bug happen with your own eyes, and name it.
**Lesson:** L1 (`subjects/java-concurrency/lessons.md` § L1).
**Concepts:** race condition vs data race, read-modify-write, check-then-act, compound actions, visibility, confinement, the first look at `synchronized` and `volatile`, `this` escaping a constructor.
**Gotchas:** `count++` "looks atomic"; locking on a new object, a boxed `Integer` or a different instance; `volatile` doesn't make `++` atomic; a `println` that makes the bug disappear; check-then-act on a synchronized collection; iterating a synchronized list without holding its lock; broken double-checked locking.
**Exit check:**
1. Why does `count++` lose updates? Show it in bytecode.
2. Race condition vs data race: one example of each, and one that is both.
3. Why can `while (!stop) {}` run forever, and why does adding a `println` "fix" it?
4. Three ways to fix a lost update. Which one shares nothing?
5. What's wrong with `if (!list.contains(x)) list.add(x)` on a `synchronizedList`?

#### S3 · Hardware and the Java Memory Model
**Goal:** the theory block. Replace "flush to main memory" with happens-before, backed by experiments on your own CPU.
**Market lens:** trading servers are x86 Linux; your Mac is ARM. Interviewers expect you to know which reorderings x86 still allows (store→load, J3.3) and why `volatile` writes cost more there. 💹
**Lessons:** L2 (`subjects/java-concurrency/lessons.md` § L2) (caches, store buffers, barriers), L3 (`subjects/java-concurrency/lessons.md` § L3) (happens-before), L4 (`subjects/java-concurrency/lessons.md` § L4) (safe publication).
**Tool:** jcstress. It runs tiny tests millions of times and lists every outcome it saw, with counts.
**Concepts:** cache lines, MESI, store buffers, memory barriers, x86-TSO vs ARM, program order, synchronization order, happens-before rules, data race (JLS definition), DRF-SC, `final` field semantics, safe publication idioms, class initialization.
**Gotchas:** writer synchronized but reader not; `volatile` on the wrong field; partially constructed objects; `long`/`double` tearing (allowed by the spec); assuming the order you see on x86 holds on ARM.
**Exit check:**
1. Explain happens-before in 2 minutes **without** the words "flush" or "main memory".
2. Message passing: why does `volatile` on `ready` fix it, but `volatile` on `data` doesn't?
3. Store buffering (Dekker): why can both threads read 0, even on x86?
4. List the happens-before rules you use most, including 3 from `java.util.concurrent`.
5. Four ways to publish an object safely. Why are immutable objects safe even when published through a race?

#### S4 · Monitors, wait/notify, deadlock
**Goal:** build coordination from the raw primitives, then break it.
**Lesson:** L5 (`subjects/java-concurrency/lessons.md` § L5).
**Concepts:** reentrancy, intrinsic locks, guarded blocks, `wait`/`notify`/`notifyAll`, condition predicates, deadlock, lock ordering, open calls, livelock, starvation.
**Gotchas:** `if` instead of `while` around `wait()`; `notify()` waking the wrong thread (lost wakeup); `wait()` without holding the lock; `sleep()` inside `synchronized` (keeps the lock); calling an unknown callback while holding a lock; lock ordering by `hashCode()`.
**Exit check:**
1. Why must `wait()` always be in a `while` loop? Give both reasons.
2. When is `notify()` safe instead of `notifyAll()`?
3. The four conditions for deadlock. Which one does lock ordering break?
4. Read a deadlock out of a thread dump: who holds what, who waits for what.
5. What's an open call and why does it prevent deadlocks?

#### S5 · `java.util.concurrent` locks and synchronizers
**Goal:** know which tool fits which coordination problem, and each tool's trap.
**Lesson:** L5, second half (AQS, `park`/`unpark`).
**Tool:** JFR. Record a run, find where threads waited (`jdk.ThreadPark`, `jdk.JavaMonitorEnter`).
**Concepts:** `ReentrantLock` (`tryLock`, timeouts, `lockInterruptibly`, fairness), `Condition`, `ReentrantReadWriteLock`, `StampedLock`, `Semaphore`, `CountDownLatch`, `CyclicBarrier`, `Phaser`.
**Gotchas:** `unlock()` not in `finally`; `lock()` inside the `try`; read → write lock upgrade (hangs); `StampedLock` isn't reentrant; `countDown()` only on the happy path; releasing a permit you never acquired; livelock with `tryLock` retries without random backoff.
**Exit check:**
1. `synchronized` vs `ReentrantLock`: what can each do that the other can't?
2. Fair vs unfair lock: what changes, and what does it cost?
3. Why does a read-write lock upgrade deadlock, and how do you do it safely?
4. Latch vs barrier vs semaphore: one real use case each.
5. In a thread dump, why does a thread waiting on a `ReentrantLock` show `WAITING (parking)` and not `BLOCKED`?

#### S6 · Atomics, CAS, lock-free
**Goal:** understand what's under every lock-free structure, and measure it.
**Market lens:** this is the foundation of the Disruptor (S15): sequences are padded `long`s published with release semantics. Treat false sharing and `setRelease`/`getAcquire` as **must know**, not optional. 💹📡
**Lesson:** L6 (`subjects/java-concurrency/lessons.md` § L6).
**Tool:** JMH (first benchmarks), JOL (field layout).
**Concepts:** CAS loops, `AtomicInteger`/`Long`/`Reference`, `updateAndGet` re-running, `LongAdder` striping, ABA and `AtomicStampedReference`, a Treiber stack, false sharing and `@Contended`, `VarHandle` access modes (plain, opaque, acquire/release, volatile), spin locks, `Thread.onSpinWait()`.
**Gotchas:** side effects inside `updateAndGet`; check-then-act across two atomics; `AtomicLong` as a hot counter under contention; two hot fields in the same cache line; acquire/release where a full fence is needed.
**Exit check:**
1. What does CAS do in hardware, and why is it not free under contention?
2. Why can the function in `updateAndGet` run more than once?
3. Explain ABA with a concrete interleaving. Why does Java's GC mostly protect you?
4. Why is `LongAdder` faster than `AtomicLong` under contention, and when is it the wrong choice?
5. What's false sharing, how did you measure it, and how do you fix it?

#### S7 · Executors and thread pools
**Goal:** run work on pools without leaks, silent failures or deadlocks.
**Market lens:** RTB-style services are pools behind a hard deadline. Size pools with Little's law and reject early instead of queueing past the deadline (pairs with P10 (`subjects/systems-performance/topics/p10-overload-and-resilience.md`)). 📡
**Lesson:** L7 (`subjects/java-concurrency/lessons.md` § L7).
**Concepts:** `ExecutorService`, `ThreadPoolExecutor` parameters and its growth rule, rejection policies, `ScheduledExecutorService`, `Future`, cancellation, `shutdown` vs `shutdownNow`, thread factories, pool sizing, backpressure, `ThreadLocal` in pools.
**Gotchas:** forgetting `shutdown()` (JVM never exits); exceptions vanishing inside `submit()`; a scheduled task that throws once and never runs again; `max` threads never created because the queue is unbounded; a task waiting on another task in the same small pool (thread-starvation deadlock); `ThreadLocal` values leaking between requests; unbounded queue → OOM.
**Exit check:**
1. In what order does a `ThreadPoolExecutor` use core threads, the queue and max threads?
2. `submit()` vs `execute()`: where does an exception go?
3. How do you size a pool for CPU-bound vs IO-bound work? Use Little's law.
4. Explain thread-starvation deadlock and two fixes.
5. Write the shutdown idiom from memory and explain each line.

#### S8 · Concurrent collections
**Goal:** pick the right collection, and know which compound actions are still yours to make atomic.
**Market lens:** how CHM works **inside** is a classic interview question; it's covered in S13, right after this stage. 💹
**Concepts:** `ConcurrentHashMap` (`compute`, `merge`, `computeIfAbsent`, weakly consistent iterators, `size()`), `CopyOnWriteArrayList`, the `BlockingQueue` family, `ConcurrentLinkedQueue`, `ConcurrentSkipListMap`, poison pills.
**Gotchas:** `HashMap` shared between threads; `get` + `put` on a CHM (lost updates); recursive `computeIfAbsent`; trusting `size()` during writes; copy-on-write under heavy writes; one poison pill for N consumers.
**Exit check:**
1. Which CHM operations are atomic, and which sequences aren't?
2. Why does recursive `computeIfAbsent` fail?
3. Weakly consistent vs fail-fast iterators.
4. `ArrayBlockingQueue` vs `LinkedBlockingQueue` vs `SynchronousQueue`: when each?
5. How do you shut down a pipeline of queues cleanly?

#### S9 · CompletableFuture, ForkJoin, parallel streams
**Goal:** compose async work with correct threading, errors and timeouts.
**Lesson:** L8 (`subjects/java-concurrency/lessons.md` § L8), first half (work stealing).
**Tool:** async-profiler in `wall` mode (where threads spend time, including waiting).
**Concepts:** `supplyAsync`, `thenApply`/`thenCompose`/`thenCombine`, `*Async` variants, `exceptionally`/`handle`/`whenComplete`, `allOf`/`anyOf`, `orTimeout`/`completeOnTimeout`, the common pool, `RecursiveTask`, work stealing, parallel streams.
**Gotchas:** blocking calls on the common pool; `thenApply` running on an unexpected thread; `CompletableFuture<CompletableFuture<T>>`; an exception nobody handles (silently lost); `cancel(true)` doesn't interrupt; side effects in parallel streams; `parallel()` on small data.
**Exit check:**
1. Which thread runs `thenApply`? Which runs `thenApplyAsync`?
2. `exceptionally` vs `handle` vs `whenComplete`.
3. Why is blocking in the common pool dangerous? What's its size?
4. How does work stealing balance a `RecursiveTask`?
5. Three ways a parallel stream can give a wrong answer or be slower.

#### S10 · Virtual threads and structured concurrency
**Goal:** know when virtual threads help, when they don't, and how to debug them.
**Market lens:** great for I/O fan-out (a bidder calling caches and services), wrong for a µs hot path (trading uses a few pinned platform threads). Be able to say which and why. 📡💹
**Lesson:** L8, second half (continuations, carrier threads, pinning).
**Tool:** `jcmd <pid> Thread.dump_to_file -format=json`, JFR `jdk.VirtualThreadPinned`.
**Concepts:** virtual threads, carrier threads, mounting, pinning (and what JDK 24 changed for `synchronized`), limiting concurrency with semaphores, `ScopedValue`, `StructuredTaskScope` (still a preview API, check your JDK's javadoc).
**Gotchas:** pooling virtual threads; expecting a speedup on CPU-bound work; heavy `ThreadLocal`s × a million threads; pinning on native frames; an unbounded fan-out that floods a downstream service.
**Exit check:**
1. What happens to a virtual thread at a blocking call?
2. What is pinning, and what still pins after JDK 24?
3. Why don't you pool virtual threads, and how do you limit concurrency instead?
4. `ThreadLocal` vs `ScopedValue`.
5. What problem does structured concurrency solve that `CompletableFuture` doesn't?

#### S11 · Diagnostics: seeing inside the JVM
**Goal:** diagnose a misbehaving concurrent program using only tools, no guessing.
**Market lens:** "support production issues… measured in microseconds". Add jHiccup and JFR in continuous mode to your toolbox: production profiling must be cheap enough to leave on. 💹📡
**Lesson:** L9 (`subjects/java-concurrency/lessons.md` § L9).
**Tools:** thread dumps, `jcmd`, JFR + JMC, async-profiler (cpu, alloc, lock, wall), heap dumps + Eclipse MAT, GC logs (`-Xlog:gc*`), JOL.
**Concepts:** reading dumps (deadlock, lock convoy, pool starvation), contention profiles, flame graphs, safepoints and safepoint bias, heap histogram, dominator tree, GC roots, STW pauses, TLABs, escape analysis.
**Exit check:**
1. Three thread-dump patterns and what each means.
2. Why do safepoint-biased profilers lie, and how does async-profiler avoid it?
3. From a heap dump: how do you find who keeps an object alive?
4. Why does a GC pause show up as latency in every thread?
5. Walk through your incident capstone: symptom → evidence → cause → fix → verification.

#### S12 · Performance engineering
**Goal:** make concurrent code faster with evidence, and know when more threads make it slower.
**Market lens:** RTB House asks for "estimating theoretical capacity to finding production bottlenecks": every benchmark here starts with an estimate written down first (P2 (`subjects/systems-performance/topics/p02-numbers-and-queueing.md`) style). 📡💹
**Lesson:** L10 (`subjects/java-concurrency/lessons.md` § L10).
**Concepts:** JMH pitfalls, Amdahl's law, Universal Scalability Law, lock striping, contention vs coherence costs, throughput vs latency, percentiles, coordinated omission, the single-writer principle.
**Exit check:**
1. Four ways a JMH benchmark lies, and the fix for each.
2. Amdahl vs USL: why can throughput **drop** with more threads?
3. Show your scaling curve for the counters and explain its shape.
4. Why is p99 more useful than the average? What is coordinated omission?
5. Defend every change in your "tune-it" capstone with a number.

#### S13 · Collections and JDK internals ★
**Goal:** answer "how does it work inside?" for every collection you use, and pick by cost, not habit. Added 27 Oct: the trading offers ask for "the Java standard library, breadth **and internals**" and "the Java Collections framework" by name.
**Lesson:** L11 (`subjects/java-concurrency/lessons.md` § L11).
**Tool:** JOL (object layout and footprint), JMH.
**Concepts:** `ArrayList` growth and `System.arraycopy`; `HashMap` inside (power-of-two table, hash spreading, load factor, resize, treeification); the `equals`/`hashCode`/`compareTo` contracts; `LinkedHashMap` access order (LRU); `TreeMap` as a red-black tree and `NavigableMap` (`floorKey`, `ceilingEntry`: an order book's price levels); `PriorityQueue` as a binary heap; `ArrayDeque` vs `LinkedList`; `ConcurrentHashMap` inside (CAS into an empty bin, a lock on the bin's first node, cooperative resize, `CounterCell`s); object headers and boxing (and JDK 25's compact object headers, JEP 519); primitive collections (fastutil, Agrona, Eclipse Collections); why Big-O hides cache misses.
**Gotchas:** a mutable key; `hashCode` without `equals`; a comparator inconsistent with `equals`; `Integer ==`; `LinkedList` as a "fast" queue; `Map<Long, X>` on a hot path; `Arrays.asList` is fixed-size; `ConcurrentModificationException` in a single thread.
**Exit check:**
1. Walk through `HashMap.put` from `hashCode()` to a tree bin. Why a power-of-two table and `h ^ (h >>> 16)`?
2. How does `ConcurrentHashMap` put without locking the whole map, and how is `size()` cheap?
3. Why is an `ArrayList<Long>` several times bigger than a `long[]`, and why does that hurt **latency**, not only memory?
4. An LRU cache from the JDK in 5 lines. What changes if it has to be thread-safe?
5. Order book price levels: `TreeMap`, a sorted array, or a fixed price ladder? Defend one with your J13.7 numbers.

#### S14 · Allocation, GC and JIT for latency 💹
**Goal:** a hot path that allocates nothing in steady state, proven; a GC choice you can defend for a latency target; no surprises from the JIT.
**Lesson:** L12 (`subjects/java-concurrency/lessons.md` § L12).
**Tools:** async-profiler (`-e alloc`), JMH `-prof gc`, JFR allocation events, `-Xlog:gc*`, `-Xlog:safepoint`, `-XX:+PrintCompilation`, Epsilon GC, jHiccup, HdrHistogram.
**Concepts:** allocation rate drives GC frequency; TLABs; escape analysis and when it fails; reuse vs pools vs flyweights; `long` fixed-point money; hidden allocations (boxing, lambdas capturing state, iterators, varargs, string concatenation, logging); GCs for latency: G1 pause goals, generational ZGC, generational Shenandoah (final in JDK 25), Epsilon as a "zero garbage" proof; safepoints and time-to-safepoint; the JIT: tiers, OSR, inlining, deoptimization, megamorphic calls; warm-up and JDK 24–25's AOT cache (JEP 483, 514, 515); `AlwaysPreTouch`, large pages.
**Gotchas:** a "garbage-free" path that allocates in the logger; boxing in generics; streams and `Optional` on the hot path; slow first calls; a deopt storm after a rare branch; `currentTimeMillis` for latency.
**Exit check:**
1. Show the hot path's allocation rate before and after, and prove "zero" with Epsilon.
2. Why does allocation rate, not heap size, decide how often GC runs? What does a TLAB buy you?
3. When does escape analysis fail to remove an allocation?
4. G1, ZGC or Shenandoah for p99.9 < 1 ms? Pick, defend, and say what your pick costs.
5. What is deoptimization, how do you see it, and why do trading systems warm up before the market opens?

#### S15 · Inter-thread messaging: mechanical sympathy 💹📡
**Goal:** build the queues low-latency systems run on, benchmark them honestly, then use the LMAX Disruptor like its authors.
**Lesson:** L13 (`subjects/java-concurrency/lessons.md` § L13).
**Tools:** JMH, HdrHistogram, JCTools, LMAX Disruptor, async-profiler; `taskset` in the Lima VM.
**Concepts:** the single-writer principle; SPSC/MPSC/MPMC queues; ring buffers with power-of-two masks; sequences, padding, `@Contended`; publication with `setRelease`/`lazySet`; smart batching; wait strategies (blocking, sleeping, yielding, busy-spin) and their CPU vs latency cost; Disruptor: claim → write → publish, consumer dependency graphs; backpressure when the ring is full; thread affinity and core isolation; jitter sources (GC, safepoints, page faults, frequency scaling, SMT siblings, interrupts); the LMAX architecture (journal and replicate in parallel, then business logic on one thread).
**Gotchas:** two writers on an "SPSC" queue; reading data before its sequence is published; more busy-spinning threads than cores; batching that hides a slow consumer until the ring fills; padding undone by field layout; per-message `nanoTime` overhead in the benchmark.
**Exit check:**
1. Why is one writer per piece of data the fastest design? Where else have you met it (H8, Kafka partitions)?
2. How does a Disruptor producer publish, and how does a consumer know it's safe to read? Which memory-order operations do that?
3. Busy-spin vs blocking wait: the cost of each, and when each is right.
4. Your queue shootout (J15.4): explain the p99.9 differences.
5. Five sources of jitter in a JVM process and how you'd detect each.

#### S16 · Off-heap, journals and low-latency I/O 💹📡
**Goal:** move bytes without garbage: in memory, to disk and over the network.
**Lesson:** L14 (`subjects/java-concurrency/lessons.md` § L14). The OS side is P6 (`subjects/systems-performance/topics/p06-network-and-i-o-models.md`).
**Tools:** JMH, async-profiler, Netty, Aeron, SBE, Chronicle Queue, `ss`/`tcpdump`.
**Concepts:** heap vs direct `ByteBuffer`; the FFM API (`MemorySegment`, `Arena`); memory-mapped files and `force()`; flyweights over buffers; binary encodings (SBE vs protobuf vs JSON); append-only journals and replay; NIO `Selector` and the reactor pattern; Netty's event loop, pipeline and pooled `ByteBuf`; `TCP_NODELAY`, socket buffers; UDP unicast vs multicast; Aeron publications, subscriptions, IPC vs UDP, Archive (record/replay) and Cluster (Raft, a teaser for D5 (`subjects/distributed-systems/topics/d05-consensus-and-coordination.md`)); FIX (session vs application layer, QuickFIX/J) and kernel bypass, as awareness only.
**Gotchas:** direct buffers freed only by GC; forgetting `flip()`; a blocking call on the event loop; Nagle on request/response; a JSON parser on the hot path; assuming UDP delivers, or in order.
**Exit check:**
1. Heap vs direct vs mapped memory: who allocates, who frees, what the GC sees.
2. Why does a memory-mapped journal survive `kill -9` but not a power cut? What does `force()` buy?
3. How does one Netty thread serve 10 000 connections, and what kills it?
4. Why do trading systems use SBE or fixed layouts instead of JSON? Show your numbers.
5. Aeron vs Kafka: what is each built for? (You'll answer it again in D7 (`subjects/distributed-systems/topics/d07-logs-messaging-and-streaming.md`).)

#### S17 · Domain capstones: an exchange and a bidder ★ 💹📡
**Goal:** one portfolio-grade project per flavour, measured. These become your interview stories ("tell me about a hard performance problem").
**Concepts:** order book (price-time priority, price levels, limit/market/IOC orders, cancel/replace); the sequencer → matcher → publisher pipeline; event sourcing, snapshots and deterministic replay; hot standby; OpenRTB request/response; a 50 ms bidder budget split into steps; a targeting index; budget pacing (token bucket); frequency caps (exact vs sketches); win notices; logging to Kafka off the hot path.
**Reading:** the LMAX architecture (Fowler's article, the QCon slides), an RTB system design walkthrough, the Aerospike AdTech reference architecture. Links in `reference/market-requirements.md`.
**Exit check:**
1. Why is the matching engine single-threaded, and how does it still handle millions of orders a second?
2. How does deterministic replay give you recovery and a hot standby? What breaks determinism?
3. Walk through your bidder's 50 ms budget, measured.
4. Where does your order book spend its p99.99? Show the evidence.
5. What changes to run the bidder in three regions? (Bridge to D9 (`subjects/distributed-systems/topics/d09-geo-distribution-and-high-availability.md`).)

#### S18 · Mixed capstones and incident sims
**Goal:** like CKAD's *Mixed and timed* phase. Real-sized problems, random order, timed, picked by Claude around the open weak spots. Includes two market-style incidents (H9 stale quotes, H10 bidder at peak).
See S18 in the drill bank (`subjects/java-concurrency/drills/`, topic `s18-mixed-capstones-and-incident-sims`).

#### S19 · Final boss
**Goal:** prove it to someone else.
1. A 45-min mock interview (explain, code, debug a dump).
2. A 20-min code review: a PR with 5 hidden concurrency bugs.
3. **Market mocks** (J19.4): one trading-style (internals rapid fire, verbal algorithm, live coding, your latency story) and one AdTech-style (design + capacity estimate, then a deep dive).
4. Teach-back: rewrite `subjects/java-concurrency/reference/old-notes/java-memory-model.md` and `subjects/java-concurrency/reference/old-notes/concurrency.md` from scratch, in your own words, no sources open. Claude reviews them like an interviewer would.

### Idioms to type from memory
Warm-up material. One per session, in rotation. Each must compile and run.

| # | Idiom | First needed |
|---|---|---|
| I1 | Start N named threads and `join()` them all | S1 |
| I2 | `catch (InterruptedException e) { Thread.currentThread().interrupt(); … }` and a loop that exits on interrupt | S1 |
| I3 | `Repeat` helper: run a snippet N times, count distinct outcomes in a map | S0 |
| I4 | Lazy holder idiom (`private static class Holder { static final X INSTANCE = new X(); }`) | S3 |
| I5 | jcstress test skeleton: `@JCStressTest`, `@State`, two `@Actor`s, `@Outcome`s | S3 |
| I6 | Guarded wait: `synchronized (lock) { while (!cond) lock.wait(); … }` + `notifyAll()` | S4 |
| I7 | `lock.lock(); try { … } finally { lock.unlock(); }` and the `Condition` version | S5 |
| I8 | Start gate / end gate harness with two `CountDownLatch`es | S5 |
| I9 | CAS retry loop with `compareAndSet` | S6 |
| I10 | JMH benchmark skeleton: `@State`, `@Benchmark`, `Blackhole`, `@Threads` | S6 |
| I11 | Full `ThreadPoolExecutor` constructor with a bounded queue, a named factory and `CallerRunsPolicy` | S7 |
| I12 | Shutdown idiom: `shutdown()`, `awaitTermination`, `shutdownNow()`, re-interrupt | S7 |
| I13 | Fan-out with `CompletableFuture.allOf` + `join` + timeout | S9 |
| I14 | `try (var ex = Executors.newVirtualThreadPerTaskExecutor()) { … }` | S10 |
| I15 | LRU cache: `new LinkedHashMap<>(16, 0.75f, true)` + `removeEldestEntry` | S13 |
| I16 | HdrHistogram: record `nanoTime` deltas, print p50/p99/p99.9/p99.99/max | S14 |
| I17 | Padded sequence: a `long` value with cache-line padding on both sides (or `@Contended` + the JVM flag) | S15 |
| I18 | SPSC ring `offer`/`poll`: power-of-two mask, `getAcquire`/`setRelease` on head and tail | S15 |
| I19 | Disruptor setup: event factory, ring size, `ProducerType.SINGLE`, wait strategy, `handleEventsWith(...).then(...)`, `publishEvent` | S15 |
| I20 | `try (Arena arena = Arena.ofConfined()) { MemorySegment seg = arena.allocate(…); … }` | S16 |

### Gotcha map
The traps every Java concurrency interview and incident comes back to. Each one is hit **on purpose** in a drill.

| Gotcha | Drill |
|---|---|
| `run()` instead of `start()` | J1.2 |
| JVM doesn't exit (user thread, pool never shut down) | J1.5, J7.2 |
| Swallowed `InterruptedException` | J1.8 |
| Thread dies silently | J1.9, J7.3 |
| `count++` isn't atomic | J2.1 |
| Locking on different objects | J2.3 |
| Visibility: a loop that never sees the flag | J2.4 |
| Check-then-act (lazy init, put-if-absent) | J2.5, J2.7 |
| Broken double-checked locking | J2.6 |
| Iterating a synchronized collection | J2.8 |
| `this` escaping a constructor | J2.9 |
| Reordering visible on ARM | J3.2, J3.3 |
| Reader without synchronization | J3.5 |
| `if` instead of `while` around `wait()` | J4.3 |
| Lost wakeup with `notify()` | J4.3 |
| Deadlock from lock order | J4.5 |
| Alien call while holding a lock | J4.8 |
| `sleep()` while holding a lock | J4.9 |
| `unlock()` not in `finally` | J5.1 |
| Livelock | J5.3 |
| Read → write lock upgrade | J5.6 |
| `StampedLock` re-entry | J5.7 |
| Latch never reaches zero | J5.12 |
| Side effects in `updateAndGet` | J6.2 |
| ABA | J6.5 |
| False sharing | J6.7 |
| Exception lost in `submit()` | J7.3 |
| Scheduled task stops after one exception | J7.4 |
| `max` pool size never reached | J7.5 |
| Thread-starvation deadlock | J7.7 |
| `ThreadLocal` leak in a pool | J7.10 |
| Unbounded queue → OOM | J7.12 |
| `HashMap` shared between threads | J8.1 |
| `get` + `put` on a CHM | J8.2 |
| Recursive `computeIfAbsent` | J8.3 |
| Blocking in the common pool | J9.5 |
| `cancel(true)` doesn't interrupt a `CompletableFuture` | J9.5 |
| Side effects in parallel streams | J9.7 |
| Virtual thread pinning | J10.3 |
| Pooling virtual threads | J10.4 |
| Benchmark lies | J12.1 |
| `Integer ==` works until 128 | J13.1 |
| Mutable key in a `HashMap` | J13.2 |
| `Map<Long, X>` on a hot path (boxing, garbage) | J13.5, J14.2 |
| `double` for money | J14.3 |
| Slow first calls, deopt after a rare branch | J14.5 |
| Two writers on an SPSC queue | J15.2 |
| More busy-spinning threads than cores | J15.5 |
| Direct buffer memory leak | J16.1 |
| Torn record after a crash | J16.2 |
| Blocking the event loop | J16.4 |
| Nagle + delayed ACK on request/response | J16.5 |
| Non-determinism breaks replay (wall clock, `HashMap` order) | J17.5 |

### Open questions
- [ ] Where the drill code lives. Proposal: single-file labs in `subjects/java-concurrency/labs/`, jcstress + JMH projects in a separate git repo outside this repo. Decide at S0
- [ ] When the track starts. Decided by the gate in `AGENTS.md`, not by this file
- [ ] A quiz game for the explain questions (like Admission Desk), once S3 is done
- [ ] Linux-only drills (J15.7 affinity, `perf` on the JVM) run in the Performance track's Lima VM. Decide with P1
- [ ] Libraries for S15–S17 (Disruptor, JCTools, Agrona, Aeron, SBE, Netty, HdrHistogram) go into the separate drill repo from S0, not this repo


## Changes
- 2026-12-10: imported (roadmap, 175 drills as drafts, lessons). The plan text is unchanged except that links now point to repo paths. Review pending: decide what stays, goes or gets added before the subject opens.

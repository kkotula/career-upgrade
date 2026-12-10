# Theory lessons
> Untimed theory lessons for this subject (planned Oct 2026). Topic files link here.

The untimed, understanding-first part of `subjects/java-concurrency/roadmap.md`. Each lesson fits one learning block (Wed 45 min or Sat 90 min).

> **Note: How a lesson runs**
> 1. **Cold questions (5 min):** Claude asks the lesson's questions before teaching. You answer what you can. This is the baseline.
> 2. **Teach + experiments:** short explanation, then an experiment where you **predict first**, run, compare.
> 3. **Same questions again (5 min).** Then you write the answers into a note in your own words, not copied from the lesson.
> 4. The lesson is ✅ when you answer its questions correctly on a **different day** (usually the stage's exit check).

| # | Lesson | Stage | Block | Status |
|---|---|---|---|---|
| L1 | The three problems (atomicity, visibility, ordering) | S2 | Wed 45 | ⏳ |
| L2 | Hardware and what a core actually sees | S3 | Sat 90 | ⏳ |
| L3 | The Java Memory Model and happens-before | S3 | Sat 90 | ⏳ |
| L4 | Safe publication, final fields, immutability | S3 | Wed 45 | ⏳ |
| L5 | Locks under the hood | S4–S5 | Sat 90 | ⏳ |
| L6 | CAS, atomics and memory order modes | S6 | Sat 90 | ⏳ |
| L7 | Thread pools and queueing | S7 | Wed 45 | ⏳ |
| L8 | Scheduling, work stealing and virtual threads | S9–S10 | Sat 90 | ⏳ |
| L9 | JVM memory and GC for concurrent programs | S11 | Sat 90 | ⏳ |
| L10 | Measuring performance | S12 | Sat 90 | ⏳ |
| L11 | Collections and object layout | S13 | Sat 90 | ⏳ |
| L12 | Allocation, GC and the JIT for latency | S14 | Sat 90 | ⏳ |
| L13 | Mechanical sympathy and the Disruptor | S15 | Sat 90 | ⏳ |
| L14 | Off-heap memory and low-latency I/O | S16 | Sat 90 | ⏳ |

---

## L1 · The three problems (atomicity, visibility, ordering)
**You'll be able to answer**
1. Why can `count++` lose updates? What are its steps?
2. Why might a thread **never** see a value another thread wrote?
3. Who reorders your code: `javac`, the JIT, the CPU, the caches? Which of them matter most?
4. Race condition vs data race: what's the difference?
5. Why do concurrency bugs disappear when you add a `println` or attach a debugger?

**Outline**
- Atomicity: a read-modify-write is several steps; another thread can run between them. Check-then-act is the same problem one level up.
- Visibility: without synchronization, nothing forces a write to become visible to another thread **ever**. The JIT may keep a value in a register and hoist a read out of a loop.
- Ordering: the compiler and CPU may reorder independent operations. The current thread can't tell; another thread can.
- **Race condition** = correctness depends on timing (a logic-level bug). **Data race** = two accesses to the same variable, at least one a write, not ordered by happens-before (a JMM term, defined in L3). You can have one without the other.
- Heisenbugs: `println` takes a lock inside `PrintStream`, and debuggers and `-Xint` change timing and the JIT. That hides the bug; it doesn't fix it.

**Experiments:** `javap -c` on `count++` (J2.1). J2.4 with and without `-Xint`, with `-XX:TieredStopAtLevel=1` (C1 only).
**Read:** *Java Concurrency in Practice* (JCIP), ch. 2–3.

---

## L2 · Hardware and what a core actually sees
**You'll be able to answer**
1. Why do CPUs have caches, and what is a cache line? How big is yours? (Predict, then `sysctl hw.cachelinesize`.)
2. What do MESI states mean, and why does a write need the line in an exclusive state?
3. What is a store buffer, and why does it let a core see its own write before others do?
4. Which reorderings does x86 (TSO) allow? Which does ARM allow?
5. What is a memory barrier, physically? What are LoadLoad, LoadStore, StoreStore and StoreLoad?
6. Roughly how long does an L1 hit, an L3 hit, a RAM access, an uncontended CAS and a contended CAS take?

**Outline**
- Memory is ~100× slower than a core, so each core has L1/L2 and shares L3. Data moves in **lines** (64 B on most x86, 128 B on Apple M-series).
- Coherence (MESI and friends): at any moment a line is either shared read-only or owned by one writer. Writing means first invalidating other copies (a "request for ownership"). That's the cost behind contention and false sharing.
- Coherence is not the problem. Caches are coherent. The reordering comes from **store buffers** (writes wait there before they reach the cache) and **invalidation queues**, plus out-of-order execution.
- x86-TSO: only a store followed by a load to a different address can be reordered (StoreLoad). ARMv8: almost anything can be reordered unless you use barriers or acquire/release instructions (`ldar`/`stlr`).
- Barriers stop the reordering: drain the store buffer, or forbid later loads from passing. They cost tens of cycles, more under contention.
- That's why Java needs its own memory model: one set of rules that the JIT maps to each CPU's instructions.

**Experiments:** `sysctl -a | grep -i cache` on the Mac. J3.3 (store buffering) shows `(0, 0)`. Preview of J6.7 (false sharing).
**Read:** Paul McKenney, *Memory Barriers: a Hardware View for Software Hackers*. Jeff Preshing's blog: *Memory Reordering Caught in the Act*, *Acquire and Release Semantics*. Optional: Sorin, Hill, Wood, *A Primer on Memory Consistency and Cache Coherence*, ch. 2–5. Your earlier MESI and false-sharing notes in `subjects/java-concurrency/reference/old-notes/concurrency.md` § Cache coherence overhead and false sharing.

---

## L3 · The Java Memory Model and happens-before
**You'll be able to answer**
1. What is happens-before, exactly? Why is it **not** "happened earlier in time"?
2. List the happens-before rules: program order, monitor, volatile, thread start, thread termination/join, interrupt, transitivity.
3. Which happens-before guarantees does `java.util.concurrent` add? (Look for "Memory consistency effects" in the javadoc.)
4. What is a data race per the JLS? What does "correctly synchronized" mean?
5. What does DRF-SC promise you?
6. Why does a `volatile` write make **earlier plain writes** visible too?
7. Why does locking on two different monitors give you nothing?

**Outline**
- Actions, program order, synchronization order. **Synchronizes-with** edges: unlock → later lock of the same monitor; volatile write → later read of the same variable that sees it; `start()` → first action of the thread; last action of a thread → `join()` returning.
- **Happens-before** = program order + synchronizes-with, closed under transitivity. If A happens-before B, B sees A's effects (and nothing later that B shouldn't).
- **Data race:** two conflicting accesses not ordered by happens-before. **DRF-SC:** if a program has no data races, every execution looks sequentially consistent. That's the deal: remove the races, and you can reason as if there were one memory and one interleaving.
- Message passing explained: `data = 42` →(program order) `ready = true` (volatile write) →(synchronizes-with) read of `ready == true` →(program order) read of `data`. Transitivity gives `data = 42` happens-before the read of `data`.
- Why "flush to main memory" is a cartoon: it comes from the pre-Java-5 model. It suggests a main memory that every write goes back to, and it can't explain `final` fields or why acquire/release is enough for some patterns and not for others. Keep it as a picture, reason with edges.
- `j.u.c` edges: `BlockingQueue.put` → `take` of that element; `Executor.submit` → task runs; task done → `Future.get` returns; `countDown` → `await` returns; `CHM` put → get that sees it.
- Advanced, short: benign races (`String.hashCode`), out-of-thin-air values (forbidden), why the formal causality rules are hard.

**Experiments:** J3.2 (message passing), J3.4 (draw the graph), J3.5 (half-synchronized).
**Read:** JLS §17.4. Aleksey Shipilëv, *Java Memory Model Pragmatics* (talk transcript on shipilev.net) and *Close Encounters of the Java Memory Model Kind*. JCIP ch. 16.

---

## L4 · Safe publication, final fields, immutability
**You'll be able to answer**
1. What does "properly constructed" mean?
2. The four safe publication idioms, and the rule behind each.
3. What does the JLS guarantee for `final` fields? Where does it stop (a `final` reference to a mutable array)?
4. Why is the holder idiom both lazy and thread-safe?
5. Why does double-checked locking need `volatile`?
6. Immutable vs effectively immutable vs mutable: what does each need to be shared safely?

**Outline**
- Publishing = making a reference visible to another thread. Unsafe publication can expose an object whose constructor hasn't "finished" from the reader's view.
- Safe idioms (JCIP 3.5.3): a static initializer; a `volatile` field or `AtomicReference`; a `final` field of a properly constructed object; a field guarded by a lock (including putting it in a thread-safe collection).
- `final` fields: a freeze at the end of the constructor. Any thread that sees the reference sees the final fields (and what they point to, as of the freeze), **if `this` didn't escape**.
- Class initialization runs under a JVM lock (JLS §12.4.2), so the holder class is initialized once, on first use, and published safely.
- DCL: without `volatile`, the write of the reference can become visible before the writes inside the constructor.

**Experiments:** J3.6, J3.7, then J2.6 again with the new vocabulary.
**Read:** JCIP ch. 3. JLS §17.5. Shipilëv, *Safe Publication and Safe Initialization in Java*.

---

## L5 · Locks under the hood
**You'll be able to answer**
1. What's in an object header? Where does a lock live?
2. How is `synchronized` implemented: the fast path without contention, and what happens under contention (inflation to a monitor)?
3. Why was biased locking removed?
4. How does `AbstractQueuedSynchronizer` work: the `state` int, the wait queue, `park`/`unpark`?
5. How do `ReentrantLock`, `Semaphore` and `CountDownLatch` each use `state`?
6. Why does a thread waiting on `synchronized` show `BLOCKED`, but one waiting on a `ReentrantLock` shows `WAITING (parking)`?
7. Why are spurious wakeups allowed, and what's a stolen wakeup?

**Outline**
- Header: a mark word (hash, GC age, lock bits) and a class pointer. Compact object headers (JDK 24+, opt-in) shrink it.
- Uncontended `synchronized`: a CAS on the header (lightweight locking). Contended: the lock inflates to an `ObjectMonitor` with an entry list and a wait set. The JVM spins a bit (adaptive spinning) before parking.
- Biased locking (deprecated JDK 15, removed later) made uncontended locks cheaper on old CPUs, but revoking bias needed safepoints. Modern CAS is cheap enough.
- The JIT also removes locks: lock elision (object doesn't escape) and lock coarsening (merging neighbouring sections).
- AQS: one `volatile int state`, a CLH-style queue of waiting nodes, and `LockSupport.park`/`unpark`. Exclusive mode (locks) vs shared mode (semaphores, latches). Fair = check `hasQueuedPredecessors()` first (see your note `subjects/java-concurrency/reference/old-notes/java-concurrency-abstractions.md` § Fairness).
- `wait()` can return without `notify` (the spec allows it, and some OS primitives do it), and between `notify` and reacquiring the lock another thread can change the condition. Hence `while`.

**Experiments:** J4.10 (JOL header), J1.6 bonus, J5.4.
**Read:** JCIP ch. 13–14. Doug Lea, *The java.util.concurrent Synchronizer Framework* (the AQS paper). Shipilëv's *JVM Anatomy Quarks* on locks.

---

## L6 · CAS, atomics and memory order modes
**You'll be able to answer**
1. What does CAS do in hardware on x86 and on ARM?
2. Why does a contended CAS cost so much more than an uncontended one?
3. Lock-free vs wait-free vs blocking.
4. What is ABA, and why does Java's GC mostly prevent it?
5. How does `LongAdder` (`Striped64`) avoid contention? What does it give up?
6. The 4 `VarHandle` access modes: plain, opaque, acquire/release, volatile. What does each guarantee?
7. Why is acquire/release enough for message passing but not for Dekker-style code?

**Outline**
- CAS: `LOCK CMPXCHG` on x86; on ARMv8 either an `LDAXR`/`STLXR` retry loop or a single `CASAL` (ARMv8.1 LSE, which Apple chips have). Both need the cache line exclusive, so many cores CASing one line = ping-pong.
- A CAS loop: read, compute, CAS, retry on failure. Under contention, retries waste work (and re-run your function: J6.2).
- ABA: the value goes A → B → A between your read and your CAS, so the CAS succeeds on a changed structure. With GC, a node can't be reused while you hold a reference to it, unless you pool nodes.
- `LongAdder`: a base value plus an array of padded cells; threads hash to different cells; `sum()` adds them up. Fast writes, slower and not-atomic reads.
- False sharing: unrelated hot fields in one line. Fix with padding or `@Contended`.
- Access modes: **plain** (no guarantees across threads), **opaque** (eventually visible, no ordering), **release/acquire** (ordering for one direction: everything before a release is visible after the matching acquire), **volatile** (acquire/release plus a total order, which forbids StoreLoad reordering).

**Experiments:** J6.2, J6.7, J6.8, J12.5 (optional assembly).
**Read:** JCIP ch. 15. Doug Lea, *Using JDK 9 Memory Order Modes*. `Striped64` source in the JDK. Optional: Herlihy & Shavit, *The Art of Multiprocessor Programming*, ch. 10–11.

---

## L7 · Thread pools and queueing
**You'll be able to answer**
1. Little's law: what is it, and how do you size a pool with it?
2. Why do queues and latency explode as utilization nears 100%?
3. The `ThreadPoolExecutor` growth algorithm, step by step.
4. What is backpressure, and 3 ways to add it?
5. Why separate pools for separate kinds of work (bulkheads)?

**Outline**
- Little's law: L = λ × W (items in the system = arrival rate × time in the system). 200 req/s × 50 ms = 10 requests in flight → ~10 threads if each blocks for the whole request.
- CPU-bound: ~N cores (+1). IO-bound: N × target utilization × (1 + wait/compute), JCIP's formula.
- TPE: below `core` → new thread; at `core` → queue; queue full → new thread up to `max`; then reject. So with an unbounded queue you never get past `core`.
- Backpressure: bounded queue + `CallerRunsPolicy` (the caller slows down), a semaphore in front, or rejecting fast with an error.
- Bulkheads: one slow dependency shouldn't take all threads (J7.7 is the extreme case).

**Experiments:** J7.5, J7.11, J7.12.
**Read:** JCIP ch. 6–8. The `ThreadPoolExecutor` javadoc, all of it: it's the spec.

---

## L8 · Scheduling, work stealing and virtual threads
**You'll be able to answer**
1. What does a platform thread cost (memory, creation, context switch)?
2. How does the OS scheduler decide who runs? What is preemption?
3. How does ForkJoinPool's work stealing work, and why does it suit divide-and-conquer?
4. What is a virtual thread? What are a continuation and a carrier thread?
5. What happens when a virtual thread blocks? When does it pin its carrier?
6. Why do virtual threads help IO-bound throughput but not CPU-bound work?
7. `ThreadLocal` vs `ScopedValue`. What problem does structured concurrency solve?

**Outline**
- A platform thread = an OS thread: a reserved stack (often ~1 MB), kernel structures, a context switch of a few microseconds plus cold caches afterwards.
- ForkJoinPool: each worker has a deque; it pushes and pops its own tasks at one end (LIFO), idle workers steal from the other end (FIFO), which tends to take the biggest tasks.
- Virtual threads (JEP 444): a Java object holding a continuation (its stack frames, kept on the heap when unmounted). A scheduler (a ForkJoinPool of carrier threads, one per core by default) mounts them. At a blocking call in the JDK, the virtual thread unmounts and the carrier runs another.
- Pinning: when the stack can't be unmounted (native frames; before JDK 24 also `synchronized`, fixed by JEP 491).
- Virtual threads are cheap, so you create one per task and never pool them. Limit access to scarce resources with semaphores.
- `ScopedValue` (final in JDK 25): an immutable value bound for a scope, cheap to inherit. Structured concurrency (still preview): child tasks can't outlive their scope, and failure or cancellation travels with it.

**Experiments:** J9.6, J10.1–J10.3, J10.C.
**Read:** JEP 444, JEP 491, JEP 506 (Scoped Values), the current structured concurrency JEP. Doug Lea, *A Java Fork/Join Framework*. Ron Pressler's *State of Loom* articles.

---

## L9 · JVM memory and GC for concurrent programs
**You'll be able to answer**
1. Which JVM memory areas are shared between threads, and which are per thread?
2. What is a TLAB, and why is allocation almost free and almost contention-free?
3. How are objects laid out (header, fields, padding, compressed oops)?
4. What is a safepoint? Why can one slow thread delay a GC pause for all of them (time to safepoint)?
5. How do G1 and ZGC pauses differ, and what does a pause do to request latency?
6. What are GC roots? How does a `ThreadLocal` or a static cache cause a leak?
7. What is escape analysis, and what does scalar replacement remove?

**Outline**
- Shared: heap, metaspace, code cache. Per thread: stack, TLAB, the thread's `ThreadLocalMap`.
- TLAB: each thread gets a chunk of the young generation and allocates by bumping a pointer; only refilling the TLAB needs synchronization.
- Safepoints: points where every thread's state is known. Stop-the-world phases need all threads there. Long counted loops used to delay that (loop strip mining helps now).
- G1: mostly concurrent, short STW pauses for evacuation. ZGC: concurrent compaction, sub-millisecond pauses. During any STW pause, every thread stops, so p99 latency jumps for everyone.
- Reachability: thread stacks, static fields, JNI and live threads' `ThreadLocal`s are roots. A pool thread lives forever, so its `ThreadLocal` values do too.
- Escape analysis: an object that never leaves a method can be broken into locals (scalar replacement), and its locks removed.

**Experiments:** J11.5–J11.8.
**Read:** *Optimizing Java* (Evans, Gough, Newland), the GC and JIT chapters. Shipilëv's *JVM Anatomy Quarks* (TLABs, safepoints, scalar replacement).

---

## L10 · Measuring performance
**You'll be able to answer**
1. Amdahl's law: what's the max speedup with 10% serial code?
2. The Universal Scalability Law: why can throughput **fall** as you add threads?
3. Throughput vs latency. Why percentiles? What is coordinated omission?
4. Four ways a microbenchmark lies, and how JMH stops each.
5. What is safepoint bias, and how do async-profiler and JFR deal with it?
6. How do you read a flame graph?

**Outline**
- Amdahl: speedup ≤ 1 / (s + (1 − s)/N). With s = 0.1 the limit is 10×, whatever N is.
- USL adds a **coherence** cost (κ) on top of contention (σ): cores spend time keeping each other's caches in sync, so past a peak, more threads = less throughput. You'll see it in J12.2.
- Latency: averages hide the tail. A load generator that waits for slow responses before sending the next request measures less latency than users see (coordinated omission).
- JMH: warmup and forks (JIT state), `Blackhole` (dead-code elimination), `@State` (constant folding), no loops in the benchmark body, `@Threads` for contention.
- Profilers: old samplers only stop threads at safepoints, so they over-report code near safepoint polls. async-profiler uses signals and `AsyncGetCallTrace`; JFR samples outside safepoints too.
- Flame graph: width = time (or samples), y = stack depth, colour means nothing. Look for wide plateaus.

**Experiments:** J12.1–J12.4.
**Read:** JCIP ch. 11. The JMH samples (`JMHSample_01` … `_38`), the best JMH tutorial there is. Gil Tene, *How NOT to Measure Latency* (talk). Brendan Gregg on flame graphs. Neil Gunther on USL.

## L11 · Collections and object layout
Added 27 Oct for S13.
**You'll be able to answer**
1. What happens inside `HashMap.put`, step by step, including resize and tree bins?
2. Why must `equals` and `hashCode` agree, and what breaks when a key changes?
3. How does `ConcurrentHashMap` stay mostly lock-free, and what does it lock?
4. What does an object cost in memory (header, alignment, references), and what does boxing add?
5. Why is a `long[]` scan so much faster than walking a `LinkedList<Long>`, even with the same Big-O?

**Outline**
- `HashMap`: table of bins, `hash = h ^ (h >>> 16)` so the high bits matter, `index = hash & (n − 1)` (needs n = 2^k). Resize at load factor 0.75 splits each bin in two. A bin becomes a red-black tree at 8 entries, but only if the table has at least 64 slots (otherwise it resizes).
- CHM: an empty bin is filled with CAS; a non-empty bin is locked via its first node; resize is shared by the threads that run into it; `size()` sums striped counters, the same idea as `LongAdder`.
- Object layout: a header (12 bytes with compressed class pointers, 8 with JDK 25's compact headers), fields, padding to 8. A `Long` is 24 bytes (16 with compact headers) plus a 4-byte reference, against 8 bytes in a `long[]`. More bytes means more cache misses and more GC work.
- Locality: an array is one contiguous run the prefetcher loves; a linked structure is a pointer chase, one possible cache miss per node.
- Primitive collections (fastutil, Agrona, Eclipse Collections) remove boxing; that's why the LMAX slides mention them.

**Experiments:** J13.2, J13.3, J13.5, J13.6.
**Read:** the JDK source: the class comments of `HashMap` and `ConcurrentHashMap` (CHM's "Overview" is one of the best design notes in the JDK). JOL samples. Shipilëv's *JVM Anatomy Quarks* (object layout entries). JEP 519 (compact object headers).

## L12 · Allocation, GC and the JIT for latency
Added 27 Oct for S14. Builds on L9.
**You'll be able to answer**
1. Why does allocation rate drive GC frequency, and what does "zero garbage in steady state" mean?
2. When does escape analysis remove an allocation, and when doesn't it?
3. G1 vs ZGC vs Shenandoah: what each optimises for, and what you pay.
4. What is a safepoint, and why can time-to-safepoint hurt more than the GC itself?
5. Tiered compilation, OSR, inlining and deoptimization: what each is, how you see it.
6. Why warm up, and what do JDK 24–25's AOT cache features change?

**Outline**
- Young GCs happen when Eden fills, so frequency ≈ allocation rate ÷ Eden size. Cut the rate and GC goes away; tuning the heap only moves it.
- TLABs make allocation a pointer bump, so allocation itself is cheap; the cost is the collection later and the cache lines you dirty.
- EA works on what C2 can see after inlining. A call that isn't inlined, an object stored in a field or returned, or a merge of two allocation sites usually defeats it. Measure, don't assume.
- GCs: G1 aims at a pause goal; ZGC and Shenandoah do most work concurrently, with pauses well under a millisecond, paid for with CPU, memory headroom and barriers on every access. Epsilon never collects: a test that your hot path is garbage-free.
- Safepoints stop all Java threads; a long counted loop without a poll can delay everyone. `-Xlog:safepoint` shows it.
- The JIT: interpreter → C1 → C2 by tiers; deopt throws compiled code away when a guess (a type, a branch never taken) turns out wrong. In trading, the first orders of the day must not hit the interpreter, hence synthetic warm-up traffic. The AOT cache (JEPs 483, 514, 515) stores loaded classes and method profiles from a training run, so the next start warms up sooner.

**Experiments:** J14.2, J14.4, J14.5, J14.6, J14.7.
**Read:** Evans & Gough, *Optimizing Cloud Native Java* (2nd ed., 2024), the GC and JIT chapters. Gil Tene, *Understanding Java Garbage Collection* (talk). *JVM Anatomy Quarks* (TLAB, escape analysis, safepoint entries). JEPs 439 (generational ZGC), 521 (generational Shenandoah), 483/514/515 (AOT).

## L13 · Mechanical sympathy and the Disruptor
Added 27 Oct for S15. Builds on L2 and L6.
**You'll be able to answer**
1. What is the single-writer principle, and why does it beat locks and even CAS?
2. How does a ring buffer with sequences replace a queue, and why are the sequences padded?
3. How does a Disruptor producer publish, and what makes a slot safe to read?
4. Wait strategies: what each costs in latency and in CPU.
5. What is jitter, where does it come from, and why do trading systems pin threads?

**Outline**
- Contention is the enemy: a contended CAS still bounces a cache line between cores. With one writer per variable, nothing bounces, and readers only need acquire/release ordering.
- Ring buffer: a pre-allocated array (no garbage), index = sequence & (size − 1). The producer claims a sequence, writes the slot, then publishes the sequence with a release write; a consumer reads the published sequence with an acquire read, then the slot. That's L3's message passing, at scale.
- Padding keeps each hot sequence on its own cache line (false sharing, L6). Apple Silicon reports 128-byte lines; x86 servers use 64, with adjacent-line prefetch.
- Batching: a consumer that's behind processes everything up to the latest published sequence in one go, so it catches up faster under load.
- Wait strategies: blocking (locks + conditions, cheap CPU, µs wake-up), yielding, busy-spin (lowest latency, burns a whole core). Busy-spin only works with a core per spinning thread.
- Jitter: GC, safepoints, page faults, interrupts, CPU frequency changes, a hyper-thread sibling, the scheduler. Fixes: no garbage, pre-touched memory, `isolcpus`, pinning, no SMT siblings on hot cores.
- LMAX architecture: input events are journaled and replicated in parallel, then one business-logic thread applies them to in-memory state. Determinism makes replay and standby possible.

**Experiments:** J15.1–J15.6.
**Read:** the LMAX Disruptor technical paper. Martin Fowler, *The LMAX Architecture*. Martin Thompson's *Mechanical Sympathy* blog (single writer, false sharing, smart batching). The LMAX QCon slides (in `reference/market-requirements.md`). JCTools source for `SpscArrayQueue`.

## L14 · Off-heap memory and low-latency I/O
Added 27 Oct for S16. The OS side is in the Performance track (PL6).
**You'll be able to answer**
1. Heap vs direct vs mapped memory: lifecycle and cost.
2. What does `force()` on a mapped file guarantee, and what does `kill -9` vs a power cut do to your data?
3. The reactor pattern: how does one thread serve thousands of connections?
4. Why binary encodings with fixed layouts (SBE) beat JSON on the hot path.
5. Aeron: what it is, how IPC and UDP differ, and what Archive and Cluster add.

**Outline**
- Direct buffers live outside the heap, so the GC doesn't move them and the OS can read them directly; they're freed only when their small heap object is collected (or an `Arena` closes, with FFM). Mapped files go through the page cache: a process crash loses nothing that was written, a power cut loses whatever wasn't forced to disk.
- Flyweights: one reusable object that reads and writes fields at offsets in a buffer. That's how SBE and Chronicle Wire avoid garbage.
- NIO: a `Selector` tells one thread which channels are ready; any blocking in that thread stalls them all. Netty adds a pipeline, pooled buffers and one event loop per core.
- TCP vs UDP: TCP gives order and delivery at the cost of head-of-line blocking; trading market data often uses UDP multicast with sequence numbers and a recovery channel. Aeron implements reliable, ordered streams on UDP (and over shared memory for IPC), with flow control and no garbage.
- FIX is the classic trading protocol (tag=value text); know the session vs application layers. Kernel bypass skips the OS network stack entirely: know that it exists and why.

**Experiments:** J16.1–J16.7.
**Read:** JEP 454 (FFM API). The Aeron wiki and Real Logic's talks. The SBE docs. Chronicle Queue's README and Peter Lawrey's blog. The Netty user guide.

---

## Corrections to the existing notes
Found while planning (25 Oct). Your notes stay as they are until J19.3 (rewrite), but read these before relying on them.

| Note | What it says | Correction |
|---|---|---|
| `subjects/java-concurrency/reference/old-notes/java-memory-model.md` | Threads have a working memory that is flushed to shared memory on unlock and invalidated on lock | That's the pre-Java-5 model (JLS 2nd edition). Today's model is happens-before (L3). The flush picture is fine as a cartoon, but it can't explain `final` fields or acquire/release, and it suggests a "main memory" that caches don't really have |
| `subjects/java-concurrency/reference/old-notes/java-memory-model.md` | Volatile: only the volatile field itself is reread / written through | A volatile write also orders **all earlier writes** before it, for any thread that reads that volatile and sees the value. That's what makes message passing work (J3.2) |
| `subjects/java-concurrency/reference/old-notes/concurrency.md` § Fairness | Unparking reloads registers and stack, "this takes milliseconds" | A context switch is a few **microseconds**, plus slower code afterwards while the caches warm up again. Still expensive compared with a ~20 ns uncontended lock |
| `subjects/java-concurrency/reference/old-notes/java-concurrency-abstractions.md` § System.identityHashCode() | Based on the memory address | In HotSpot it's generated (a thread-local random by default) and stored in the header the first time it's asked for; objects move during GC, so it can't be the address. It **can collide**: lock ordering by identity hash needs a tie-breaker lock (J4.6) |
| `subjects/java-concurrency/reference/old-notes/concurrency.md` § Consistent global order | Use object ID or "any other attribute" | Fine with a unique id. Without one, see the row above |
| Both notes | Two different `#### Fairness` headings | Merge into one at the rewrite |

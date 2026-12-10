> Old notes (written Jun 2026, before the Oct 2026 restart; not fully understood at the time). Corrections: `subjects/java-concurrency/lessons.md`, section "Corrections to the existing notes". Kept as reference.


## Concepts

#### Contention
Contention happens when multiple threads want the same resource at the same time. 
**Example**: 10 threads want to acquire the same lock. Only one gets it; the others wait. Eventually each lock gets it, release and others can proceed.
It's slow, but moves forward and there's no circiular dependency. It's like a queue in a coffee shop.
**Solution**: 
- Use finer-grained locks
- Reduce critical section size
- Consider lock-free/concurrent data structures

#### Dead lock
Dead lock is when threads are stuck waiting forever due because of circiular dependency.
**Example**: Thread T1 has lock L1, is waiting for L2. The thread T2 has lock L2, is waiting for L1.
The system doesn't make any progress and threads are locked permanently. 
**Solution**:
- Always acquire locks in a consistent global order
- Use timeouts (tryLock() instead of blocking forever)
- Avoid nested blocks if possible

#### Consistent global order
Multiple threads must always acquire locks in the same predefined order, when they need to acquire more than one lock. There needs to be an attribute or a hash of the object to determine the order acquiring locks. We can use object ID or any other attribute as long as we can compare values and acquire locks in the same order.

> **Note**
> Be very catious when using hashCode() as a way to compare objects. Two objects might have the same hashCode(), causing the hashCode1 < hashCode2 to always be false, thus leading to a deadlock. Refer to System.identityHashCode() (`subjects/java-concurrency/reference/old-notes/java-concurrency-abstractions.md` § System.identityHashCode())

``` java
void transfer(Account from, Account to, int amount) {  
	Account first = from.getId() < to.getId() ? from : to;  
	Account second = from.getId() < to.getId() ? to : from;  
  
	synchronized(first) {  
		synchronized(second) {  
			from.withdraw(amount);  
			to.deposit(amount);  
		}  
	}  
}
```

#### Fairness

Fairness is a synchronization strategy that ensures threads acquire a shared resource in the exact order they requested it, preventing any single thread from being skipped. By enforcing a strict First-In-First-Out (FIFO) queue, it eliminates the risk of "starvation" at the cost of lower overall system throughput.

Fairness requires the system to frequently 'park' and 'unpark' threads to maintain the order, which creates a **context-switching overhead**. Non-fair locks are usually the default because they allow a 'warm' thread already on the CPU to grab the lock immediately, significantly increasing the total number of operations the system can handle per second.

**Use Non-Fair** when:
- Throughput is important - you want the most operations per second,
- Tasks are short - if the logic execution time is brief, the chance of a thread being starved for a long time is statistically very low
- Examples: High-frequency trading, database connection pooling, low-level OS scheduling

**Use Fair** when:
- Latency consistency is important - you need to guarantee that no single request takes 10 seconds while others take 10 miliseconds,
- Tasks are long - the context-switching overhead is acceptable in this case,
- Fair locks reduce "thundering herd" CPU spikes - CPU intensive as the CPU tries to manage many threads racing for one variable,
- Examples: When first come, first serve is a business requirement

**The context switching tax** - when a thread is `parked`, the CPU stops track of it. To `unpark` it, the OS has to reload thread's registers and stack into the CPU. This takes milliseconds. In the Non-Fair lock, the thread that is already running on the CPU (and hasn't been parked yet) can grab the lock and keep going. We save the tax of parking/unparking. That's why Non-Fair Locks outperform Fair Locks by a factor of 10 or more in a high-contention scenarios. (`subjects/java-concurrency/reference/old-notes/concurrency.md` § Contention) 

#### Cache coherence overhead and false sharing
Modern CPUs use **L-caches** to speed up data access — instead of fetching from slow RAM every time, frequently used data is stored in small fixed-size chunks called **cache lines**.
 
When tasks run on a thread pool, they can land on different CPU cores. If two tasks modify *different variables* that happen to sit in the **same cache line**, a problem arises:
 
- Core A modifies its variable → marks the shared cache line as dirty
- Core B now has to **invalidate its copy** of that cache line and reload it from RAM or Core A's cache
- This keeps happening back and forth
This is **false sharing** — the cores aren't actually sharing data, but the cache hardware thinks they are, causing constant invalidation and reloading that hurts performance.
 
**Key point:** The variables don't need to be related at all. Just being *close enough in memory* to share a cache line is enough to trigger the problem.
 
> Common in frameworks like Java's Executor, where tasks are spread across CPU cores automatically.
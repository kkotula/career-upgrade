> Old notes (written Jun 2026, before the Oct 2026 restart; not fully understood at the time). Corrections: `subjects/java-concurrency/lessons.md`, section "Corrections to the existing notes". Kept as reference.


#### lock.lockInterruptibly() vs lock.lock()

Both methods block the current thread until the lock becomes available, but they handle thread interruptions very differently.

- **`lock.lock()` is stubborn:** It ignores thread interruptions entirely while it is waiting in the queue. If you interrupt a thread waiting on `lock()`, it will stubbornly remain in the queue until it gets the lock. Only _after_ it successfully acquires the lock will it acknowledge the interruption (by setting its interrupt flag).
    
- **`lockInterruptibly()` is responsive:** If a thread is waiting in the queue for a lock and another thread interrupts it, it will immediately wake up, abandon its attempt to get the lock, and throw an `InterruptedException`.
    
**Why use it?** Graceful shutdowns. If you decide to terminate your application or cancel the simulation using `executorService.shutdownNow()`, the executor sends an interrupt signal to all its threads. If your philosophers are waiting via `lock.lock()`, they will ignore the shutdown request until they eventually get their sticks. If they are waiting via `lockInterruptibly()`, they will immediately throw an exception, drop what they are doing, and allow the program to exit cleanly.

#### InteruptedException e
``` java
catch (InterruptedException e) {
	Thread.currentThread().interrupt();
	throw new RuntimeException(e);
}
```
When a thread is interrupted via Thread.interrupt() sets an internal flag, causing blocking methods (such as sleep(), wait(), or blocking I/O operations) to throw InterruptedException. However, catching this exception clears the interrupted flag, which can cause problems for code higher up the call stack that needs to know about the interruption. Thread.currentThread().interrupt() resets the interrupted flag on the current thread. This ensures that any calling code checking Thread.interrupted() or Thread.currentThread().isInterrupted() will correctly see that an interruption occurred.

#### System.identityHashCode()

This method generates a hash code based on memory address, ignoring the implementation of the hashCode() of the class. If we have two instances of the same class and they happen to have the same attributes, the method x.hashCode(), being calculated on those same attributes, will return the same value. 

If we wanted to use such class as a Lock and the apply global concurrency order (`subjects/java-concurrency/reference/old-notes/concurrency.md` § Consistent global order)  rule, we shouldn't use hash of such class due to a conflict of hashes. We should use the memory identity hash instead. 

#### Compound actions
Sequences of actions that need to be executed atomically in order to remain thread safe. The operations such as `counter++` or as code below:
``` java
// This is thread unsafe
if(this.service == null){
	this.service = new Service();
}
```

#### Fairness

In Java, AbstractQueuedSynchronizer is a backbone of almost all Java synchronizers (Semaphore, CountDownLatch, ReentrantLock). It manages two things:
- a single int - representing the state, locked/unlocked
- queue of waiting threads

**The queue** - it's a double linked-list of nodes. Each node represents a single thread that is currently blocked and waiting for the lock. 
When we call `lock()` on a fair lock, the first thing the code does is to check whether is there any other node ahead in the queue - `hasQueuedPredecessors`. If that's the case, it attaches itself at the end of the node list and goes to sleep. Otherwise, when the queue is empty, it attempts to grab the lock state. 

When a thread is in the queue, it becomes `parked`. Java uses the `LockSupport.park()` to tell the OS to stop scheduling this thread until someone explicitly unparks it. 

> **Note**
> An unfair lock skips the entire "is there a line" check . It tries to grab the lock immediatelly even if 100 threads are already waiting. With the right timing, it can grab the lock when it is released, making the other 100 threads to continue waiting.

> **Warning**
> In high-performance production systems (like database connection pools), **Non-Fair** locks are usually the default because the performance boost from avoiding unnecessary thread parking/unparking is significant.

| Feature | Fair Lock | Non-Fair Lock (Default) |
| :--- | :--- | :--- |
| **Barging** | Strictly forbidden. Threads must join the tail of the queue. | Allowed. New threads can "cut in line" if the lock is free. |
| **Throughput** | **Lower.** Frequent context switching to wake up the exact next thread in line. | **Higher.** Reduces idle CPU time by letting "warm" threads grab the lock immediately. |
| **Starvation** | **Impossible.** Every thread is guaranteed to eventually reach the head. | **Possible.** Unlucky threads can be skipped repeatedly by "barging" threads. |
| **Complexity** | **Higher.** Requires extra checks (`hasQueuedPredecessors`) before acquisition. | **Lower.** Optimized for the "fast-path" where the lock is currently available. |

#### Reentrancy
Reentrancy is implemented by associating with each lock an acquistion count and an owning thread. When the count is zero, the lock is considered unheld. When a lock acquired a previously unheld lock, the JVM records the owner and sets the acquistiion count to one. If that same thread tries to acquire the lock again, the count is incremented, and the owning thread exists the synchronized block, the count is decremented. WHen the count reaches zero, the lock is released. 


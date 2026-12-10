> Old notes (written Jun 2026, before the Oct 2026 restart; not fully understood at the time). Corrections: `subjects/java-concurrency/lessons.md`, section "Corrections to the existing notes". Kept as reference.


**Synchronization**

*Synchronized block and locks*
Usually, the term "synchronization" implies some form of atomicity or mutual exclusion. In Java, however, it also implies reconciling a thread's working memory with the shared memory. 
A thread can achieve mutual exclusion either by entering a synchronized block or method, which acquires an implicit lock, or by acquiring an explicit lock (such as the ReentrantLock). Both approaches have the same implications for memory behaviour. 

If all access to a particular field are protected by the same lock, then read-writes to that field are linearizable. Specifically, when a thread releases a lock, modified fields in the working memory are written back to the shared memory, performing modifications while holding the lock accessible to other threads. When a thread acquires the lock, it invalidates its working memory to ensure fields are reread from shared memory. Together these conditions ensure that read-writes to the fields of any object protected by a single thread are linearizable. 

*Volatile*
Volatile fields are linearizable. Reading a volatile field is like acquiring a lock: the working memory is invalidated and the volatile field's current value is reread from the shared memory. Writing a volatile filed is like releasing the lock: the volatile field is written directly to the shared memory. Although reading and writing to a volatile field has the same effect on memory as acquiring and releasing a lock,  **multiple read-writes are not atomic!** The `x++` will not necessarily increment `x` if concurrent threads modify `x`. Some form of mutual exclusivity is needed as well. 




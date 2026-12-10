import java.util.List;
import java.util.Random;
import java.util.concurrent.Callable;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.Executors;
import java.util.concurrent.locks.Lock;
import java.util.concurrent.locks.ReentrantLock;

class ConcurrencyPhilosophers {

    static void main(String[] args) throws InterruptedException {

        var latch = new CountDownLatch(10);

        var stick_1 = new ReentrantLock(true);
        var stick_2 = new ReentrantLock(true);
        var stick_3 = new ReentrantLock(true);
        var stick_4 = new ReentrantLock(true);
        var stick_5 = new ReentrantLock(true);
        var stick_6 = new ReentrantLock(true);
        var stick_7 = new ReentrantLock(true);
        var stick_8 = new ReentrantLock(true);
        var stick_9 = new ReentrantLock(true);
        var stick_10 = new ReentrantLock(true);

        var philosophers = List.of(
                new Philosopher("A", stick_2, stick_1),
                new Philosopher("B", stick_3, stick_2),
                new Philosopher("C", stick_4, stick_3),
                new Philosopher("D", stick_5, stick_4),
                new Philosopher("E", stick_6, stick_5),
                new Philosopher("F", stick_7, stick_6),
                new Philosopher("G", stick_8, stick_7),
                new Philosopher("H", stick_9, stick_8),
                new Philosopher("I", stick_10, stick_9),
                new Philosopher("J", stick_1, stick_10)
        );

        var executorService = Executors.newFixedThreadPool(philosophers.size());

        var callables = philosophers.stream()
                .map(p -> phiosopherCallable(p, latch))
                .toList();

        executorService.invokeAll(callables);

        executorService.shutdown();
        latch.await();
        System.out.println("Finished");
    }

    private static Callable<Boolean> phiosopherCallable(Philosopher p, CountDownLatch latch) {
        return () -> {
            p.dineAndThink();
            latch.countDown();
            return true;
        };
    }

    record Philosopher(String name, ReentrantLock leftStick, ReentrantLock rightStick) {

        void dineAndThink() throws InterruptedException {

            System.out.println(this.name + " is thinking");
            Thread.sleep(2000 + new Random().nextInt(0, 300));
            System.out.println(name + " is hungry and will attempts to eat");

            // Global consistent order
            var fistLock = this.leftStick.hashCode() < this.rightStick.hashCode() ? this.leftStick : this.rightStick;
            var secondLock = this.leftStick.hashCode() < this.rightStick.hashCode() ? this.rightStick : this.leftStick;

            exec(fistLock, secondLock, () -> System.out.println(name + " is eating"));
        }

        void exec(Lock firstLock, Lock secondLock, Runnable runnable) {
            try {
                firstLock.lockInterruptibly();
                try {
                    secondLock.lockInterruptibly();
                    try {
                        runnable.run();
                    } finally {
                        secondLock.unlock();
                    }
                } finally {
                    firstLock.unlock();
                }
            } catch (InterruptedException e) {
                // Standard practice when catching InterruptedException
                Thread.currentThread().interrupt();
                System.err.println(e);
            }
        }
    }
}
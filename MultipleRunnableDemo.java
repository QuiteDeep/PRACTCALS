class Worker implements Runnable {
    private String taskName;

    Worker(String taskName) {
        this.taskName = taskName;
    }

    public void run() {
        for (int i = 1; i <= 3; i++) {
            System.out.println(taskName + " - " + i);
        }
    }
}

public class MultipleRunnableDemo {
    public static void main(String[] args) {
        Thread t1 = new Thread(new Worker("Thread-1"));
        Thread t2 = new Thread(new Worker("Thread-2"));
        t1.start();
        t2.start();
    }
}

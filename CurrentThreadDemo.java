public class CurrentThreadDemo {
    public static void main(String[] args) {
        Thread t = Thread.currentThread();
        System.out.println("Thread: " + t.getName());
        System.out.println("Priority: " + t.getPriority());
    }
}

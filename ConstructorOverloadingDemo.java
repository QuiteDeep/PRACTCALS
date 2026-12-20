public class ConstructorOverloadingDemo {
    int id;
    String name;
    int age;

    ConstructorOverloadingDemo() {
        id = 0;
        name = "Unknown";
        age = 0;
    }

    ConstructorOverloadingDemo(int id, String name) {
        this.id = id;
        this.name = name;
        age = 18;
    }

    ConstructorOverloadingDemo(int id, String name, int age) {
        this.id = id;
        this.name = name;
        this.age = age;
    }

    void display() {
        System.out.println(id + " " + name + " " + age);
    }

    public static void main(String[] args) {
        ConstructorOverloadingDemo d1 = new ConstructorOverloadingDemo();
        ConstructorOverloadingDemo d2 = new ConstructorOverloadingDemo(101, "Aman");
        ConstructorOverloadingDemo d3 = new ConstructorOverloadingDemo(102, "Riya", 21);
        d1.display();
        d2.display();
        d3.display();
    }
}

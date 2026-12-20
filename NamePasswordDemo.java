import java.awt.*;
import java.awt.event.*;

public class NamePasswordDemo extends Frame implements ActionListener {
    TextField nameField, passField;
    Button btn;
    Label lbl;

    NamePasswordDemo() {
        setLayout(new FlowLayout());
        nameField = new TextField(15);
        passField = new TextField(15);
        passField.setEchoChar('*');
        btn = new Button("Submit");
        lbl = new Label("");
        btn.addActionListener(this);
        add(new Label("Name:"));
        add(nameField);
        add(new Label("Password:"));
        add(passField);
        add(btn);
        add(lbl);
        setSize(380, 180);
        setVisible(true);
    }

    public void actionPerformed(ActionEvent e) {
        String name = nameField.getText();
        String selected = nameField.getSelectedText();
        String pass = passField.getText();
        lbl.setText("Name: " + name + " | Selected: " + selected + " | Password: " + pass);
    }

    public static void main(String[] args) {
        new NamePasswordDemo();
    }
}

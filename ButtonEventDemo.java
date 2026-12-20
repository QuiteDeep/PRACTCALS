import java.awt.*;
import java.awt.event.*;

public class ButtonEventDemo extends Frame implements ActionListener {
    Button btn;
    Label lbl;

    ButtonEventDemo() {
        setLayout(new FlowLayout());
        btn = new Button("Click Me");
        lbl = new Label("");
        btn.addActionListener(this);
        add(btn);
        add(lbl);
        setSize(300, 150);
        setVisible(true);
    }

    public void actionPerformed(ActionEvent e) {
        lbl.setText("Button Clicked");
    }

    public static void main(String[] args) {
        new ButtonEventDemo();
    }
}

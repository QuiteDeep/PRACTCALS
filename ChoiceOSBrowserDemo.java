import java.awt.*;
import java.awt.event.*;

public class ChoiceOSBrowserDemo extends Frame implements ItemListener {
    Choice osChoice, browserChoice;
    Label lbl;

    ChoiceOSBrowserDemo() {
        setLayout(new FlowLayout());
        osChoice = new Choice();
        osChoice.add("Windows");
        osChoice.add("Linux");
        osChoice.add("macOS");
        browserChoice = new Choice();
        browserChoice.add("Chrome");
        browserChoice.add("Firefox");
        browserChoice.add("Brave");
        lbl = new Label("");
        osChoice.addItemListener(this);
        browserChoice.addItemListener(this);
        add(osChoice);
        add(browserChoice);
        add(lbl);
        setSize(400, 150);
        setVisible(true);
    }

    public void itemStateChanged(ItemEvent e) {
        lbl.setText("OS: " + osChoice.getSelectedItem() + ", Browser: " + browserChoice.getSelectedItem());
    }

    public static void main(String[] args) {
        new ChoiceOSBrowserDemo();
    }
}

import java.awt.*;
import java.awt.event.*;

public class RadioOSDemo extends Frame implements ItemListener {
    CheckboxGroup cbg;
    Checkbox win, lin, mac;
    Label lbl;

    RadioOSDemo() {
        setLayout(new FlowLayout());
        cbg = new CheckboxGroup();
        win = new Checkbox("Windows", cbg, false);
        lin = new Checkbox("Linux", cbg, false);
        mac = new Checkbox("macOS", cbg, false);
        lbl = new Label("");
        win.addItemListener(this);
        lin.addItemListener(this);
        mac.addItemListener(this);
        add(win);
        add(lin);
        add(mac);
        add(lbl);
        setSize(350, 150);
        setVisible(true);
    }

    public void itemStateChanged(ItemEvent e) {
        Checkbox selected = cbg.getSelectedCheckbox();
        if (selected != null) {
            lbl.setText("Selected OS: " + selected.getLabel());
        }
    }

    public static void main(String[] args) {
        new RadioOSDemo();
    }
}

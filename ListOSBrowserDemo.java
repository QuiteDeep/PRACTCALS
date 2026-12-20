import java.awt.*;
import java.awt.event.*;

public class ListOSBrowserDemo extends Frame implements ItemListener {
    Choice os, browser;
    String msg = "";

    public ListOSBrowserDemo() {
        setLayout(new FlowLayout());
        os = new Choice();
        browser = new Choice();

        os.add("Windows");
        os.add("Android");
        os.add("Solaris");
        os.add("Mac OS");

        browser.add("Internet Explorer");
        browser.add("Firefox");
        browser.add("Chrome");

        add(os);
        add(browser);

        os.addItemListener(this);
        browser.addItemListener(this);

        addWindowListener(new WindowAdapter() {
            public void windowClosing(WindowEvent we) {
                System.exit(0);
            }
        });
    }

    public void itemStateChanged(ItemEvent ie) {
        repaint();
    }

    public void paint(Graphics g) {
        msg = "Current OS: " + os.getSelectedItem();
        g.drawString(msg, 20, 140);
        msg = "Current Browser: " + browser.getSelectedItem();
        g.drawString(msg, 20, 160);
    }

    public static void main(String args[]) {
        ListOSBrowserDemo appwin = new ListOSBrowserDemo();
        appwin.setSize(new Dimension(240, 200));
        appwin.setTitle("List OS Browser Demo");
        appwin.setVisible(true);
    }
}

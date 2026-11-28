import javax.swing.SwingUtilities;
import javax.swing.UIManager;

/**
 * Punto de entrada del programa.
 */
public class Main {

    public static void main(String[] args) {
        try {
            UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());
        } catch (Exception ex) {
            // Si no se puede cargar el look and feel del sistema se usa el predeterminado.
        }
        SwingUtilities.invokeLater(() -> new VentanaParticipantes().setVisible(true));
    }
}

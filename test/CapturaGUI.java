import javax.imageio.ImageIO;
import javax.swing.JButton;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;
import javax.swing.UIManager;
import java.awt.Component;
import java.awt.Container;
import java.awt.Graphics2D;
import java.awt.Point;
import java.awt.Rectangle;
import java.awt.Robot;
import java.awt.image.BufferedImage;
import java.io.File;

/**
 * Utilidad de apoyo para generar las capturas de la interfaz que se
 * incluyen en el informe técnico. No forma parte de la aplicación.
 */
public class CapturaGUI {

    public static void main(String[] args) throws Exception {
        try {
            UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName());
        } catch (Exception ignored) {
            // Se usa el look and feel predeterminado.
        }

        new File("assets").mkdirs();

        capturarExito();
        capturarVacio();
        capturarDuplicado();
        capturarEdadInvalida();

        System.out.println("Capturas generadas en la carpeta assets.");
        System.exit(0);
    }

    private static void capturarExito() throws Exception {
        GestorParticipantes gestor = crearGestorDemo();
        VentanaParticipantes ventana = crearVentana(gestor);
        capturar(ventana, "ejecucion_exito.png");
    }

    private static void capturarVacio() throws Exception {
        VentanaParticipantes ventana = crearVentana(new GestorParticipantes());
        capturar(ventana, "ejecucion_vacio.png");
    }

    private static void capturarDuplicado() throws Exception {
        GestorParticipantes gestor = crearGestorDemo();
        VentanaParticipantes ventana = crearVentana(gestor);

        SwingUtilities.invokeAndWait(() -> {
            JTextField matricula = buscar(ventana.getContentPane(), "matricula", JTextField.class);
            JTextField edad = buscar(ventana.getContentPane(), "edad", JTextField.class);
            JButton agregar = buscar(ventana.getContentPane(), "btnAgregar", JButton.class);
            matricula.setText("253612");
            edad.setText("20");
            agregar.doClick();
        });
        Thread.sleep(350);
        capturar(ventana, "ejecucion_fallo_duplicado.png");
    }

    private static void capturarEdadInvalida() throws Exception {
        GestorParticipantes gestor = crearGestorDemo();
        VentanaParticipantes ventana = crearVentana(gestor);

        SwingUtilities.invokeAndWait(() -> {
            JTextField matricula = buscar(ventana.getContentPane(), "matricula", JTextField.class);
            JTextField edad = buscar(ventana.getContentPane(), "edad", JTextField.class);
            JButton agregar = buscar(ventana.getContentPane(), "btnAgregar", JButton.class);
            matricula.setText("253999");
            edad.setText("150");
            agregar.doClick();
        });
        Thread.sleep(350);
        capturar(ventana, "ejecucion_fallo_edad.png");
    }

    private static VentanaParticipantes crearVentana(GestorParticipantes gestor)
            throws Exception {
        final VentanaParticipantes[] referencia = new VentanaParticipantes[1];
        SwingUtilities.invokeAndWait(() -> {
            referencia[0] = new VentanaParticipantes(gestor);
            referencia[0].setVisible(true);
            referencia[0].actualizarVista();
            referencia[0].toFront();
        });
        Thread.sleep(600);
        return referencia[0];
    }

    private static void capturar(VentanaParticipantes ventana, String nombre)
            throws Exception {
        SwingUtilities.invokeAndWait(() -> {
            ventana.setAlwaysOnTop(true);
            ventana.toFront();
            ventana.requestFocus();
            ventana.revalidate();
            ventana.repaint();
        });
        Thread.sleep(700);

        BufferedImage imagen;
        try {
            Robot robot = new Robot();
            Point posicion = ventana.getLocationOnScreen();
            Rectangle area = new Rectangle(posicion.x, posicion.y,
                    ventana.getWidth(), ventana.getHeight());
            imagen = robot.createScreenCapture(area);
        } catch (Exception ex) {
            imagen = new BufferedImage(ventana.getWidth(), ventana.getHeight(),
                    BufferedImage.TYPE_INT_RGB);
            Graphics2D grafico = imagen.createGraphics();
            SwingUtilities.invokeAndWait(() -> ventana.paintAll(grafico));
            grafico.dispose();
        }

        File salida = new File("assets", nombre);
        ImageIO.write(imagen, "png", salida);
        System.out.println("Generada: " + salida.getAbsolutePath());

        SwingUtilities.invokeAndWait(ventana::dispose);
        Thread.sleep(300);
    }

    private static <T extends Component> T buscar(Container contenedor, String nombre,
            Class<T> tipo) {
        for (Component componente : contenedor.getComponents()) {
            if (tipo.isInstance(componente) && nombre.equals(componente.getName())) {
                return tipo.cast(componente);
            }
            if (componente instanceof Container hijo) {
                T encontrado = buscar(hijo, nombre, tipo);
                if (encontrado != null) {
                    return encontrado;
                }
            }
        }
        return null;
    }

    private static GestorParticipantes crearGestorDemo() {
        GestorParticipantes gestor = new GestorParticipantes();
        gestor.agregar("253685", Categoria.AVANZADO, 22);
        gestor.agregar("253612", Categoria.PRINCIPIANTE, 18);
        gestor.agregar("253740", Categoria.INTERMEDIO, 21);
        gestor.agregar("253598", Categoria.AVANZADO, 20);
        gestor.agregar("253701", Categoria.PRINCIPIANTE, 19);
        gestor.agregar("253655", Categoria.INTERMEDIO, 23);
        gestor.agregar("253720", Categoria.PRINCIPIANTE, 17);
        gestor.agregar("253633", Categoria.AVANZADO, 24);
        return gestor;
    }
}

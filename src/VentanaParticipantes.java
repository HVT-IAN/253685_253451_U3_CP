import javax.swing.Box;
import javax.swing.BoxLayout;
import javax.swing.JButton;
import javax.swing.JComboBox;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JScrollPane;
import javax.swing.JTable;
import javax.swing.JTextField;
import javax.swing.SwingConstants;
import javax.swing.border.CompoundBorder;
import javax.swing.border.EmptyBorder;
import javax.swing.border.LineBorder;
import javax.swing.border.MatteBorder;
import javax.swing.plaf.basic.BasicButtonUI;
import javax.swing.table.DefaultTableCellRenderer;
import javax.swing.table.DefaultTableModel;
import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Component;
import java.awt.Cursor;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.GridLayout;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import java.util.Locale;
import java.util.Map;
import java.util.Objects;

/**
 * Ventana principal del sistema de registro de participantes.
 * Presenta el formulario de alta, la tabla ordenada por matrícula y
 * las estadísticas solicitadas en el caso práctico.
 */
public class VentanaParticipantes extends JFrame {

    private static final Color AZUL = new Color(23, 54, 93);
    private static final Color AZUL_HOVER = new Color(35, 74, 122);
    private static final Color AZUL_CLARO = new Color(219, 234, 254);
    private static final Color FONDO = new Color(245, 247, 250);
    private static final Color TEXTO = new Color(33, 37, 41);
    private static final Color GRIS = new Color(108, 117, 125);
    private static final Color BORDE = new Color(222, 226, 230);
    private static final Color EXITO = new Color(25, 135, 84);
    private static final Color ERROR = new Color(190, 45, 45);
    private static final Font FUENTE = new Font("Segoe UI", Font.PLAIN, 14);

    private final GestorParticipantes gestor;

    private final JTextField campoMatricula = new JTextField(14);
    private final JTextField campoEdad = new JTextField(6);
    private final JComboBox<Categoria> comboCategoria = new JComboBox<>(Categoria.values());

    private final DefaultTableModel modeloTabla;
    private final JTable tabla;
    private final JLabel etiquetaEstado = new JLabel("Listo para registrar participantes.");
    private final JLabel valorTotal = new JLabel("0");
    private final JLabel valorPromedio = new JLabel("0.00 años");
    private final JLabel valorPrincipiante = new JLabel("0");
    private final JLabel valorIntermedio = new JLabel("0");
    private final JLabel valorAvanzado = new JLabel("0");

    public VentanaParticipantes() {
        this(new GestorParticipantes());
    }

    public VentanaParticipantes(GestorParticipantes gestor) {
        this.gestor = Objects.requireNonNull(gestor, "El gestor no puede ser nulo.");

        setTitle("Registro de Participantes — Concurso");
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setMinimumSize(new Dimension(1040, 640));
        setSize(1120, 700);
        setLocationRelativeTo(null);

        modeloTabla = new DefaultTableModel(
                new Object[]{"Matrícula", "Categoría", "Edad"}, 0) {
            @Override
            public boolean isCellEditable(int fila, int columna) {
                return false;
            }

            @Override
            public Class<?> getColumnClass(int columna) {
                return columna == 2 ? Integer.class : String.class;
            }
        };
        tabla = new JTable(modeloTabla);

        configurarTabla();
        construirInterfaz();
        actualizarVista();
        limpiarFormulario();
    }

    private void construirInterfaz() {
        setLayout(new BorderLayout());
        add(crearEncabezado(), BorderLayout.NORTH);

        JPanel contenido = new JPanel(new BorderLayout(18, 0));
        contenido.setBackground(FONDO);
        contenido.setBorder(new EmptyBorder(20, 20, 16, 20));
        contenido.add(crearPanelFormulario(), BorderLayout.WEST);
        contenido.add(crearPanelParticipantes(), BorderLayout.CENTER);

        add(contenido, BorderLayout.CENTER);
        add(crearBarraEstado(), BorderLayout.SOUTH);
    }

    private JPanel crearEncabezado() {
        JPanel panel = new JPanel(new BorderLayout());
        panel.setBackground(AZUL);
        panel.setBorder(new EmptyBorder(22, 28, 22, 28));

        JLabel titulo = new JLabel("Registro de Participantes");
        titulo.setFont(new Font("Segoe UI", Font.BOLD, 26));
        titulo.setForeground(Color.WHITE);

        JLabel subtitulo = new JLabel(
                "Concurso por categorías  ·  Estructura de Datos  ·  "
                + "Árbol Binario de Búsqueda");
        subtitulo.setFont(new Font("Segoe UI", Font.PLAIN, 13));
        subtitulo.setForeground(new Color(206, 222, 242));

        JPanel textos = new JPanel();
        textos.setOpaque(false);
        textos.setLayout(new BoxLayout(textos, BoxLayout.Y_AXIS));
        textos.add(titulo);
        textos.add(Box.createVerticalStrut(4));
        textos.add(subtitulo);

        JLabel etiqueta = new JLabel("Árbol binario");
        etiqueta.setFont(new Font("Segoe UI", Font.BOLD, 12));
        etiqueta.setForeground(Color.WHITE);
        etiqueta.setBorder(new CompoundBorder(
                new LineBorder(new Color(120, 160, 210), 1, true),
                new EmptyBorder(6, 12, 6, 12)));

        panel.add(textos, BorderLayout.WEST);
        panel.add(etiqueta, BorderLayout.EAST);
        return panel;
    }

    private JPanel crearPanelFormulario() {
        JPanel panel = new JPanel();
        panel.setLayout(new BoxLayout(panel, BoxLayout.Y_AXIS));
        panel.setBackground(Color.WHITE);
        panel.setPreferredSize(new Dimension(330, 0));
        panel.setBorder(new CompoundBorder(
                new LineBorder(BORDE, 1, true),
                new EmptyBorder(20, 20, 20, 20)));

        JLabel titulo = new JLabel("Nuevo participante");
        titulo.setFont(new Font("Segoe UI", Font.BOLD, 18));
        titulo.setForeground(TEXTO);
        titulo.setAlignmentX(Component.LEFT_ALIGNMENT);
        panel.add(titulo);
        panel.add(Box.createVerticalStrut(4));

        JLabel ayuda = new JLabel(
                "<html>Completa los datos. La matrícula<br>debe ser única.</html>");
        ayuda.setFont(new Font("Segoe UI", Font.PLAIN, 12));
        ayuda.setForeground(GRIS);
        ayuda.setAlignmentX(Component.LEFT_ALIGNMENT);
        panel.add(ayuda);
        panel.add(Box.createVerticalStrut(22));

        panel.add(etiquetaCampo("Matrícula"));
        campoMatricula.setName("matricula");
        configurarCampo(campoMatricula);
        panel.add(campoMatricula);
        panel.add(Box.createVerticalStrut(14));

        panel.add(etiquetaCampo("Categoría"));
        comboCategoria.setName("categoria");
        comboCategoria.setFont(FUENTE);
        comboCategoria.setMaximumSize(new Dimension(Integer.MAX_VALUE, 36));
        comboCategoria.setAlignmentX(Component.LEFT_ALIGNMENT);
        panel.add(comboCategoria);
        panel.add(Box.createVerticalStrut(14));

        panel.add(etiquetaCampo("Edad"));
        campoEdad.setName("edad");
        configurarCampo(campoEdad);
        campoEdad.setMaximumSize(new Dimension(110, 36));
        panel.add(campoEdad);
        panel.add(Box.createVerticalStrut(24));

        JButton btnAgregar = botonPrimario("Agregar participante");
        btnAgregar.setName("btnAgregar");
        btnAgregar.addActionListener(e -> agregarParticipante());
        btnAgregar.setAlignmentX(Component.LEFT_ALIGNMENT);
        btnAgregar.setMaximumSize(new Dimension(Integer.MAX_VALUE, 42));
        panel.add(btnAgregar);
        panel.add(Box.createVerticalStrut(10));

        JButton btnLimpiar = botonSecundario("Limpiar campos");
        btnLimpiar.setName("btnLimpiar");
        btnLimpiar.addActionListener(e -> {
            limpiarFormulario();
            mostrarInfo("Formulario limpio.");
        });
        btnLimpiar.setAlignmentX(Component.LEFT_ALIGNMENT);
        btnLimpiar.setMaximumSize(new Dimension(Integer.MAX_VALUE, 38));
        panel.add(btnLimpiar);

        panel.add(Box.createVerticalGlue());

        JLabel nota = new JLabel(
                "<html>Los registros se ordenan<br>automáticamente por matrícula.</html>");
        nota.setFont(new Font("Segoe UI", Font.PLAIN, 11));
        nota.setForeground(GRIS);
        nota.setAlignmentX(Component.LEFT_ALIGNMENT);
        panel.add(nota);

        return panel;
    }

    private JLabel etiquetaCampo(String texto) {
        JLabel etiqueta = new JLabel(texto);
        etiqueta.setFont(new Font("Segoe UI", Font.BOLD, 12));
        etiqueta.setForeground(TEXTO);
        etiqueta.setAlignmentX(Component.LEFT_ALIGNMENT);
        return etiqueta;
    }

    private void configurarCampo(JTextField campo) {
        campo.setFont(FUENTE);
        campo.setMaximumSize(new Dimension(Integer.MAX_VALUE, 36));
        campo.setPreferredSize(new Dimension(250, 36));
        campo.setAlignmentX(Component.LEFT_ALIGNMENT);
        campo.setBorder(new CompoundBorder(
                new LineBorder(BORDE, 1, true),
                new EmptyBorder(0, 10, 0, 10)));
        campo.addActionListener(e -> agregarParticipante());
    }

    private JButton botonPrimario(String texto) {
        JButton boton = new JButton(texto);
        boton.setFont(new Font("Segoe UI", Font.BOLD, 14));
        boton.setForeground(Color.WHITE);
        boton.setBackground(AZUL);
        boton.setFocusPainted(false);
        boton.setBorder(new EmptyBorder(10, 16, 10, 16));
        boton.setCursor(new Cursor(Cursor.HAND_CURSOR));
        boton.setOpaque(true);
        boton.setContentAreaFilled(true);
        boton.setUI(new BasicButtonUI());
        boton.addMouseListener(new MouseAdapter() {
            @Override
            public void mouseEntered(MouseEvent e) {
                boton.setBackground(AZUL_HOVER);
            }

            @Override
            public void mouseExited(MouseEvent e) {
                boton.setBackground(AZUL);
            }
        });
        return boton;
    }

    private JButton botonSecundario(String texto) {
        JButton boton = new JButton(texto);
        boton.setFont(new Font("Segoe UI", Font.BOLD, 13));
        boton.setForeground(AZUL);
        boton.setBackground(Color.WHITE);
        boton.setFocusPainted(false);
        boton.setBorder(new CompoundBorder(
                new LineBorder(BORDE, 1, true),
                new EmptyBorder(8, 14, 8, 14)));
        boton.setCursor(new Cursor(Cursor.HAND_CURSOR));
        boton.setOpaque(true);
        boton.setContentAreaFilled(true);
        return boton;
    }

    private JPanel crearPanelParticipantes() {
        JPanel panel = new JPanel(new BorderLayout(0, 14));
        panel.setOpaque(false);

        JPanel cabecera = new JPanel(new BorderLayout());
        cabecera.setOpaque(false);

        JLabel titulo = new JLabel("Participantes registrados");
        titulo.setFont(new Font("Segoe UI", Font.BOLD, 18));
        titulo.setForeground(TEXTO);

        JLabel pista = new JLabel("Ordenados por matrícula (recorrido inorden)");
        pista.setFont(new Font("Segoe UI", Font.PLAIN, 12));
        pista.setForeground(GRIS);

        cabecera.add(titulo, BorderLayout.WEST);
        cabecera.add(pista, BorderLayout.EAST);

        JScrollPane scroll = new JScrollPane(tabla);
        scroll.setBorder(new LineBorder(BORDE, 1, true));
        scroll.getViewport().setBackground(Color.WHITE);

        JPanel estadisticas = new JPanel(new GridLayout(1, 5, 10, 0));
        estadisticas.setOpaque(false);
        estadisticas.add(crearTarjeta("TOTAL", valorTotal, AZUL));
        estadisticas.add(crearTarjeta("PROMEDIO", valorPromedio, new Color(13, 110, 180)));
        estadisticas.add(crearTarjeta("PRINCIPIANTE", valorPrincipiante, new Color(32, 201, 151)));
        estadisticas.add(crearTarjeta("INTERMEDIO", valorIntermedio, new Color(255, 159, 67)));
        estadisticas.add(crearTarjeta("AVANZADO", valorAvanzado, new Color(214, 51, 108)));

        panel.add(cabecera, BorderLayout.NORTH);
        panel.add(scroll, BorderLayout.CENTER);
        panel.add(estadisticas, BorderLayout.SOUTH);
        return panel;
    }

    private JPanel crearTarjeta(String titulo, JLabel valor, Color color) {
        JPanel tarjeta = new JPanel();
        tarjeta.setLayout(new BoxLayout(tarjeta, BoxLayout.Y_AXIS));
        tarjeta.setBackground(Color.WHITE);
        tarjeta.setBorder(new CompoundBorder(
                new MatteBorder(0, 4, 0, 0, color),
                new EmptyBorder(12, 14, 12, 14)));

        JLabel etiqueta = new JLabel(titulo);
        etiqueta.setFont(new Font("Segoe UI", Font.BOLD, 10));
        etiqueta.setForeground(GRIS);

        valor.setFont(new Font("Segoe UI", Font.BOLD, 18));
        valor.setForeground(TEXTO);

        tarjeta.add(etiqueta);
        tarjeta.add(Box.createVerticalStrut(4));
        tarjeta.add(valor);
        return tarjeta;
    }

    private JPanel crearBarraEstado() {
        JPanel panel = new JPanel(new BorderLayout());
        panel.setBackground(new Color(238, 242, 247));
        panel.setBorder(new CompoundBorder(
                new MatteBorder(1, 0, 0, 0, BORDE),
                new EmptyBorder(10, 20, 10, 20)));

        etiquetaEstado.setFont(new Font("Segoe UI", Font.PLAIN, 13));
        etiquetaEstado.setForeground(GRIS);

        JLabel referencia = new JLabel("ED · Unidad 3 · Árbol Binario");
        referencia.setFont(new Font("Segoe UI", Font.PLAIN, 11));
        referencia.setForeground(GRIS);

        panel.add(etiquetaEstado, BorderLayout.WEST);
        panel.add(referencia, BorderLayout.EAST);
        return panel;
    }

    private void configurarTabla() {
        tabla.setFont(FUENTE);
        tabla.setRowHeight(34);
        tabla.setShowVerticalLines(false);
        tabla.setGridColor(new Color(233, 236, 239));
        tabla.setSelectionBackground(AZUL_CLARO);
        tabla.setSelectionForeground(TEXTO);
        tabla.setFillsViewportHeight(true);
        tabla.setIntercellSpacing(new Dimension(0, 1));

        tabla.getTableHeader().setFont(new Font("Segoe UI", Font.BOLD, 12));
        tabla.getTableHeader().setBackground(new Color(241, 245, 249));
        tabla.getTableHeader().setForeground(new Color(73, 80, 87));
        tabla.getTableHeader().setPreferredSize(new Dimension(0, 38));
        tabla.getTableHeader().setReorderingAllowed(false);

        tabla.getColumnModel().getColumn(0).setPreferredWidth(220);
        tabla.getColumnModel().getColumn(1).setPreferredWidth(180);
        tabla.getColumnModel().getColumn(2).setPreferredWidth(80);

        DefaultTableCellRenderer centrado = new DefaultTableCellRenderer();
        centrado.setHorizontalAlignment(SwingConstants.CENTER);
        tabla.getColumnModel().getColumn(1).setCellRenderer(centrado);
        tabla.getColumnModel().getColumn(2).setCellRenderer(centrado);
    }

    private void agregarParticipante() {
        String matricula = campoMatricula.getText().trim();
        String edadTexto = campoEdad.getText().trim();

        if (matricula.isEmpty()) {
            mostrarError("La matrícula no puede estar vacía.");
            campoMatricula.requestFocusInWindow();
            return;
        }

        int edad;
        try {
            edad = Integer.parseInt(edadTexto);
        } catch (NumberFormatException ex) {
            mostrarError("La edad debe ser un número entero.");
            campoEdad.requestFocusInWindow();
            campoEdad.selectAll();
            return;
        }

        if (edad < 1 || edad > 120) {
            mostrarError("La edad debe estar entre 1 y 120 años.");
            campoEdad.requestFocusInWindow();
            campoEdad.selectAll();
            return;
        }

        Categoria categoria = (Categoria) comboCategoria.getSelectedItem();
        try {
            if (!gestor.agregar(matricula, categoria, edad)) {
                mostrarError("Ya existe un participante con la matrícula " + matricula + ".");
                campoMatricula.requestFocusInWindow();
                campoMatricula.selectAll();
                return;
            }
            actualizarVista();
            limpiarFormulario();
            mostrarExito("Participante " + matricula + " agregado correctamente.");
        } catch (IllegalArgumentException ex) {
            mostrarError(ex.getMessage());
        }
    }

    /**
     * Refresca la tabla y las tarjetas de estadísticas.
     * Es público para que las pruebas y la utilidad de captura puedan
     * actualizar la vista después de precargar datos.
     */
    public void actualizarVista() {
        modeloTabla.setRowCount(0);
        for (Participante participante : gestor.obtenerParticipantes()) {
            modeloTabla.addRow(new Object[]{
                    participante.getMatricula(),
                    participante.getCategoria().getNombreVisible(),
                    participante.getEdad()
            });
        }

        Map<Categoria, Integer> conteo = gestor.contarPorCategoria();
        valorTotal.setText(String.valueOf(gestor.total()));
        valorPromedio.setText(String.format(Locale.US, "%.2f años", gestor.promedioEdades()));
        valorPrincipiante.setText(String.valueOf(conteo.get(Categoria.PRINCIPIANTE)));
        valorIntermedio.setText(String.valueOf(conteo.get(Categoria.INTERMEDIO)));
        valorAvanzado.setText(String.valueOf(conteo.get(Categoria.AVANZADO)));
    }

    public GestorParticipantes getGestor() {
        return gestor;
    }

    private void limpiarFormulario() {
        campoMatricula.setText("");
        campoEdad.setText("");
        comboCategoria.setSelectedIndex(0);
        campoMatricula.requestFocusInWindow();
    }

    private void mostrarExito(String mensaje) {
        etiquetaEstado.setText("●  " + mensaje);
        etiquetaEstado.setForeground(EXITO);
    }

    private void mostrarError(String mensaje) {
        etiquetaEstado.setText("●  " + mensaje);
        etiquetaEstado.setForeground(ERROR);
    }

    private void mostrarInfo(String mensaje) {
        etiquetaEstado.setText("●  " + mensaje);
        etiquetaEstado.setForeground(GRIS);
    }
}

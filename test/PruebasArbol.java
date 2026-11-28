import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.Map;
import java.util.Random;

/**
 * Pruebas automatizadas del árbol binario de búsqueda y del gestor.
 * No requiere librerías externas: se ejecuta con java -cp out PruebasArbol.
 */
public class PruebasArbol {

    private static int verificaciones = 0;
    private static int fallidas = 0;

    public static void main(String[] args) {
        System.out.println("=== PRUEBAS DEL ARBOL BINARIO DE PARTICIPANTES ===");
        System.out.println();

        probarInsercionYOrden();
        probarDuplicado();
        probarBusqueda();
        probarPromedio();
        probarConteoPorCategoria();
        probarArbolVacio();
        probarAltura();
        probarValidaciones();
        probarCategoria();
        probarInsercionAleatoria();

        System.out.println();
        System.out.println("-----------------------------------------------");
        System.out.println("Verificaciones ejecutadas: " + verificaciones);
        System.out.println("Fallidas: " + fallidas);
        if (fallidas == 0) {
            System.out.println("RESULTADO: TODAS LAS PRUEBAS PASARON");
        } else {
            System.out.println("RESULTADO: HAY PRUEBAS FALLIDAS");
            System.exit(1);
        }
    }

    private static void probarInsercionYOrden() {
        System.out.println("[Prueba 1] Insercion desordenada y recorrido inorden");
        GestorParticipantes gestor = crearGestorDemo();
        List<Participante> lista = gestor.obtenerParticipantes();

        String[] esperadas = {
                "253598", "253612", "253633", "253655",
                "253685", "253701", "253720", "253740"
        };

        verificar(lista.size() == esperadas.length,
                "Se insertaron los 8 participantes");
        for (int i = 0; i < esperadas.length; i++) {
            verificar(lista.get(i).getMatricula().equals(esperadas[i]),
                    "Posicion " + i + " contiene la matricula " + esperadas[i]);
        }
        verificar(esAscendente(lista),
                "El recorrido inorden devuelve las matriculas ordenadas");
        System.out.println();
    }

    private static void probarDuplicado() {
        System.out.println("[Prueba 2] Rechazo de matricula duplicada");
        GestorParticipantes gestor = crearGestorDemo();
        int totalAntes = gestor.total();

        boolean agregado = gestor.agregar("253612", Categoria.INTERMEDIO, 30);

        verificar(!agregado, "La insercion duplicada devuelve false");
        verificar(gestor.total() == totalAntes,
                "El total de participantes no cambia al rechazar el duplicado");
        System.out.println();
    }

    private static void probarBusqueda() {
        System.out.println("[Prueba 3] Busqueda por matricula");
        GestorParticipantes gestor = crearGestorDemo();

        Participante encontrado = gestor.buscar("253612");
        verificar(encontrado != null && encontrado.getEdad() == 18,
                "Se encuentra la matricula 253612 con edad 18");
        verificar(gestor.buscar("999999") == null,
                "Una matricula inexistente devuelve null");
        System.out.println();
    }

    private static void probarPromedio() {
        System.out.println("[Prueba 4] Promedio de edades");
        GestorParticipantes gestor = crearGestorDemo();
        double promedio = gestor.promedioEdades();

        verificar(Math.abs(promedio - 20.5) < 0.0001,
                "El promedio calculado es 20.5 (obtenido: " + promedio + ")");
        System.out.println();
    }

    private static void probarConteoPorCategoria() {
        System.out.println("[Prueba 5] Conteo por categoria");
        GestorParticipantes gestor = crearGestorDemo();
        Map<Categoria, Integer> conteo = gestor.contarPorCategoria();

        verificar(conteo.get(Categoria.PRINCIPIANTE) == 3,
                "Hay 3 participantes en Principiante");
        verificar(conteo.get(Categoria.INTERMEDIO) == 2,
                "Hay 2 participantes en Intermedio");
        verificar(conteo.get(Categoria.AVANZADO) == 3,
                "Hay 3 participantes en Avanzado");
        System.out.println();
    }

    private static void probarArbolVacio() {
        System.out.println("[Prueba 6] Comportamiento con el arbol vacio");
        GestorParticipantes gestor = new GestorParticipantes();

        verificar(gestor.estaVacio(), "El arbol nuevo esta vacio");
        verificar(gestor.total() == 0, "El total es cero");
        verificar(gestor.promedioEdades() == 0.0,
                "El promedio es cero para evitar division entre cero");
        verificar(gestor.altura() == 0, "La altura de un arbol vacio es cero");
        verificar(gestor.obtenerParticipantes().isEmpty(), "La lista inorden esta vacia");
        verificar(gestor.buscar("253685") == null, "La busqueda en un arbol vacio devuelve null");
        verificar(gestor.contarPorCategoria().values().stream().allMatch(v -> v == 0),
                "Todos los contadores de categoria valen cero");
        System.out.println();
    }

    private static void probarAltura() {
        System.out.println("[Prueba 7] Altura del arbol");
        GestorParticipantes gestor = crearGestorDemo();
        verificar(gestor.altura() == 4,
                "La altura esperada es 4 (obtenida: " + gestor.altura() + ")");
        System.out.println();
    }

    private static void probarValidaciones() {
        System.out.println("[Prueba 8] Validaciones de los datos del participante");

        verificar(lanzaExcepcion(() -> new Participante("", Categoria.AVANZADO, 20)),
                "Se rechaza una matricula vacia");
        verificar(lanzaExcepcion(() -> new Participante("  ", Categoria.AVANZADO, 20)),
                "Se rechaza una matricula con solo espacios");
        verificar(lanzaExcepcion(() -> new Participante("253685", null, 20)),
                "Se rechaza una categoria nula");
        verificar(lanzaExcepcion(() -> new Participante("253685", Categoria.AVANZADO, 0)),
                "Se rechaza una edad menor que 1");
        verificar(lanzaExcepcion(() -> new Participante("253685", Categoria.AVANZADO, 121)),
                "Se rechaza una edad mayor que 120");
        System.out.println();
    }

    private static void probarCategoria() {
        System.out.println("[Prueba 9] Conversion de opciones de categoria");

        verificar(Categoria.desdeOpcion(1) == Categoria.PRINCIPIANTE,
                "La opcion 1 corresponde a Principiante");
        verificar(Categoria.desdeOpcion(2) == Categoria.INTERMEDIO,
                "La opcion 2 corresponde a Intermedio");
        verificar(Categoria.desdeOpcion(3) == Categoria.AVANZADO,
                "La opcion 3 corresponde a Avanzado");
        verificar(lanzaExcepcion(() -> Categoria.desdeOpcion(4)),
                "Una opcion fuera de rango produce una excepcion");
        System.out.println();
    }

    private static void probarInsercionAleatoria() {
        System.out.println("[Prueba 10] Insercion aleatoria de 200 matriculas");
        List<String> matriculas = new ArrayList<>();
        for (int i = 1; i <= 200; i++) {
            matriculas.add(String.format("%06d", i));
        }
        Collections.shuffle(matriculas, new Random(42));

        GestorParticipantes gestor = new GestorParticipantes();
        Random random = new Random(7);
        for (String matricula : matriculas) {
            Categoria categoria = Categoria.values()[random.nextInt(3)];
            int edad = 15 + random.nextInt(40);
            gestor.agregar(matricula, categoria, edad);
        }

        List<Participante> lista = gestor.obtenerParticipantes();
        verificar(gestor.total() == 200, "Se insertaron las 200 matriculas");
        verificar(lista.size() == 200, "El recorrido inorden contiene 200 elementos");
        verificar(esAscendente(lista), "La lista inorden permanece ordenada");

        boolean todasEncontradas = true;
        for (String matricula : matriculas) {
            if (gestor.buscar(matricula) == null) {
                todasEncontradas = false;
                break;
            }
        }
        verificar(todasEncontradas, "Todas las matriculas se pueden buscar");

        boolean sinDuplicados = gestor.agregar(matriculas.get(0), Categoria.AVANZADO, 25) == false;
        verificar(sinDuplicados, "Se rechaza un duplicado dentro del conjunto aleatorio");
        System.out.println();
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

    private static boolean esAscendente(List<Participante> lista) {
        for (int i = 1; i < lista.size(); i++) {
            if (lista.get(i - 1).compareTo(lista.get(i)) >= 0) {
                return false;
            }
        }
        return true;
    }

    private static boolean lanzaExcepcion(Runnable accion) {
        try {
            accion.run();
            return false;
        } catch (IllegalArgumentException ex) {
            return true;
        }
    }

    private static void verificar(boolean condicion, String descripcion) {
        verificaciones++;
        if (condicion) {
            System.out.println("[OK]    " + descripcion);
        } else {
            fallidas++;
            System.out.println("[FALLO] " + descripcion);
        }
    }
}

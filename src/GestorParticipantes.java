import java.util.List;
import java.util.Map;

/**
 * Clase de proceso: concentra las operaciones que solicita el organizador
 * del evento y encapsula el árbol binario de participantes.
 */
public class GestorParticipantes {

    private final ArbolBinario arbol;

    public GestorParticipantes() {
        this.arbol = new ArbolBinario();
    }

    /**
     * Agrega un participante a partir de los datos capturados.
     *
     * @return false si la matrícula ya está registrada
     */
    public boolean agregar(String matricula, Categoria categoria, int edad) {
        return arbol.insertar(new Participante(matricula, categoria, edad));
    }

    /**
     * Variante usada por las pruebas y por la carga de datos de demostración.
     */
    public boolean agregar(Participante participante) {
        return arbol.insertar(participante);
    }

    public Participante buscar(String matricula) {
        return arbol.buscar(matricula);
    }

    /**
     * Participantes ordenados por matrícula mediante recorrido inorden.
     */
    public List<Participante> obtenerParticipantes() {
        return arbol.inOrden();
    }

    public int total() {
        return arbol.total();
    }

    public boolean estaVacio() {
        return arbol.estaVacio();
    }

    public double promedioEdades() {
        return arbol.promedioEdades();
    }

    public Map<Categoria, Integer> contarPorCategoria() {
        return arbol.contarPorCategoria();
    }

    public int altura() {
        return arbol.altura();
    }
}

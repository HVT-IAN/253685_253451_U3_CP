import java.util.ArrayList;
import java.util.EnumMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;

/**
 * Árbol binario de búsqueda (BST) cuya clave es la matrícula.
 * Las matrículas menores se ubican a la izquierda y las mayores a la
 * derecha, por lo que el recorrido inorden devuelve los participantes
 * ordenados de forma ascendente.
 */
public class ArbolBinario {

    private NodoArbol raiz;
    private int tamanio;

    /**
     * Inserta un participante respetando la propiedad del BST.
     *
     * @return false si ya existe un participante con la misma matrícula
     */
    public boolean insertar(Participante participante) {
        Objects.requireNonNull(participante, "El participante no puede ser nulo.");

        if (raiz == null) {
            raiz = new NodoArbol(participante);
            tamanio++;
            return true;
        }

        NodoArbol actual = raiz;
        while (true) {
            int comparacion = participante.compareTo(actual.getDato());
            if (comparacion == 0) {
                return false;
            }
            if (comparacion < 0) {
                if (actual.getIzquierdo() == null) {
                    actual.setIzquierdo(new NodoArbol(participante));
                    tamanio++;
                    return true;
                }
                actual = actual.getIzquierdo();
            } else {
                if (actual.getDerecho() == null) {
                    actual.setDerecho(new NodoArbol(participante));
                    tamanio++;
                    return true;
                }
                actual = actual.getDerecho();
            }
        }
    }

    /**
     * Busca un participante por matrícula.
     *
     * @return el participante encontrado o null si no existe
     */
    public Participante buscar(String matricula) {
        if (matricula == null) {
            return null;
        }
        String clave = matricula.trim();
        NodoArbol actual = raiz;
        while (actual != null) {
            int comparacion = clave.compareTo(actual.getDato().getMatricula());
            if (comparacion == 0) {
                return actual.getDato();
            }
            actual = comparacion < 0 ? actual.getIzquierdo() : actual.getDerecho();
        }
        return null;
    }

    /**
     * Recorrido inorden: izquierdo, raíz, derecho.
     */
    public List<Participante> inOrden() {
        List<Participante> resultado = new ArrayList<>(tamanio);
        inOrden(raiz, resultado);
        return resultado;
    }

    private void inOrden(NodoArbol nodo, List<Participante> resultado) {
        if (nodo == null) {
            return;
        }
        inOrden(nodo.getIzquierdo(), resultado);
        resultado.add(nodo.getDato());
        inOrden(nodo.getDerecho(), resultado);
    }

    public int total() {
        return tamanio;
    }

    public boolean estaVacio() {
        return raiz == null;
    }

    /**
     * Promedio de las edades de todos los participantes.
     */
    public double promedioEdades() {
        if (tamanio == 0) {
            return 0.0;
        }
        return (double) sumarEdades(raiz) / tamanio;
    }

    private int sumarEdades(NodoArbol nodo) {
        if (nodo == null) {
            return 0;
        }
        return nodo.getDato().getEdad()
                + sumarEdades(nodo.getIzquierdo())
                + sumarEdades(nodo.getDerecho());
    }

    /**
     * Cuenta los participantes de cada categoría.
     */
    public Map<Categoria, Integer> contarPorCategoria() {
        Map<Categoria, Integer> conteo = new EnumMap<>(Categoria.class);
        for (Categoria categoria : Categoria.values()) {
            conteo.put(categoria, 0);
        }
        contarPorCategoria(raiz, conteo);
        return conteo;
    }

    private void contarPorCategoria(NodoArbol nodo, Map<Categoria, Integer> conteo) {
        if (nodo == null) {
            return;
        }
        Categoria categoria = nodo.getDato().getCategoria();
        conteo.put(categoria, conteo.get(categoria) + 1);
        contarPorCategoria(nodo.getIzquierdo(), conteo);
        contarPorCategoria(nodo.getDerecho(), conteo);
    }

    /**
     * Altura del árbol medida en niveles. Un árbol vacío tiene altura 0.
     */
    public int altura() {
        return altura(raiz);
    }

    private int altura(NodoArbol nodo) {
        if (nodo == null) {
            return 0;
        }
        return 1 + Math.max(altura(nodo.getIzquierdo()), altura(nodo.getDerecho()));
    }
}

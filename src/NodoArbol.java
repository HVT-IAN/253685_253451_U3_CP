import java.util.Objects;

/**
 * Nodo del árbol binario. Guarda un participante y los enlaces
 * a sus subárboles izquierdo y derecho.
 */
public class NodoArbol {

    private final Participante dato;
    private NodoArbol izquierdo;
    private NodoArbol derecho;

    public NodoArbol(Participante dato) {
        this.dato = Objects.requireNonNull(dato, "El dato del nodo no puede ser nulo.");
    }

    public Participante getDato() {
        return dato;
    }

    public NodoArbol getIzquierdo() {
        return izquierdo;
    }

    public void setIzquierdo(NodoArbol izquierdo) {
        this.izquierdo = izquierdo;
    }

    public NodoArbol getDerecho() {
        return derecho;
    }

    public void setDerecho(NodoArbol derecho) {
        this.derecho = derecho;
    }
}

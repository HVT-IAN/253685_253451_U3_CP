import java.util.Objects;

/**
 * Entidad que representa a un participante del concurso.
 * La matrícula es la clave única dentro del árbol.
 */
public class Participante implements Comparable<Participante> {

    private final String matricula;
    private final Categoria categoria;
    private final int edad;

    public Participante(String matricula, Categoria categoria, int edad) {
        if (matricula == null || matricula.isBlank()) {
            throw new IllegalArgumentException("La matrícula no puede estar vacía.");
        }
        if (categoria == null) {
            throw new IllegalArgumentException("La categoría es obligatoria.");
        }
        if (edad < 1 || edad > 120) {
            throw new IllegalArgumentException("La edad debe estar entre 1 y 120 años.");
        }
        this.matricula = matricula.trim();
        this.categoria = categoria;
        this.edad = edad;
    }

    public String getMatricula() {
        return matricula;
    }

    public Categoria getCategoria() {
        return categoria;
    }

    public int getEdad() {
        return edad;
    }

    /**
     * Orden natural del árbol: comparación lexicográfica por matrícula.
     */
    @Override
    public int compareTo(Participante otro) {
        Objects.requireNonNull(otro, "El participante a comparar no puede ser nulo.");
        return this.matricula.compareTo(otro.matricula);
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof Participante otro)) {
            return false;
        }
        return matricula.equals(otro.matricula);
    }

    @Override
    public int hashCode() {
        return matricula.hashCode();
    }

    @Override
    public String toString() {
        return matricula + " | " + categoria.getNombreVisible() + " | " + edad + " años";
    }
}

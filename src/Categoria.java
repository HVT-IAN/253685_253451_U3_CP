/**
 * Categorías en las que puede participar un concursante.
 */
public enum Categoria {
    PRINCIPIANTE("Principiante"),
    INTERMEDIO("Intermedio"),
    AVANZADO("Avanzado");

    private final String nombreVisible;

    Categoria(String nombreVisible) {
        this.nombreVisible = nombreVisible;
    }

    public String getNombreVisible() {
        return nombreVisible;
    }

    /**
     * Convierte una opción numérica (1, 2 o 3) en una categoría.
     *
     * @param opcion número de opción
     * @return categoría correspondiente
     * @throws IllegalArgumentException si la opción no existe
     */
    public static Categoria desdeOpcion(int opcion) {
        return switch (opcion) {
            case 1 -> PRINCIPIANTE;
            case 2 -> INTERMEDIO;
            case 3 -> AVANZADO;
            default -> throw new IllegalArgumentException(
                    "Opción de categoría inválida: " + opcion);
        };
    }

    @Override
    public String toString() {
        return nombreVisible;
    }
}

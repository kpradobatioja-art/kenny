import java.util.ArrayList;

public class Gestorproductos {

    ArrayList<productos> inventario = new ArrayList<>();

    public void agregarproducto(productos producto) {
        inventario.add(producto);
    }

    public void mostrarproducto() {
        System.out.println("\n***LISTA DE PRODUCTOS***\n");
        for (productos producto : inventario) {
            System.out.println(producto);
        }
    }

    public double gananciaTotal() {
        double total = 0;

        for (productos producto : inventario) {
            total += producto.calcularTotal();
        }

        return total;
    }
}

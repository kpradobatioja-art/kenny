public class Main {
    public static void main(String[] args) {

        productos producto1 =
                new productos("Leche la vaquita", 50, 5, TipoProducto.ALIMENTOS);

        productos producto2 =
                new productos("Detergente", 54, 5, TipoProducto.LIMPIEZA);

        // Mostrar información individual del producto 1
        System.out.println("Nombre: " + producto1.getNombre() +
                "\nPrecio: $" + producto1.getPrecio() +
                "\nCantidad: " + producto1.getCantidad());

        System.out.println("Total: " + producto1.calcularTotal());

        // Crear gestor
        Gestorproductos gp = new Gestorproductos();

        // Agregar productos al inventario
        gp.agregarproducto(producto1);
        gp.agregarproducto(producto2);

        // Mostrar lista de productos
        gp.mostrarproducto();

        // Mostrar ganancia total
        System.out.println("Ganancia total: " + gp.gananciaTotal());


        System.out.println("************************");
        TipoProducto buscando = TipoProducto.buscarPorCodigo("AXN8");
        System.out.println(buscando);
    }
}



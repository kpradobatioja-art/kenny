public class productos {

    private String nombre;
    private double precio;
    private int cantidad;
    private TipoProducto tipo;

    public productos(String nombre, double precio, int cantidad, TipoProducto tipo){
        this.nombre = nombre;
        this.precio = precio;
        this.cantidad = cantidad;
        this.tipo = tipo;
    }

    public String getNombre() {
        return nombre;
    }

    public double getPrecio() {
        return precio;
    }

    public int getCantidad() {
        return cantidad;
    }

    public TipoProducto getTipo() {
        return tipo;
    }

    public void setNombre(String nombre) {
        this.nombre = nombre;
    }

    public void setCantidad(int cantidad) {
        this.cantidad = cantidad;
    }

    public void setPrecio(double precio) {
        this.precio = precio;
    }

    public void setTipo(TipoProducto tipo) {
        this.tipo = tipo;
    }

    public double calcularTotal() {
        return precio * cantidad;
    }

    @Override
    public String toString() {
        return "Nombre: " + nombre +
                "\nPrecio: $" + precio +
                "\nCantidad: " + cantidad +
                "\nTipo: " + tipo +
                "\nCódigo tipo: " + tipo.getCodigo() +
                "\nDescripción tipo: " + tipo.getDescripcion() +
                "\nImpuesto aplicado: " + tipo.getImpuesto() +
                "\n----------------------------";
    }
}

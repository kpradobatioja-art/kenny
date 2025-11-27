public enum TipoProducto {

    LIMPIEZA("AXN8", "Productos para limpieza del hogar o uso industrial.", 0.10),
    MUEBLES("MUEB8", "Mobiliario para oficina u hogar.", 0.12),
    TECNOLOGIA("TEC06", "Equipos electrónicos, cómputo o accesorios digitales.", 0.15),
    ALIMENTOS("ALIP", "Productos alimenticios perecibles o no perecibles.", 0.16),
    OTROS("OTR096", "Productos no clasificados en otra categoría.", 0.08);

    private final String codigo;
    private final String descripcion;
    private final double impuesto;

    TipoProducto(String codigo, String descripcion, double impuesto){
        this.codigo = codigo;
        this.descripcion = descripcion;
        this.impuesto = impuesto;
    }

    public String getCodigo() {
        return codigo;
    }

    public String getDescripcion() {
        return descripcion;
    }

    public double getImpuesto() {
        return impuesto;
    }
    public static TipoProducto buscarPorCodigo(String codigo) {
        for (TipoProducto tipo: values()) {
            if (tipo.codigo.equalsIgnoreCase(codigo)) {
                return tipo;
            }
        }
        return null;
    }
}

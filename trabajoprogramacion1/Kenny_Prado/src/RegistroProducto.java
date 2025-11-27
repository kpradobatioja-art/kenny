import java.util.Scanner;

public class RegistroProducto {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        // Lista de productos inventados
        String[] productos = {
                "Arroz 1kg",
                "Azúcar 1kg",
                "Leche 1L",
                "Aceite 900ml",
                "Pollo entero",
                "Pan de trigo",
                "Gaseosa 1.5L",
                "Atún en lata"
        };

        double[] precios = {
                1.20,
                1.10,
                0.95,
                2.30,
                5.50,
                0.20,
                1.75,
                1.40
        };

        int[] tieneIVA = {1,1,1,1,1,0,1,1}; // 1 = con IVA, 0 = exento

        System.out.println("=== FACTURA - EL BUEN SABOR ===");

        // Datos del cliente
        System.out.print("Ingrese la cédula del cliente: ");
        String cedula = sc.nextLine();

        System.out.print("Ingrese el nombre del cliente: ");
        String nombreCliente = sc.nextLine();

        // Mostrar lista de productos
        System.out.println("\n--- LISTA DE PRODUCTOS DISPONIBLES ---");
        for (int i = 0; i < productos.length; i++) {
            System.out.println((i + 1) + ". " + productos[i] + " - $" + precios[i]);
        }

        System.out.print("\n¿Cuántos productos diferentes desea comprar? ");
        int cantidad = sc.nextInt();

        double totalIVA = 0, totalIMC = 0, totalFinal = 0;

        System.out.println("\n--- DETALLE DE COMPRA ---");

        for (int i = 1; i <= cantidad; i++) {

            System.out.print("Ingrese el número del producto " + i + ": ");
            int opcion = sc.nextInt();

            // Evitar que escojan mal
            while (opcion < 1 || opcion > productos.length) {
                System.out.println("Opción no válida, intente otra vez.");
                System.out.print("Ingrese el número del producto " + i + ": ");
                opcion = sc.nextInt();
            }

            int index = opcion - 1;

            System.out.print("Cantidad de '" + productos[index] + "': ");
            int cant = sc.nextInt();

            double precioBase = precios[index] * cant;

            double iva = (tieneIVA[index] == 1) ? precioBase * 0.12 : 0;
            double imc = precioBase * 0.015;
            double total = precioBase + iva + imc;

            totalIVA += iva;
            totalIMC += imc;
            totalFinal += total;

            System.out.println("Producto: " + productos[index]);
            System.out.println("Precio base: " + precioBase);
            System.out.println("IVA: " + iva);
            System.out.println("IMC: " + imc);
            System.out.println("Total: " + total);
            System.out.println("---------------------------------");
        }

        // FACTURA FINAL
        System.out.println("\n=========== FACTURA FINAL ===========");
        System.out.println("Cliente: " + nombreCliente);
        System.out.println("Cédula: " + cedula);
        System.out.println("-------------------------------------");
        System.out.println("Total IVA: $" + totalIVA);
        System.out.println("Total IMC: $" + totalIMC);
        System.out.println("Total a pagar: $" + totalFinal);
        System.out.println("=====================================");

        sc.close();
    }
}
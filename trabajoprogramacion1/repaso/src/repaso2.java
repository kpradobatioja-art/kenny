import java.util.Scanner;

//Calculador de operaciones aritmeticas
//Calculador de areas de figuras geometricas
public class repaso2 {
    public static void main(String[] args) {

        //suma, resta, multiplicacion y division

        //ingreso de 2 numeros
        //double puedes ingresar diferentes tipos de numeros sean decimales o enteros
        //int puede ingresar numeros enteros mas nodecimales
        //float puede ingresar numeros decimales pero nunca enteros

       // float numero_uno = 15F;
        //float numero_dos = 10F;

        Scanner scanner = new Scanner(System.in);

        System.out.println("INGRESA NUMERO #1: ");
        float numero_uno = scanner.nextFloat();
        System.out.println("INGRESA NUMERO #2: ");

        //SUMA
        float suma = numero_dos + numero_uno;

        //RESTA
        float resta = numero_uno - numero_dos;

        //MULTIPLICACION
        float multiplicacion = numero_dos * numero_uno;

        //DIVISION
        float division = numero_uno/numero_dos;

        if (numero_dos != 0) {
            System.out.println("division = " + division);
        } else {
            System.out.println("ERROR EL SEGUNDO NUMERO NO PUEDE SER 0");
        }

        scanner.close();

        System.out.println("SUMA: " + suma);
        System.out.println("RESTA: " + resta);
        System.out.println("MULTIPLICACION: " + multiplicacion);
        System.out.println("DIVISION: " + division);

    }
}




import java.util.Scanner;
// Press Shift twice to open the Search Everywhere dialog and type `show whitespaces`,
// then press Enter. You can now see whitespace characters in your code.
public class Main {
    public static void main(String[] args) {

        int numero1,numero2;
        Scanner entrada = new Scanner(System.in);
        String operacion;
        System.out.print("Introduzca el primer numero:");
        numero1=entrada.nextInt();
        System.out.print("Introduzca el segundo numero:");
        numero2= entrada.nextInt();
        operacion=entrada.nextLine();
        System.out.print("Introduzca el operador (-,+,*,/):");
        operacion=entrada.nextLine();

        switch (operacion){

            case "+":
                System.out.print("El resultado de la suma es:"+(numero1+numero2));
                break;
            case "-":
                System.out.print("El resultado de la resta es:"+(numero1-numero2));
                break;
            case "/":
                System.out.print("El resultado de la division es:"+(numero1/numero2));
                break;
            case "*":
                System.out.print("El resultado de la multiplicacion es:"+(numero1*numero2));
                break;
            default:
                System.out.print("Error en la entrada");

        }












    }}
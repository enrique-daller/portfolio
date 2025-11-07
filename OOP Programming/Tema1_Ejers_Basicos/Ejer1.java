import java.util.Scanner;
// Press Shift twice to open the Search Everywhere dialog and type `show whitespaces`,
// then press Enter. You can now see whitespace characters in your code.
public class Main {
    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);
        System.out.println("Introduce el numero de mes:(1-12)");
        int mes = input.nextInt();
        System.out.println();
        System.out.println("Introduce el Anyo(xxxx)");
        int anyo = input.nextInt();



        switch (mes){

            case 1:
            case 3:
            case 5:
            case 7:
            case 8:
            case 10:
            case 12:
                System.out.println("El mes tiene 31 dias\n");
                break;

            case 4:
            case 6:
            case 9:
            case 11:
                System.out.println("El mes tiene 30 dias\n");
                break;

            case 2:
                if((anyo%400==0) || ((anyo%100!=0)&& (anyo%4==0))){
                    System.out.println("El mes tiene 29 dias\n");

                }else System.out.println("El mes tiene 28 dias\n");

            break;

            default:
                System.out.println("Mes incorrecto");
                break;

        }








}}
import java.util.Scanner;
// Press Shift twice to open the Search Everywhere dialog and type `show whitespaces`,
// then press Enter. You can now see whitespace characters in your code.
public class Main {
    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);
        System.out.println("Introduce el numero");
        int numero = input.nextInt();
       if(numero%2==0){
           for(int i=0;i<numero;i++){

               System.out.print(numero + " ");
           }

       }else{
           for (int i=0;i<10;i++){
               System.out.println(numero+"\n");
           }
       }







}}
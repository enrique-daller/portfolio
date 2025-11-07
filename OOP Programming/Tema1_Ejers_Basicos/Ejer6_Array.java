import java.util.Scanner;
// Press Shift twice to open the Search Everywhere dialog and type `show whitespaces`,
// then press Enter. You can now see whitespace characters in your code.
public class Main {
    public static void main(String[] args) {

        float positivos=0;
        float negativos=0;
        float contadorpositivo=0;
        float contadornegativo=0;
        Scanner entrada = new Scanner(System.in);
        int [] array = new int[10];

        for(int i=0;i<10;i++){

            System.out.print("Numero"+i+":");
            array[i]=entrada.nextInt();

        }
        for(int i=0;i<10;i++){
            if(array[i]>0){
                contadorpositivo++;
                positivos+=array[i];
            }else {
                contadornegativo++;
                negativos+=array[i];
            }

        }
        float mediapos,medianeg;
        mediapos=positivos/contadorpositivo;
        medianeg=negativos/contadornegativo;
        System.out.println("Media positivos es"+mediapos);
        System.out.println("media negativos es"+medianeg);





}}
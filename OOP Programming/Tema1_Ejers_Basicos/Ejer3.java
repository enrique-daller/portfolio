import java.util.Scanner;
// Press Shift twice to open the Search Everywhere dialog and type `show whitespaces`,
// then press Enter. You can now see whitespace characters in your code.
public class Main {
    public static void main(String[] args) {


        int num1,num2,num3;
        num1=1;num2=1;
        int res=0;
        int i=0;
        do{

            if(i<2){
                System.out.print("1"+" ");
                i++;
            }else{

                res = num1 + num2;
                if (res<800)
                    System.out.print(res + " ");
                num1=num2;
                num2=res;
            }
            i++;
        }while (res<800);







}}
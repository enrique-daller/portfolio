import java.util.ArrayList;
import java.util.Scanner;
public class Gestor {
    private ArrayList<Instrumento> instrumentos;
    Scanner scanner1 = new Scanner(System.in);

    public Gestor(){
        System.out.println("tienda vacia. cuantos instrumentos quieres anyadir inicialmente?");
        int inicial=scanner1.nextInt();
        scanner1.nextLine();
        instrumentos= new ArrayList<Instrumento>(inicial);
        for(int i=1; i<inicial;i++){
            crearInstrumento();
        }


    }

    public void crearInstrumento(){
        System.out.println("Que tipo de isntrumento quieres anyadir?");
        String tipo=scanner1.nextLine();
        if (tipo.equals("Cuerda")){
            InstrumentoCuerda cuerda = new Piano();
            instrumentos.add(cuerda);
        }

    }

    public void imprimirTodos(){
        for(Instrumento instrumento: instrumentos){
            System.out.println(instrumento);
        }
    }
    public void aplicarRebaja(Instrumento instrumento){

    }



}

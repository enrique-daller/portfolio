import java.util.Scanner;
public abstract class Instrumento {


    protected float precio;
    protected String tipo;
    protected String marca;
    Scanner scanner= new Scanner(System.in);
    public Instrumento(){
        System.out.println("cual es el precio de venta base");
        precio=scanner.nextInt();

    }


    @Override
    public String toString() {

        return "Instrumento de " + tipo +"fabricado en "+etiqueta() +"\n"+ precio;



    }
    public abstract String etiqueta();
    public abstract void crearInstrumento(Instrumento intrumento);
    public abstract void mostrarEtiqueta(Instrumento instrumento);
    public  abstract void aplicarDescuento(int descuento, Instrumento intrumento);

}

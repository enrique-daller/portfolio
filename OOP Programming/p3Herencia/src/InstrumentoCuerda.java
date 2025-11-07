import java.util.Scanner;
public  abstract class InstrumentoCuerda extends Instrumento{
    private String anyo;
    Scanner scanner = new Scanner(System.in);
    public InstrumentoCuerda(){
        super();
        this.tipo="Cuerda";
        System.out.println("De que anyo es?");
        anyo= scanner.nextLine();
        System.out.println("De que modelo es?");
        this.marca = scanner.nextLine();

    }
    public String etiqueta(){
       return anyo;
    }

    /*@Override
    public String toString() {
        return "Instrumento de Cuerda fabricado en "+ anyo+ "\n" + this.marca + this.precio;
    }*/

    @Override
    public void crearInstrumento(Instrumento intrumento) {

    }

    @Override
    public void mostrarEtiqueta(Instrumento instrumento) {

    }

    @Override
    public void aplicarDescuento(int descuento, Instrumento intrumento) {

    }
}

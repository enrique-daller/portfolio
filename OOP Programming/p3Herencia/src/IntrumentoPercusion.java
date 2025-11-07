public class IntrumentoPercusion extends Instrumento {

    public IntrumentoPercusion(){
        super();

    }

    @Override
    public String etiqueta() {
        return "hola";
    }

    @Override
    public void crearInstrumento(Instrumento intrumento) {
        System.out.println("ggs" +
                "");
    }

    @Override
    public void mostrarEtiqueta(Instrumento instrumento) {

    }

    @Override
    public void aplicarDescuento(int descuento, Instrumento intrumento) {

    }
}

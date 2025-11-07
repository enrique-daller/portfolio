public class VehiculoHibrido extends Vehiculo{
    public VehiculoHibrido(String matricula, int cv) {
        super(matricula, cv);
    }

    @Override
    public void calcularImpuesto() {
        if(cv<140){
            impuesto+=50*0.70;
        }else{
            impuesto+=60*0.70;
        }
        System.out.println(impuesto);

    }

    @Override
    public String toString() {
        return "VehiculoHibrido{" +
                "cv=" + cv +
                ", impuesto=" + impuesto +
                '}';
    }
}

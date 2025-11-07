public class VehiculoElectrico extends Vehiculo{
    public VehiculoElectrico(String matricula, int cv) {
        super(matricula, cv);
    }

    @Override
    public void calcularImpuesto() {
        if(cv<140){
            impuesto+=25;
        }else{
            impuesto+=30;
        }
        System.out.println(impuesto);

    }

    @Override
    public String toString() {
        return "VehiculoElectrico{" +
                "cv=" + cv +
                ", impuesto=" + impuesto +
                '}';
    }
}

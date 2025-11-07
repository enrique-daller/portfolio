public class VehiculoDiesel extends VehiculoCombustion{
    public VehiculoDiesel(String matricula, int cv) {
        super(matricula, cv);
    }

    @Override
    public void calcularImpuesto() {
        impuesto+=10;
        if(cv<140){
            impuesto+=25;
        }else{
            impuesto+=30;
        }
        System.out.println(impuesto);

    }

    @Override
    public String toString() {
        return "VehiculoDiesel{" +
                "cv=" + cv +
                ", impuesto=" + impuesto +
                '}'+ matricula;
    }
}

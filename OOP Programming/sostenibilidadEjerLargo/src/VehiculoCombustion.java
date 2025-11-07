public abstract class VehiculoCombustion extends Vehiculo{
    public VehiculoCombustion(String matricula, int cv) {
        super(matricula, cv);
    }

    @Override
    public abstract void calcularImpuesto() ;
}

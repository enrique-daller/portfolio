public abstract class Vehiculo {
    public String getMatricula() {
        return matricula;
    }

    protected String matricula;
    protected int cv;
    protected double impuesto=0;

    public Vehiculo(String matricula, int cv) {
        this.matricula = matricula;
        this.cv = cv;
        calcularImpuesto();
    }

    public abstract void calcularImpuesto();

    @Override
    public String toString() {
        return "Vehiculo{" +
                "matricula='" + matricula + '\'' +
                ", cv=" + cv +
                ", impuesto=" + impuesto +
                '}';
    }
}

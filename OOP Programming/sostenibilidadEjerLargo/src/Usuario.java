import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;

public class Usuario {

    private String DNI;
    HashMap<String,Vehiculo> vehiculosmapa = new HashMap<String,Vehiculo>(10);

    ArrayList<Vehiculo> vehiculos = new ArrayList<Vehiculo>(5);

    public Usuario(String DNI) {
        this.DNI = DNI;
    }

    @Override
    public String toString() {
        return "Usuario{" +
                "DNI='" + DNI + '\'' +
                ", vehiculos=" + vehiculos +
                '}';
    }


    public void AnyadirVehiculo(){

        Vehiculo vehiculo = new VehiculoDiesel("45453CV",23);
        Vehiculo vehiculo2 = new VehiculoGasolina("dfsfs",23);
        vehiculosmapa.put("13219432LMG",vehiculo2);


        if(vehiculos.contains(vehiculo2)){
            System.out.println("Ya contiene");
        }else{
            vehiculos.add(vehiculo);
        }
    }

    public void mostrarVehiculos() {

        for(Map.Entry<String,Vehiculo> e : vehiculosmapa.entrySet()){
            System.out.println("mapa "+ e.getKey()+e.getValue());


        }
        System.out.println("Los vehiculso de ciudadanos con "+DNI+"son:");
        for(Vehiculo vehiculo: vehiculos){
            System.out.println(vehiculo);
        }
    }
    public Boolean ObtenerDNI(String DNI2){
        return DNI2.equals(DNI);
    }

    public String getDNI() {
        return DNI;
    }

    public void calcularImpuesto(String matricula) {
        for (Vehiculo vehiculos : vehiculos){
            if (vehiculos.getMatricula().equals(matricula)){
                vehiculos.calcularImpuesto();
            }
        }

    }
}

public class Espacio {

    TipoEspacio espacio;
    private String nombre;
    private int capacidad;
    private double dimension;
    private String direccion;
    private float costeDia;


    public Espacio(String nombre, int capacidad, double dimension, String direccion, float costeDia,TipoEspacio espacio) {
        this.nombre = nombre;
        this.capacidad = capacidad;
        this.dimension = dimension;
        this.direccion = direccion;
        this.costeDia = costeDia;
        this.espacio = espacio;
    }

    public boolean contieneTipoEspacio(TipoEspacio espacio1){


            for(TipoEspacio e : TipoEspacio.values()){
                return e.equals(espacio);
            }


        return false;
    }
}

import java.util.HashSet;
import java.util.Set;
import java.util.HashMap;
public class Gestor {
    Set<Usuario> usuarios;
    HashMap<String,Usuario> mapaUsuarios;


    public Gestor() {
        usuarios = new HashSet<Usuario>(10);
        mapaUsuarios = new HashMap<String,Usuario>(10);

    }

    public void anyadirUsuario(Usuario usuario) throws ExcepcionPersonalizada {
        if (mapaUsuarios.containsKey(usuario.getDNI())){
            throw new ExcepcionPersonalizada("ya existe ese usuario");
        }else{
            mapaUsuarios.put(usuario.getDNI(),usuario);
        }
        if(usuarios.contains(usuario)){
            System.out.println("Este usuario ya esta registrado en el sistema");
        }else{
        usuarios.add(usuario);

    }}
    public void anyadirvehiculo(Usuario usuario){
        if(usuarios.contains(usuario)){
            usuario.AnyadirVehiculo();
        }else{
            System.out.println("El usuario no existe, no se puede anyadir vehiculo ");
        }
    }

    public void VehiculosCiudadano(Usuario usuario){

            usuario.mostrarVehiculos();
        }
    public void calcularImpuesto(String DNI,String matricula){
        for (Usuario usuario : usuarios){
           if (usuario.getDNI().equals(DNI)){
               usuario.calcularImpuesto(matricula);
           }

        }
    }
    }


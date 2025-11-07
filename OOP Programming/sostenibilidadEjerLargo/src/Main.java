// Press Shift twice to open the Search Everywhere dialog and type `show whitespaces`,
// then press Enter. You can now see whitespace characters in your code.
public class Main {
    public static void main(String[] args) throws ExcepcionPersonalizada {
       try{
       Gestor gestor = new Gestor();
       Usuario user1= new Usuario("4545353");
       gestor.anyadirUsuario(user1);
       gestor.anyadirUsuario(user1);
       Usuario user2 = new Usuario("454353453");
       user1.AnyadirVehiculo();
       user1.mostrarVehiculos();
       user1.AnyadirVehiculo();
       user1.mostrarVehiculos();
       gestor.calcularImpuesto("4545353","45453CV");
    }catch (ExcepcionPersonalizada e){
          System.out.println("excepcion"+e.getMessage());

       }
    }
}
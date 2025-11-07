import java.util.HashSet;
import java.util.Set;
import java.util.SortedSet;
public class Agenda {

    private Set<Contacto> contactos;
    private int capacity=10;

    public Agenda(){
       contactos = new HashSet<Contacto>(10);


    }
    public Agenda(int tamanyo){
        this.capacity= tamanyo;
        contactos = new HashSet<Contacto>(tamanyo);

    }

    public void anyadirContacto(Contacto contacto){
        if (contactos.size()<capacity){
            contactos.add(contacto);}
        else{
            System.out.println("repetido");
        }

    }
    public boolean existeContacto(Contacto contacto){
        if (contactos.contains(contacto)){
            return true;
        }
        return false;
    }
    public void listarContactos(){
        System.out.println(contactos);

    }
    public void BuscaContacto(String nombre){
        for (Contacto contacto: contactos){
            contacto.contiene(nombre);
         }

    }

}

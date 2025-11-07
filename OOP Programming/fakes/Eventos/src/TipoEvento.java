import java.util.ArrayList;
public class TipoEvento {

    TipoEspacio
    ArrayList<String> tipos = new ArrayList<>(5);


    public void insertarTipo(String tipo){
       if(tipos.contains(tipo)){
           System.out.println("ya contiene este tipo");
       }else{
        tipos.add(tipo);
    }}


}

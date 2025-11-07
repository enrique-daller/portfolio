// Press Shift twice to open the Search Everywhere dialog and type `show whitespaces`,
// then press Enter. You can now see whitespace characters in your code.
public class Main {
    public static void main(String[] args) {

        Agenda agenda1= new Agenda();
        Contacto contacto1 = new Contacto("Javier","680530344");
        Contacto contacto2 = new Contacto("Marcos","68543893");
        Contacto contacto3 = new Contacto("javi","68543893");

        agenda1.anyadirContacto(contacto1);
        agenda1.anyadirContacto(contacto2);

        agenda1.listarContactos();
        agenda1.existeContacto(contacto3);
        agenda1.BuscaContacto("Javier");
    }
}
package repositories;
import models.Contact;
import java.util.List;

// Contract(gharar dad) for contact repository
public interface IContactRepository {

    void load_data_from_csv(); // Load all contacts from CSV file into memory If file does not exist, start with an empty list.
    void save_data_to_csv(); //Save all contacts from memory into CSV file

    List<Contact> load_list_contact(); //Return all contacts as a read-only list.
    List<Contact> search_by_name(String term); //Search contacts by name Returns all contacts whose name contains the given term
    void add_new_contact(Contact c); //Add a new contact to the in to memory list.
    boolean remove_by_index(int index); //Remove a contact by its index in the list.
}

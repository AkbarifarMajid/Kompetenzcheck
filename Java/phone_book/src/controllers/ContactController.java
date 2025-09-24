package controllers;

import models.Contact;
import repositories.IContactRepository;
import util.Logger;
import util.ValidationHelper;
import java.util.List;

 // controller that validates inputs, logs actions, and do the operation is on the Repository.
public class ContactController {

    private final IContactRepository myRepository;

    // Inject repository via constructor
    public ContactController(IContactRepository repository)
    {
        this.myRepository = repository;
    }


    // Load from CSV File
    public void load_data_from_csv_controller() {
        Logger.info("Controller.load() called");
        myRepository.load_data_from_csv();
    }


    // Save to CSV
    public void save_data_to_csv_controller() {
        Logger.info("Controller.save() called");
        myRepository.save_data_to_csv();
    }

    // List all contacts read-only list from repo
    public List<Contact> list_all_controller() {
        return myRepository.load_list_contact();
    }

    // Search by name
    public List<Contact> search_by_name_controller(String name_user) {
        return myRepository.search_by_name(name_user);
    }

    // Add a new contact after validation; returns true on success
    public boolean add_new_contact_controller(String name, String phone, String email) {
        //  Validation
        if (!ValidationHelper.notBlank(name)) {
            Logger.warn("Add failed: name is blank");
            return false;
        }
        if (!ValidationHelper.isPhone(phone)) {
            Logger.warn("Add failed: invalid phone - " + phone);
            return false;
        }
        if (!ValidationHelper.isEmailOrEmpty(email)) {
            Logger.warn("Add failed: invalid email - " + email);
            return false;
        }

        // Normalize values (
        String name_OK = name.trim();
        String phone_OK = phone.trim();
        String email_OK = (email == null) ? "" : email.trim();

        // Build model and delegate to repo
        Contact contact_OK = new Contact(name_OK, phone_OK, email_OK);
        myRepository.add_new_contact(contact_OK);
        Logger.info("Contact added via controller: " + contact_OK);
        return true;
    }

    // Delete by index  after check done in repo as well
    public boolean delete_contact_controller(int index) {
        boolean ok = myRepository.remove_by_index(index);
        if (!ok) {
            Logger.warn("Delete failed in controller. Index: " + index);
        } else {
            Logger.info("Delete succeeded in controller. Index: " + index);
        }
        return ok;
    }
}

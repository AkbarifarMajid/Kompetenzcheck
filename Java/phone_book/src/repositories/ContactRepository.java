package repositories;

import models.Contact;
import util.Logger;
import java.io.*;
import java.util.*;
import java.nio.file.Files;   // To read/write a file


//  CSV based implementation of IContactRepository
public class ContactRepository implements IContactRepository {

    //All info for DB(CSV) come in data just in memory
    private final List<Contact> data = new ArrayList<>();
    private final File file;

    //constructor
    public ContactRepository(String csvPath) {
        this.file = new File(csvPath);
    }


    @Override
    public void load_data_from_csv() {
        // Make sure parent directory exists (harmless if already exists)
        File parent = file.getParentFile(); // finds the Parent directory of the CSV file
        if (parent != null) parent.mkdirs();

        // If the file does not exist, just start with an empty list
        if (!file.exists()) {
            Logger.info("CSV not found. Starting with empty list.");
            return;
        }
        try {
            data.clear(); // Clear any old data in memory

            // Read all lines from the file into a List
            List<String> lines = Files.readAllLines(file.toPath()); // take path to Read

            for (String line : lines) { // Process each line
                if (!line.isBlank()) {
                    // Convert CSV line into a Contact object
                    data.add(Contact.from_CSV_to_string(line));
                }
            }

            // Log how many contacts were loaded
            Logger.info("Loaded " + data.size() + " contacts.");

        } catch (Exception ex) {
            // If any error happens (like: file read error, parse error), log exception
            Logger.exception(ex);
        }
    }


    @Override
    public void save_data_to_csv() {
        try {
            // Ensure parent directory exists (if path includes folders)
            File parent = file.getParentFile();
            if (parent != null) parent.mkdirs();

            // Convert all contacts into CSV lines
            List<String> lines = new ArrayList<>();
            for (Contact c : data) {
                lines.add(c.convert_to_CSV());
            }

            Files.write(file.toPath(), lines); // Write all lines

            // Log how many contacts were loaded
            Logger.info("Saved " + data.size() + " contacts.");
        } catch (Exception ex) {
            // If any error happens (like: file read error, parse error), log exception
            Logger.exception(ex);
        }
    }



    @Override
    public List<Contact> load_list_contact() {
        return Collections.unmodifiableList(data); //Creates a read-only version of the list
    }


    @Override
    public List<Contact> search_by_name(String term) {
        //  If the search term is null, replace with empty string
        String t = (term == null) ? "" : term.toLowerCase();

        List<Contact> result = new ArrayList<>(); // Make a new list for results

        // Loop through all contacts
        for (Contact c : data) {
            // Be null safe on name before toLowerCase()
            String name = (c.getName() == null) ? "" : c.getName().toLowerCase();

            // If the contact's name (lowercased) contains the search term
            if (name.contains(t)) {
                result.add(c);// Add this contact to result list
            }
        }
        return result;// Return the list of found contacts
    }


    @Override
    public void add_new_contact(Contact c) {
        // Add the given contact to the internal list
        data.add(c);

        // Log that a new contact was added
        Logger.info("Added: " + c);
    }


    @Override
    public boolean remove_by_index(int index) {
        if (index < 0 || index >= data.size()) { // Check if the given index is valid
            // If invalid, log a warning and return false
            Logger.warn("Remove failed. Invalid index: " + index);
            return false;
        }
        // Log which contact is being removed
        Logger.info("Removed: " + data.get(index));

        // Remove the contact at the given index
        data.remove(index);

        return true;
    }

}

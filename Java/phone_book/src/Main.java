import controllers.ContactController;
import models.Contact;
import repositories.ContactRepository;
import util.Logger;
import java.util.List;
import java.util.Scanner;

 //Console-based menu for managing contacts

public class Main {

    public static void main(String[] args) {
        Logger.info("Application started");

        // Create repository to manages CSV file
        ContactRepository myRepository = new ContactRepository("kontakte.csv");

        // Create controller to uses the repository
        ContactController myController = new ContactController(myRepository);

        // Load existing data
        myController.load_data_from_csv_controller();

        Scanner myScanner = new Scanner(System.in);

        while (true) {
            showMenu(); // Print menu
            String choice = myScanner.nextLine().trim();

            switch (choice) {
                case "1" -> add_contact_menu(myController, myScanner);
                case "2" -> list_contact_menu(myController);
                case "3" -> search_name_menu(myController, myScanner);
                case "4" -> delete_by_index_menu(myController, myScanner);
                case "0" -> {
                    myController.save_data_to_csv_controller();
                    Logger.info("Application exiting");
                    System.out.println("Goodbye!");
                    return;
                }
                default -> System.out.println("Invalid choice.");
            }
        }
    }

    // ------------------- Menu  -------------------

    private static void showMenu() {
        System.out.println("\n######## Contact Manage ###### ");
        System.out.println("1) Add contact");
        System.out.println("2) List contacts");
        System.out.println("3) Search contacts");
        System.out.println("4) Delete contact");
        System.out.println("0) Exit");
        System.out.print("Choose: ");
    }

    private static void add_contact_menu(ContactController controller, Scanner sc) {
        System.out.print("Please Enter the Name: ");
        String name = sc.nextLine();
        System.out.print("Please Enter the Phone: ");
        String phone = sc.nextLine();
        System.out.print("Please Enter the Email _ optional _: ");
        String email = sc.nextLine();

        boolean ok = controller.add_new_contact_controller(name, phone, email);
        if (ok) {
            System.out.println(" Contact saved.");
        } else {
            System.out.println("Invalid input. Not saved.");
        }
    }

    private static void list_contact_menu(ContactController controller) {
        List<Contact> list = controller.list_all_controller();
        if (list.isEmpty()) {
            System.out.println("(no contacts)");
        } else {
            print_table(list);
        }
    }

    private static void search_name_menu(ContactController controller, Scanner myScanner) {
        System.out.print("Please Enter the Name to Search: ");
        String user_input = myScanner.nextLine();
        List<Contact> results = controller.search_by_name_controller(user_input);
        if (results.isEmpty()) {
            System.out.println("(no results)");
        } else {
            for (int i = 0; i < results.size(); i++) {
                System.out.println(i + ": " + results.get(i));
            }
        }
    }

    private static void delete_by_index_menu(ContactController controller, Scanner maScanner) {
        System.out.print("Please Enter the Index to delete: ");
        try {
            int index_input = Integer.parseInt(maScanner.nextLine());
            if (controller.delete_contact_controller(index_input)) {
                System.out.println("Deleted.");
            } else {
                System.out.println("invalid index.");
            }
            //with convert a string to int
        } catch (NumberFormatException e) {
            System.out.println("Not a valid number.");
        }
    }

    //  fixed-width table printer
    private static void print_table(java.util.List<models.Contact> list) {
        int W_index=3, W_name=22, W_phon=16, W_email=28;

        // header
        String header = String.format("%-" + W_index + "s  %-" + W_name + "s  %-" + W_phon + "s  %-" + W_email + "s",
                "index", "Name", "Telefon", "Email");
        System.out.println(header);
        System.out.println("-".repeat(header.length()));

        // rows
        for (int i = 0; i < list.size(); i++) {
            models.Contact c = list.get(i);
            String line = String.format("%-" + W_index + "d  %-" + W_name + "s  %-" + W_phon + "s  %-" + W_email + "s",
                    i,
                    value_or_dash(c.getName()),   // show - if empty
                    value_or_dash(c.getPhone()),
                    value_or_dash(c.getEmail()));
            System.out.println(line);
        }
    }

    // Null == - if empty
    private static String value_or_dash(String myString) {
        return (myString == null || myString.isBlank()) ? "-" : myString;
    }

}

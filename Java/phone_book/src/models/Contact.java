package models;

// contact model

public class Contact {
    // All Fields
    private String name;
    private String phone;
    private String email;

    // Constructor
    public Contact(String name, String phone, String email) {
        this.name  = name;
        this.phone = phone;
        this.email = email == null ? "" : email;  // if is null than "" else email
    }

    //Getter / Setter  to Allow reading and updating fields
    public String getName()  { return name;  }
    public String getPhone() { return phone; }
    public String getEmail() { return email; }


    //Ensures that no field ever stays null. At worst, it is an empty string
    public void setName(String name) {this.name = (name != null) ? name : "";}
    public void setPhone(String phone) {this.phone = (phone != null) ? phone : "";}
    public void setEmail(String email) {this.email = (email != null) ? email : "";}



    //Converts the contact into one CSV line: Name;Phone;Email
    public String convert_to_CSV() { return name + ";" + phone + ";" + email; }

    //Take one line from CSV, splits it by ;, and builds a Contact
    public static Contact from_CSV_to_string(String line) {
        String[] part_contact = line.split(";", -1);

        String name_contact = part_contact.length > 0 ? part_contact[0] : "";
        String phone_contact= part_contact.length > 1 ? part_contact[1] : "";
        String email_contact= part_contact.length > 2 ? part_contact[2] : "";

        return new Contact(name_contact, phone_contact, email_contact);
    }


    // Show to user
    @Override
    public String toString() {
        return name + " = " + phone + (email.isBlank() ? "" : " = " + email);
    }
}

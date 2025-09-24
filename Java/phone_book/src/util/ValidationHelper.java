package util;

public final class ValidationHelper {

    private ValidationHelper() {} //  prevent(stop) to make object instantiation

    //  Checks that input is not null/empty/whitespace
    public static boolean notBlank(String myString) {
        return myString != null && !myString.trim().isEmpty();
    }

    // phone check (digits + space/+/- allowed)
    public static boolean isPhone(String myString) {
        return notBlank(myString) && myString.matches("[0-9 +\\-()]{3,}");
    }

    // optional email if present, do a light check
    public static boolean isEmailOrEmpty(String myString) {
        return myString == null || myString.isBlank() || myString.matches("^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$");
    }
}

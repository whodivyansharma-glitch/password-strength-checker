import java.util.Scanner;

public class PasswordStrengthChecker {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter your password: ");
        String password = sc.nextLine();

        checkStrength(password);
    }

    public static void checkStrength(String password) {
        boolean hasUpper = false;
        boolean hasLower = false;
        boolean hasDigit = false;
        boolean hasSpecial = false;

        if (password.length() < 8) {
            System.out.println("Weak Password: Minimum 8 characters required");
            return;
        }

        for (int i = 0; i < password.length(); i++) {
            char ch = password.charAt(i);

            if (Character.isUpperCase(ch))
                hasUpper = true;
            else if (Character.isLowerCase(ch))
                hasLower = true;
            else if (Character.isDigit(ch))
                hasDigit = true;
            else
                hasSpecial = true;
        }

        if (hasUpper && hasLower && hasDigit && hasSpecial)
            System.out.println("Strong Password 💪");
        else if ((hasUpper || hasLower) && hasDigit)
            System.out.println("Medium Password 🙂");
        else
            System.out.println("Weak Password ❌");
    }
}
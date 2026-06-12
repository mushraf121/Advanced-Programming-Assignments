import java.util.Scanner; import java.util.regex.Pattern;

class InvalidEmailException extends Exception { public
InvalidEmailException(String message) {
super(message);
}
}

class UnderageException extends RuntimeException { public
UnderageException(String message) { super(message);
}
}

class RegistrationService {

private static final String EMAIL_REGEX =
"^[A-Za-z0-9+_.-]+[A-Za-z0-9.-]+\\.[A-Za-z]{2,}$";

public boolean registerUser(String email, int age) throws
InvalidEmailException {

assert age >= 0 : "Age cannot be negative";

if (email == null || email.trim().isEmpty()) { throw new

InvalidEmailException("Email cannot be null or empty.");
}

if (!Pattern.matches(EMAIL_REGEX, email)) { throw new
InvalidEmailException("Invalid email format: " + email);
}

if (age < 18) {
throw new UnderageException(
"User must be at least 18 years old."
);
}

return true;
}
}

public class RegistrationDemo { public
static void main(String[] args) {
Scanner sc = new Scanner(System.in);
RegistrationService service = new RegistrationService();

System.out.print("Enter Email: ");
String email = sc.nextLine();

System.out.print("Enter Age: "); int
age = sc.nextInt();
try
{

boolean
result = service.r
egisterU
ser(ema
il, age);
if (result)
{
System.out.println("Registration Successful");
}

} catch (InvalidEmailException e) {
System.out.println("Registration Unsuccessful");
System.out.println("Reason: " + e.getMessage());

} catch (UnderageException e) {
System.out.println("Registration Unsuccessful");
System.out.println("Reason: " + e.getMessage());
}

sc.close();
}
}
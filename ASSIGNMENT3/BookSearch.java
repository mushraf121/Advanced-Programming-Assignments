import java.util.ArrayList;
import java.util.Scanner;
public class BookSearch {
public static void main(String[] args) {
// Step 1: Create ArrayList
ArrayList<String> books = new ArrayList<>();
// Step 2: Add books
books.add("Java Programming Basics");
books.add("Data Structures in Java");
books.add("Introduction to Algorithms");
books.add(" Basic Python for Beginners");
books.add("Advanced to Basic Java Concepts");
books.add("Learning Python");
books.add("Effective Java");
books.add(" Basic Java Concurrency in Practice");
books.add("Head First Java");
// Step 3: Take input from user
Scanner sc = new Scanner(System.in);
System.out.print("Enter word to search: ");

String searchWord = sc.nextLine();
System.out.println("\nBooks containing '" + searchWord + "':");
// Step 4: Search
boolean found = false;
for (String title : books) {
if (title.toLowerCase().contains(searchWord.toLowerCase())) {
System.out.println(title);
found = true;
}
}
if (!found) {
System.out.println("No matching books found.");
}
sc.close();
}
}
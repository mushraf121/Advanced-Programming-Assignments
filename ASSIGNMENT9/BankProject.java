import java.util.ArrayList;
import java.util.List;

class Account {
private String accountNumber;
private String ownerName;
private double balance;

// Constructor 1
public Account() {
this("0000000000000000", "Unknown", 0.0);
}

// Constructor 2
public Account(String accountNumber, String ownerName, double balance) {
setAccountNumber(accountNumber);
setOwnerName(ownerName);
setBalance(balance);
}

// Getters
public String getAccountNumber() {

return accountNumber;
}

public String getOwnerName() {
return ownerName;
}

public double getBalance() {
return balance;
}

// Setters
public void setAccountNumber(String accountNumber) {
if (accountNumber == null || accountNumber.isEmpty())
throw new IllegalArgumentException("Invalid Account Number");
this.accountNumber = accountNumber;
}

public void setOwnerName(String ownerName) {
if (ownerName == null || ownerName.isEmpty())
throw new IllegalArgumentException("Invalid Owner Name");
this.ownerName = ownerName;
}

public void setBalance(double balance) {
if (balance < 0)

throw new IllegalArgumentException("Balance cannot be negative");
this.balance = balance;
}

// Deposit
public void deposit(double amount) {
if (amount <= 0)
throw new IllegalArgumentException("Invalid Deposit Amount");

balance += amount;
}

// Withdraw
public void withdraw(double amount) {
if (amount <= 0)
throw new IllegalArgumentException("Invalid Withdraw Amount");

if (amount > balance)
throw new IllegalArgumentException("Insufficient Balance");

balance -= amount;
}

// Display
public void display() {
System.out.println("Account Number : " + accountNumber);

System.out.println("Owner Name : " + ownerName);
System.out.println("Balance : " + balance);
}
}

// Savings Account
class SavingsAccount extends Account {
private double interestRate;

public SavingsAccount(String accNo, String name, double bal, double rate) {
super(accNo, name, bal);
setInterestRate(rate);
}

public void setInterestRate(double interestRate) {
if (interestRate < 0)
throw new IllegalArgumentException("Invalid Interest Rate");

this.interestRate = interestRate;
}

public double calculateInterest() {
return getBalance() * interestRate / 100;
}

@Override

public void display() {
super.display();
System.out.println("Account Type : Savings Account");
System.out.println("Interest Rate : " + interestRate + "%");
System.out.println("Interest Amount: " + calculateInterest());
System.out.println("-----------------------------------");
}
}

// Current Account
class CurrentAccount extends Account {
private double overdraftLimit;

public CurrentAccount(String accNo, String name, double bal, double limit) {
super(accNo, name, bal);
setOverdraftLimit(limit);
}

public void setOverdraftLimit(double overdraftLimit) {
if (overdraftLimit < 0)
throw new IllegalArgumentException("Invalid Overdraft Limit");

this.overdraftLimit = overdraftLimit;
}

@Override

public void withdraw(double amount) {
if (amount <= 0)
throw new IllegalArgumentException("Invalid Withdraw Amount");

if (amount > getBalance() + overdraftLimit)
throw new IllegalArgumentException("Overdraft Limit Exceeded");

// Negative allow nahi
if (amount > getBalance())
throw new IllegalArgumentException("Cannot make balance negative");

setBalance(getBalance() - amount);
}

@Override
public void display() {
super.display();
System.out.println("Account Type : Current Account");
System.out.println("Overdraft Limit: " + overdraftLimit);
System.out.println("-----------------------------------");
}
}

// Main Class
public class BankProject {
public static void main(String[] args) {

List<Account> accounts = new ArrayList<>();

// 3 LOG
accounts.add(new SavingsAccount(
"6083141029082616",
"ROHIT SHARMA",
10000,
5.0));

accounts.add(new CurrentAccount(
"6083141029082617",
"AMAN KUMAR",
5000,
2000));

accounts.add(new SavingsAccount(
"6083141029082618",
"CHOUDHARY RAHUL",
8000,
4.0));

// Transactions
accounts.get(0).deposit(2000); // Rohit = 12000
accounts.get(1).withdraw(4000); // Aman = 1000
accounts.get(2).deposit(1000); // Rahul = 9000

// Polymorphism
for (Account acc : accounts) {
acc.display();
}
}
}
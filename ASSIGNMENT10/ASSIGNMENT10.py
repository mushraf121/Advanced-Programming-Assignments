class Address:
def __init__(self, street, city, zipCode):
self.street = street
self.city = city
self.zipCode = zipCode

def __str__(self):
return f"{self.street}, {self.city} - {self.zipCode}"

class Student:
def __init__(self, name, age, address, courses=None):
self.name = name

# Composition: Student HAS-A Address
if not isinstance(address, Address):
raise TypeError("address must be an Address object")
self.address = address

# Mutable list
self.courses = courses if courses is not None else []

# Protected attribute
self._age = None
self.age = age # property validation

# Getter
@property
def age(self):
return self._age

# Setter with validation
@age.setter
def age(self, value):
if not isinstance(value, int):
raise TypeError("Age must be an integer")
if value <= 0 or value > 120:
raise ValueError("Age must be between 1 and 120")
self._age = value

def add_course(self, course):
if not isinstance(course, str) or course.strip() == "":
raise ValueError("Course must be a valid string")
self.courses.append(course)

def display(self):
print("----- Student Details -----")
print("Name :", self.name)

print("Age :", self.age)
print("Address :", self.address)

if self.courses:
print("Courses :", ", ".join(self.courses))
else:
print("Courses : No courses")

class ScholarshipStudent(Student):
def __init__(self, name, age, address, scholarshipAmount, courses=None):
super().__init__(name, age, address, courses)
self.scholarshipAmount = scholarshipAmount

# Overriding display()
def display(self):
super().display()
print("Scholarship Amount : Rs", self.scholarshipAmount)
print("---------------------------")

# ---------------- MAIN PROGRAM ----------------

# Student object
addr1 = Address("TEZPUR", "ASSAM", "784028")
student1 = Student("VAIBHAV ", 22, addr1)

student1.add_course("Python")

student1.add_course(" JAVA PROGRAMMING")

student1.display()

print()

# Scholarship Student object
addr2 = Address("OLD BAZAAR", "JAMMU", "182315")
scholar = ScholarshipStudent("CHOUDHARY", 24, addr2, 50000)

scholar.add_course("ADVANCED PROGRAMMING")
scholar.add_course("OPERATING SYSTEM")

scholar.display()

print()
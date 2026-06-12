from abc import ABC, abstractmethod

# Abstract Base Class
class LibraryItem(ABC):
item_count = 0

def __init__(self, title, year):
self.title = title
self.year = year
LibraryItem.item_count += 1

@abstractmethod
def display_info(self):
pass

@classmethod
def total_items(cls):
return cls.item_count

# Book Class
class Book(LibraryItem):
def __init__(self, title, year, author="Unknown Author"):

super().__init__(title, year)
self.author = author

def display_info(self):
print(f"Book | Title: {self.title}, Year: {self.year}, Author: {self.author}")

# DVD Class
class DVD(LibraryItem):
def __init__(self, title, year, duration=0, genre="Unknown"):
super().__init__(title, year)
self.duration = duration
self.genre = genre

def display_info(self):
print(f"DVD | Title: {self.title}, Year: {self.year}, Duration: {self.duration} mins, Genre:
{self.genre}")

# Main Program
if __name__ == "__main__":
items = [
Book ("RICH DAD POOR DAD", 1997, "Robert Kiyosaki"),
DVD("AVATAR", 2009, 162, "FANTASYy"),
Book("THINK AND GROW RICH", 1937, "Napoleon Hill"),
DVD("THE DARK KNIGHT", 2008, 152, "Action")
]

for item in items:
item.display_info()

print("\nTotal Library Items:", LibraryItem.total_items())
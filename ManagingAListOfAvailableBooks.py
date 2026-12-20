# a. Creating a list of book titles
books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Initial book list", books)

# b. Add two more books using append()
books.append("Oliver Twist")
books.append("Kweku Ananse and the Wisdom Pot")
print("After adding two books", books)

# c. Remove one damaged book using remove()
books.remove("Moby Dick")
print("After removing the damaged book ('Moby Dick')", books)

# Sort the list alphabetically using sort()
books.sort()
print("Final sorted book list:", books)
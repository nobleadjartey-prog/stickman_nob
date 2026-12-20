# a. Create a tuple for borrower details
borrower = ("John Doe", "B1023", "2025-10-15")
print("Borrower tuple:", borrower)

# Try to modify one element
# borrower[0] = "Jane Doe" #This line will cause an error if uncommented

# c. Print length and display each element using a loop
print("Number of data fields:", len(borrower))
print("Borrower details:")
for item in borrower:
    print(item)
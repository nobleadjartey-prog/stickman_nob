# a. Create a tuple representing borrower's name, library ID, and membership date
borrower = ("John Doe", "B1023", "2025-10-15")
print("Borrower Tuple:", borrower)

# b. Attempt to modify one element in the tuple and observe the result
try:
    borrower[0] = "Jane Doe"
except TypeError as e:
    print("Modification Error Observed:", e)
    
# c. print the length of the tuple and display each element using a loop
print("Number of fields in tuple:", len(borrower))
print("Borrower details:")
for index, field in enumerate(borrower, start=1):
    print(f"   Field {index}: {field}")
    
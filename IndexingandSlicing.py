borrowed_books = [23, 19, 31, 27, 22, 30, 25]

# a. Extract week 2 to week 5 using slicing 
# Week 2 is index 1, week 5 is index 4, slice end is exclusive so use 1:5
week_2_to_5 = borrowed_books[1:5]

# b. Replace week 1 value with 20 using indexing
borrowed_books[0] = 20

# c. Display updated list and sliced portion
print("Updated list:", borrowed_books)
print("Records from week 2 to week 5:", week_2_to_5)
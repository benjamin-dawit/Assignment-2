# Ask user for four marks, convert them into integers and store in variables
mark1 = int(input("Enter the first mark:"))
mark2 = int(input("Enter the second mark:"))
mark3 = int(input("Enter the third mark:"))
mark4 = int(input("Enter the fourth mark:"))

# Sort the marks in ascending order and exclude the lowest mark
marks = [mark1, mark2, mark3, mark4]
marks.sort()

# Calculate the average of the three highest marks
average = sum(marks[1:]) / 3

# Print the average of the three highest marks and add a "%" sign at the end
print(f"The average of the three highest marks is: {average}%")

"""take the student name and 5 marks as input and print the total and average marks"""
student_name = input("Enter the student name: ")
mark1 = float(input("Enter the first mark: "))
mark2 = float(input("Enter the second mark: "))
mark3 = float(input("Enter the third mark: "))
mark4 = float(input("Enter the fourth mark: "))
mark5 = float(input("Enter the fifth mark: "))

total = mark1 + mark2 + mark3 + mark4 + mark5
average = total / 5

print("Student Name:", student_name)
print("Total Marks:", total)
print("Average Marks:", average)
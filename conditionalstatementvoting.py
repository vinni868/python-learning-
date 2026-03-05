# Voting Conditional Statement
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
elif age <18 and age >=0:
    print("You are not eligible to vote. because you are underage.")
else:
    print("You are not eligible to vote.")
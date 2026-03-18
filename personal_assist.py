# Create a simple program that acts as a basic personal assistant
# by asking for user input and performing simple operations.

# Ask user for name only str validation
name=input("Enter your name: ")
if not name.isalpha():
    print("Invalid name! Please enter only alphabets.")
    
# Ask for birth year
try:
    birth_year=int(input("What's your date of birth: "))
except ValueError:
    print("Integers only")

# it automatically get current year
import datetime
current_year=datetime.datetime.now().year

#  Calculate age automatically
age = current_year - birth_year

# : Calculate year when user will turn 100
year_100 = birth_year + 100

# Ask for lucky number 
try:
    lucky_number = float(input("Enter your lucky number: "))
except ValueError:
    print("float only")
    
# Step 7: Print summary
print("\n--- Summary ---")
print("Name:", name)
print("You were born in:", birth_year)
print("Your current age is:", age)
print("You will turn 100 years old in the year:", year_100)
print("Your Lucky Number is:", lucky_number)
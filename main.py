# 1. Take a number from the user
num = int(input("Enter a number: "))

# List of all numbers under the input value
all_numbers = [i for i in range(num)]

# List of odd numbers under the input value
odd_numbers = [i for i in range(num) if i % 2 != 0]

print("All numbers under", num, ":", all_numbers)
print("Odd numbers under", num, ":", odd_numbers)


# 2. Create a list of fruits
fruits = ["apple", "banana", "mango", "orange", "grapes"]

# Convert first letter of each fruit to capital
capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Original fruits list:", fruits)
print("Updated fruits list:", capitalized_fruits)
# This program calculates the percentage of a given number based on user input.
number_input = float(input("Enter a number: "))
percentage_input = float(input("Enter the percentage value: "))
# Calculate the percentage and display the result
result = percentage_input / 100 * number_input
# Display the result to the user
print(f"The {percentage_input}% of {number_input} is: {result}")

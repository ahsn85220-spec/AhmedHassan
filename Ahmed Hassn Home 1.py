# Create a list of 10 integers entered by the user
numbers = []

for i in range(10):
    num = int(input(f"Enter integer {i+1}: "))
    numbers.append(num)

# Calculate required values
maximum_value = max(numbers)
minimum_value = min(numbers)
total_sum = sum(numbers)
average = total_sum / len(numbers)

# Print results
print("Maximum value:", maximum_value)
print("Minimum value:", minimum_value)
print("Sum of all elements:", total_sum)
print("Average:", average)

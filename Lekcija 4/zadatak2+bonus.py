numbers = [12, 45, 6, 72, 21, 8, 94, 57]

even_sum = 0
even_count = 0

odd_sum = 0
odd_count = 0

for number in numbers:
    if number % 2 == 0:
        even_sum += number
        even_count += 1
    else:
        odd_sum += number
        odd_count += 1

even_average = even_sum / even_count
odd_average = odd_sum / odd_count

print("Sum of even numbers:", even_sum)
print("Count of even numbers:", even_count)
print("Average of even numbers:", even_average)

print("Sum of odd numbers:", odd_sum)
print("Count of odd numbers:", odd_count)
print("Average of odd numbers:", odd_average)
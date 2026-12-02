#Input list: [12, 5, 27, 8, 14]
#Smallest: 5
#Largest: 27
#Total: 66
#Average: 13.2
numbers = [12, 5, 27, 8, 14]
highest_number = numbers[0]
lowest_number = numbers[0]
total = 0
for number in numbers:
    if number > highest_number:
        highest_number = number
    if number < lowest_number:
        lowest_number = number
    total = total + number
    average = total / len(numbers)
print(average)
print(total)
print(highest_number)
print(lowest_number)
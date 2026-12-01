def grades(num):
    if num < 55:
        print("Failed")
    elif 55 <= num < 90:
        num = num + 10
        print(f"Your grade is normal and you have bonus 10. The final grade is: {num}")
    else:
        num = num + 15
        print(f"Your grade is Excellent and you have bonus 15. The final grade is: {num}")
    return num


numbers=[55,95,65]
number_1= grades(numbers[0])
number_2=grades(numbers[1])
number_3=grades(numbers[2])

def calc_avg(num_list_1):
    return sum(num_list_1) / len(num_list_1)


new_numbers = []
new_numbers.append(number_1)
new_numbers.append(number_2)
new_numbers.append(number_3)

avg = calc_avg(new_numbers)
print("Updated grades:", new_numbers)
print("Average:", avg)

#for num in numbers():
 # x=grades(num)
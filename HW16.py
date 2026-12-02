#Name: Coach Mack
#Class: 5th Hour
#Assignment: HW16


#1. import the "random" library
import random
#2. print "Hello World!"
print("Hello World!")
#3. Create three variables named a, b, and c, and allow the user to input an integer for each.
a = int(input("Give Number for A:" ))
b = int(input("Give Number for B:" ))
c = int(input("Give Number for C:" ))
#4. Add a and b together, then divide the sum by c. Print the result.
abc_math = (a + b) / c
print(abc_math)
#5. Round the result from #4 up or down, and then determine if it is even or odd.
rounded_abc_math = round(abc_math)
if rounded_abc_math % 2 == 0:
    print(f"{rounded_abc_math} is even")
else:
    print(f"{rounded_abc_math} is odd")
#6. Create a list of five different random integers between 1 and 10.
rand_num_list_16 = [random.randint(1,10),random.randint(1,10),random.randint(1,10),
                    random.randint(1,10),random.randint(1,10),]
print(rand_num_list_16)
#7. Print the 4th number in the list.
print(rand_num_list_16[3])
#8. Append another integer to the end of the list, also random from 1 to 10.
rand_num_list_16.append(random.randint(1,10))
#9. Sort the list from lowest to highest and then print the 4th number in the list again.
rand_num_list_16.sort()
print(rand_num_list_16)
print(rand_num_list_16[3])
#10. Create a while loop that starts at 1, prints i and then adds i to itself until it is greater than 100.
i = 1
while i <= 100:
    print(i)
    i += i

#11. Create a list containing the names of five other students in the classroom.
class_list = ["Cruzzzzz", "Jake", "Echo", "Adrian", "Gavin"]
#12. Create a for loop that individually prints out the names of each student in the list.
for j in class_list:
    print(j)
#13. Create a for loop that counts from 1 to 100, but ends early if the number is a multiple of 10.
for k in range(1,101):
    print(k)
    if k % 10 == 0:
        break
#14. Free space. Do something creative. :)
print("Something creative.")

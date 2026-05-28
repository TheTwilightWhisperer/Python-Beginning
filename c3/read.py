import random

i = int(0)
sum = int(0)

f = open("numbers.txt", "r")

for i in range (int(20)):
    sum = int(f.readline()) + sum

print(sum)
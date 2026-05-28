setT = {}
i = int(0)
j = int(0)
setT2 = {}
set1 = {20, 40, 60, 80, 100}
set2 = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}

# Question 1

setT = set1.union(set2)

print(setT)

# Question 2
set2 = {10, 30, 50, 70, 80, 90, 100}

setT2 = set1.intersection(set2)

set1 = set2.difference(setT2)
        
print(set1)
list1 = input("Enter the first list separated by space: ").split()
list2 = input("Enter the second list separated by space: ").split()
list3 = input("Enter the third list separated by space: ").split()

listT = list1 + list2 + list3

listT.sort()
print(list(dict.fromkeys(listT)))
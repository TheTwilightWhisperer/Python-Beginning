yn = "Y"

f = open("stats.txt", "a")
f.write("First Name, Last Name, GPA\n")


while yn == "Y":
    inputData = input("Please enter First, Last names, and GPA: ")
    f.write(inputData + ",\n")
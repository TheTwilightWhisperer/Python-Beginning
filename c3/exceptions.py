yn = "Y"
try:
    f = open("stats.txt", "a")
    f.write("First Name, Last Name, GPA\n")


    while yn == "Y":
        inputData = input("Please enter First, Last names, and GPA: ")
        f.write(inputData + ",\n")
except FileError:
    print("File could not be found/created. Exiting now...")
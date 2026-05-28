print("Welcome to your personal program!\n")

stgpa = {}

name = input("Please enter the student's last name: ").upper()
GPA = input("Please enter the student's GPA: ")
stgpa[name] = GPA

anotherSt = str(input("Would you like to enter another student? (Y/N): ")).upper()

while anotherSt == "Y":
    name = input("Please enter the student's last name: ")
    GPA = input("Please enter the student's GPA: ")
    stgpa[name] = GPA
    anotherSt = str(input("Would you like to enter another student? (Y/N): ")).upper()

search = input("What student would you like to search for? ").upper()

if search in stgpa:
    print([search], " : GPA -", {stgpa[search]})
else:
    print("No such student found. Exiting now...")
    exit()
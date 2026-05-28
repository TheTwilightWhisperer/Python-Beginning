courseCodes = []
courseNames = []
dictionary = {} #use dictionary to match the lists
stddic = {}
loop = "Y"
# Need to create a list for:
# Course Code
# Course Name

def appLoop(loop, courseCodes, courseNames, dictionary):
    while loop == "Y":
        userInput = int(input("What would you like to do?:\n\n0. To leave, Enter 0.\n1. To add a new course, Enter 1.\n2. To remove an existing course, Enter 2.\n3. To add a student, Enter 3.\n4. To remove a student, Enter 4.\n\nEntered: "))

        if userInput == 0:
            #Adding a course to the list
            print("Have a good day!\n\n")
            loop = "N"
        elif userInput == 1:
            courseCode = str(input("Please enter your course code: "))
            courseName = str(input("Please enter the course name: "))
            if(str(input("Your course code is: " + courseCode + " and course name is: " + courseName + ", is this correct? (T/F) ")).upper() == "T"):
                courseCodes.append(courseCode)
                courseNames.append(courseName)
                dictionary[courseCode] = courseName #Adding the course to the dictionary
                print(dictionary)
        elif userInput == 2:
            print(dictionary)
            #Removing a course off the list
            course = str(input("Enter the course code to remove it from the list, or enter 0 to go back: "))
            if (course in courseCodes):
                courseCodes.remove(course)
                courseNames.remove(dictionary[course])
                dictionary.pop(course)
            elif(course == "0"):
                pass
        elif userInput == 3:
            #Adding a student.
            studentName = str(input("Enter the student name: "))
            studentId = str(input("Enter the student ID: "))
            stddic[studentId] = studentName
            toAdd = str(input("Where would you like to add the student to? (Enter course code)"))
            if toAdd in courseCodes:
                dictionary[toAdd] = stddic
                print(dictionary)

        courseCodes.sort()
        courseNames.sort()


def main(loop, courseCodes, courseNames, dictionary):
    appLoop(loop, courseCodes, courseNames, dictionary)


if __name__ == "__main__":
    main(loop, courseCodes, courseNames, dictionary)
courseCodes = []
courseNames = []
dictionary = {}
loop = "Y"
# Need to create a list for:
# Course Code
# Course Name

def appLoop(loop, courseCodes, courseNames, dictionary):
    while loop == "Y":
        userInput = int(input("What would you like to do?:\n\n0. To leave, Enter 0.\n1. To add a new course, Enter 1.\n2. To remove an existing course, Enter 2.\n3. To add a student, Enter 3.\n4. To remove a student, Enter 4.\n5. To save the data, and quit, Enter 5.\n6. To view the entire list of students and faculties, Enter 6.\n7. To find a student by last name, Enter 7.\n\nEntered: "))

        if userInput == 0:
            print("Have a good day!\n\n")
            loop = "N"
        elif userInput == 1:
            courseCode = str(input("Please enter your course code: "))
            courseName = str(input("Please enter the course name: "))
            if(str(input("Your course code is: " + courseCode + " and course name is: " + courseName + ", is this correct? (T/F)")).upper() == "T"):
                courseCodes.append(courseCode)
                courseNames.append(courseName)
        elif userInput == 2:
            course = str(input("Enter the course code, or the course name to remove it from the list, or enter 0 to go back: "))
            if (course in courseCodes) or (course in courseNames):
                dictionary[courseCodes.remove(course)] = courseNames.remove(course)
                print(1)
            elif(course == "0"):
                pass
        elif userInput == 3:
            pass
        elif userInput == 4:
            pass
        elif userInput == 5:
            pass
        elif userInput == 6:
            pass
        elif userInput == 7:
            pass

        courseCodes.sort()
        courseNames.sort()


def main(loop, courseCodes, courseNames, dictionary):
    appLoop(loop, courseCodes, courseNames, dictionary)


if __name__ == "__main__":
    main(loop, courseCodes, courseNames, dictionary)
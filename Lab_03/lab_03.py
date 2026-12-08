from sys import argv
from Student import Student
from Utils import FileUtils


def inputStudent():
    name = input("Please enter student name: ")
    phone = input("Please enter student phone: ")
    email = input("Please enter student email: ")
    group = input("Please enter student group: ")
    return Student(name, phone, email, group)


def main():
    if len(argv) < 2:
        print("Please enter file name: python lab_03.py lab3.csv")
        return

    fileUtils = FileUtils(argv[1])
    studentList = fileUtils.load()

    while True:
        choice = input("Please specify the action [ C create, U update, D delete, P print, X exit ] ")
        match choice:
            case "C" | "c":
                print("New element will be created:")
                studentList.addStudent(inputStudent())
                print("New element has been added")
            case "U" | "u":
                print("Existing element will be updated")
                name = input("Please enter name to be updated: ")
                newStudent = inputStudent()
                if studentList.updateStudent(name, newStudent):
                    print("Element has been updated")
                else:
                    print("Element was not found")
            case "D" | "d":
                print("Element will be deleted")
                name = input("Please enter name to be deleted: ")
                if studentList.deleteStudent(name):
                    print("Element has been deleted")
                else:
                    print("Element was not found")
            case "P" | "p":
                print("List will be printed")
                studentList.printAll()
            case "X" | "x":
                fileUtils.save(studentList)
                print("Data saved to " + argv[1])
                print("Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()
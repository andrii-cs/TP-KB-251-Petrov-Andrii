import csv
from sys import argv


def loadFromCsv(fileName):
    listForLoad = []
    with open(fileName, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            newItem = {"name": row["name"], "phone": row["phone"], "email": row["email"], "group": row["group"]}
            addNewElement(listForLoad, newItem)
    return listForLoad


def saveToCsv(fileName, listForSave):
    with open(fileName, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "phone", "email", "group"])
        writer.writeheader()
        for item in listForSave:
            writer.writerow(item)


def printAllList(listForPrint):
    for elem in listForPrint:
        strForPrint = "Student name is " + elem["name"] + ", Phone is " + elem["phone"] + ", Email is " + elem["email"] + ", Group is " + elem["group"]
        print(strForPrint)


def findPosition(listForFind, name):
    position = 0
    for item in listForFind:
        if item["name"] < name:
            position += 1
        else:
            break
    return position


def addNewElement(listForAdd, newItem):
    insertPosition = findPosition(listForAdd, newItem["name"])
    listForAdd.insert(insertPosition, newItem)
    return True


def deleteElement(listForDel, name):
    position = findPosition(listForDel, name)
    if position < len(listForDel) and listForDel[position]["name"] == name:
        del listForDel[position]
        return True
    return False


def updateElement(listForUpdate, name, newItem):
    if deleteElement(listForUpdate, name):
        addNewElement(listForUpdate, newItem)
        return True
    return False


def inputStudent():
    name = input("Please enter student name: ")
    phone = input("Please enter student phone: ")
    email = input("Please enter student email: ")
    group = input("Please enter student group: ")
    return {"name": name, "phone": phone, "email": email, "group": group}


def main():
    if len(argv) < 2:
        print("Please enter file name: python lab_02.py lab2.csv")
        return

    fileName = argv[1]
    students = loadFromCsv(fileName)

    while True:
        choice = input("Please specify the action [ C create, U update, D delete, P print, X exit ] ")
        match choice:
            case "C" | "c":
                print("New element will be created:")
                addNewElement(students, inputStudent())
                print("New element has been added")
            case "U" | "u":
                print("Existing element will be updated")
                name = input("Please enter name to be updated: ")
                newItem = inputStudent()
                if updateElement(students, name, newItem):
                    print("Element has been updated")
                else:
                    print("Element was not found")
            case "D" | "d":
                print("Element will be deleted")
                name = input("Please enter name to be deleted: ")
                if deleteElement(students, name):
                    print("Element has been deleted")
                else:
                    print("Element was not found")
            case "P" | "p":
                print("List will be printed")
                printAllList(students)
            case "X" | "x":
                saveToCsv(fileName, students)
                print("Data saved to " + fileName)
                print("Exit()")
                break
            case _:
                print("Wrong choice")


if __name__ == "__main__":
    main()
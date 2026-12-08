from Student import Student
from StudentList import StudentList
from Utils import FileUtils


def makeList():
    studentList = StudentList()
    studentList.addStudent(Student("Zak", "0634567890", "zak@gmail.com", "KB-222"))
    studentList.addStudent(Student("Bob", "0631234567", "bob@gmail.com", "KB-221"))
    studentList.addStudent(Student("Emma", "0632345678", "emma@gmail.com", "KB-222"))
    return studentList


def test_student():
    student = Student("Bob", "0631234567", "bob@gmail.com", "KB-221")
    assert student.name == "Bob"
    assert student.group == "KB-221"
    assert student.getInfo() == "Student name is Bob, Phone is 0631234567, Email is bob@gmail.com, Group is KB-221"


def test_addStudent():
    studentList = makeList()
    assert studentList.students[0].name == "Bob"
    assert studentList.students[1].name == "Emma"
    assert studentList.students[2].name == "Zak"

    studentList.addStudent(Student("Anna", "1", "anna@gmail.com", "KB-251"))
    assert studentList.students[0].name == "Anna"
    assert len(studentList.students) == 4


def test_findPosition():
    studentList = makeList()
    assert studentList.findPosition("Bob") == 0
    assert studentList.findPosition("Michael") == 2
    assert studentList.findPosition("Zoe") == 3


def test_deleteStudent():
    studentList = makeList()
    assert studentList.deleteStudent("Emma") == True
    assert len(studentList.students) == 2
    assert studentList.deleteStudent("Michael") == False
    assert len(studentList.students) == 2


def test_updateStudent():
    studentList = makeList()
    newStudent = Student("Alex", "0991112233", "alex@gmail.com", "KB-251")
    assert studentList.updateStudent("Zak", newStudent) == True
    assert studentList.students[0].name == "Alex"
    assert studentList.students[0].phone == "0991112233"
    assert studentList.updateStudent("Michael", newStudent) == False


def test_saveAndLoad():
    fileUtils = FileUtils("test.csv")
    fileUtils.save(makeList())
    loaded = fileUtils.load()
    assert len(loaded.students) == 3
    assert loaded.students[0].name == "Bob"
    assert loaded.students[2].email == "zak@gmail.com"
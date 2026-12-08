class StudentList:
    def __init__(self):
        self.students = []

    def findPosition(self, name):
        position = 0
        for student in self.students:
            if student.name < name:
                position += 1
            else:
                break
        return position

    def addStudent(self, student):
        position = self.findPosition(student.name)
        self.students.insert(position, student)
        return True

    def deleteStudent(self, name):
        position = self.findPosition(name)
        if position < len(self.students) and self.students[position].name == name:
            del self.students[position]
            return True
        return False

    def updateStudent(self, name, newStudent):
        if self.deleteStudent(name):
            self.addStudent(newStudent)
            return True
        return False

    def printAll(self):
        for student in self.students:
            print(student.getInfo())
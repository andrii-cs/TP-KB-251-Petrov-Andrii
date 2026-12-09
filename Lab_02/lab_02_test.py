from lab_02 import (addNewElement, deleteElement, updateElement, findPosition,
                    loadFromCsv, saveToCsv, printAllList, inputStudent)


def makeItem(name, phone, email, group):
    return {"name": name, "phone": phone, "email": email, "group": group}


def makeList():
    students = []
    addNewElement(students, makeItem("Zak", "0634567890", "zak@gmail.com", "KB-222"))
    addNewElement(students, makeItem("Bob", "0631234567", "bob@gmail.com", "KB-221"))
    addNewElement(students, makeItem("Emma", "0632345678", "emma@gmail.com", "KB-222"))
    return students


def test_addNewElement_keeps_sorted_order():
    students = makeList()
    assert [s["name"] for s in students] == ["Bob", "Emma", "Zak"]

    addNewElement(students, makeItem("Anna", "1", "anna@gmail.com", "KB-251"))
    assert students[0]["name"] == "Anna"
    assert len(students) == 4


def test_findPosition():
    students = makeList()
    assert findPosition(students, "Bob") == 0
    assert findPosition(students, "Michael") == 2
    assert findPosition(students, "Zoe") == 3


def test_deleteElement():
    students = makeList()
    assert deleteElement(students, "Emma") is True
    assert [s["name"] for s in students] == ["Bob", "Zak"]
    assert deleteElement(students, "Michael") is False
    assert len(students) == 2


def test_updateElement():
    students = makeList()
    newItem = makeItem("Alex", "0991112233", "alex@gmail.com", "KB-251")
    assert updateElement(students, "Zak", newItem) is True
    assert students[0]["name"] == "Alex"
    assert students[0]["phone"] == "0991112233"
    assert updateElement(students, "Michael", newItem) is False


def test_printAllList(capsys):
    printAllList(makeList())
    lines = capsys.readouterr().out.splitlines()
    assert lines[0] == "Student name is Bob, Phone is 0631234567, Email is bob@gmail.com, Group is KB-221"
    assert len(lines) == 3


def test_inputStudent(monkeypatch):
    answers = iter(["Bob", "0631234567", "bob@gmail.com", "KB-221"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))
    assert inputStudent() == makeItem("Bob", "0631234567", "bob@gmail.com", "KB-221")


def test_saveToCsv_and_loadFromCsv(tmp_path):
    path = str(tmp_path / "students.csv")
    saveToCsv(path, makeList())
    loaded = loadFromCsv(path)
    assert len(loaded) == 3
    assert loaded[0]["name"] == "Bob"
    assert loaded[2]["email"] == "zak@gmail.com"


def test_loadFromCsv_reads_file(tmp_path):
    path = tmp_path / "students.csv"
    path.write_text("name,phone,email,group\nZak,0634567890,zak@gmail.com,KB-222\n"
                    "Bob,0631234567,bob@gmail.com,KB-221\n", encoding="utf-8")
    students = loadFromCsv(str(path))
    assert [s["name"] for s in students] == ["Bob", "Zak"]

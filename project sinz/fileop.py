FILE = "students.txt"

def add_student():
    id = input("Enter ID: ")
    name = input("Enter Name: ")
    m1 = input("Enter Mark1: ")
    m2 = input("Enter Mark2: ")
    m3 = input("Enter Mark3: ")

    with open(FILE, "a") as f:
        f.write(id + "," + name + "," + m1 + "," + m2 + "," + m3 + "\n")

    print("Student Added")


def view_students():
    try:
        with open(FILE, "r") as f:
            for line in f:
                data = line.strip().split(",")
                print("ID:", data[0], "Name:", data[1], "Marks:", data[2:])

    except:
        print("No file found")


def search_student():
    sid = input("Enter ID to search: ")
    found = False

    try:
        with open(FILE, "r") as f:
            for line in f:
                data = line.strip().split(",")
                if data[0] == sid:
                    print("Found:", data)
                    found = True

        if not found:
            print("Not found")

    except:
        print("File not found")


def calculate_grade(marks):
    total = sum(marks)
    avg = total / 3

    if avg >= 85:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"


def delete_student():
    sid = input("Enter ID to delete: ")
    new_data = []

    try:
        with open(FILE, "r") as f:
            for line in f:
                if line.split(",")[0] != sid:
                    new_data.append(line)

        with open(FILE, "w") as f:
            f.writelines(new_data)

        print("Deleted (if existed)")

    except:
        print("File not found")


def main():
    while True:
        print("\n1.Add 2.View 3.Search 4.Delete 5.Exit")
        ch = input("Enter choice: ")

        if ch == "1":
            add_student()
        elif ch == "2":
            view_students()
        elif ch == "3":
            search_student()
        elif ch == "4":
            delete_student()
        elif ch == "5":
            break
        else:
            print("Wrong choice")


main()
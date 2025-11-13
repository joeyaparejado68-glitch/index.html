# student_records.py

students = []

def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    grade = float(input("Enter Grade: "))
    students.append({"id": sid, "name": name, "grade": grade})
    print("Student added successfully!\n")

def edit_student():
    sid = input("Enter Student ID to edit: ")
    for s in students:
        if s["id"] == sid:
            s["name"] = input("Enter new name: ")
            s["grade"] = float(input("Enter new grade: "))
            print("Student record updated!\n")
            return
    print("Student not found!\n")

def delete_student():
    sid = input("Enter Student ID to delete: ")
    for s in students:
        if s["id"] == sid:
            students.remove(s)
            print("Student deleted successfully!\n")
            return
    print("Student not found!\n")

def bubble_sort(key):
    n = len(students)
    for i in range(n):
        for j in range(0, n - i - 1):
            if students[j][key] > students[j + 1][key]:
                students[j], students[j + 1] = students[j + 1], students[j]

def binary_search(target_id):
    left, right = 0, len(students) - 1
    while left <= right:
        mid = (left + right) // 2
        if students[mid]["id"] == target_id:
            return students[mid]
        elif students[mid]["id"] < target_id:
            left = mid + 1
        else:
            right = mid - 1
    return None

def display_students():
    choice = input("Sort by (name/grade): ").lower()
    if choice in ["name", "grade"]:
        bubble_sort(choice)
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")
    print()

def search_student():
    bubble_sort("id")
    sid = input("Enter ID to search: ")
    result = binary_search(sid)
    if result:
        print(f"Student found: {result}")
    else:
        print("Student not found!\n")

def menu():
    while True:
        print("\n--- Student Record Management ---")
        print("1. Add Student")
        print("2. Edit Student")
        print("3. Delete Student")
        print("4. Display Students")
        print("5. Search Student by ID")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            edit_student()
        elif choice == '3':
            delete_student()
        elif choice == '4':
            display_students()
        elif choice == '5':
            search_student()
        elif choice == '6':
            print("Exiting program...")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    menu()

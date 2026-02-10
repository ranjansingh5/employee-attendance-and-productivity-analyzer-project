employees = []

def add_record():
    name = input("Employee name: ")
    present_days = int(input("Days present this month: "))
    tasks = int(input("Tasks completed: "))

    employees.append({
        "name": name,
        "present": present_days,
        "tasks": tasks
    })
    print("✅ Record added")

def analyze():
    if not employees:
        print("No data")
        return

    total_tasks = sum(e["tasks"] for e in employees)
    avg_tasks = total_tasks / len(employees)

    most_productive = max(employees, key=lambda x: x["tasks"])
    least_productive = min(employees, key=lambda x: x["tasks"])

    print("\n📊 Productivity Analysis")
    print("Average Tasks:", round(avg_tasks, 2))
    print("Most Productive:", most_productive["name"])
    print("Least Productive:", least_productive["name"])

def menu():
    while True:
        print("\n1. Add Record\n2. Analyze\n3. Exit")
        ch = input("Choice: ")
        if ch == "1":
            add_record()
        elif ch == "2":
            analyze()
        else:
            break

menu()

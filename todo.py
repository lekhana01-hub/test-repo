from storage import load, save

tasks = load()
while True:
    choice = input("1 Add, 2 List, 3 Exit: ")
    if choice == "1":
        tasks.append(input("Task: "))
        save(tasks)
    elif choice == "2":
        print("\n".join(tasks) or "No tasks yet")
    elif choice == "3":
        break
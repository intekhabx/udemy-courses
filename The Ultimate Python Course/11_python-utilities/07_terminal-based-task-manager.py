# import os
# os.path.abspath(TASKS_FILE) # it give the path

TASKS_FILE = "tasks.txt";


def display_task_list():
    print("\nYour Tasks: ")
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            for i, line in enumerate(file, start=1):
                print(f"{i}. {line.strip()}")
                
    except FileNotFoundError:
        print("No task exists, Please add some task first");


def add_task_in_list():
    task = input("Write you task: ").strip();
    if(len(task) > 1):
        with open(TASKS_FILE, "a") as f:
            f.write(f"{task}||not_done\n");
            print("Your task has saved");


def delete_task():
    display_task_list();
    num = int(input("Enter task number to delete: ").strip());
    tasks = "";
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            if (num != i):
                tasks += line
    
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        f.write(tasks);
    print("Your task has deleted");


def mark_task_as_completed():
    display_task_list();
    num = int(input("Enter tast number: ").strip());
    tasks = "";
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            if (num == i):
                task = line.rsplit("||")[0];
                tasks += f"{task}||done"
            else:
                tasks += line
    
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        f.write(tasks);
    print("Task has marked DONE")




def task_manager():
    while True:
        print("\n--------Task List Manager--------");
        print("1. - Add a task");
        print("2. - View all task");
        print("3. - Mark task as completed");
        print("4. - Delete task (d)");
        print("5. - Exit");

        choise = input("\nchoose your option: ").strip();
        
        match choise:
            case "1":
                add_task_in_list();
            case "2":
                display_task_list();
            case "3":
                mark_task_as_completed();
            case "4":
                delete_task();
            case "5":
                print("Thankyou...");
                break;
            case "_":
                print("Please Enter Valid Input");
                


task_manager();

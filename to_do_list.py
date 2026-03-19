import json
from datetime import datetime
from tabulate import tabulate
from collections import defaultdict

FILE = "todo_list.json"

date_table:list = []
date_index:int = 0

# At first Read/Load data from todo.json when run the program
try:  
    with open(FILE,"r") as file:
        todo_data = json.load(file)
        # print(todo_data)
except:
    todo_data:list = list([])

# Save data in xyz.json file
def save_file(data:list):
    try:
        with open(FILE, "w") as file:
            json.dump(data, file, indent=4)
            return
    except Exception as e:
        print(f"Error msg: {e}")
        exit()

# Take Integer Type Input
def take_integer_input(input_text:str, err_msg:str):
    while True:
        try:
            input_val:int = int(input(input_text))
            return int(input_val)
        except:
            print(err_msg)
            continue

# Check Empty
def is_empty():
    global todo_data
    if len(todo_data) == 0:
        print('No Task Found...')
        return True
    return False

# Prints table output using tabulate.
def show_table(data, headers):
    print(tabulate(data, headers=headers, tablefmt="fancy_grid")) #tablefmt: grid, rounded_grid, double_grid, fancy_grid

# Create a progress bar
def progress_bar(done, total, length=10):
    pct = done / total
    filled = int(round(length * pct,0))
    return "█" * filled + "░" * (length - filled) + f" {int(round(pct * 100,0))}%"

# Add tasks
def add_task():
    todo_task:dict = dict({})
    print('\n----- Add Task -----')
    input_task:str = input("Enter Task : ")
    if len(input_task.strip()) < 1: 
        print('Task should not empty...')
        return
    is_done:bool = False
    task_date = datetime.now().strftime("%d-%m-%Y")
    task_time = datetime.now().strftime("%H:%M:%S")
    todo_task:dict = dict({'Date':task_date,'Time':task_time,'Task':input_task,'Status':is_done})
    todo_data.append(todo_task)
    save_file(todo_data)
    print("Task Added Successfully")

# View task
def view_task():
    global todo_data
    if is_empty(): return
    print('\n----- View Task -----')
    # Sort by date and time
    todo_data.sort(key=lambda x: (datetime.strptime(x["Date"], "%d-%m-%Y"),
                            datetime.strptime(x["Time"], "%H:%M:%S")))

    grouped = defaultdict(list)
    for task in todo_data:
        grouped[task["Date"]].append(task)

    table = []
    for date, items in grouped.items():
        completed = sum(1 for t in items if t["Status"])
        total = len(items)
        for idx, task in enumerate(items, start=1):
            status = ("\033[32m ✔ \033[0m" if task["Status"] else "\033[31m ✘ \033[0m")
            date = (task["Date"] if idx==1 else "")

            table.append([
                date,
                idx,
                task["Time"],
                task["Task"],
                status,
                progress_bar(completed, total) if idx==1 else ""
                # f"[S]tatus/{idx}"
            ])
        table.append(["","","","","",""])

    headers = ["Date", "ID", "Time", "Task", "Status","Progress"]
    show_table(table,headers)

    # print(tabulate(table, headers=headers, tablefmt="fancy_grid"))
    
    # print(tabulate(todo_data, headers="keys", tablefmt="fancy_grid"))
    # show_table(todo_data,"keys")
    
    # print('\n----- View Task -----')
    # for index, task in enumerate(todo_data, start=1):
    #     print(f'Id : {index} <=> Task : {task}')

# View only Dates list
def view_dates():
    global todo_data
    global date_table
    global date_index
    date_table = []
    date_index = 0
    if is_empty(): return
    print('\nDates List')

    # Sort by date and time
    todo_data.sort(key=lambda x: (datetime.strptime(x["Date"], "%d-%m-%Y"),
                            datetime.strptime(x["Time"], "%H:%M:%S")))

    grouped = defaultdict(list)
    for t in todo_data:
        grouped[t["Date"]].append(t)
    # print(grouped)
    
    for date, items in grouped.items():
        for idx, task in enumerate(items, start=1):
            if idx == 1:
                date = task["Date"]
                date_index += 1
            else:
                break
            date_table.append([date_index,date])
    headers = ["Index","Date"]
    show_table(date_table,headers)

# View Date wise task
def view_date_wise_task(index):
    if is_empty(): return
    global todo_data
    global date_table

    input_index = index
    print('\nView Task according to Date')
    date_task = [x for x in todo_data if x["Date"] == date_table[input_index-1][1]]
    # print(date_task)
    table=[]
    for idx, task in enumerate(date_task, start=1):
        status = ("\033[32m ✔ \033[0m" if task["Status"] else "\033[31m ✘ \033[0m")
        table.append([idx,task["Date"],task["Time"],task["Task"],status])

    headers = ["ID", "Date", "Time", "Task", "Status"]
    show_table(table,headers)
    return date_task

# Update completed task 
def status_change():
    if is_empty(): return
    global todo_data
    global date_table
    print('\n----- Mark Task as Completed -----')
    view_dates()
    input_index:int = take_integer_input("\nEnter Index according to date: ","Enter Integer number (1,2,3...) !")
    if input_index <= len(date_table):
        date_task = view_date_wise_task(input_index)
        input_indexes = input("\nEnter the indexes for the tasks to Change Status, (',' separated): ").split(",")
        for indx in input_indexes:
            try:
                indx = int(indx.strip())
                selected = date_task[indx - 1]
                # print(f'Outer:{selected}')
                for task in todo_data:
                    # print(f'inner: {task}')
                    if selected == task:
                        # print(f'inner IF: {task}')
                        # print(task["Status"])
                        task["Status"] = not task["Status"]
                        save_file(todo_data)
                        print("\nStatus changed successfully...\n")
                        break
            except:
                print(f"\nTask Index:- ' {indx} ' Is not a valid Index.")
                continue
    else:
        print('Date Not Found...')

# Update task
def update_task():
    if is_empty(): return
    global todo_data
    global date_table
    print('\n----- Update Task -----')
    view_dates()
    input_index:int = take_integer_input("\nEnter Index according to date: ","Enter Integer number (1,2,3...) !")
    if input_index <= len(date_table):
        date_task = view_date_wise_task(input_index)
        input_indexes = input("\nEnter the indexes for the tasks to Update, (',' separated): ").split(",")
        for indx in input_indexes:
            try:
                indx = int(indx.strip())
                selected = date_task[indx - 1]
                for task in todo_data:
                    if selected == task:
                        print(f'\nOld Task: {task["Task"]}')
                        updated_task = input('Enter updated task: ')
                        if len(updated_task.strip()) < 1: 
                            print('Task should not empty...')
                            return
                        task["Task"] = updated_task
                        save_file(todo_data)
                        print("Task Updated successfully...")
                        break
            except:
                print(f"\nTask Index:- ' {indx} ' Is not a valid Index.")
                continue
    else:
        print('Date Not Found...')

# Delete task
def delete_task():
    if is_empty(): return
    global todo_data
    global date_table
    print('\n----- Delete Task -----')
    view_dates()
    input_index:int = take_integer_input("\nEnter Index according to date: ","Enter Integer number (1,2,3...) !")
    if input_index <= len(date_table):
        date_task = view_date_wise_task(input_index)
        input_indexes = input("\nEnter the indexes for the tasks to Delete, (',' separated): ").split(",")
        for indx in input_indexes:
            try:
                indx = int(indx.strip())
                selected = date_task[indx - 1]
                for task in todo_data:
                    if selected == task:
                        print(f'\nTask: {task["Task"]}')
                        is_confirm = input("Are you sure (Y/N) : ")
                        if is_confirm.upper() == 'Y':
                            todo_data.remove(task)
                            save_file(todo_data)
                            print("Task Deleted successfully...")
                            break
                        else:
                            print("Task was not Deleted ...")
                        
            except:
                print(f"\nTask Index:- ' {indx} ' Is not a valid Index.")
                continue
    else:
        print('Date Not Found...')

# Bold a text
def bold_text(input_text:str):
    return(f"\033[1m{input_text}\033[0m")

# Main Menu
def menu():
    while True:
        print(f'\n========= {bold_text("To-Do List Menu")} =========')
        print('1. Add Task')
        print('2. View Task')
        print('3. Toggle Task Status')
        print('4. Update Task Details')
        print('5. Delete Task')
        print('6. Exit')
        
        choice:int = take_integer_input("Enter your choice: ","Enter Integer number (1,2,3...) !")
        if choice == 1: add_task()
        elif choice == 2: view_task()
        elif choice == 3: status_change()
        elif choice == 4: update_task()
        elif choice == 5: delete_task()
        elif choice == 6:
            print("....Thank you for using....")
            break
        else:
            print("Invalid choice, please try again.")
        
if __name__ == '__main__':
    menu()

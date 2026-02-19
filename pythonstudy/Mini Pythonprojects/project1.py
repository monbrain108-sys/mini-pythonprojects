task_list = []

def add_task():
   
   while True:
      task = input("Enter a Task (or type 'done' to stop): ")
      if task.lower() == "done":
         break
      task_list.append(task)
      print("Task added sucessfully")

def View_task():
   
   if not task_list:
      print("No task available")
   else:
      print("Tasks:")
      for task in task_list:
         print("-", task)

def delete_task():
   delete_task = input("task to delete: ")

   if delete_task in task_list:
      task_list.remove(delete_task)
      print("Task deleted")
   else:
      print("Task not found")


while True:
    print("\n**TO-DO LIST**")
    print("1. Add task")
    print("2. View Task")
    print("3. Delete Task")
    print("4. Exit")

    try:
       choice = int(input("Enter choice: "))
    except ValueError:
       print("Invalid input, please enter a number")
       continue
    
    if choice == 1:
      add_task()
    elif choice == 2:
      View_task()
    elif choice == 3:
      delete_task()
    elif choice == 4:
       print("Goodbye ")
       break
else:
    print("Invalid task, Try a valid choice")


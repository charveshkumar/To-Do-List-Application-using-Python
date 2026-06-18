class To_do_list:
    def __init__(self):
        self.task = []
        
    def add_task(self):
        task = input("Enter the task:")
        self.task.append(task)
        print("Task is added sucessfully!")
        
    def view_task(self):
        if not self.task:
            print("No task is available")
            
        else:
            print("\n----to do list-----")
            for i, task in enumerate(self.task, 1):
                print(f"{i} . {task}")
                
    def remove_task(self):
        self.view_task()
        
        if not self.task:
            print("no task to remove")
            return 
        
        try:
            task_no = int(input("enter the task number to remove:"))
            
            if 1 <= task_no <= len(self.task):
                removed = self.task.pop(task_no - 1)
                print(f"'{removed}' removed successfully!")
            else:
                print("Invaild task number")
                
        except ValueError:
            print("Please enter a valid number.")
            
    def memu(self):
        while True:
            print("\n======to-do-list memu======") 
            print("1.Add task")
            print("2.View tasks")
            print("3. Remove task")
            print("4.Exit")   
            
            choice = input("enter your choice:")
            
            if choice == "1":
                self.add_task()
                
            elif choice == "2":
                self.view_task()
                
            elif choice == "3":
                self.remove_task()
                
            elif choice == "4":
                print("exiting to do list")
                
            else:
                print("invaild choice .try again.")    
            21
        
todo = To_do_list()
todo.memu()
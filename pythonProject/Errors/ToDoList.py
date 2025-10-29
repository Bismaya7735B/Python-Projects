class InvalidTaskIdException(Exception):
    def __init__(self, message, error_code):
        super().__init__(message)
        self.error_code = error_code

    def __str__(self):
        return f"{self.message} (Error Code: {self.error_code})"


class ToDolist:
    listOfTask=[]
    while True:
        print("1. For adding new tasks\n2. For deleting tasks\n3. For displaying tasks\n4. For marking tasks as completed\n5. For exiting")
        userInput=int(input("Enter one of the choice:"))
        if userInput==1:
            newTask=input("Enter your task:")
            listOfTask.append(newTask)
        elif userInput==2:
            taskId=int(input("Enter task id:"))
            if (taskId-1)>=len(listOfTask):
                raise InvalidTaskIdException("Task Id is not valid enter valid task id!",404)
            deleted_task = listOfTask.pop((taskId-1))
            print(f"Successfully deleted {deleted_task}")
        elif userInput==3:
            if len(listOfTask)==0:
                print("There is no tasks in the list.")
            else:
                print(f"All tasks are :{listOfTask}")
        elif userInput==4:
            taskId=int(input("Enter the task id:"))
            print(f"{listOfTask[taskId-1]} is marked as completed")
        elif userInput==5:
            print("Are you sure?")
            ch=input("Press (\"Y\" for YES or \"N\" for NO):").lower()
            if ch=="y":
                break

if __name__=="__main__":
    todolist=ToDolist()




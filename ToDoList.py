tasks = []

def addTask():
    task = input("Please enter a task:")
    tasks.append(task)
    print(f"Task '{task}' added to the list.")

def listTask():
    if not tasks:
        print("There are no tasks in the list.")
    else:
        print("Current tasks:")
        for index, task in enumerate(tasks):
            print(f"Task #{index}. {task}")
        #ฟังก์ชันที่ใช้วนลูปพร้อมกับเลข index โดยจะคืนค่าเป็นคู่ (index, value) ในแต่ละรอบของลูป 0 A , 1 B ,2 C


def deleteTask():
    listTask()
    try:
        taskToDelete = int(input("Choose the # of the task to delete: "))
        if taskToDelete >=0 and taskToDelete < len(tasks):
            tasks.pop(taskToDelete)
            print(f"Task #{taskToDelete} deleted.")
        else:
            print(f"Task #{taskToDelete} does not exist.")
    except:
        print("Invalid input.")
    # try-except ใช้ในการจัดการข้อผิดพลาดที่อาจเกิดขึ้นในโค้ดภายในบล็อก try

if __name__ == "__main__":
    # __name__ เป็นตัวแปรพิเศษที่ใช้ตรวจสอบว่าไฟล์นี้ถูกเรียกใช้งานโดยตรงหรือถูกนำเข้าเป็นโมดูล
    ### Cteate a loop to run the app
    print("Welcome to the To-Do LIst App!")
    while True:
        ### print the menu
        print("\n")
        #\n ใช้เพื่อขึ้นบรรทัดใหม่
        print("Please select one of the following options:")
        print("--------------------------")
        print("1. Add a task")
        print("2. Delete a task")
        print("3. List tasks" )
        print("4. Quit")

        choice = input("Enter your choice :")

        if choice == "1":
            addTask()
        elif choice == "2":
            deleteTask()
        elif choice == "3":
            listTask()
        elif choice == "4":
            break
        else:
            print("Invalid input. Please try again.")
    print("Goodbye!!")
        
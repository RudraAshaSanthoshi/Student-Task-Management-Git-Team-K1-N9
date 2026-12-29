# Assign a task to a student

def assign_task(tasks, task_id, student_name):

    for task in tasks:
        if task["id"] == task_id:
            task["assigned_to"] = student_name
            print("Task assigned successfully!")
            return

    print("Task not found!")

# Set priority for a task

def set_priority(tasks, task_id, priority):

    valid_priorities = ["High", "Medium", "Low"]

    if priority not in valid_priorities:
        print("Invalid priority!")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["priority"] = priority
            print("Priority updated successfully!")
            return

    print("Task not found!")
# View tasks assigned to a student

def view_assigned_tasks(tasks, student_name):

    found = False

    print("\nTasks assigned to", student_name)

    for task in tasks:
        if task["assigned_to"] == student_name:

            print("Task ID:", task["id"])
            print("Task Name:", task["name"])
            print("Priority:", task["priority"])
            print("-------------------")

            found = True

    if not found:
        print("No tasks assigned to this student!")
# Sample tasks
tasks = [
    {"id": 1, "name": "Python Assignment",
     "assigned_to": "Not Assigned", "priority": "Medium"},

    {"id": 2, "name": "DevOps Record",
     "assigned_to": "Not Assigned", "priority": "Low"}
]


# Assign task 1 to Ravi
assign_task(tasks, 1, "Ravi")

set_priority(tasks, 1, "High")

view_assigned_tasks(tasks, "Ravi")

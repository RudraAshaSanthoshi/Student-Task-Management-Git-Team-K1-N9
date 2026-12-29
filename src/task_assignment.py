# Assign a task to a student

def assign_task(tasks, task_id, student_name):

    for task in tasks:
        if task["id"] == task_id:
            task["assigned_to"] = student_name
            print("Task assigned successfully!")
            return

    print("Task not found!")


# Sample tasks
tasks = [
    {"id": 1, "name": "Python Assignment",
     "assigned_to": "Not Assigned", "priority": "Medium"},

    {"id": 2, "name": "DevOps Record",
     "assigned_to": "Not Assigned", "priority": "Low"}
]


# Assign task 1 to Ravi
assign_task(tasks, 1, "Ravi")

print(tasks)

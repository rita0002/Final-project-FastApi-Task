import json
import os

FILE_NAME = "tasks.txt"   # file where tasks are stored


# read tasks from file and convert json lines into python objects
def load_tasks():

    if not os.path.exists(FILE_NAME):
        return []

    tasks = []

    with open(FILE_NAME, "r") as file:
        for line in file:
            line = line.strip()   # remove spaces/newlines

            if line:
                tasks.append(json.loads(line))   # convert json → dict

    return tasks


# save the current task list back into the file
def save_tasks(tasks):

    with open(FILE_NAME, "w") as file:

        for task in tasks:
            file.write(json.dumps(task) + "\n")   # each task on new line
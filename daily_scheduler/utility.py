from datetime import datetime, timedelta
import csv
import os
import time
import schedule
import tkinter
from tkinter import messagebox



filepath = "tracker.csv"

def datetime_utility():
    return datetime.now() - timedelta(days=1)

def getWeekday():
    weekday = datetime_utility()
    return f"{weekday.strftime('%a')}"

def getDate():
    required_date = datetime_utility()
    return required_date.strftime("%d-%m-%y")


def goal_tracker():

    #start this code everyday at 12am
    while True:
        print(f"\n{'='*20}Daily Tracker{'='*20}\n"
            f"Date: {getDate()}\n"
            f"Day: {getWeekday()}\n"
            f"Answer the below questions to mantain Tracker!!")

        TASKS = ["OFFICE_WORK","PYTHON PROGRAMMING","RUNNING","4L_H20","PUSHUP","PULLUP","CRUNCHES"]

        if not os.path.exists(filepath):
            with open(filepath,mode="w",newline="",encoding="utf-8") as f:
                writer = csv.writer(f)
                # writer.writerow()
                writer.writerow(["DAY","DATE",*TASKS])

        row_values = [getWeekday(), getDate()]

        for task in TASKS:
            while True:
                answer = input(f"{task}? Y|N: ").upper()
                if answer in ("Y", "YES", "N", "NO"):
                    row_values.append(answer)
                    break
                else:
                    print("Invalid input!!")

        with open(filepath,mode="a",newline="",encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(row_values)

        break



#schedule script evceryday at 12am
#dialogue box should appear
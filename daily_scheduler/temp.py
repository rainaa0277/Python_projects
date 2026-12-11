
from datetime import datetime, timedelta
import csv
import os
import time
import schedule
import tkinter
from tkinter import messagebox

tracker_open = False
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

    global tracker_open

    if tracker_open:
        return

    tracker_open = True

    #dialogue box should appear

    popup = tkinter.Toplevel(root)
    popup.title("Daily Tracker")
    popup.geometry("400x450")
    popup.attributes("-topmost", True)

    tkinter.Label(
        popup,
        text=f"Daily Tracker\n"
             f"Date: {getDate()}\n"
             f"Day: {getWeekday()}\n"
             f"Answer the below questions to maintain Tracker!!",
        font=("Arial", 11)
    ).pack(pady=10)

    TASKS = ["OFFICE_WORK","PYTHON PROGRAMMING","RUNNING","4L_H20","PUSHUP","PULLUP","CRUNCHES"]

    if not os.path.exists(filepath):
        with open(filepath,mode="w",newline="",encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["DAY","DATE",*TASKS])

    row_values = [getWeekday(), getDate()]
    answers = []

    for task in TASKS:
        frame = tkinter.Frame(popup)
        frame.pack(fill="x", padx=20, pady=3)

        tkinter.Label(frame, text=task, width=22, anchor="w").pack(side="left")

        answer = tkinter.StringVar(master=popup, value="")
        answers.append(answer)

        tkinter.Radiobutton(
            frame, text="Yes", variable=answer, value="Y",
            indicatoron=True
        ).pack(side="left")

        tkinter.Radiobutton(
            frame, text="No", variable=answer, value="N",
            indicatoron=True
        ).pack(side="left")

    def close_tracker():
        global tracker_open
        tracker_open = False
        popup.destroy()

    popup.protocol("WM_DELETE_WINDOW", close_tracker)

    def submit():
        global tracker_open

        if any(answer.get() == "" for answer in answers):
            messagebox.showwarning("Incomplete", "Please answer all questions!")
            return

        row_values.extend([answer.get() for answer in answers])

        with open(filepath,mode="a",newline="",encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(row_values)

        messagebox.showinfo("Success", "Tracker saved successfully!")
        tracker_open = False
        popup.destroy()

    tkinter.Button(
        popup,
        text="Submit",
        command=submit
    ).pack(pady=15)


schedule.every(10).seconds.do(goal_tracker)


def run_schedule():
    schedule.run_pending()
    root.after(1000, run_schedule)


root = tkinter.Tk()
root.withdraw()

run_schedule()

root.mainloop()

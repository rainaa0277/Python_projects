from utility import *



schedule.every(10).seconds.do(goal_tracker)

while True:
    schedule.run_pending()
    time.sleep(3)
from datetime import datetime

exam_day=datetime(2026,1,12)
now = datetime.now()
remainingdays = exam_day-now
print("Days Left For Exam:",remainingdays)
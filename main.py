import csv
import json
import numpy as np
import pandas as pd

# ------------------ DATA ------------------
courses = []
faculty_db = {}
timetable = {}
course_codes = set()

# ------------------ VALIDATORS ------------------
def valid_code(code):
    return len(code.strip()) > 0

def valid_credits(c):
    return c > 0

def valid_day(day):
    return day in ["Mon", "Tue", "Wed", "Thu", "Fri"]

# ------------------ FILE HANDLING ------------------
def save_courses():
    with open("courses.csv", "w", newline="") as f:
        writer = csv.writer(f)
        for c in courses:
            writer.writerow(c)

def load_courses():
    try:
        with open("courses.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                courses.append([row[0], row[1], int(row[2]), int(row[3])])
                course_codes.add(row[0])
    except:
        pass

def save_faculty():
    with open("faculty.json", "w") as f:
        json.dump(faculty_db, f)

def load_faculty():
    global faculty_db
    try:
        with open("faculty.json", "r") as f:
            faculty_db = json.load(f)
    except:
        faculty_db = {}

def save_timetable():
    with open("timetable.csv", "w", newline="") as f:
        writer = csv.writer(f)
        for day in timetable:
            for e in timetable[day]:
                writer.writerow([day, e["time"], e["course"], e["faculty"]])

# ------------------ COURSE ------------------
def add_course():
    code = input("Code: ")
    if not valid_code(code) or code in course_codes:
        print("Invalid/Duplicate")
        return

    name = input("Name: ")
    credits = int(input("Credits: "))
    semester = int(input("Semester: "))

    if not valid_credits(credits):
        print("Invalid credits")
        return

    courses.append([code, name, credits, semester])
    course_codes.add(code)

def view_courses():
    for c in courses:
        print(c)

# ------------------ FACULTY ------------------
def add_faculty():
    fid = input("Faculty ID: ")
    name = input("Name: ")
    faculty_db[fid] = {"name": name, "courses": []}

def assign_course():
    fid = input("Faculty ID: ")
    course = input("Course Code: ")

    if fid in faculty_db:
        if course not in faculty_db[fid]["courses"]:
            faculty_db[fid]["courses"].append(course)

def view_faculty():
    for fid in faculty_db:
        print(fid, faculty_db[fid])

# ------------------ TIMETABLE ------------------
def add_timetable():
    day = input("Day: ")
    time = input("Time: ")
    course = input("Course: ")
    faculty = input("Faculty: ")

    if not valid_day(day):
        print("Invalid day")
        return

    if day not in timetable:
        timetable[day] = []

    for e in timetable[day]:
        if e["time"] == time:
            print("Time conflict")
            return

    timetable[day].append({
        "time": time,
        "course": course,
        "faculty": faculty
    })

def view_timetable():
    for d in timetable:
        print(d, timetable[d])

# ------------------ ANALYTICS ------------------
def analytics():
    if len(timetable) == 0:
        print("No data")
        return

    faculty_hours = {}

    for day in timetable:
        for e in timetable[day]:
            f = e["faculty"]
            faculty_hours[f] = faculty_hours.get(f, 0) + 1

    arr = np.array(list(faculty_hours.values()))
    print("Average workload:", np.mean(arr))

    df = pd.DataFrame(list(faculty_hours.items()), columns=["Faculty", "Hours"])
    print(df)

# ------------------ LOAD DATA ------------------
load_courses()
load_faculty()

# ------------------ MAIN MENU ------------------
while True:
    print("\n1 Courses\n2 Faculty\n3 Timetable\n4 Analytics\n5 Exit")
    ch = input("Choice: ")

    if ch == '1':
        add_course()
        view_courses()
        save_courses()

    elif ch == '2':
        add_faculty()
        assign_course()
        view_faculty()
        save_faculty()

    elif ch == '3':
        add_timetable()
        view_timetable()
        save_timetable()

    elif ch == '4':
        analytics()

    elif ch == '5':
        break

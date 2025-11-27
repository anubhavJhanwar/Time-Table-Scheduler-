import csv
from src.time_utils import slot_to_day, slot_to_period
from src.scheduler import schedule_courses  

def load_courses(filepath):
    courses = []
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            preferred_days = []
            if row['preferred_days'].strip():
                preferred_days = [int(d) for d in row['preferred_days'].strip('"').split()]
            
            courses.append({
                'course_id': row['course_id'],
                'course_name': row['course_name'],
                'teacher': row['teacher'],
                'hours': int(row['hours']),
                'preferred_days': preferred_days,
                'even_period_only': row['even_period_only'].lower() == 'yes'
            })
    return courses

def load_teachers(filepath):
    teacher_busy = {}
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            teacher_id = row['teacher_id']
            unavailable = set()
            if row['unavailable_slots'].strip():
                unavailable = {int(s) for s in row['unavailable_slots'].strip('"').split()}
            teacher_busy[teacher_id] = unavailable
    return teacher_busy

def load_rooms(filepath):
    room_busy = {}
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            room_busy[row['room_id']] = set()
    return room_busy

def print_timetable(schedule):
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    
    sorted_slots = sorted(schedule.keys())
    
    print("\n" + "="*50)
    print("TIMETABLE")
    print("="*50)
    
    for slot in sorted_slots:
        day = slot_to_day(slot)
        period = slot_to_period(slot)
        course_id = schedule[slot]
        print(f"{day_names[day]}, Period {period} -> {course_id}")
    
    print("="*50 + "\n")

if __name__ == "__main__":
    courses = load_courses('data/courses.csv')
    teacher_busy = load_teachers('data/teachers.csv')
    room_busy = load_rooms('data/rooms.csv')
    
    schedule = schedule_courses(courses, teacher_busy, room_busy)
    
    print_timetable(schedule)

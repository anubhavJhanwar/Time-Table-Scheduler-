from src.time_utils import TOTAL_SLOTS, slot_to_day, slot_to_period
from src.constraint_engine import is_valid_slot
import random

def schedule_courses(courses, teacher_busy, room_busy):
    """
    Improved scheduler that distributes courses across different days
    to create a balanced timetable for students.
    Skips lunch period (period 4) automatically.
    """
    schedule = {}
    
    # Track how many times each course has been scheduled per day
    course_day_count = {course['course_id']: {day: 0 for day in range(5)} for course in courses}
    
    # Sort courses by hours (schedule courses with more hours first)
    sorted_courses = sorted(courses, key=lambda x: x['hours'], reverse=True)
    
    for course in sorted_courses:
        hours_needed = course['hours']
        hours_assigned = 0
        course_id = course['course_id']
        
        # Create a list of all possible slots (excluding lunch periods)
        possible_slots = []
        for slot in range(TOTAL_SLOTS):
            period = slot_to_period(slot)
            # Skip lunch period (period 4)
            if period != 4:
                possible_slots.append(slot)
        
        # Shuffle to add randomness and avoid clustering
        random.shuffle(possible_slots)
        
        # Try to distribute across different days
        attempts = 0
        max_attempts = len(possible_slots) * 2
        
        while hours_assigned < hours_needed and attempts < max_attempts:
            attempts += 1
            
            # Find the day with minimum assignments for this course
            min_day = min(course_day_count[course_id].items(), key=lambda x: x[1])[0]
            
            # Try to find a slot on the least used day first
            slot_found = False
            
            # First pass: Try slots on the least used day
            for slot in possible_slots:
                if slot in schedule:
                    continue
                    
                day = slot_to_day(slot)
                period = slot_to_period(slot)
                
                # Skip lunch period
                if period == 4:
                    continue
                
                # Prefer the day with minimum assignments
                if day == min_day and is_valid_slot(course, slot, teacher_busy, room_busy):
                    schedule[slot] = course_id
                    
                    teacher = course['teacher']
                    if teacher not in teacher_busy:
                        teacher_busy[teacher] = set()
                    teacher_busy[teacher].add(slot)
                    
                    room = course.get('room', 'R1')
                    if room not in room_busy:
                        room_busy[room] = set()
                    room_busy[room].add(slot)
                    
                    course_day_count[course_id][day] += 1
                    hours_assigned += 1
                    slot_found = True
                    break
            
            # Second pass: If no slot found on preferred day, try any valid slot
            if not slot_found:
                for slot in possible_slots:
                    if slot in schedule:
                        continue
                        
                    day = slot_to_day(slot)
                    period = slot_to_period(slot)
                    
                    # Skip lunch period
                    if period == 4:
                        continue
                    
                    # Avoid scheduling more than 2 periods of same subject per day
                    if course_day_count[course_id][day] >= 2:
                        continue
                    
                    if is_valid_slot(course, slot, teacher_busy, room_busy):
                        schedule[slot] = course_id
                        
                        teacher = course['teacher']
                        if teacher not in teacher_busy:
                            teacher_busy[teacher] = set()
                        teacher_busy[teacher].add(slot)
                        
                        room = course.get('room', 'R1')
                        if room not in room_busy:
                            room_busy[room] = set()
                        room_busy[room].add(slot)
                        
                        course_day_count[course_id][day] += 1
                        hours_assigned += 1
                        break
    
    return schedule

from src.time_utils import TOTAL_SLOTS, slot_to_day, slot_to_period, SLOTS_PER_DAY
from src.constraint_engine import is_valid_slot
import random

def schedule_multi_section(courses, sections, teacher_busy, room_busy):
    """
    Advanced scheduler for multiple sections (A-G)
    - Each section gets the same subjects with same weekly hours
    - Teachers are optimized across sections
    - Includes vacant periods for teachers
    - No subject needs to be daily, but weekly hours are maintained
    """
    
    # Initialize schedules for each section
    section_schedules = {section['section_id']: {} for section in sections}
    
    # Track teacher workload per day to ensure vacant periods
    teacher_daily_load = {teacher_busy_key: {day: 0 for day in range(5)} for teacher_busy_key in teacher_busy.keys()}
    
    # Track course assignments per section per day (max 1-2 per day)
    section_course_day_count = {}
    for section in sections:
        section_course_day_count[section['section_id']] = {
            course['course_id']: {day: 0 for day in range(5)} 
            for course in courses
        }
    
    # Create teacher assignment for each section (round-robin)
    section_teacher_assignment = {}
    for section_idx, section in enumerate(sections):
        section_teacher_assignment[section['section_id']] = {}
        for course in courses:
            # Assign teacher from the pool (round-robin across sections)
            teachers_list = course.get('teachers', [course.get('teacher')])
            if isinstance(teachers_list, str):
                teachers_list = [teachers_list]
            
            # Assign teacher based on section index
            teacher_idx = section_idx % len(teachers_list)
            section_teacher_assignment[section['section_id']][course['course_id']] = teachers_list[teacher_idx]
    
    # Process each section
    for section in sections:
        section_id = section['section_id']
        
        # Sort courses by periods_per_week (more hours first)
        sorted_courses = sorted(courses, key=lambda x: x['periods_per_week'], reverse=True)
        
        for course in sorted_courses:
            periods_needed = course['periods_per_week']
            periods_assigned = 0
            course_id = course['course_id']
            
            # Get assigned teacher for this section
            teacher_id = section_teacher_assignment[section_id][course_id]
            
            # Create list of possible slots (excluding lunch)
            possible_slots = []
            for slot in range(TOTAL_SLOTS):
                period = slot_to_period(slot)
                if period != 4:  # Skip lunch
                    possible_slots.append(slot)
            
            random.shuffle(possible_slots)
            
            attempts = 0
            max_attempts = len(possible_slots) * 3
            
            while periods_assigned < periods_needed and attempts < max_attempts:
                attempts += 1
                
                # Find day with minimum assignments for this course in this section
                min_day = min(
                    section_course_day_count[section_id][course_id].items(),
                    key=lambda x: x[1]
                )[0]
                
                slot_found = False
                
                # Try to assign on the least used day
                for slot in possible_slots:
                    if slot in section_schedules[section_id]:
                        continue
                    
                    day = slot_to_day(slot)
                    period = slot_to_period(slot)
                    
                    # Skip lunch
                    if period == 4:
                        continue
                    
                    # Limit to max 2 periods per subject per day
                    if section_course_day_count[section_id][course_id][day] >= 2:
                        continue
                    
                    # Check if teacher is available
                    if teacher_id in teacher_busy and slot in teacher_busy[teacher_id]:
                        continue
                    
                    # Ensure teacher doesn't have too many classes per day (max 6 out of 7)
                    if teacher_daily_load.get(teacher_id, {}).get(day, 0) >= 6:
                        continue
                    
                    # Prefer the day with minimum assignments
                    if day == min_day:
                        # Create course entry for this section
                        course_entry = {
                            'course_id': course_id,
                            'course_name': course['course_name'],
                            'teacher': teacher_id,
                            'section': section_id
                        }
                        
                        # Create a temporary course dict with single teacher for validation
                        course_for_validation = course.copy()
                        course_for_validation['teacher'] = teacher_id
                        
                        # Check constraints
                        if is_valid_slot(course_for_validation, slot, teacher_busy, room_busy):
                            section_schedules[section_id][slot] = course_entry
                            
                            # Mark teacher as busy
                            if teacher_id not in teacher_busy:
                                teacher_busy[teacher_id] = set()
                            teacher_busy[teacher_id].add(slot)
                            
                            # Update teacher daily load
                            if teacher_id not in teacher_daily_load:
                                teacher_daily_load[teacher_id] = {d: 0 for d in range(5)}
                            teacher_daily_load[teacher_id][day] += 1
                            
                            # Update course day count
                            section_course_day_count[section_id][course_id][day] += 1
                            
                            periods_assigned += 1
                            slot_found = True
                            break
                
                # If no slot found on preferred day, try any valid day
                if not slot_found:
                    for slot in possible_slots:
                        if slot in section_schedules[section_id]:
                            continue
                        
                        day = slot_to_day(slot)
                        period = slot_to_period(slot)
                        
                        if period == 4:
                            continue
                        
                        if section_course_day_count[section_id][course_id][day] >= 2:
                            continue
                        
                        if teacher_id in teacher_busy and slot in teacher_busy[teacher_id]:
                            continue
                        
                        if teacher_daily_load.get(teacher_id, {}).get(day, 0) >= 6:
                            continue
                        
                        course_entry = {
                            'course_id': course_id,
                            'course_name': course['course_name'],
                            'teacher': teacher_id,
                            'section': section_id
                        }
                        
                        # Create a temporary course dict with single teacher for validation
                        course_for_validation = course.copy()
                        course_for_validation['teacher'] = teacher_id
                        
                        if is_valid_slot(course_for_validation, slot, teacher_busy, room_busy):
                            section_schedules[section_id][slot] = course_entry
                            
                            if teacher_id not in teacher_busy:
                                teacher_busy[teacher_id] = set()
                            teacher_busy[teacher_id].add(slot)
                            
                            if teacher_id not in teacher_daily_load:
                                teacher_daily_load[teacher_id] = {d: 0 for d in range(5)}
                            teacher_daily_load[teacher_id][day] += 1
                            
                            section_course_day_count[section_id][course_id][day] += 1
                            
                            periods_assigned += 1
                            break
    
    return section_schedules, teacher_daily_load

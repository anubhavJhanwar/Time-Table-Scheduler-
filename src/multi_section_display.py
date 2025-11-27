import pandas as pd
from src.time_utils import slot_to_day, slot_to_period, get_time_slot_info

def format_section_timetable(section_schedules, section_id, teachers_df):
    """Format timetable for a specific section"""
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    
    # Create teacher name lookup
    teacher_lookup = {}
    if teachers_df is not None:
        for _, row in teachers_df.iterrows():
            teacher_lookup[row['teacher_id']] = row['name']
    
    schedule = section_schedules.get(section_id, {})
    
    timetable_data = []
    for day_idx in range(5):
        for period in range(8):
            slot = day_idx * 8 + period
            time_info = get_time_slot_info(period)
            
            if period == 4:  # Lunch
                timetable_data.append({
                    'Day': day_names[day_idx],
                    'Period': period,
                    'Time': f"{time_info['start']} - {time_info['end']}",
                    'Subject': '🍽️ LUNCH BREAK',
                    'Teacher': '-',
                    'Course Code': '-'
                })
            elif slot in schedule:
                course_entry = schedule[slot]
                teacher_id = course_entry.get('teacher', 'N/A')
                teacher_name = teacher_lookup.get(teacher_id, teacher_id)
                
                timetable_data.append({
                    'Day': day_names[day_idx],
                    'Period': period,
                    'Time': f"{time_info['start']} - {time_info['end']}",
                    'Subject': course_entry.get('course_name', 'Unknown'),
                    'Teacher': teacher_name,
                    'Course Code': course_entry.get('course_id', 'N/A')
                })
            else:
                timetable_data.append({
                    'Day': day_names[day_idx],
                    'Period': period,
                    'Time': f"{time_info['start']} - {time_info['end']}",
                    'Subject': 'Free Period',
                    'Teacher': '-',
                    'Course Code': '-'
                })
    
    return pd.DataFrame(timetable_data)

def format_multi_section_teacher_timetable(section_schedules, teachers_df):
    """Format timetable showing all teachers across all sections"""
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    
    # Create teacher name lookup
    teacher_lookup = {}
    for _, row in teachers_df.iterrows():
        teacher_lookup[row['teacher_id']] = row['name']
    
    teacher_data = []
    
    # Collect all teacher assignments across sections
    for section_id, schedule in section_schedules.items():
        for slot, course_entry in schedule.items():
            day = slot_to_day(slot)
            period = slot_to_period(slot)
            
            if period == 4:  # Skip lunch
                continue
            
            time_info = get_time_slot_info(period)
            teacher_id = course_entry['teacher']
            teacher_name = teacher_lookup.get(teacher_id, teacher_id)
            
            teacher_data.append({
                'Teacher ID': teacher_id,
                'Teacher Name': teacher_name,
                'Section': section_id,
                'Day': day_names[day],
                'Period': period,
                'Time': f"{time_info['start']} - {time_info['end']}",
                'Subject': course_entry['course_name'],
                'Course Code': course_entry['course_id']
            })
    
    return pd.DataFrame(teacher_data) if teacher_data else pd.DataFrame()

def calculate_teacher_vacant_periods(section_schedules, teachers_df):
    """Calculate vacant periods for each teacher"""
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    
    # Create teacher name lookup
    teacher_lookup = {}
    for _, row in teachers_df.iterrows():
        teacher_lookup[row['teacher_id']] = row['name']
    
    # Track all teacher assignments
    teacher_assignments = {}
    for teacher_id in teacher_lookup.keys():
        teacher_assignments[teacher_id] = {day: set() for day in range(5)}
    
    # Collect assignments
    for section_id, schedule in section_schedules.items():
        for slot, course_entry in schedule.items():
            day = slot_to_day(slot)
            period = slot_to_period(slot)
            
            if period == 4:  # Skip lunch
                continue
            
            teacher_id = course_entry['teacher']
            if teacher_id in teacher_assignments:
                teacher_assignments[teacher_id][day].add(period)
    
    # Calculate workload and vacant periods
    workload_data = []
    for teacher_id, daily_assignments in teacher_assignments.items():
        teacher_name = teacher_lookup.get(teacher_id, teacher_id)
        
        total_classes = sum(len(periods) for periods in daily_assignments.values())
        total_possible = 7 * 5  # 7 periods per day, 5 days
        vacant_periods = total_possible - total_classes
        
        for day_idx, periods in daily_assignments.items():
            day_name = day_names[day_idx]
            classes_today = len(periods)
            vacant_today = 7 - classes_today
            
            # Get vacant period numbers
            all_periods = {0, 1, 2, 3, 5, 6, 7}  # Excluding lunch (4)
            vacant_period_nums = sorted(all_periods - periods)
            vacant_times = [get_time_slot_info(p)['start'] for p in vacant_period_nums]
            
            workload_data.append({
                'Teacher ID': teacher_id,
                'Teacher Name': teacher_name,
                'Day': day_name,
                'Classes': classes_today,
                'Vacant Periods': vacant_today,
                'Vacant Times': ', '.join(vacant_times) if vacant_times else 'None'
            })
    
    return pd.DataFrame(workload_data)

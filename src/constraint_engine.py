from src.time_utils import slot_to_day, slot_to_period

def is_valid_slot(course, slot, teacher_busy, room_busy):
    day = slot_to_day(slot)
    period = slot_to_period(slot)
    
    if course['preferred_days']:
        if day not in course['preferred_days']:
            return False
    
    if course['even_period_only']:
        if period % 2 != 0:
            return False
    
    teacher = course['teacher']
    if teacher in teacher_busy and slot in teacher_busy[teacher]:
        return False
    
    room = course.get('room', 'R1')
    if room in room_busy and slot in room_busy[room]:
        return False
    
    return True

DAYS = 5
SLOTS_PER_DAY = 8  # 7 class periods + 1 lunch break
TOTAL_SLOTS = DAYS * SLOTS_PER_DAY

# Time slot definitions (9:15 AM to 5:00 PM)
TIME_SLOTS = {
    0: {"start": "09:15 AM", "end": "10:10 AM", "duration": 55, "type": "Class"},
    1: {"start": "10:15 AM", "end": "11:10 AM", "duration": 55, "type": "Class"},
    2: {"start": "11:15 AM", "end": "12:10 PM", "duration": 55, "type": "Class"},
    3: {"start": "12:15 PM", "end": "01:10 PM", "duration": 55, "type": "Class"},
    4: {"start": "01:10 PM", "end": "02:05 PM", "duration": 55, "type": "Lunch Break"},
    5: {"start": "02:05 PM", "end": "03:00 PM", "duration": 55, "type": "Class"},
    6: {"start": "03:05 PM", "end": "04:00 PM", "duration": 55, "type": "Class"},
    7: {"start": "04:05 PM", "end": "05:00 PM", "duration": 55, "type": "Class"},
}

def slot_to_day(slot):
    return slot // SLOTS_PER_DAY

def slot_to_period(slot):
    return slot % SLOTS_PER_DAY

def day_period_to_slot(day, period):
    return day * SLOTS_PER_DAY + period

def get_time_slot_info(period):
    """Get timing information for a period"""
    return TIME_SLOTS.get(period, {"start": "N/A", "end": "N/A", "duration": 0, "type": "Unknown"})

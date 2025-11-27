import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.time_utils import slot_to_day, slot_to_period, get_time_slot_info
from src.scheduler import schedule_courses
from src.multi_section_scheduler import schedule_multi_section
from src.multi_section_display import (
    format_section_timetable,
    format_multi_section_teacher_timetable,
    calculate_teacher_vacant_periods
)

st.set_page_config(page_title="School Timetable Scheduler", layout="wide", page_icon="📚")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        animation: fadeIn 0.8s ease-in;
    }
    .main-header h1 {
        color: white !important;
        margin: 0;
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        font-size: 2.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    .main-header p {
        color: white !important;
        opacity: 0.95;
        font-family: 'Poppins', sans-serif;
        font-size: 1.2rem;
        margin-top: 0.5rem;
    }
    
    .step-header {
        background: linear-gradient(135deg, #4A90E2 0%, #357ABD 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 6px solid #2E5C8A;
        margin: 2rem 0 1rem 0;
        box-shadow: 0 4px 15px rgba(74, 144, 226, 0.3);
        transition: transform 0.3s ease;
    }
    .step-header:hover {
        transform: translateX(5px);
        box-shadow: 0 6px 20px rgba(74, 144, 226, 0.4);
    }
    .step-header h2 {
        color: #FFFFFF !important;
        margin: 0;
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
        font-size: 1.8rem;
    }
    
    .info-box {
        background: linear-gradient(135deg, #5DADE2 0%, #3498DB 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #2874A6;
        margin: 1.5rem 0;
        color: #FFFFFF;
        box-shadow: 0 4px 12px rgba(52, 152, 219, 0.3);
        font-family: 'Poppins', sans-serif;
    }
    .info-box strong {
        color: #FFFFFF;
        font-weight: 600;
    }
    
    .success-box {
        background: linear-gradient(135deg, #85C1E9 0%, #5DADE2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #2E86C1;
        margin: 1.5rem 0;
        color: #FFFFFF;
        box-shadow: 0 4px 12px rgba(93, 173, 226, 0.3);
        animation: slideIn 0.5s ease-out;
    }
    .success-box h3 {
        color: #FFFFFF !important;
        margin-top: 0;
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
    }
    .success-box p {
        color: #FFFFFF !important;
        margin-bottom: 0;
        font-family: 'Poppins', sans-serif;
    }
    
    .upload-card {
        background: linear-gradient(135deg, #AED6F1 0%, #85C1E9 100%);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(133, 193, 233, 0.3);
        transition: all 0.3s ease;
        border: 2px solid #5DADE2;
    }
    .upload-card:hover {
        box-shadow: 0 8px 25px rgba(74, 144, 226, 0.4);
        border-color: #3498DB;
        transform: translateY(-5px);
    }
    
    div[data-testid="stExpander"] {
        background: linear-gradient(135deg, #D6EAF8 0%, #AED6F1 100%);
        border: 2px solid #5DADE2;
        border-radius: 15px;
        box-shadow: 0 2px 10px rgba(93, 173, 226, 0.2);
        transition: all 0.3s ease;
    }
    div[data-testid="stExpander"]:hover {
        border-color: #3498DB;
        box-shadow: 0 4px 20px rgba(52, 152, 219, 0.3);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
        font-size: 1.1rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    .stDownloadButton > button {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.6rem 1.5rem;
        font-family: 'Poppins', sans-serif;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    .stDownloadButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(17, 153, 142, 0.3);
    }
    
    div[data-testid="stMetricValue"] {
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        font-size: 2rem;
        color: #FFFFFF;
    }
    div[data-testid="stMetricLabel"] {
        font-family: 'Poppins', sans-serif;
        font-weight: 500;
        color: #FFFFFF;
    }
    
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes slideIn {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    hr {
        margin: 2rem 0;
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
    }
    
    .caption {
        font-family: 'Poppins', sans-serif;
        font-size: 0.85rem;
        color: #FFFFFF;
        font-style: italic;
    }
    
    .main * {
        color: #FFFFFF;
    }
    
    .main-header, .main-header *, 
    .stButton > button, .stButton > button *,
    .stDownloadButton > button, .stDownloadButton > button * {
        color: white !important;
    }
    
    p, span, div, label, h1, h2, h3, h4, h5, h6 {
        color: #FFFFFF !important;
    }
    
    div[data-testid="stExpander"] * {
        color: #FFFFFF !important;
    }
    
    .upload-card * {
        color: #FFFFFF !important;
    }
    
    label {
        color: #FFFFFF !important;
    }
    
    /* Dataframe text */
    .dataframe, .dataframe * {
        color: #000000 !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>📚 School Timetable Scheduler</h1>
    <p>✨ Intelligent Scheduling System ✨</p>
</div>
""", unsafe_allow_html=True)

st.divider()

st.markdown('<div class="step-header"><h2>📤 Step 1: Upload School Data</h2></div>', unsafe_allow_html=True)

st.markdown("""
<div class="info-box">
    <strong>📝 Instructions:</strong> Upload CSV files containing your school's courses, teachers, and rooms data.
    You can use the sample files in the <code>data/</code> folder or create your own.
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="upload-card">', unsafe_allow_html=True)
    st.markdown("### 📚 Courses Data")
    courses_file = st.file_uploader("Upload courses.csv", type=['csv'], key="courses", label_visibility="collapsed")
    st.markdown('<p class="caption">📋 course_id, course_name, teacher, hours, preferred_days</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
with col2:
    st.markdown('<div class="upload-card">', unsafe_allow_html=True)
    st.markdown("### 👨‍🏫 Teachers Data")
    teachers_file = st.file_uploader("Upload teachers.csv", type=['csv'], key="teachers", label_visibility="collapsed")
    st.markdown('<p class="caption">👤 teacher_id, name, unavailable_slots</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
with col3:
    st.markdown('<div class="upload-card">', unsafe_allow_html=True)
    st.markdown("### 🏫 Rooms Data")
    rooms_file = st.file_uploader("Upload rooms.csv", type=['csv'], key="rooms", label_visibility="collapsed")
    st.markdown('<p class="caption">🚪 room_id, capacity, type</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")

# Multi-section mode toggle
use_multi_section = st.checkbox("🎓 Enable Multi-Section Mode (7 Sections: A-G)", value=False)

# Initialize file variables
sections_file = None
course_sections_file = None
courses_df = None
teachers_df = None
rooms_df = None

if use_multi_section:
    st.markdown("""
    <div class="info-box">
        <strong>📚 Multi-Section Mode:</strong> This mode creates timetables for 7 sections (A-G) with the same subjects.
        Teachers will be optimized across sections with vacant periods included.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="upload-card">', unsafe_allow_html=True)
        st.markdown("### 📑 Sections Data")
        sections_file = st.file_uploader("Upload sections.csv", type=['csv'], key="sections_upload", label_visibility="collapsed")
        st.markdown('<p class="caption">📋 section_id, section_name, grade, strength</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="upload-card">', unsafe_allow_html=True)
        st.markdown("### 📚 Course Sections Data")
        course_sections_file = st.file_uploader("Upload course_sections.csv", type=['csv'], key="course_sections_upload", label_visibility="collapsed")
        st.markdown('<p class="caption">📖 course_id, course_name, periods_per_week, teacher</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

if courses_file or teachers_file or rooms_file:
    st.markdown("---")
    st.markdown("### 👀 Preview Uploaded Data")
    
    preview_cols = st.columns(3)
    
    if courses_file:
        courses_df = pd.read_csv(courses_file)
        with preview_cols[0]:
            with st.expander(f"📋 Courses ({len(courses_df)} items)", expanded=False):
                st.dataframe(courses_df, use_container_width=True, height=250)

    if teachers_file:
        teachers_df = pd.read_csv(teachers_file)
        with preview_cols[1]:
            with st.expander(f"👨‍🏫 Teachers ({len(teachers_df)} items)", expanded=False):
                st.dataframe(teachers_df, use_container_width=True, height=250)

    if rooms_file:
        rooms_df = pd.read_csv(rooms_file)
        with preview_cols[2]:
            with st.expander(f"🏫 Rooms ({len(rooms_df)} items)", expanded=False):
                st.dataframe(rooms_df, use_container_width=True, height=250)

st.divider()

def validate_courses(df):
    required = ['course_id', 'teacher', 'hours', 'preferred_days', 'even_period_only']
    return all(col in df.columns for col in required)

def validate_teachers(df):
    required = ['teacher_id', 'unavailable_slots']
    return all(col in df.columns for col in required)

def validate_rooms(df):
    required = ['room_id']
    return all(col in df.columns for col in required)

def parse_courses(df):
    courses = []
    for _, row in df.iterrows():
        preferred_days = []
        if pd.notna(row['preferred_days']) and str(row['preferred_days']).strip():
            preferred_days = [int(d) for d in str(row['preferred_days']).strip('"').split()]
        
        courses.append({
            'course_id': row['course_id'],
            'course_name': row.get('course_name', row['course_id']),
            'teacher': row['teacher'],
            'hours': int(row['hours']),
            'preferred_days': preferred_days,
            'even_period_only': str(row['even_period_only']).lower() == 'yes'
        })
    return courses

def parse_teachers(df):
    teacher_busy = {}
    for _, row in df.iterrows():
        teacher_id = row['teacher_id']
        unavailable = set()
        if pd.notna(row['unavailable_slots']) and str(row['unavailable_slots']).strip():
            unavailable = {int(s) for s in str(row['unavailable_slots']).strip('"').split()}
        teacher_busy[teacher_id] = unavailable
    return teacher_busy

def parse_rooms(df):
    room_busy = {}
    for _, row in df.iterrows():
        room_busy[row['room_id']] = set()
    return room_busy

def format_timetable(schedule, courses_data, teachers_df):
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    
    # Create course lookup
    course_lookup = {c['course_id']: c for c in courses_data}
    
    # Create teacher name lookup
    teacher_lookup = {}
    for _, row in teachers_df.iterrows():
        teacher_lookup[row['teacher_id']] = row['name']
    
    timetable_data = []
    for slot in sorted(schedule.keys()):
        day = slot_to_day(slot)
        period = slot_to_period(slot)
        course_id = schedule[slot]
        
        course_info = course_lookup.get(course_id, {})
        time_info = get_time_slot_info(period)
        teacher_id = course_info.get('teacher', 'N/A')
        teacher_name = teacher_lookup.get(teacher_id, teacher_id)
        
        timetable_data.append({
            'Slot': slot,
            'Day': day_names[day],
            'Period': period,
            'Time': f"{time_info['start']} - {time_info['end']}",
            'Course': course_id,
            'Course Name': course_info.get('course_name', course_id),
            'Teacher': teacher_name
        })
    
    return pd.DataFrame(timetable_data)

def format_student_timetable(schedule, courses_data, teachers_df):
    """Format timetable for students - shows courses with teachers and timings"""
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    course_lookup = {c['course_id']: c for c in courses_data}
    
    # Create teacher name lookup
    teacher_lookup = {}
    for _, row in teachers_df.iterrows():
        teacher_lookup[row['teacher_id']] = row['name']
    
    student_data = []
    for day_idx in range(5):  # Monday to Friday
        for period in range(8):  # 8 periods per day (including lunch)
            slot = day_idx * 8 + period
            time_info = get_time_slot_info(period)
            
            # Handle lunch period
            if period == 4:
                student_data.append({
                    'Day': day_names[day_idx],
                    'Period': period,
                    'Time': f"{time_info['start']} - {time_info['end']}",
                    'Subject': '🍽️ LUNCH BREAK',
                    'Teacher': '-',
                    'Course Code': '-'
                })
            elif slot in schedule:
                course_id = schedule[slot]
                course_info = course_lookup.get(course_id, {})
                teacher_id = course_info.get('teacher', 'N/A')
                teacher_name = teacher_lookup.get(teacher_id, teacher_id)
                
                student_data.append({
                    'Day': day_names[day_idx],
                    'Period': period,
                    'Time': f"{time_info['start']} - {time_info['end']}",
                    'Subject': course_info.get('course_name', course_id),
                    'Teacher': teacher_name,
                    'Course Code': course_id
                })
            else:
                student_data.append({
                    'Day': day_names[day_idx],
                    'Period': period,
                    'Time': f"{time_info['start']} - {time_info['end']}",
                    'Subject': 'Free Period',
                    'Teacher': '-',
                    'Course Code': '-'
                })
    
    return pd.DataFrame(student_data)

def format_teacher_timetable(schedule, courses_data, teachers_df):
    """Format timetable for teachers - shows what each teacher teaches when with timings"""
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
    course_lookup = {c['course_id']: c for c in courses_data}
    
    # Get all unique teachers
    teachers = teachers_df['teacher_id'].unique()
    
    teacher_schedules = {}
    for teacher_id in teachers:
        teacher_name = teachers_df[teachers_df['teacher_id'] == teacher_id]['name'].values[0]
        teacher_slots = []
        
        for day_idx in range(5):
            for period in range(8):
                # Skip lunch period for teachers too
                if period == 4:
                    continue
                    
                slot = day_idx * 8 + period
                if slot in schedule:
                    course_id = schedule[slot]
                    course_info = course_lookup.get(course_id, {})
                    if course_info.get('teacher') == teacher_id:
                        time_info = get_time_slot_info(period)
                        teacher_slots.append({
                            'Teacher ID': teacher_id,
                            'Teacher Name': teacher_name,
                            'Day': day_names[day_idx],
                            'Period': period,
                            'Time': f"{time_info['start']} - {time_info['end']}",
                            'Subject': course_info.get('course_name', course_id),
                            'Course Code': course_id
                        })
        
        if teacher_slots:
            teacher_schedules[teacher_id] = teacher_slots
    
    # Combine all teacher schedules
    all_teacher_data = []
    for teacher_id, slots in teacher_schedules.items():
        all_teacher_data.extend(slots)
    
    return pd.DataFrame(all_teacher_data) if all_teacher_data else pd.DataFrame()

# Check if we have required files based on mode
can_generate = False

if use_multi_section:
    # Check if multi-section files are uploaded
    if (sections_file is not None and 
        course_sections_file is not None and
        teachers_df is not None and 
        rooms_df is not None):
        can_generate = True
    
    # Show preview for multi-section files
    if sections_file is not None or course_sections_file is not None:
        st.markdown("---")
        st.markdown("### 👀 Preview Multi-Section Data")
        
        preview_cols = st.columns(2)
        
        if sections_file is not None:
            try:
                sections_file.seek(0)  # Reset file pointer
                sections_preview_df = pd.read_csv(sections_file)
                with preview_cols[0]:
                    with st.expander(f"📑 Sections ({len(sections_preview_df)} items)", expanded=False):
                        st.dataframe(sections_preview_df, use_container_width=True, height=250)
            except Exception as e:
                with preview_cols[0]:
                    st.error(f"Error reading sections file: {str(e)}")
        
        if course_sections_file is not None:
            try:
                course_sections_file.seek(0)  # Reset file pointer
                course_sections_preview_df = pd.read_csv(course_sections_file)
                with preview_cols[1]:
                    with st.expander(f"📚 Course Sections ({len(course_sections_preview_df)} items)", expanded=False):
                        st.dataframe(course_sections_preview_df, use_container_width=True, height=250)
            except Exception as e:
                with preview_cols[1]:
                    st.error(f"Error reading course sections file: {str(e)}")
else:
    if courses_df is not None and teachers_df is not None and rooms_df is not None:
        can_generate = True

if can_generate:
    st.divider()
    st.markdown('<div class="step-header"><h2>⚙️ Step 2: Generate Timetable</h2></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        button_label = "🚀 Generate Multi-Section Timetable" if use_multi_section else "🚀 Generate School Timetable"
        if st.button(button_label, type="primary", use_container_width=True):
            if use_multi_section:
                # Multi-section mode
                with st.spinner("Generating multi-section timetable..."):
                    try:
                        # Reset file pointers to beginning
                        sections_file.seek(0)
                        course_sections_file.seek(0)
                        
                        sections_df = pd.read_csv(sections_file)
                        course_sections_df = pd.read_csv(course_sections_file)
                        
                        # Parse data
                        sections = sections_df.to_dict('records')
                        courses_multi = []
                        for _, row in course_sections_df.iterrows():
                            preferred_days = []
                            if pd.notna(row.get('preferred_days')) and str(row['preferred_days']).strip():
                                preferred_days = [int(d) for d in str(row['preferred_days']).strip('"').split()]
                            
                            # Parse teachers (can be multiple)
                            teachers_str = str(row.get('teachers', row.get('teacher', '')))
                            teachers_list = [t.strip() for t in teachers_str.strip('"').split()]
                            
                            courses_multi.append({
                                'course_id': row['course_id'],
                                'course_name': row['course_name'],
                                'periods_per_week': int(row['periods_per_week']),
                                'teachers': teachers_list,  # List of teachers
                                'preferred_days': preferred_days,
                                'even_period_only': str(row.get('even_period_only', 'no')).lower() == 'yes'
                            })
                        
                        teacher_busy = parse_teachers(teachers_df)
                        room_busy = parse_rooms(rooms_df)
                        
                        section_schedules, teacher_daily_load = schedule_multi_section(
                            courses_multi, sections, teacher_busy, room_busy
                        )
                        
                        if not section_schedules or all(not schedule for schedule in section_schedules.values()):
                            st.warning("⚠️ No valid schedule could be generated.")
                        else:
                            st.markdown("""
                            <div class="success-box">
                                <h3>✅ Multi-Section Timetable Generated Successfully!</h3>
                                <p>Timetables created for all 7 sections with optimized teacher schedules.</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            st.session_state['multi_section_mode'] = True
                            st.session_state['section_schedules'] = section_schedules
                            st.session_state['sections'] = sections
                            st.session_state['courses_data'] = courses_multi
                            st.session_state['teachers_df'] = teachers_df
                            st.session_state['teacher_daily_load'] = teacher_daily_load
                    
                    except Exception as e:
                        st.error(f"❌ Error generating timetable: {str(e)}")
                        import traceback
                        st.code(traceback.format_exc())
            else:
                # Single section mode
                if not validate_courses(courses_df):
                    st.error("❌ Invalid courses.csv format. Required columns: course_id, teacher, hours, preferred_days, even_period_only")
                elif not validate_teachers(teachers_df):
                    st.error("❌ Invalid teachers.csv format. Required columns: teacher_id, unavailable_slots")
                elif not validate_rooms(rooms_df):
                    st.error("❌ Invalid rooms.csv format. Required columns: room_id")
                else:
                    with st.spinner("Generating timetable..."):
                        try:
                            courses = parse_courses(courses_df)
                            teacher_busy = parse_teachers(teachers_df)
                            room_busy = parse_rooms(rooms_df)
                            
                            schedule = schedule_courses(courses, teacher_busy, room_busy)
                            
                            if not schedule:
                                st.warning("⚠️ No valid schedule could be generated with the given constraints.")
                            else:
                                st.markdown("""
                                <div class="success-box">
                                    <h3>✅ Timetable Generated Successfully!</h3>
                                    <p>Your school timetable has been created.</p>
                                </div>
                                """, unsafe_allow_html=True)
                                
                                st.session_state['multi_section_mode'] = False
                                st.session_state['schedule'] = schedule
                                st.session_state['courses_data'] = courses
                                st.session_state['teachers_df'] = teachers_df
                                st.session_state['timetable_df'] = format_timetable(schedule, courses, teachers_df)
                                st.session_state['student_timetable_df'] = format_student_timetable(schedule, courses, teachers_df)
                                st.session_state['teacher_timetable_df'] = format_teacher_timetable(schedule, courses, teachers_df)
                        
                        except Exception as e:
                            st.error(f"❌ Error generating timetable: {str(e)}")

if 'timetable_df' in st.session_state or 'section_schedules' in st.session_state:
    st.divider()
    st.markdown('<div class="step-header"><h2>📊 Step 3: View Timetables</h2></div>', unsafe_allow_html=True)
    
    # Check if multi-section mode
    is_multi_section = st.session_state.get('multi_section_mode', False)
    
    if is_multi_section:
        # Multi-section timetable options
        timetable_type = st.radio(
            "Select Timetable Type:",
            ["🎓 Section Timetable", "👨‍🏫 Teacher Timetable", "📊 Teacher Workload"],
            horizontal=True
        )
    else:
        # Single section timetable options
        timetable_type = st.radio(
            "Select Timetable Type:",
            ["👨‍🎓 Student Timetable", "👨‍🏫 Teacher Timetable", "📋 Master Schedule"],
            horizontal=True
        )
    
    st.markdown("---")
    
    # Multi-section mode displays
    if is_multi_section:
        if timetable_type == "🎓 Section Timetable":
            st.markdown("### 🎓 Section Timetable")
            st.markdown("*View timetable for each section (A-G)*")
            
            sections = st.session_state['sections']
            section_schedules = st.session_state['section_schedules']
            teachers_df = st.session_state['teachers_df']
            
            # Section selector
            section_names = [s['section_name'] for s in sections]
            selected_section_name = st.selectbox("Select Section:", section_names, key="view_section_selector")
            
            # Find selected section
            selected_section = next(s for s in sections if s['section_name'] == selected_section_name)
            section_id = selected_section['section_id']
            
            # Format and display timetable
            section_df = format_section_timetable(section_schedules, section_id, teachers_df)
            
            # Statistics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("📚 Total Classes", len(section_df[section_df['Subject'] != 'Free Period']) - 5)  # Exclude lunch
            with col2:
                st.metric("🎯 Subjects", section_df[section_df['Subject'] != 'Free Period']['Subject'].nunique() - 1)
            with col3:
                st.metric("👨‍🏫 Teachers", section_df[section_df['Teacher'] != '-']['Teacher'].nunique())
            with col4:
                st.metric("🆓 Free Periods", len(section_df[section_df['Subject'] == 'Free Period']))
            
            st.dataframe(section_df, use_container_width=True, hide_index=True, height=400)
            
            # Day-wise view
            with st.expander(f"📅 {selected_section_name} Day-wise Schedule"):
                for day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']:
                    st.markdown(f"**{day}**")
                    day_schedule = section_df[section_df['Day'] == day][['Period', 'Time', 'Subject', 'Teacher']]
                    st.dataframe(day_schedule, use_container_width=True, hide_index=True)
                    st.markdown("---")
        
        elif timetable_type == "👨‍🏫 Teacher Timetable":
            st.markdown("### 👨‍🏫 Teacher Timetable (Multi-Section)")
            st.markdown("*View teacher schedules across all sections*")
            
            section_schedules = st.session_state['section_schedules']
            teachers_df = st.session_state['teachers_df']
            
            teacher_df = format_multi_section_teacher_timetable(section_schedules, teachers_df)
            
            if not teacher_df.empty:
                # Statistics
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("👨‍🏫 Total Teachers", teacher_df['Teacher ID'].nunique())
                with col2:
                    st.metric("📚 Total Classes", len(teacher_df))
                with col3:
                    st.metric("🎓 Sections Covered", teacher_df['Section'].nunique())
                with col4:
                    avg_classes = len(teacher_df) / teacher_df['Teacher ID'].nunique()
                    st.metric("📊 Avg Classes/Teacher", f"{avg_classes:.1f}")
                
                # Teacher filter
                teacher_names = sorted(teacher_df['Teacher Name'].unique().tolist())
                selected_teacher = st.selectbox("👤 Select Teacher:", ["All Teachers"] + teacher_names, key="multi_teacher_filter")
                
                if selected_teacher != "All Teachers":
                    filtered_df = teacher_df[teacher_df['Teacher Name'] == selected_teacher]
                    st.markdown(f"#### Schedule for {selected_teacher}")
                    st.dataframe(filtered_df[['Section', 'Day', 'Period', 'Time', 'Subject']], 
                               use_container_width=True, hide_index=True, height=400)
                else:
                    st.dataframe(teacher_df, use_container_width=True, hide_index=True, height=400)
        
        elif timetable_type == "📊 Teacher Workload":
            st.markdown("### 📊 Teacher Workload & Vacant Periods")
            st.markdown("*View teacher workload distribution and vacant periods*")
            
            section_schedules = st.session_state['section_schedules']
            teachers_df = st.session_state['teachers_df']
            
            workload_df = calculate_teacher_vacant_periods(section_schedules, teachers_df)
            
            if not workload_df.empty:
                # Overall statistics
                col1, col2, col3 = st.columns(3)
                with col1:
                    total_classes = workload_df['Classes'].sum()
                    st.metric("📚 Total Classes/Week", total_classes)
                with col2:
                    total_vacant = workload_df['Vacant Periods'].sum()
                    st.metric("🆓 Total Vacant Periods", total_vacant)
                with col3:
                    avg_load = workload_df.groupby('Teacher ID')['Classes'].sum().mean()
                    st.metric("📊 Avg Load/Teacher", f"{avg_load:.1f}")
                
                # Teacher filter
                teacher_names = sorted(workload_df['Teacher Name'].unique().tolist())
                selected_teacher = st.selectbox("👤 Select Teacher:", ["All Teachers"] + teacher_names, key="workload_teacher_filter")
                
                if selected_teacher != "All Teachers":
                    filtered_df = workload_df[workload_df['Teacher Name'] == selected_teacher]
                    st.markdown(f"#### Workload for {selected_teacher}")
                    
                    # Summary
                    total_classes_teacher = filtered_df['Classes'].sum()
                    total_vacant_teacher = filtered_df['Vacant Periods'].sum()
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.metric("📚 Weekly Classes", total_classes_teacher)
                    with col2:
                        st.metric("🆓 Weekly Vacant Periods", total_vacant_teacher)
                    
                    st.dataframe(filtered_df[['Day', 'Classes', 'Vacant Periods', 'Vacant Times']], 
                               use_container_width=True, hide_index=True)
                else:
                    st.dataframe(workload_df, use_container_width=True, hide_index=True, height=400)
    
    # Single section mode displays
    elif timetable_type == "👨‍🎓 Student Timetable":
        st.markdown("### 👨‍🎓 Student Timetable")
        st.markdown("*This shows the complete weekly schedule with subjects and assigned teachers*")
        
        student_df = st.session_state['student_timetable_df']
        
        # Statistics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("📚 Total Classes", len(student_df[student_df['Subject'] != 'Free Period']))
        with col2:
            st.metric("🎯 Subjects", student_df[student_df['Subject'] != 'Free Period']['Subject'].nunique())
        with col3:
            st.metric("👨‍🏫 Teachers", student_df[student_df['Teacher'] != '-']['Teacher'].nunique())
        with col4:
            st.metric("🆓 Free Periods", len(student_df[student_df['Subject'] == 'Free Period']))
        
        # Filters
        col1, col2 = st.columns(2)
        with col1:
            selected_day = st.selectbox("🗓️ Filter by Day", ["All Days"] + sorted(student_df['Day'].unique().tolist()), key="student_day_filter")
        with col2:
            subjects = ["All Subjects"] + sorted(student_df[student_df['Subject'] != 'Free Period']['Subject'].unique().tolist())
            selected_subject = st.selectbox("📚 Filter by Subject", subjects, key="student_subject_filter")
        
        filtered_student_df = student_df.copy()
        if selected_day != "All Days":
            filtered_student_df = filtered_student_df[filtered_student_df['Day'] == selected_day]
        if selected_subject != "All Subjects":
            filtered_student_df = filtered_student_df[filtered_student_df['Subject'] == selected_subject]
        
        st.dataframe(filtered_student_df, use_container_width=True, hide_index=True, height=400)
        
        # Day-wise view
        with st.expander("📅 Day-wise Schedule View"):
            for day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']:
                st.markdown(f"**{day}**")
                day_schedule = student_df[student_df['Day'] == day][['Period', 'Subject', 'Teacher']]
                st.dataframe(day_schedule, use_container_width=True, hide_index=True)
                st.markdown("---")
    
    elif timetable_type == "👨‍🏫 Teacher Timetable":
        st.markdown("### 👨‍🏫 Teacher Timetable")
        st.markdown("*This shows each teacher's schedule with their assigned classes*")
        
        teacher_df = st.session_state['teacher_timetable_df']
        
        if not teacher_df.empty:
            # Statistics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("👨‍🏫 Total Teachers", teacher_df['Teacher ID'].nunique())
            with col2:
                st.metric("📚 Total Classes", len(teacher_df))
            with col3:
                st.metric("🎯 Subjects Taught", teacher_df['Subject'].nunique())
            with col4:
                avg_classes = len(teacher_df) / teacher_df['Teacher ID'].nunique()
                st.metric("📊 Avg Classes/Teacher", f"{avg_classes:.1f}")
            
            st.markdown("---")
            
            # Teacher selection with two options
            col1, col2 = st.columns([2, 1])
            with col1:
                # Option 1: Select by Teacher Name
                teacher_names = sorted(teacher_df['Teacher Name'].unique().tolist())
                selected_teacher_name = st.selectbox("👤 Select Teacher by Name", ["All Teachers"] + teacher_names, key="single_teacher_name_filter")
            
            with col2:
                # Option 2: Select by Teacher ID
                teacher_ids = sorted(teacher_df['Teacher ID'].unique().tolist())
                selected_teacher_id = st.selectbox("🆔 Or by Teacher ID", ["All"] + teacher_ids, key="single_teacher_id_filter")
            
            # Filter based on selection
            if selected_teacher_name != "All Teachers":
                teacher_schedule = teacher_df[teacher_df['Teacher Name'] == selected_teacher_name]
                teacher_id = teacher_schedule['Teacher ID'].iloc[0]
                
                st.markdown(f"#### 📋 Schedule for {selected_teacher_name} ({teacher_id})")
                
                # Show statistics for this teacher
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("📚 Total Classes", len(teacher_schedule))
                with col2:
                    st.metric("🎯 Subjects", teacher_schedule['Subject'].nunique())
                with col3:
                    st.metric("📅 Days Teaching", teacher_schedule['Day'].nunique())
                
                st.dataframe(teacher_schedule[['Day', 'Period', 'Time', 'Subject', 'Course Code']], 
                           use_container_width=True, hide_index=True, height=400)
                
                # Day-wise view for selected teacher
                with st.expander(f"📅 {selected_teacher_name}'s Day-wise Schedule"):
                    for day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']:
                        day_classes = teacher_schedule[teacher_schedule['Day'] == day]
                        if not day_classes.empty:
                            st.markdown(f"**{day}**")
                            st.dataframe(day_classes[['Period', 'Time', 'Subject', 'Course Code']], 
                                       use_container_width=True, hide_index=True)
                        else:
                            st.markdown(f"**{day}** - No classes scheduled")
                        st.markdown("---")
                        
            elif selected_teacher_id != "All":
                teacher_schedule = teacher_df[teacher_df['Teacher ID'] == selected_teacher_id]
                teacher_name = teacher_schedule['Teacher Name'].iloc[0]
                
                st.markdown(f"#### 📋 Schedule for {teacher_name} ({selected_teacher_id})")
                
                # Show statistics for this teacher
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("📚 Total Classes", len(teacher_schedule))
                with col2:
                    st.metric("🎯 Subjects", teacher_schedule['Subject'].nunique())
                with col3:
                    st.metric("📅 Days Teaching", teacher_schedule['Day'].nunique())
                
                st.dataframe(teacher_schedule[['Day', 'Period', 'Time', 'Subject', 'Course Code']], 
                           use_container_width=True, hide_index=True, height=400)
                
                # Day-wise view for selected teacher
                with st.expander(f"📅 {teacher_name}'s Day-wise Schedule"):
                    for day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']:
                        day_classes = teacher_schedule[teacher_schedule['Day'] == day]
                        if not day_classes.empty:
                            st.markdown(f"**{day}**")
                            st.dataframe(day_classes[['Period', 'Time', 'Subject', 'Course Code']], 
                                       use_container_width=True, hide_index=True)
                        else:
                            st.markdown(f"**{day}** - No classes scheduled")
                        st.markdown("---")
            else:
                # Show all teachers
                st.markdown("#### 📋 All Teachers Schedule")
                st.dataframe(teacher_df, use_container_width=True, hide_index=True, height=400)
        else:
            st.warning("No teacher schedule data available.")
    
    else:  # Master Schedule
        st.markdown("### 📋 Master Schedule")
        st.markdown("*Complete institutional view of all courses*")
        
        timetable_df = st.session_state['timetable_df']
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("📅 Total Slots", len(timetable_df))
        with col2:
            st.metric("📚 Unique Courses", timetable_df['Course'].nunique())
        with col3:
            st.metric("📆 Days Covered", timetable_df['Day'].nunique())
        with col4:
            st.metric("⏰ Periods Used", timetable_df['Period'].nunique())
        
        col1, col2, col3 = st.columns([2, 2, 1])
        with col1:
            selected_day = st.selectbox("🗓️ Filter by Day", ["All Days"] + sorted(timetable_df['Day'].unique().tolist()), key="master_day_filter")
        with col2:
            selected_course = st.selectbox("📚 Filter by Course", ["All Courses"] + sorted(timetable_df['Course'].unique().tolist()), key="master_course_filter")
        with col3:
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("🔄 Reset Filters"):
                st.rerun()
        
        filtered_df = timetable_df.copy()
        if selected_day != "All Days":
            filtered_df = filtered_df[filtered_df['Day'] == selected_day]
        if selected_course != "All Courses":
            filtered_df = filtered_df[filtered_df['Course'] == selected_course]
        
        st.dataframe(filtered_df, use_container_width=True, hide_index=True, height=400)
    
    st.divider()
    st.markdown('<div class="step-header"><h2>💾 Step 4: Export Timetables</h2></div>', unsafe_allow_html=True)
    
    st.markdown("Download your generated timetables in your preferred format:")
    
    # Check if multi-section mode
    is_multi_section = st.session_state.get('multi_section_mode', False)
    
    # Export type selection based on mode
    if is_multi_section:
        export_options = ["Section Timetable", "Teacher Timetable", "Teacher Workload"]
        export_type = st.selectbox("Select timetable to export:", export_options, key="multi_export_type")
        
        # Get the appropriate dataframe
        if export_type == "Section Timetable":
            # For section timetable, we need to select which section
            sections = st.session_state.get('sections', [])
            if sections:
                section_names = [s['section_name'] for s in sections]
                selected_section_name = st.selectbox("Select Section:", section_names, key="export_section_selector")
                selected_section = next(s for s in sections if s['section_name'] == selected_section_name)
                section_id = selected_section['section_id']
                
                section_schedules = st.session_state['section_schedules']
                teachers_df = st.session_state['teachers_df']
                export_df = format_section_timetable(section_schedules, section_id, teachers_df)
                file_prefix = f"section_{section_id}_timetable"
            else:
                st.error("No sections data available")
                export_df = pd.DataFrame()
                file_prefix = "error"
        elif export_type == "Teacher Timetable":
            section_schedules = st.session_state['section_schedules']
            teachers_df = st.session_state['teachers_df']
            export_df = format_multi_section_teacher_timetable(section_schedules, teachers_df)
            file_prefix = "multi_section_teacher_timetable"
        else:  # Teacher Workload
            section_schedules = st.session_state['section_schedules']
            teachers_df = st.session_state['teachers_df']
            export_df = calculate_teacher_vacant_periods(section_schedules, teachers_df)
            file_prefix = "teacher_workload"
    else:
        # Single section mode
        export_options = ["Student Timetable", "Teacher Timetable", "Master Schedule"]
        export_type = st.selectbox("Select timetable to export:", export_options, key="single_export_type")
        
        if export_type == "Student Timetable":
            export_df = st.session_state.get('student_timetable_df', pd.DataFrame())
            file_prefix = "student_timetable"
        elif export_type == "Teacher Timetable":
            export_df = st.session_state.get('teacher_timetable_df', pd.DataFrame())
            file_prefix = "teacher_timetable"
        else:
            export_df = st.session_state.get('timetable_df', pd.DataFrame())
            file_prefix = "master_schedule"
    
    # Check if export_df is valid
    if export_df.empty:
        st.warning("⚠️ No data available to export. Please generate a timetable first.")
    else:
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            csv = export_df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"{file_prefix}.csv",
                mime="text/csv",
                use_container_width=True
            )
    
        with col2:
            html = export_df.to_html(index=False, classes='timetable')
            title = export_type
            html_full = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>{title}</title>
                <style>
                    body {{
                        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                        margin: 20px;
                        background-color: #f5f5f5;
                    }}
                    h1 {{
                        color: #333;
                        text-align: center;
                        padding: 20px;
                        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
                        color: white;
                        border-radius: 10px;
                    }}
                    .timetable {{
                        border-collapse: collapse;
                        width: 100%;
                        background-color: white;
                        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                        margin-top: 20px;
                    }}
                    .timetable th, .timetable td {{
                        border: 1px solid #ddd;
                        padding: 12px;
                        text-align: left;
                    }}
                    .timetable th {{
                        background-color: #667eea;
                        color: white;
                        font-weight: bold;
                    }}
                    .timetable tr:nth-child(even) {{
                        background-color: #f9f9f9;
                    }}
                    .timetable tr:hover {{
                        background-color: #f0f0f0;
                    }}
                    .footer {{
                        text-align: center;
                        margin-top: 30px;
                        color: #666;
                        font-size: 0.9rem;
                    }}
                </style>
            </head>
            <body>
                <h1>📚 {title}</h1>
                {html}
                <div class="footer">
                    <p>Generated using School Timetable Scheduler</p>
                </div>
            </body>
            </html>
            """
            st.download_button(
                label="📥 Download HTML",
                data=html_full,
                file_name=f"{file_prefix}.html",
                mime="text/html",
                use_container_width=True
            )
        
        with col3:
            text_output = f"{export_type.upper()}\n" + "="*50 + "\n\n"
            for _, row in export_df.iterrows():
                text_output += " | ".join([f"{col}: {row[col]}" for col in export_df.columns])
                text_output += "\n"
            text_output += "\n" + "="*50
            
            st.download_button(
                label="📥 Download TXT",
                data=text_output,
                file_name=f"{file_prefix}.txt",
                mime="text/plain",
                use_container_width=True
            )

# 📚 School Timetable Scheduler

An intelligent timetable scheduling system using **Modular Arithmetic** and **Constraint Satisfaction** algorithms. Built as a Discrete Mathematics project demonstrating practical applications of Number Theory.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🎯 Features

- **Automated Scheduling**: Generates conflict-free timetables for schools
- **Multi-Section Support**: Handles 7 sections (A-G) with optimized teacher distribution
- **Smart Constraints**: 
  - Teacher availability management
  - Preferred days for subjects
  - Even period constraints (for labs)
  - Balanced workload distribution
- **Interactive Web UI**: Beautiful Streamlit interface
- **Export Options**: Download as CSV, HTML, or TXT
- **Teacher Workload Analysis**: Track vacant periods and class distribution

## 🔢 Mathematical Concepts

This project implements:

1. **Division Algorithm**: Converting slot numbers to day/period
   ```
   slot = 17 → day = 17 ÷ 7 = 2 (Wednesday), period = 17 mod 7 = 3
   ```

2. **Modular Arithmetic**: Even period validation, day calculations
   ```
   period ≡ 0 (mod 2) → Even periods only
   ```

3. **Linear Congruence**: Slot calculation from day and period
   ```
   slot = 7 × day + period
   ```

4. **Constraint Satisfaction Problem (CSP)**: Multi-constraint optimization

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/timetable-scheduler.git
cd timetable-scheduler

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Run the Application

**Web Interface (Recommended):**
```bash
streamlit run streamlit_app/app.py
```

**Command Line:**
```bash
python app.py
```

## 📁 Project Structure

```
timetable-scheduler/
├── app.py                          # CLI version
├── streamlit_app/
│   └── app.py                      # Web UI
├── src/
│   ├── scheduler.py                # Main scheduling algorithm
│   ├── multi_section_scheduler.py  # Multi-section support
│   ├── constraint_engine.py        # Constraint validation
│   ├── time_utils.py               # Time slot utilities
│   └── multi_section_display.py    # Display formatting
├── data/
│   ├── courses.csv                 # Course information
│   ├── teachers.csv                # Teacher data
│   ├── rooms.csv                   # Room data
│   ├── sections.csv                # Section data (multi-section)
│   └── course_sections.csv         # Course-section mapping
├── MATHEMATICAL_EXPLANATION.md     # Detailed math concepts
├── VIVA_PREPARATION.md             # Viva questions & answers
└── requirements.txt                # Python dependencies
```

## 📊 Data Format

### courses.csv
```csv
course_id,course_name,teacher,hours,preferred_days,even_period_only
MATH,Mathematics,T1,5,"0 1 2 3 4",no
PHY_LAB,Physics Lab,T2,2,"1 3",yes
```

### teachers.csv
```csv
teacher_id,name,unavailable_slots
T1,Rajesh Kumar,""
T2,Priya Sharma,"10 15"
```

### rooms.csv
```csv
room_id,capacity,type
R1,60,Theory
R2,30,Lab
```

## 🎓 Usage Examples

### Single Section Mode
1. Upload courses.csv, teachers.csv, and rooms.csv
2. Click "Generate School Timetable"
3. View student/teacher timetables
4. Export as needed

### Multi-Section Mode
1. Enable "Multi-Section Mode"
2. Upload all 5 CSV files
3. Click "Generate Multi-Section Timetable"
4. View section-wise or teacher-wise schedules
5. Analyze teacher workload

## 🧮 Algorithm

**Greedy Algorithm with Constraint Checking:**

1. Sort courses by hours (descending)
2. For each course:
   - Find valid time slots
   - Check all constraints
   - Assign to first valid slot
   - Update busy schedules
3. Optimize for balanced distribution

**Time Complexity:** O(n) where n = number of courses  
**Space Complexity:** O(n)

## 🎯 Constraints Handled

- ✅ Teacher availability (no conflicts)
- ✅ Room availability (no double booking)
- ✅ Preferred days for subjects
- ✅ Even period requirements (labs)
- ✅ Maximum 2 periods per subject per day
- ✅ Balanced teacher workload (max 6 classes/day)
- ✅ Lunch break (Period 4) automatically excluded

## 📈 Key Highlights

- **35 Time Slots**: 5 days × 7 periods (excluding lunch)
- **Modular Arithmetic**: Core mathematical foundation
- **CSP Approach**: Multiple constraint satisfaction
- **Round-Robin**: Fair teacher distribution in multi-section
- **Vacant Period Tracking**: Teacher workload optimization

## 🛠️ Technologies Used

- **Python 3.8+**: Core programming language
- **Streamlit**: Web interface framework
- **Pandas**: Data manipulation and CSV handling
- **CSV Module**: File I/O operations

## 📚 Documentation

- **[MATHEMATICAL_EXPLANATION.md](MATHEMATICAL_EXPLANATION.md)**: Detailed mathematical concepts with proofs
- **[VIVA_PREPARATION.md](VIVA_PREPARATION.md)**: Comprehensive viva guide with Q&A
- **[MULTI_SECTION_GUIDE.md](MULTI_SECTION_GUIDE.md)**: Multi-section mode documentation

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Created as a Discrete Mathematics project demonstrating practical applications of Number Theory and Constraint Satisfaction Problems.

## 🙏 Acknowledgments

- Division Algorithm and Modular Arithmetic concepts from Number Theory
- Constraint Satisfaction Problem (CSP) approach
- Greedy algorithm optimization techniques

---

**⭐ If you find this project helpful, please give it a star!**

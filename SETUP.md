# 🚀 Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/timetable-scheduler.git
cd timetable-scheduler
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

**Option A: Web Interface (Recommended)**
```bash
streamlit run streamlit_app/app.py
```
Then open your browser to `http://localhost:8501`

**Option B: Command Line**
```bash
python app.py
```

## Troubleshooting

### Issue: "streamlit: command not found"
**Solution:** Make sure virtual environment is activated and streamlit is installed:
```bash
pip install streamlit
```

### Issue: "ModuleNotFoundError"
**Solution:** Install all dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Virtual environment not activating
**Windows:** Try using PowerShell instead of CMD
**Linux/Mac:** Make sure you have execute permissions

## Data Files

Sample data files are provided in the `data/` folder:
- `courses.csv` - Course information
- `teachers.csv` - Teacher details
- `rooms.csv` - Room information
- `sections.csv` - Section data (for multi-section mode)
- `course_sections.csv` - Course-section mapping

You can modify these files or create your own following the same format.

## Next Steps

1. Start the application
2. Upload your CSV files (or use sample data)
3. Generate timetable
4. View and export results

For detailed documentation, see:
- [README.md](README.md) - Project overview
- [MATHEMATICAL_EXPLANATION.md](MATHEMATICAL_EXPLANATION.md) - Math concepts
- [MULTI_SECTION_GUIDE.md](MULTI_SECTION_GUIDE.md) - Multi-section usage

## Support

If you encounter any issues, please check:
1. Python version (3.8+)
2. All dependencies installed
3. Virtual environment activated
4. CSV files properly formatted

For more help, open an issue on GitHub.

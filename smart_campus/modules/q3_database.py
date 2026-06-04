from flask import Blueprint, render_template, request, current_app, redirect, url_for
import os

database_mod = Blueprint('q3', __name__)

RECORDS_FILE = 'assessment_records.txt'

def get_records_path():
    return os.path.join(current_app.root_path, RECORDS_FILE)

def load_assessment_records():
    """Read, parse, and return data from assessment_records.txt as a list of dictionaries."""
    records = []
    file_path = get_records_path()
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            lines = f.readlines()
            # Skip header if exists or handle directly. Let's assume CSV format:
            # Name,CourseCode,Subj1Name,Subj1Score,Subj2Name,Subj2Score,Subj3Name,Subj3Score,Total,Average,Assessment
            for line in lines:
                parts = line.strip().split(',')
                if len(parts) >= 11:
                    if parts[0] == 'Name':
                        continue # skip header
                    records.append({
                        'Name': parts[0],
                        'CourseCode': parts[1],
                        'Subj1Name': parts[2],
                        'Subj1Score': float(parts[3]),
                        'Subj2Name': parts[4],
                        'Subj2Score': float(parts[5]),
                        'Subj3Name': parts[6],
                        'Subj3Score': float(parts[7]),
                        'Total': float(parts[8]),
                        'Average': float(parts[9]),
                        'Assessment': parts[10]
                    })
    return records

@database_mod.route('/', methods=['GET'])
def index():
    records = load_assessment_records()
    return render_template('database.html', records=records)

@database_mod.route('/data_warehouse', methods=['POST'])
def data_warehouse():
    try:
        student_name = request.form.get('student_name', '').strip()
        course_code = request.form.get('course_code', '').strip()
        
        subj1_name = request.form.get('subj1_name', '').strip()
        subj1_score = float(request.form.get('subj1_score', 0))
        
        subj2_name = request.form.get('subj2_name', '').strip()
        subj2_score = float(request.form.get('subj2_score', 0))
        
        subj3_name = request.form.get('subj3_name', '').strip()
        subj3_score = float(request.form.get('subj3_score', 0))
        
        total = subj1_score + subj2_score + subj3_score
        average = total / 3.0
        
        # Assessment Logic
        if average >= 90:
            assessment = "Excellent"
        elif average >= 75:
            assessment = "Very Good"
        elif average >= 60:
            assessment = "Good"
        elif average >= 40:
            assessment = "Average"
        else:
            assessment = "Needs Improvement"
            
        file_path = get_records_path()
        write_header = not os.path.exists(file_path)
        
        with open(file_path, 'a') as f:
            if write_header:
                f.write("Name,CourseCode,Subj1Name,Subj1Score,Subj2Name,Subj2Score,Subj3Name,Subj3Score,Total,Average,Assessment\n")
            
            row = f"{student_name},{course_code},{subj1_name},{subj1_score},{subj2_name},{subj2_score},{subj3_name},{subj3_score},{total},{average:.2f},{assessment}\n"
            f.write(row)
            
    except ValueError:
        pass # In a real app we'd handle validation errors better
        
    return redirect(url_for('q3.index'))

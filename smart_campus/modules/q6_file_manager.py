from flask import Blueprint, render_template, request, current_app
import os

q6_bp = Blueprint('q6', __name__)

FILE_NAME = "student_records.txt"

@q6_bp.route('/', methods=['GET', 'POST'])
def file_manager():
    messages = []
    report = None
    records_display = []
    
    file_path = os.path.join(current_app.root_path, FILE_NAME)
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'write':
            # Step 1: Write student details to a file
            with open(file_path, "w") as file:
                file.write("ID,Name,Marks\n")
                file.write("101,Arjun,85\n")
                file.write("102,Meera,92\n")
                file.write("103,Ravi,76\n")
                file.write("104,Anita,89\n")
            messages.append("Student records written to file successfully.")
            
        elif action == 'read_process':
            if not os.path.exists(file_path):
                messages.append(f"Error: {FILE_NAME} does not exist. Please write records first.")
            else:
                # Step 2: Read stored records from the file
                with open(file_path, "r") as file:
                    records = file.readlines()
                    
                for record in records:
                    records_display.append(record.strip())
                    
                # Step 3: Process stored data to generate a simple report
                total_students = 0
                total_marks = 0
                highest_marks = -1
                top_student = ""
                
                # Skip header line
                for record in records[1:]:
                    parts = record.strip().split(",")
                    if len(parts) == 3:
                        student_id = parts[0]
                        name = parts[1]
                        marks = int(parts[2])
                        
                        total_students += 1
                        total_marks += marks
                        
                        if marks > highest_marks:
                            highest_marks = marks
                            top_student = name
                            
                if total_students > 0:
                    average_marks = total_marks / total_students
                    report = {
                        'total_students': total_students,
                        'average_marks': round(average_marks, 2),
                        'top_student': top_student,
                        'highest_marks': highest_marks
                    }

    return render_template('file_manager.html', messages=messages, records=records_display, report=report)

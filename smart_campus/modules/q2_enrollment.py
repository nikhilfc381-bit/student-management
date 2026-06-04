from flask import Blueprint, render_template, request

q2_bp = Blueprint('q2', __name__)

@q2_bp.route('/', methods=['GET', 'POST'])
def enrollment():
    courses = []
    error_logs = []
    
    if request.method == 'POST':
        # Simulated sequence of user inputs from the frontend form
        course_names = request.form.getlist('course_name[]')
        credit_values = request.form.getlist('credit[]')
        
        max_courses = 5
        
        # Simulating the while True loop from Lab 2
        i = 0
        while True:
            if len(courses) >= max_courses:
                error_logs.append("Maximum course limit reached!")
                break
                
            if i >= len(course_names):
                break # No more inputs
                
            course_name = course_names[i]
            if course_name.lower() == "done" or not course_name:
                break
                
            credits_str = credit_values[i]
            i += 1
            
            # Validation using if-elif-else
            # Replicating isdigit check. If negative, isdigit() is False.
            if not credits_str.isdigit() and not (credits_str.startswith('-') and credits_str[1:].isdigit()):
                error_logs.append(f"Invalid credit value for {course_name}! Skipping entry...")
                continue
                
            try:
                credits_val = int(credits_str)
            except ValueError:
                error_logs.append(f"Invalid credit value for {course_name}! Skipping entry...")
                continue
                
            if credits_val <= 0:
                error_logs.append(f"Credit must be positive for {course_name}! Skipping entry...")
                continue
                
            courses.append({'name': course_name, 'credits': credits_val})
            
    return render_template('enrollment.html', courses=courses, error_logs=error_logs)

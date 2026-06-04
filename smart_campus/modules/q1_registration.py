from flask import Blueprint, render_template, request

q1_bp = Blueprint('q1', __name__)

@q1_bp.route('/', methods=['GET', 'POST'])
def registration():
    result = None
    if request.method == 'POST':
        student_name = request.form.get('student_name', '')
        try:
            score = float(request.form.get('score', 0))
            
            # Step 2: Grade evaluation exact logic from Lab 1
            if score >= 90 and score <= 100:
                grade = "A"
                remark = "Excellent"
            elif score >= 75:
                grade = "B"
                remark = "Very Good"
            elif score >= 60:
                grade = "C"
                remark = "Good"
            elif score >= 40:
                grade = "D"
                remark = "Average"
            else:
                grade = "F"
                remark = "Needs Improvement"
                
            result = {
                'name': student_name,
                'score': score,
                'grade': grade,
                'remark': remark
            }
        except ValueError:
            result = {'error': 'Invalid score. Please enter a number.'}
            
    return render_template('registration.html', result=result)

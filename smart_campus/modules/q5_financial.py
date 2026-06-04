from flask import Blueprint, render_template, request

q5_bp = Blueprint('q5', __name__)

# Function to calculate total fee (Exact Lab 5 logic)
def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
    total_fee = tuition_fee + hostel_fee + transportation_fee
    return total_fee

@q5_bp.route('/', methods=['GET', 'POST'])
def financial():
    result = None
    if request.method == 'POST':
        try:
            tuition_fee = float(request.form.get('tuition_fee', 0))
            
            # Use optional arguments logic
            kwargs = {}
            hostel_fee_str = request.form.get('hostel_fee')
            transportation_fee_str = request.form.get('transportation_fee')
            
            if hostel_fee_str:
                kwargs['hostel_fee'] = float(hostel_fee_str)
            if transportation_fee_str:
                kwargs['transportation_fee'] = float(transportation_fee_str)
                
            total = calculate_fee(tuition_fee, **kwargs)
            result = {
                'tuition': tuition_fee,
                'hostel': kwargs.get('hostel_fee', 0),
                'transport': kwargs.get('transportation_fee', 0),
                'total': total
            }
        except ValueError:
            result = {'error': 'Invalid input. Please enter numbers.'}
            
    return render_template('financial.html', result=result)

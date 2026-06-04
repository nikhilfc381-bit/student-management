from flask import Flask, render_template

# Initialize Flask App
app = Flask(__name__)

# Register Blueprints for each lab module
from modules.q1_registration import q1_bp
from modules.q2_enrollment import q2_bp
from modules.q3_database import database_mod
from modules.q4_search_sort import q4_bp
from modules.q5_financial import q5_bp
from modules.q6_file_manager import q6_bp
from modules.q7_infrastructure import q7_bp
from modules.q8_analytics import q8_bp

app.register_blueprint(q1_bp, url_prefix='/q1')
app.register_blueprint(q2_bp, url_prefix='/q2')
app.register_blueprint(database_mod, url_prefix='/q3')
app.register_blueprint(q4_bp, url_prefix='/q4')
app.register_blueprint(q5_bp, url_prefix='/q5')
app.register_blueprint(q6_bp, url_prefix='/q6')
app.register_blueprint(q7_bp, url_prefix='/q7')
app.register_blueprint(q8_bp, url_prefix='/q8')

@app.route('/')
def dashboard():
    """Main dashboard integrating all modules."""
    return render_template('dashboard.html')

if __name__ == '__main__':
    # Run in debug mode for development
    app.run(debug=True, port=5000)

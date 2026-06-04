from flask import Blueprint, render_template, request, current_app
import os

q7_bp = Blueprint('q7', __name__)

# User-defined exception
class MissingFileOrFolderError(Exception):
    """Raised when a required file or folder is missing in the directory."""
    pass

@q7_bp.route('/', methods=['GET', 'POST'])
def infrastructure():
    scan_output = []
    
    if request.method == 'POST':
        # Create a dummy "Projects" directory for demonstration if it doesn't exist
        demo_dir = os.path.join(current_app.root_path, 'Projects')
        if not os.path.exists(demo_dir):
            os.makedirs(os.path.join(demo_dir, 'Student1'))
            with open(os.path.join(demo_dir, 'Student1', 'report.docx'), 'w') as f:
                f.write('dummy')
            os.makedirs(os.path.join(demo_dir, 'Student2'))
            with open(os.path.join(demo_dir, 'Student2', 'code.py'), 'w') as f:
                f.write('dummy')
            os.makedirs(os.path.join(demo_dir, 'EmptyFolder'))
            
        directory_path = request.form.get('path', demo_dir)
        
        # Exact scan_directory logic
        try:
            if not os.path.exists(directory_path):
                raise FileNotFoundError(f"Invalid directory path: {directory_path}")
                
            scan_output.append(f"Scanning directory: {directory_path}")
            
            for root, dirs, files in os.walk(directory_path):
                level = root.replace(directory_path, "").count(os.sep)
                indent = " " * 4 * level
                scan_output.append(f"{indent}{os.path.basename(root)}/")
                
                sub_indent = " " * 4 * (level + 1)
                for f in files:
                    scan_output.append(f"{sub_indent}{f}")
                    
                # Example: Raise user-defined exception if no files found in a folder
                if not files and not dirs:
                    raise MissingFileOrFolderError(f"Empty folder detected: {root}")
                    
        except FileNotFoundError as e:
            scan_output.append(f"Error: {e}")
        except MissingFileOrFolderError as e:
            scan_output.append(f"Custom Error: {e}")
        except Exception as e:
            scan_output.append(f"Unexpected Error: {e}")

    return render_template('infrastructure.html', scan_output=scan_output)

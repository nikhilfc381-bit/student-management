from flask import Blueprint, render_template, current_app
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg') # Ensure no GUI is required
import matplotlib.pyplot as plt
import io
import base64

# Import the new load_assessment_records function from q3 module
from modules.q3_database import load_assessment_records

q8_bp = Blueprint('q8', __name__)

def plot_to_base64(plt):
    """Helper to convert matplotlib plot to base64 string"""
    img = io.BytesIO()
    plt.savefig(img, format='png', bbox_inches='tight', transparent=True)
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode('utf8')
    plt.close()
    return f"data:image/png;base64,{plot_url}"

@q8_bp.route('/')
def analytics():
    error_msg = None
    tables = {}
    analysis = {}
    charts = {}
    
    try:
        # Load records directly from Q3 module's helper
        records = load_assessment_records()
        
        if not records:
            raise ValueError("No assessment records found. Please add records in Lab 3 first.")
            
        # Create DataFrame from the list of dicts
        df = pd.DataFrame(records)
        
        # We only need Name, Total, Average for the required operations
        df_subset = df[["Name", "Total", "Average"]]
        
        tables['raw'] = df_subset.head().to_html(classes="min-w-full text-left text-sm font-light text-slate-300", index=False)
        
        # Statistical summaries
        tables['summary'] = df_subset.describe().to_html(classes="min-w-full text-left text-sm font-light text-slate-300")
        
        # Convert to NumPy array
        scores = df_subset[["Total", "Average"]].to_numpy()
        
        # NumPy computation
        mean_scores = np.mean(scores, axis=0)
        median_scores = np.median(scores, axis=0)
        std_dev_scores = np.std(scores, axis=0)
        
        analysis['numpy'] = {
            'mean': mean_scores.tolist(),
            'median': median_scores.tolist(),
            'std': std_dev_scores.tolist()
        }
        
        # Find top performer based on Total
        top_total = df_subset.loc[df_subset["Total"].idxmax(), "Name"]
        top_average = df_subset.loc[df_subset["Average"].idxmax(), "Name"]
        
        analysis['top'] = {
            'math': top_total, # Mapped to UI: Top Total
            'science': top_average, # Mapped to UI: Top Average
            'english': "N/A" # No longer applicable
        }
        
        # Visualization: Average scores per metric
        subjects = ["Total", "Average"]
        plt.figure(figsize=(6, 4))
        plt.bar(subjects, mean_scores, color=["#3b82f6", "#10b981"]) 
        plt.title("Campus Averages", color='white')
        plt.xlabel("Metric", color='white')
        plt.ylabel("Value", color='white')
        plt.tick_params(colors='white')
        plt.gca().spines['bottom'].set_color('gray')
        plt.gca().spines['left'].set_color('gray')
        plt.gca().spines['top'].set_visible(False)
        plt.gca().spines['right'].set_visible(False)
        charts['average'] = plot_to_base64(plt)
        
        # Visualization: Student-wise performance (Average score)
        # Using just the Average for a cleaner chart
        df_subset.plot(x="Name", y=["Average"], kind="bar", figsize=(8, 4), color=["#10b981"])
        plt.title("Student Average Comparison", color='white')
        plt.xlabel("Student Name", color='white')
        plt.ylabel("Average Score", color='white')
        plt.tick_params(colors='white')
        plt.legend(facecolor='#1e293b', edgecolor='gray', labelcolor='white')
        plt.gca().spines['bottom'].set_color('gray')
        plt.gca().spines['left'].set_color('gray')
        plt.gca().spines['top'].set_visible(False)
        plt.gca().spines['right'].set_visible(False)
        charts['comparison'] = plot_to_base64(plt)
        
    except ValueError as e:
        error_msg = str(e)
    except Exception as e:
        error_msg = f"Unexpected Error: {e}"
        
    return render_template('analytics.html', error=error_msg, tables=tables, analysis=analysis, charts=charts)

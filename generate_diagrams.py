"""
Generate supplemental diagrams for the 60-page academic project report.
Creates high-resolution figures for architecture, workflows, categorization, and UI modules.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import os

figures_dir = r"c:\Users\kavin\OneDrive\Desktop\students\STUDENT-PERFORMANCE-PREDICTOR\results\figures"
os.makedirs(figures_dir, exist_ok=True)

# 1. Figure 3.1: Overall System Architecture
def create_system_architecture():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.axis('off')
    
    # Background card
    rect_bg = patches.FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.02",
                                     edgecolor="#CBD5E1", facecolor="#F8FAFC", linewidth=1.5)
    ax.add_patch(rect_bg)
    
    # Title
    ax.text(0.5, 0.93, "AI-Based Student Performance Prediction System - System Architecture",
            fontsize=13, fontweight='bold', ha='center', va='center', color="#0F172A", fontfamily='serif')
    
    # 4 Major Tiers
    tiers = [
        {"name": "DATA INGESTION & QUALITY", "color": "#E0F2FE", "border": "#0284C7", "y": 0.70,
         "boxes": ["Student Academic CSV\n(505 records, 8 attributes)", "Data Cleaning &\nDuplicate Removal (500 clean)", "Median Imputation &\nRange Validation"]},
        {"name": "DATA PREPROCESSING & SPLITTING", "color": "#FEF3C7", "border": "#D97706", "y": 0.50,
         "boxes": ["ID Exclusion\n(Prevent Data Leakage)", "Feature / Target Separation\n(6 Features, 1 Target)", "Reproducible Split\n(80% Train, 20% Test)"]},
        {"name": "MODEL TRAINING & BENCHMARKING", "color": "#DCFCE7", "border": "#16A34A", "y": 0.30,
         "boxes": ["Linear Regression (OLS)\n(R²=0.6915, RMSE=5.1748)", "Random Forest (200 trees)\n(R²=0.6444, RMSE=5.5563)", "Decision Tree (depth=5)\n(R²=0.4599, RMSE=6.8478)"]},
        {"name": "DEPLOYMENT & USER INTERFACES", "color": "#F3E8FF", "border": "#9333EA", "y": 0.10,
         "boxes": ["Model Persistence\n(Joblib .pkl serialization)", "Streamlit Dashboard\n(8 Interactive Modules)", "Prediction & What-If Engine\n(4 Categorical Bands)"]}
    ]
    
    for tier in tiers:
        y_pos = tier["y"]
        # Tier label
        ax.text(0.06, y_pos + 0.08, tier["name"], fontsize=9.5, fontweight='bold', color=tier["border"], fontfamily='serif')
        
        # 3 boxes per tier
        x_positions = [0.06, 0.38, 0.70]
        for idx, (bx, text) in enumerate(zip(x_positions, tier["boxes"])):
            box = patches.FancyBboxPatch((bx, y_pos - 0.05), 0.24, 0.11, boxstyle="round,pad=0.015",
                                         edgecolor=tier["border"], facecolor=tier["color"], linewidth=1.2)
            ax.add_patch(box)
            ax.text(bx + 0.12, y_pos + 0.005, text, fontsize=8, ha='center', va='center', color="#1E293B", fontfamily='serif')
            
            # Draw downward arrow from tier 1->2, 2->3, 3->4
            if y_pos > 0.2:
                arrow = patches.FancyArrow(bx + 0.12, y_pos - 0.05, 0, -0.04,
                                           width=0.003, head_width=0.015, head_length=0.015,
                                           fc="#64748B", ec="#64748B")
                ax.add_patch(arrow)

    plt.tight_layout()
    out_path = os.path.join(figures_dir, "system_architecture_overview.png")
    plt.savefig(out_path, dpi=300, bbox_inches='tight')
    plt.close()
    print("Saved:", out_path)

# 2. Figure 3.2: Data Preprocessing Workflow
def create_preprocessing_workflow():
    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
    ax.axis('off')
    
    rect_bg = patches.FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.02",
                                     edgecolor="#CBD5E1", facecolor="#F8FAFC", linewidth=1.5)
    ax.add_patch(rect_bg)
    
    ax.text(0.5, 0.92, "Six-Stage Data Preprocessing Pipeline",
            fontsize=12, fontweight='bold', ha='center', va='center', color="#0F172A", fontfamily='serif')
    
    steps = [
        ("Step 1: CSV Ingestion", "Raw Dataset\n505 Rows, 8 Columns\nstudent_performance.csv", "#EFF6FF", "#3B82F6"),
        ("Step 2: Duplicate Removal", "Detection via .duplicated()\n5 duplicates identified\nDataset shape: 500 rows", "#FEF2F2", "#EF4444"),
        ("Step 3: Missing Value Imputation", "Median Imputation\n61 total missing values filled\nRobust to distributional skew", "#F0FDF4", "#22C55E"),
        ("Step 4: Range Validation", "Boundary clipping\nAttendance (0-100), Study (0-50)\nScores (0-100) verified", "#FFFBEB", "#F59E0B"),
        ("Step 5: Feature Separation", "Student_ID dropped\n6 input predictors isolated\nFinal_Score set as target", "#FAF5FF", "#A855F7"),
        ("Step 6: Train-Test Split", "Stratified/Reproducible 80:20\nTraining: 400 instances\nTesting: 100 instances", "#ECFEFF", "#06B6D4")
    ]
    
    # 2 rows of 3 boxes
    coords = [
        (0.06, 0.55), (0.38, 0.55), (0.70, 0.55),
        (0.70, 0.18), (0.38, 0.18), (0.06, 0.18)
    ]
    
    for i, (title, desc, bg, border) in enumerate(steps):
        x, y = coords[i]
        box = patches.FancyBboxPatch((x, y), 0.24, 0.24, boxstyle="round,pad=0.015",
                                     edgecolor=border, facecolor=bg, linewidth=1.2)
        ax.add_patch(box)
        ax.text(x + 0.12, y + 0.19, title, fontsize=8.5, fontweight='bold', ha='center', va='center', color=border, fontfamily='serif')
        ax.text(x + 0.12, y + 0.09, desc, fontsize=7.5, ha='center', va='center', color="#334155", fontfamily='serif')
        
    # Arrows between boxes
    # 1 -> 2
    ax.add_patch(patches.FancyArrow(0.30, 0.67, 0.07, 0, width=0.003, head_width=0.02, head_length=0.01, fc="#64748B", ec="#64748B"))
    # 2 -> 3
    ax.add_patch(patches.FancyArrow(0.62, 0.67, 0.07, 0, width=0.003, head_width=0.02, head_length=0.01, fc="#64748B", ec="#64748B"))
    # 3 -> 4 (down)
    ax.add_patch(patches.FancyArrow(0.82, 0.55, 0, -0.12, width=0.003, head_width=0.02, head_length=0.01, fc="#64748B", ec="#64748B"))
    # 4 -> 5 (left)
    ax.add_patch(patches.FancyArrow(0.70, 0.30, -0.07, 0, width=0.003, head_width=0.02, head_length=0.01, fc="#64748B", ec="#64748B"))
    # 5 -> 6 (left)
    ax.add_patch(patches.FancyArrow(0.38, 0.30, -0.07, 0, width=0.003, head_width=0.02, head_length=0.01, fc="#64748B", ec="#64748B"))

    plt.tight_layout()
    out_path = os.path.join(figures_dir, "data_preprocessing_workflow.png")
    plt.savefig(out_path, dpi=300, bbox_inches='tight')
    plt.close()
    print("Saved:", out_path)

# 3. Figure 3.13: Performance Categorization Thresholds
def create_categorization_chart():
    fig, ax = plt.subplots(figsize=(8, 4), dpi=300)
    
    categories = ["Needs Improvement\n(< 50%)", "Average\n(50% - 69%)", "Good\n(70% - 84%)", "Excellent\n(85% - 100%)"]
    score_ranges = [50, 20, 15, 15]
    colors = ["#EF4444", "#F59E0B", "#3B82F6", "#10B981"]
    
    left = 0
    for cat, width, col in zip(categories, score_ranges, colors):
        ax.barh(0, width, left=left, color=col, edgecolor="#FFFFFF", height=0.5, linewidth=2)
        # Add text label
        ax.text(left + width/2, 0, cat, ha='center', va='center', color="#FFFFFF", fontweight='bold', fontsize=9, fontfamily='serif')
        left += width
        
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([])
    ax.set_xticks([0, 50, 70, 85, 100])
    ax.set_xticklabels(["0%", "50%", "70%", "85%", "100%"], fontsize=10, fontfamily='serif')
    ax.set_xlabel("Predicted Final Academic Score (%)", fontsize=11, fontweight='bold', fontfamily='serif', labelpad=10)
    ax.set_title("Project-Defined Performance Categorization Thresholds", fontsize=12, fontweight='bold', fontfamily='serif', pad=15)
    
    for spine in ['top', 'left', 'right']:
        ax.spines[spine].set_visible(False)
    ax.spines['bottom'].set_color('#94A3B8')

    plt.tight_layout()
    out_path = os.path.join(figures_dir, "performance_categorization_thresholds.png")
    plt.savefig(out_path, dpi=300, bbox_inches='tight')
    plt.close()
    print("Saved:", out_path)

# 4. Figure 3.14 to 3.17: Streamlit UI Dashboards Diagrams
def create_ui_dashboards():
    ui_pages = [
        ("streamlit_executive_dashboard.png", "Streamlit Executive Dashboard Module",
         ["Key Performance Indicators (KPIs)", "Population Average: 60.42%", "Model Best R²: 0.6915", "Student Distribution Curve", "Correlation Matrix Plot", "Indicator Scatter Analysis"]),
        ("streamlit_prediction_interface.png", "Student Performance Prediction Interface",
         ["Interactive Input Sliders (6 Features)", "Real-Time Prediction Trigger", "Continuous Final Score Display", "Performance Badge Category", "Confidence Score Indicator", "Target Indicator Comparison"]),
        ("streamlit_whatif_simulation.png", "What-If Scenario Simulation Interface",
         ["Baseline Academic Profile Holding", "Study Hours Delta Adjustment (+1 to +10 hrs)", "Simulated Trajectory Output", "Estimated Score Increments", "Category Transition Check", "Educational Guidance Feedback"]),
        ("streamlit_history_interface.png", "Prediction History & CSV Export Interface",
         ["In-Memory Session Data Log", "Timestamped Student Prediction Records", "Feature Configuration Tracking", "Session Summary Statistics", "Single-Click CSV Download", "Real-Time Table Sorting"])
    ]
    
    for filename, title, items in ui_pages:
        fig, ax = plt.subplots(figsize=(8.5, 4.5), dpi=300)
        ax.axis('off')
        
        # Outer Card
        outer = patches.FancyBboxPatch((0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.02",
                                       edgecolor="#CBD5E1", facecolor="#FAF6EE", linewidth=1.5)
        ax.add_patch(outer)
        
        # Header bar
        header = patches.FancyBboxPatch((0.04, 0.80), 0.92, 0.14, boxstyle="round,pad=0.015",
                                        edgecolor="#1E293B", facecolor="#161D24", linewidth=1.0)
        ax.add_patch(header)
        ax.text(0.5, 0.87, f"Streamlit Application: {title}", fontsize=11, fontweight='bold',
                ha='center', va='center', color="#F8FAFC", fontfamily='serif')
        
        # 6 layout cards representing the module's panels
        positions = [
            (0.06, 0.44), (0.36, 0.44), (0.66, 0.44),
            (0.06, 0.12), (0.36, 0.12), (0.66, 0.12)
        ]
        
        for (x, y), label in zip(positions, items):
            card = patches.FancyBboxPatch((x, y), 0.28, 0.26, boxstyle="round,pad=0.015",
                                          edgecolor="#E2E8F0", facecolor="#FFFFFF", linewidth=1.0)
            ax.add_patch(card)
            # Dot indicator
            dot = patches.Circle((x + 0.03, y + 0.20), 0.012, color="#3B82F6")
            ax.add_patch(dot)
            ax.text(x + 0.06, y + 0.20, "Feature Component", fontsize=7.5, fontweight='bold', color="#64748B", fontfamily='serif')
            ax.text(x + 0.14, y + 0.10, label, fontsize=8.5, fontweight='bold', ha='center', va='center', color="#0F172A", fontfamily='serif', wrap=True)

        plt.tight_layout()
        out_path = os.path.join(figures_dir, filename)
        plt.savefig(out_path, dpi=300, bbox_inches='tight')
        plt.close()
        print("Saved:", out_path)

if __name__ == "__main__":
    create_system_architecture()
    create_preprocessing_workflow()
    create_categorization_chart()
    create_ui_dashboards()
    print("All supplemental diagrams generated successfully!")

# 🎓 AI-Based Student Performance Prediction System

## B.Tech CSE Minor Project

---

## 📋 Project Description

An end-to-end **Machine Learning system** that predicts a student's final academic performance based on six key academic indicators. The system uses supervised learning (regression) to learn patterns from historical student data and predict final scores for new students.

Early prediction of student performance helps educators identify at-risk students and provide timely academic support, enabling data-driven decision making in educational institutions.

---

## 🎯 Objectives

1. Collect and preprocess a student performance dataset.
2. Perform Exploratory Data Analysis (EDA) to understand feature relationships.
3. Train and evaluate multiple regression models.
4. Select the best-performing model based on evaluation metrics.
5. Build a prediction interface for real-time score estimation.
6. Categorize predicted performance into meaningful labels.

---

## ✨ Features

- **Synthetic Dataset Generation** — Realistic 500-student dataset with intentional imperfections for preprocessing demonstration.
- **Data Preprocessing** — Missing value handling (median imputation), duplicate removal, range validation.
- **Exploratory Data Analysis** — Comprehensive visualizations including distributions, scatter plots, boxplots, and correlation heatmaps.
- **Multi-Model Training** — Linear Regression, Decision Tree, and Random Forest regressors.
- **Model Evaluation** — MAE, MSE, RMSE, and R² Score comparison.
- **Automatic Best Model Selection** — Based on R² Score (primary) and RMSE (secondary).
- **Feature Importance Analysis** — Random Forest-based feature importance ranking.
- **Command-Line Prediction** — Interactive CLI for real-time student score prediction.
- **Web Interface (Optional)** — Streamlit-based web application for user-friendly predictions.
- **Performance Categorization** — Excellent, Good, Average, Needs Improvement.

---

## 🛠 Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.x | Primary programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning models and evaluation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Joblib | Model serialization |
| Jupyter Notebook | Interactive development and analysis |
| Streamlit (Optional) | Web-based prediction interface |

---

## 📊 Dataset Description

The project uses a **synthetic student performance dataset** with 500 student records.

| Column | Description | Range |
|---|---|---|
| `Student_ID` | Unique student identifier | STU0001–STU0500 |
| `Attendance` | Class attendance percentage | 40–100% |
| `Study_Hours` | Weekly study hours | 1–30 hours |
| `Previous_Score` | Previous academic score | 35–100% |
| `Assignment_Performance` | Assignment scores | 30–100% |
| `Internal_Assessment` | Internal assessment scores | 30–100% |
| `Participation` | Class participation score | 20–100% |
| `Final_Score` | Target variable — final academic score | 30–100% |

**Data Imperfections (for preprocessing demonstration):**
- ~2% missing values per numerical column
- ~1% intentional duplicate rows

---

## 🤖 Machine Learning Models

| Model | Description |
|---|---|
| **Linear Regression** | Finds a linear relationship between input features and the target score. |
| **Decision Tree Regressor** | Uses decision rules to split data and predict values (max_depth=5). |
| **Random Forest Regressor** | Ensemble of 200 decision trees for improved stability and accuracy (max_depth=10). |

---

## 📏 Evaluation Metrics

| Metric | Description | Preferred Direction |
|---|---|---|
| **MAE** (Mean Absolute Error) | Average absolute difference between predicted and actual values | Lower is better |
| **MSE** (Mean Squared Error) | Average squared difference — penalizes large errors more | Lower is better |
| **RMSE** (Root Mean Squared Error) | Square root of MSE — same units as target | Lower is better |
| **R² Score** | Proportion of variance explained by the model (0–1) | Higher is better |

### Model Comparison Results

| Model | MAE | MSE | RMSE | R² Score |
|---|---|---|---|---|
| Linear Regression | 4.1922 | 26.7790 | 5.1748 | **0.6915** |
| Decision Tree | 5.4226 | 46.8924 | 6.8478 | 0.4599 |
| Random Forest | 4.2171 | 30.8725 | 5.5563 | 0.6444 |

**Best Model: Linear Regression** (R² = 0.6915)

---

## 📁 Project Structure

```
AI-Based-Student-Performance-Prediction/
│
├── dataset/
│   └── student_performance.csv          # Student performance dataset (500 records)
│
├── notebooks/
│   └── Student_Performance_Prediction.ipynb  # Complete project notebook
│
├── src/
│   ├── __init__.py                      # Package initializer
│   ├── data_preprocessing.py            # Data loading, cleaning, splitting
│   ├── train_model.py                   # Model training, evaluation, visualization
│   ├── predict.py                       # Command-line prediction interface
│   └── utils.py                         # Helper functions and dataset generation
│
├── models/
│   └── best_student_performance_model.pkl  # Saved best model (Linear Regression)
│
├── results/
│   ├── figures/                         # All generated visualizations
│   │   ├── target_distribution.png
│   │   ├── feature_distributions.png
│   │   ├── feature_boxplots.png
│   │   ├── feature_vs_target_scatter.png
│   │   ├── correlation_heatmap.png
│   │   ├── model_comparison.png
│   │   ├── actual_vs_predicted.png
│   │   ├── residual_analysis.png
│   │   └── feature_importance.png
│   ├── model_comparison.csv             # Model evaluation results
│   ├── predictions.csv                  # Test set predictions
│   └── feature_importance.csv           # Feature importance rankings
│
├── screenshots/                         # Screenshots for documentation
│
├── documentation/
│   ├── Project_Report.md                # Complete B.Tech project report
│   └── Viva_Questions.md               # 25+ viva Q&A
│
├── app.py                               # Streamlit web interface (optional)
├── requirements.txt                     # Python dependencies
├── README.md                            # This file
└── .gitignore                           # Git ignore rules
```

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/AI-Based-Student-Performance-Prediction.git
   cd AI-Based-Student-Performance-Prediction
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## ▶️ How to Run

### Option 1: Run the Complete Training Pipeline
Train all models, generate visualizations, and save results:
```bash
python src/train_model.py
```

### Option 2: Run Data Preprocessing Only
```bash
python src/data_preprocessing.py
```

### Option 3: Generate a New Dataset
```bash
python src/utils.py
```

### Option 4: Run the Jupyter Notebook
```bash
jupyter notebook notebooks/Student_Performance_Prediction.ipynb
```
Execute all cells from top to bottom.

### Option 5: Run the CLI Prediction Program
```bash
python src/predict.py
```
Enter student details when prompted. Example:
```
  Enter Attendance (%) [0-100]: 85
  Enter Study Hours per Week [0-50]: 12
  Enter Previous Academic Score (%) [0-100]: 78
  Enter Assignment Performance (%) [0-100]: 82
  Enter Internal Assessment (%) [0-100]: 75
  Enter Participation (%) [0-100]: 80
```

### Option 6: Run the Streamlit Web Application (Optional)
```bash
streamlit run app.py
```
Open the URL shown in the terminal (typically `http://localhost:8501`).

---

## 📤 Expected Output

### Training Pipeline Output
```
Best Model:      Linear Regression
R² Score:        0.6915
RMSE:            5.1748
MAE:             4.1922
```

### Prediction Output
```
  Predicted Final Score:  XX.XX%
  Performance Category:   Good
```

### Performance Categories

| Score Range | Category |
|---|---|
| 85–100 | Excellent |
| 70–84 | Good |
| 50–69 | Average |
| Below 50 | Needs Improvement |

---

## 🔮 Future Enhancements

1. **Larger Real-World Datasets** — Integrate actual student records from educational institutions.
2. **Deep Learning Models** — Experiment with neural networks for improved accuracy.
3. **Additional Features** — Include socioeconomic factors, extracurricular activities, and learning styles.
4. **Hyperparameter Tuning** — Use Grid Search or Random Search for optimal model parameters.
5. **Real-Time Dashboard** — Build an analytics dashboard for educators using Streamlit or Django.
6. **Student Recommendation System** — Suggest personalized study plans based on predicted weaknesses.
7. **Deployment** — Host the prediction system as a cloud-based web service.
8. **Classification Extension** — Add a classification model to directly predict performance categories.

---

## 📄 License

This project is developed as a B.Tech CSE Minor Project for academic purposes.

---

## 👤 Author

**B.Tech CSE Student**
AI-Based Student Performance Prediction System — Minor Project

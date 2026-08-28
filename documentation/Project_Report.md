# AI-Based Student Performance Prediction System

## B.Tech CSE Minor Project Report

---

## 1. Title Page

| | |
|---|---|
| **Project Title** | AI-Based Student Performance Prediction System |
| **Project Type** | B.Tech CSE Minor Project |
| **Technologies** | Python, Scikit-learn, Pandas, NumPy, Matplotlib, Seaborn |
| **Domain** | Machine Learning / Education Technology |

---

## 2. Abstract

This project presents an **AI-Based Student Performance Prediction System** that uses machine learning regression models to predict a student's final academic score based on measurable academic indicators. The system takes six input features — Attendance, Study Hours, Previous Score, Assignment Performance, Internal Assessment, and Participation — and predicts the final examination score.

Three regression models were trained and evaluated: **Linear Regression**, **Decision Tree Regressor**, and **Random Forest Regressor**. The models were compared using standard evaluation metrics including Mean Absolute Error (MAE), Root Mean Squared Error (RMSE), and R² Score.

**Linear Regression** was identified as the best-performing model with an R² Score of **0.6915**, MAE of **4.1922**, and RMSE of **5.1748** on the test set. The system includes a command-line prediction interface and an optional Streamlit web application for real-time performance prediction.

The project demonstrates the complete machine learning pipeline from data collection through preprocessing, exploratory analysis, model training, evaluation, and deployment, making it suitable for academic submission and practical demonstration.

---

## 3. Introduction

Education is one of the most critical sectors in any society, and the ability to predict student performance can significantly impact how educators provide timely support to struggling students. Traditional methods of identifying at-risk students often rely on subjective assessment or post-examination analysis, which is typically too late for effective intervention.

Machine learning offers a data-driven approach to predicting student outcomes using readily available academic data. By analyzing patterns in historical student records, a trained model can estimate a student's likely final score before the examination, enabling proactive academic support.

This project develops a complete machine learning system that:
1. Collects and preprocesses student academic data
2. Performs exploratory data analysis to understand feature relationships
3. Trains multiple regression models
4. Selects the best model based on objective evaluation metrics
5. Provides prediction interfaces for real-time use

The system is designed to be understandable, reproducible, and extensible, making it suitable as a B.Tech CSE minor project.

---

## 4. Problem Statement

Many educational institutions lack data-driven tools to predict student outcomes before final examinations. Students who are struggling academically are often identified only after poor examination results, by which time the opportunity for effective intervention has passed.

**Goal:** Build a machine learning-based system that predicts a student's final academic score using readily available academic indicators, enabling educators to identify at-risk students early and provide targeted support.

**Specific Problem:** Given a student's Attendance (%), Study Hours per week, Previous Academic Score (%), Assignment Performance (%), Internal Assessment (%), and Class Participation (%), predict the student's Final Score (%).

---

## 5. Objectives

1. **Data Collection:** Create a realistic student performance dataset suitable for machine learning.
2. **Data Preprocessing:** Clean and prepare the data by handling missing values, duplicates, and invalid entries.
3. **Exploratory Data Analysis (EDA):** Visualize and understand feature distributions, correlations, and relationships.
4. **Feature Selection:** Identify the most relevant features for prediction while avoiding data leakage.
5. **Model Training:** Train Linear Regression, Decision Tree, and Random Forest regression models.
6. **Model Evaluation:** Compare models using MAE, MSE, RMSE, and R² Score.
7. **Model Selection:** Automatically select the best-performing model.
8. **Prediction System:** Build a user-friendly interface for real-time performance prediction.
9. **Performance Categorization:** Classify predicted scores into Excellent, Good, Average, or Needs Improvement.
10. **Documentation:** Create comprehensive documentation suitable for academic submission.

---

## 6. Scope of the Project

### In Scope:
- Supervised regression-based prediction of student final scores
- Training and comparison of three machine learning models
- Data preprocessing and EDA visualization
- Command-line and web-based prediction interfaces
- Feature importance analysis
- Performance categorization

### Out of Scope:
- Deep learning models (future enhancement)
- Real-time data streaming from student information systems
- Multi-semester longitudinal analysis
- Integration with existing Learning Management Systems (LMS)
- Socioeconomic or demographic factor analysis

---

## 7. Existing System

Current approaches to student performance monitoring in most educational institutions include:

1. **Manual Monitoring:** Faculty manually track attendance and grades, often detecting poor performance only after examinations.
2. **Basic Analytics:** Some institutions use spreadsheet-based analysis of historical grades, lacking predictive capability.
3. **Rule-Based Systems:** Simple threshold-based alerts (e.g., attendance below 75%) that don't consider the combined effect of multiple factors.

**Limitations of Existing Systems:**
- Reactive rather than predictive
- Do not consider multiple academic factors simultaneously
- Cannot identify complex patterns in student data
- Lack quantitative prediction of final scores

---

## 8. Proposed System

The proposed AI-Based Student Performance Prediction System addresses these limitations by:

1. **Multi-Factor Analysis:** Considers six academic indicators simultaneously rather than individual thresholds.
2. **Predictive Capability:** Uses trained regression models to predict actual final scores, not just risk categories.
3. **Data-Driven:** Learns patterns from historical data rather than relying on manually defined rules.
4. **Model Comparison:** Evaluates multiple algorithms and automatically selects the best one.
5. **User-Friendly Interface:** Provides both command-line and web-based prediction interfaces.
6. **Performance Categorization:** Maps predicted scores to intuitive performance labels.
7. **Reproducibility:** Uses fixed random seeds and documented methodology for reproducible results.

---

## 9. System Requirements

### Software Requirements

| Component | Requirement |
|---|---|
| Operating System | Windows 10/11, Linux, or macOS |
| Programming Language | Python 3.8 or higher |
| IDE | VS Code, Jupyter Notebook, or PyCharm |
| Package Manager | pip |
| Version Control | Git (optional) |

### Python Library Requirements

| Library | Version | Purpose |
|---|---|---|
| pandas | Latest | Data manipulation |
| numpy | Latest | Numerical computing |
| scikit-learn | Latest | Machine learning |
| matplotlib | Latest | Visualization |
| seaborn | Latest | Statistical visualization |
| joblib | Latest | Model serialization |
| jupyter | Latest | Interactive notebook |
| streamlit | Latest | Web interface (optional) |

### Hardware Requirements

| Component | Minimum |
|---|---|
| Processor | Intel Core i3 or equivalent |
| RAM | 4 GB |
| Storage | 500 MB free space |
| Display | 1024×768 resolution |

---

## 10. Technologies Used

### Python 3.x
Python is the primary programming language used for this project due to its extensive ecosystem of data science and machine learning libraries. It provides clean syntax, rapid development, and excellent community support.

### Pandas
Used for loading, manipulating, and analyzing the student dataset. Pandas DataFrames provide a convenient tabular data structure for data preprocessing operations.

### NumPy
Provides numerical computing support for array operations, statistical calculations, and synthetic dataset generation.

### Scikit-learn
The primary machine learning library used for:
- Model implementations (LinearRegression, DecisionTreeRegressor, RandomForestRegressor)
- Data splitting (train_test_split)
- Evaluation metrics (mean_absolute_error, mean_squared_error, r2_score)

### Matplotlib
Used for creating publication-quality static visualizations including histograms, scatter plots, bar charts, and boxplots.

### Seaborn
Built on top of Matplotlib, Seaborn provides statistical visualization capabilities, particularly for correlation heatmaps and styled plots.

### Joblib
Used for serializing (saving and loading) trained machine learning models as `.pkl` files.

### Streamlit (Optional)
A Python web framework used to create the optional web-based prediction interface with minimal code.

---

## 11. Dataset Description

### Overview
The project uses a **synthetic student performance dataset** generated using NumPy with controlled randomness for reproducibility. The dataset simulates realistic academic records of 500 students.

### Dataset Statistics

| Property | Value |
|---|---|
| Total Records (with duplicates) | 505 |
| Records after cleaning | 500 |
| Number of Features | 6 |
| Target Variable | Final_Score |
| Missing Values | ~2% per numerical column |
| Duplicate Rows | 5 (intentionally introduced) |

### Feature Descriptions

| Feature | Type | Range | Description |
|---|---|---|---|
| Student_ID | String | STU0001–STU0500 | Unique identifier (NOT used for prediction) |
| Attendance | Float | 40–100 | Class attendance percentage |
| Study_Hours | Float | 1–30 | Weekly study hours |
| Previous_Score | Float | 35–100 | Previous academic score percentage |
| Assignment_Performance | Float | 30–100 | Assignment score percentage |
| Internal_Assessment | Float | 30–100 | Internal exam score percentage |
| Participation | Float | 20–100 | Class participation score |
| Final_Score | Float | 30–100 | **Target** — Final examination score |

### Target Variable Generation
The `Final_Score` is generated as a weighted combination of input features:

```
Final_Score = 0.15 × Attendance
            + 0.20 × (Study_Hours / 30 × 100)
            + 0.20 × Previous_Score
            + 0.15 × Assignment_Performance
            + 0.15 × Internal_Assessment
            + 0.10 × Participation
            + Gaussian Noise (μ=0, σ=5)
```

The Gaussian noise ensures the target is not perfectly predictable, simulating real-world variability.

---

## 12. System Architecture

```
┌─────────────────────────────┐
│     Student Dataset         │
│  (student_performance.csv)  │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│     Data Collection         │
│  (Load CSV using Pandas)    │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│     Data Cleaning           │
│  • Remove duplicates        │
│  • Handle missing values    │
│  • Validate value ranges    │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│  Exploratory Data Analysis  │
│  • Distributions            │
│  • Correlations             │
│  • Scatter plots            │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│     Feature Selection       │
│  • 6 input features         │
│  • Student_ID excluded      │
│  • Importance analysis      │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│    Train / Test Split       │
│  (80% Train / 20% Test)    │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│   Machine Learning Models   │
│  • Linear Regression        │
│  • Decision Tree            │
│  • Random Forest            │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│    Model Evaluation         │
│  • MAE, MSE, RMSE, R²      │
│  • Comparison table         │
│  • Visualization            │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│   Best Model Selection      │
│  (Highest R² Score)         │
└──────────────┬──────────────┘
               │
               ▼
┌─────────────────────────────┐
│  Performance Prediction     │
│  • Predicted Final Score    │
│  • Performance Category     │
└─────────────────────────────┘
```

---

## 13. Methodology

The project follows a structured machine learning methodology:

### Step 1: Data Collection
A synthetic dataset of 500 student records is generated with realistic academic data. Small imperfections (missing values, duplicates) are intentionally introduced to demonstrate preprocessing techniques.

### Step 2: Data Preprocessing
- **Duplicate Removal:** 5 duplicate rows are identified and removed.
- **Missing Value Handling:** Median imputation is used for ~60 missing values across 6 numerical columns. Median is chosen over mean because it is robust to outliers.
- **Range Validation:** All values are checked against expected ranges and clipped if necessary.

### Step 3: Exploratory Data Analysis
Comprehensive visualization and statistical analysis of feature distributions, relationships, and correlations.

### Step 4: Feature Selection
Six academic indicators are selected as input features. `Student_ID` is explicitly excluded to prevent data leakage. Feature importance is analyzed using Random Forest.

### Step 5: Train-Test Split
The dataset is split into 80% training and 20% testing sets using `random_state=42` for reproducibility.

### Step 6: Model Training
Three regression models are trained on the training set with specific hyperparameters chosen for balance between performance and interpretability.

### Step 7: Model Evaluation
All models are evaluated on the test set using four standard regression metrics.

### Step 8: Best Model Selection
The model with the highest R² Score is automatically selected and saved.

---

## 14. Data Preprocessing

### 14.1 Loading the Dataset
The dataset is loaded from `dataset/student_performance.csv` using `pd.read_csv()`. Initial shape: 505 rows × 8 columns.

### 14.2 Missing Value Analysis

| Column | Missing Count | Missing % |
|---|---|---|
| Student_ID | 0 | 0.00% |
| Attendance | 10 | 1.98% |
| Study_Hours | 11 | 2.18% |
| Previous_Score | 10 | 1.98% |
| Assignment_Performance | 10 | 1.98% |
| Internal_Assessment | 10 | 1.98% |
| Participation | 10 | 1.98% |
| Final_Score | 0 | 0.00% |

**Total missing values: 61**

### 14.3 Duplicate Analysis
- **5 duplicate rows** were detected and removed.
- Dataset reduced from 505 to 500 rows.

### 14.4 Missing Value Handling
**Method:** Median imputation
**Rationale:** Median is more robust to outliers than mean. Each column's missing values were filled with the column's median value.

### 14.5 Range Validation
All values were verified to be within expected ranges. No out-of-range values were found after imputation.

### 14.6 Feature-Target Separation
- **Features (X):** 6 columns — Attendance, Study_Hours, Previous_Score, Assignment_Performance, Internal_Assessment, Participation
- **Target (y):** Final_Score
- **Student_ID:** Excluded from features to prevent data leakage

### 14.7 Train-Test Split
- **Training set:** 400 samples (80%)
- **Testing set:** 100 samples (20%)
- **Random state:** 42

---

## 15. Exploratory Data Analysis

### 15.1 Target Variable Distribution
The Final_Score follows a roughly normal distribution centered around 60%, with values ranging from approximately 31 to 90. The distribution shows that most students score between 50 and 70, consistent with typical academic performance patterns.

### 15.2 Feature Distributions
All six input features show approximately uniform distributions within their respective ranges, as expected from the synthetic data generation process. This ensures adequate coverage across the feature space for model training.

### 15.3 Correlation Analysis
The correlation matrix reveals the following relationships with Final_Score:
- **Study_Hours:** Moderate positive correlation — students who study more tend to score higher
- **Previous_Score:** Moderate positive correlation — past performance is a predictor of future performance
- **Attendance, Assignment_Performance, Internal_Assessment, Participation:** Each shows a positive correlation with the final score

All features contribute meaningfully to the prediction, justifying their inclusion in the model.

---

## 16. Feature Selection

### Selected Features (6 Input Variables):
1. **Attendance** — Measures regularity and engagement
2. **Study_Hours** — Quantifies dedicated study effort
3. **Previous_Score** — Captures academic baseline
4. **Assignment_Performance** — Reflects continuous assessment outcomes
5. **Internal_Assessment** — Represents structured examination performance
6. **Participation** — Indicates classroom engagement

### Feature Importance (from Random Forest):

| Rank | Feature | Importance Score |
|---|---|---|
| 1 | Study_Hours | 0.3013 |
| 2 | Previous_Score | 0.2390 |
| 3 | Assignment_Performance | 0.1327 |
| 4 | Internal_Assessment | 0.1191 |
| 5 | Attendance | 0.1138 |
| 6 | Participation | 0.0942 |

**Key Insight:** Study Hours and Previous Score are the two most influential predictors of final performance, together accounting for over 54% of the model's feature importance.

### Data Leakage Prevention
- `Student_ID` is NEVER used as a feature — it is merely an identifier with no predictive value.
- `Final_Score` is NEVER used as an input feature — it is the target variable being predicted.
- Train-test split occurs before any model fitting to prevent information leakage.

---

## 17. Machine Learning Algorithms

### 17.1 Linear Regression

**Concept:** Linear Regression models the relationship between input features and the target variable as a linear equation:

```
y = β₀ + β₁x₁ + β₂x₂ + ... + β₆x₆
```

Where `y` is the predicted Final Score, `x₁...x₆` are the input features, and `β₀...β₆` are the learned coefficients.

**Strengths:** Simple, interpretable, computationally efficient, works well when the true relationship is approximately linear.

**Limitations:** Cannot capture non-linear relationships between features and the target.

**Parameters:** Default Scikit-learn settings.

### 17.2 Decision Tree Regressor

**Concept:** Decision Trees make predictions by learning a series of if-then rules from the data. At each node, the algorithm selects the feature and threshold that best splits the data to minimize prediction error.

**Strengths:** Can capture non-linear relationships, no feature scaling required, easy to visualize and interpret.

**Limitations:** Prone to overfitting on training data, sensitive to small data variations.

**Parameters:**
- `max_depth=5` — Limits tree depth to prevent overfitting
- `random_state=42` — For reproducibility

### 17.3 Random Forest Regressor

**Concept:** Random Forest is an ensemble method that trains multiple decision trees on random subsets of the data and averages their predictions. This reduces overfitting and improves prediction stability.

**Strengths:** High accuracy, robust to noise, handles non-linear relationships, provides feature importance scores.

**Limitations:** Less interpretable than individual decision trees, higher computational cost.

**Parameters:**
- `n_estimators=200` — Number of trees in the forest
- `max_depth=10` — Maximum depth per tree
- `random_state=42` — For reproducibility

---

## 18. Model Training

Each model was trained using the training set (400 samples) and evaluated on the held-out test set (100 samples).

### Training Process:
1. Initialize the model with specified hyperparameters
2. Fit the model on `X_train` and `y_train`
3. Generate predictions on `X_test`
4. Calculate evaluation metrics by comparing predictions to `y_test`

---

## 19. Model Evaluation

### Evaluation Metrics Explained

**MAE (Mean Absolute Error):**
Average of the absolute differences between predicted and actual values. Easy to interpret — represents the average prediction error in the same units as the target (percentage points).

**MSE (Mean Squared Error):**
Average of the squared differences. Penalizes large errors more heavily than small ones.

**RMSE (Root Mean Squared Error):**
Square root of MSE. Expressed in the same units as the target variable, making it directly interpretable.

**R² Score (Coefficient of Determination):**
Represents the proportion of variance in the target variable explained by the model. Ranges from 0 to 1, where 1 indicates perfect prediction.

---

## 20. Results

### Model Comparison Table

| Model | MAE | MSE | RMSE | R² Score |
|---|---|---|---|---|
| **Linear Regression** | **4.1922** | **26.7790** | **5.1748** | **0.6915** |
| Decision Tree | 5.4226 | 46.8924 | 6.8478 | 0.4599 |
| Random Forest | 4.2171 | 30.8725 | 5.5563 | 0.6444 |

### Best Model: Linear Regression

| Metric | Value | Interpretation |
|---|---|---|
| R² Score | 0.6915 | Explains ~69% of variance in final scores |
| RMSE | 5.1748 | Average error of ~5.17 percentage points |
| MAE | 4.1922 | Average absolute error of ~4.19 percentage points |

### Analysis of Results

1. **Linear Regression** performed the best overall with the highest R² Score (0.6915) and lowest RMSE (5.1748). This suggests that the relationship between input features and the final score is approximately linear, which is expected given how the synthetic dataset was generated (as a weighted linear combination with noise).

2. **Random Forest** came in second with R² = 0.6444. While it can capture non-linear patterns, the relatively small dataset (500 samples) and linear underlying relationship did not give it a significant advantage.

3. **Decision Tree** performed the worst with R² = 0.4599, likely due to overfitting on the training data despite the max_depth constraint.

### Performance Categories Distribution (Test Set)

Based on the best model's predictions on the 100-sample test set:
- **Good (70–84):** Multiple students predicted to perform above average
- **Average (50–69):** The majority of predictions fall in this range
- **Needs Improvement (<50):** A small number of students identified as at-risk

---

## 21. Prediction System

### Command-Line Interface (CLI)
The `src/predict.py` module provides an interactive command-line prediction program:

1. Loads the saved best model from `models/best_student_performance_model.pkl`
2. Prompts the user for six input values with validation
3. Makes a prediction using the loaded model
4. Displays the predicted score and performance category

### Example Prediction

**Input:**
| Parameter | Value |
|---|---|
| Attendance | 85% |
| Study Hours | 12 per week |
| Previous Score | 78% |
| Assignment Performance | 82% |
| Internal Assessment | 75% |
| Participation | 80% |

**Output:** The predicted final score and corresponding performance category are generated by the trained model.

### Web Interface (Optional)
A Streamlit application (`app.py`) provides a web-based interface with:
- Slider inputs for all six parameters
- "Predict Performance" button
- Display of predicted score and performance category
- Input summary table

---

## 22. Advantages

1. **Data-Driven Predictions:** Uses statistical patterns rather than subjective assessment.
2. **Early Identification:** Can predict performance before final examinations.
3. **Multi-Factor Analysis:** Considers six academic indicators simultaneously.
4. **Automated Model Selection:** Objectively chooses the best model based on metrics.
5. **User-Friendly:** Provides both CLI and web interfaces for easy use.
6. **Reproducible:** Fixed random seeds ensure consistent results.
7. **Extensible:** Architecture supports adding new features or models easily.
8. **Performance Categorization:** Translates numerical predictions into actionable categories.
9. **Transparent:** All preprocessing and training steps are documented and visible.
10. **Low Resource Requirements:** Runs on standard hardware without GPU requirements.

---

## 23. Limitations

1. **Synthetic Dataset:** The model is trained on synthetic data, not real-world student records. Performance on real data may differ.
2. **Limited Features:** Only six academic indicators are used. Real student performance depends on many additional factors (socioeconomic background, health, motivation, etc.).
3. **Linear Assumption:** The best model (Linear Regression) assumes linear relationships, which may not hold for all students.
4. **R² Score of 0.69:** While reasonable, the model leaves ~31% of variance unexplained, indicating room for improvement.
5. **No Temporal Analysis:** Does not consider how student performance changes over time within a semester.
6. **Small Dataset:** 500 records may not capture the full diversity of student populations.
7. **Single Outcome:** Predicts only the final examination score, not individual subject performance.
8. **No External Validation:** The model has not been validated against independent external datasets.

---

## 24. Future Enhancements

1. **Real-World Dataset Integration:** Replace synthetic data with actual student records from educational institutions, with appropriate privacy protections.
2. **Deep Learning Models:** Implement neural networks (MLP, LSTM for sequential data) for potentially improved predictions.
3. **Additional Features:** Include attendance patterns over time, assignment submission timeliness, peer interaction metrics, and socioeconomic factors.
4. **Hyperparameter Tuning:** Apply Grid Search CV or Bayesian Optimization for optimal model parameters.
5. **Cross-Validation:** Implement k-fold cross-validation for more robust model evaluation.
6. **Real-Time Dashboard:** Develop a comprehensive educator dashboard with batch prediction and trend analysis capabilities.
7. **Recommendation System:** Generate personalized study improvement recommendations based on predicted weak areas.
8. **Cloud Deployment:** Deploy the prediction system as a RESTful API using Flask/FastAPI on cloud platforms (AWS, GCP, or Azure).
9. **Multi-Subject Prediction:** Extend the system to predict performance in individual subjects.
10. **Student Clustering:** Use unsupervised learning to identify natural student segments for targeted interventions.

---

## 25. Conclusion

This project successfully demonstrates the development of an **AI-Based Student Performance Prediction System** using supervised machine learning. The system was built following a structured methodology that includes data preprocessing, exploratory data analysis, feature selection, multi-model training, evaluation, and deployment.

Three regression models were trained and compared:
- **Linear Regression** achieved the highest R² Score of **0.6915**
- **Random Forest** achieved an R² Score of **0.6444**
- **Decision Tree** achieved an R² Score of **0.4599**

Linear Regression was selected as the best model because it achieved the highest R² Score and lowest RMSE, indicating the most accurate predictions on the test set.

The system provides practical prediction interfaces through both a command-line program and an optional Streamlit web application, making it accessible to educators and administrators.

While the current system uses synthetic data and a limited set of features, the architecture is designed to be extensible. Future enhancements including real-world data integration, deep learning models, and cloud deployment could significantly improve the system's practical utility.

The project demonstrates competency in data science fundamentals, machine learning model development, Python programming, and software engineering practices, meeting the requirements for a B.Tech CSE minor project.

---

## 26. References

1. Pedregosa, F., et al. (2011). "Scikit-learn: Machine Learning in Python." *Journal of Machine Learning Research*, 12, pp. 2825–2830.
2. McKinney, W. (2010). "Data Structures for Statistical Computing in Python." *Proceedings of the 9th Python in Science Conference*, pp. 56–61.
3. Harris, C.R., et al. (2020). "Array programming with NumPy." *Nature*, 585, pp. 357–362.
4. Hunter, J.D. (2007). "Matplotlib: A 2D Graphics Environment." *Computing in Science & Engineering*, 9(3), pp. 90–95.
5. Waskom, M. (2021). "seaborn: statistical data visualization." *Journal of Open Source Software*, 6(60), 3021.
6. Breiman, L. (2001). "Random Forests." *Machine Learning*, 45(1), pp. 5–32.
7. Hastie, T., Tibshirani, R., and Friedman, J. (2009). *The Elements of Statistical Learning*. Springer.
8. Scikit-learn Documentation. https://scikit-learn.org/stable/
9. Pandas Documentation. https://pandas.pydata.org/docs/
10. Streamlit Documentation. https://docs.streamlit.io/

---

## Appendix: How to Convert This Report to PDF

To convert this Markdown report to a PDF:

### Method 1: Using VS Code
1. Install the "Markdown PDF" extension in VS Code.
2. Open this file (`Project_Report.md`).
3. Press `Ctrl+Shift+P` → Type "Markdown PDF: Export (pdf)".
4. The PDF will be saved in the same directory.

### Method 2: Using Pandoc (Command Line)
```bash
pip install pandoc
pandoc documentation/Project_Report.md -o documentation/Project_Report.pdf
```

### Method 3: Using an Online Converter
1. Copy the contents of this file.
2. Visit a Markdown-to-PDF converter (e.g., https://www.markdowntopdf.com/).
3. Paste the content and download the PDF.

"""
Prediction Module for AI-Based Student Performance Prediction System.

This module loads the trained model and allows users to:
- Input student academic parameters via the command line
- Get a predicted final score
- See the performance category

All inputs are validated before prediction.
"""

import os
import sys
import joblib
import numpy as np
import pandas as pd

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import categorize_performance, validate_input, get_model_path, print_section_header


def load_trained_model(filepath=None):
    """
    Load the trained model from a .pkl file.

    Parameters:
        filepath (str): Path to the model file. Uses default if None.

    Returns:
        The loaded model instance.
    """
    if filepath is None:
        filepath = get_model_path()

    if not os.path.exists(filepath):
        print(f"\nError: Model file not found at {filepath}")
        print("Please run 'python src/train_model.py' first to train and save the model.")
        sys.exit(1)

    model = joblib.load(filepath)
    print(f"Model loaded from: {filepath}")
    return model


def get_user_input():
    """
    Interactively collect and validate student performance inputs from the user.

    Returns:
        dict: Validated input values.
    """
    print_section_header("ENTER STUDENT DETAILS")

    inputs = {}
    fields = [
        ("Attendance", "Attendance (%)", 0, 100),
        ("Study_Hours", "Study Hours per Week", 0, 50),
        ("Previous_Score", "Previous Academic Score (%)", 0, 100),
        ("Assignment_Performance", "Assignment Performance (%)", 0, 100),
        ("Internal_Assessment", "Internal Assessment (%)", 0, 100),
        ("Participation", "Participation (%)", 0, 100),
    ]

    for key, label, min_val, max_val in fields:
        while True:
            try:
                value = float(input(f"  Enter {label} [{min_val}-{max_val}]: "))
                value = validate_input(value, label, min_val, max_val)
                inputs[key] = value
                break
            except ValueError as e:
                print(f"  [!] Invalid input: {e}. Please try again.")

    return inputs


def predict_performance(model, inputs):
    """
    Predict a student's final score and performance category.

    Parameters:
        model: Trained machine learning model.
        inputs (dict): Student input features.

    Returns:
        tuple: (predicted_score, category)
    """
    feature_order = [
        "Attendance", "Study_Hours", "Previous_Score",
        "Assignment_Performance", "Internal_Assessment", "Participation"
    ]

    # Create DataFrame with feature names matching training data
    features = pd.DataFrame([[inputs[f] for f in feature_order]], columns=feature_order)

    predicted_score = model.predict(features)[0]
    predicted_score = round(float(predicted_score), 2)

    # Clip to valid range
    predicted_score = max(0, min(100, predicted_score))

    category = categorize_performance(predicted_score)

    return predicted_score, category


def run_prediction():
    """
    Run the complete prediction workflow:
    1. Load the trained model
    2. Get user input
    3. Make prediction
    4. Display results
    """
    print_section_header("AI-BASED STUDENT PERFORMANCE PREDICTION SYSTEM", char="*", width=60)

    # Load model
    model = load_trained_model()

    # Get inputs
    inputs = get_user_input()

    # Predict
    predicted_score, category = predict_performance(model, inputs)

    # Display results
    print_section_header("PREDICTION RESULT")
    print(f"  Predicted Final Score:  {predicted_score:.2f}%")
    print(f"  Performance Category:   {category}")
    print()
    print("  The prediction is based on the trained machine learning model")
    print("  and the academic factors entered.")
    print()


if __name__ == "__main__":
    run_prediction()

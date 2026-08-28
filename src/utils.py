"""
Utility functions for the AI-Based Student Performance Prediction System.

This module contains helper functions used across the project, including:
- Performance categorization
- Input validation
- Dataset generation
- Display formatting
"""

import numpy as np
import pandas as pd
import os


def categorize_performance(score):
    """
    Categorize a predicted score into a performance category.

    Categories:
        85-100 : Excellent
        70-84  : Good
        50-69  : Average
        Below 50: Needs Improvement

    Parameters:
        score (float): The predicted final score.

    Returns:
        str: The performance category.
    """
    if score >= 85:
        return "Excellent"
    elif score >= 70:
        return "Good"
    elif score >= 50:
        return "Average"
    else:
        return "Needs Improvement"


def validate_input(value, name, min_val=0, max_val=100):
    """
    Validate that a numerical input is within the expected range.

    Parameters:
        value (float): The input value to validate.
        name (str): The name of the input field (for error messages).
        min_val (float): Minimum allowed value (default: 0).
        max_val (float): Maximum allowed value (default: 100).

    Returns:
        float: The validated value.

    Raises:
        ValueError: If the value is outside the valid range.
    """
    if not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number. Got: {type(value).__name__}")
    if value < min_val or value > max_val:
        raise ValueError(
            f"{name} must be between {min_val} and {max_val}. Got: {value}"
        )
    return float(value)


def generate_synthetic_dataset(n_samples=500, random_state=42, output_path=None):
    """
    Generate a realistic synthetic student performance dataset.

    The Final_Score is computed as a weighted combination of input features
    with added Gaussian noise for realism. A small number of missing values
    and duplicate rows are intentionally introduced.

    Parameters:
        n_samples (int): Number of student records to generate.
        random_state (int): Seed for reproducibility.
        output_path (str or None): Path to save the CSV file.

    Returns:
        pd.DataFrame: The generated dataset.
    """
    np.random.seed(random_state)

    # Generate input features with realistic distributions
    attendance = np.random.uniform(40, 100, n_samples).round(1)
    study_hours = np.random.uniform(1, 30, n_samples).round(1)
    previous_score = np.random.uniform(35, 100, n_samples).round(1)
    assignment_performance = np.random.uniform(30, 100, n_samples).round(1)
    internal_assessment = np.random.uniform(30, 100, n_samples).round(1)
    participation = np.random.uniform(20, 100, n_samples).round(1)

    # Generate Final_Score using a weighted relationship with noise
    # Weights reflect realistic academic importance
    final_score = (
        0.15 * attendance
        + 0.20 * (study_hours / 30 * 100)   # Normalize study hours to 0-100 scale
        + 0.20 * previous_score
        + 0.15 * assignment_performance
        + 0.15 * internal_assessment
        + 0.10 * participation
        + np.random.normal(0, 5, n_samples)  # Gaussian noise for realism
    )

    # Clip Final_Score to realistic range [30, 100]
    final_score = np.clip(final_score, 30, 100).round(1)

    # Create DataFrame
    df = pd.DataFrame({
        "Student_ID": [f"STU{str(i).zfill(4)}" for i in range(1, n_samples + 1)],
        "Attendance": attendance,
        "Study_Hours": study_hours,
        "Previous_Score": previous_score,
        "Assignment_Performance": assignment_performance,
        "Internal_Assessment": internal_assessment,
        "Participation": participation,
        "Final_Score": final_score,
    })

    # --- Introduce intentional imperfections for preprocessing demonstration ---

    # Add ~2% missing values randomly across numerical columns
    numerical_cols = [
        "Attendance", "Study_Hours", "Previous_Score",
        "Assignment_Performance", "Internal_Assessment", "Participation"
    ]
    n_missing = int(n_samples * 0.02)
    rng = np.random.RandomState(random_state + 1)
    for col in numerical_cols:
        missing_indices = rng.choice(df.index, size=n_missing, replace=False)
        df.loc[missing_indices, col] = np.nan

    # Add ~1% duplicate rows (copy random rows and append)
    n_duplicates = max(5, int(n_samples * 0.01))
    dup_indices = rng.choice(df.index, size=n_duplicates, replace=False)
    duplicates = df.loc[dup_indices].copy()
    df = pd.concat([df, duplicates], ignore_index=True)

    # Save to CSV if output path is provided
    if output_path:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        print(f"Dataset saved to: {output_path}")
        print(f"Total records (with duplicates): {len(df)}")
        print(f"Missing values introduced: ~{n_missing} per numerical column")
        print(f"Duplicate rows introduced: {n_duplicates}")

    return df


def print_section_header(title, char="=", width=60):
    """Print a formatted section header for console output."""
    print(f"\n{char * width}")
    print(f"  {title}")
    print(f"{char * width}\n")


def get_project_root():
    """Get the absolute path to the project root directory."""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_model_path():
    """Get the path to the saved model file."""
    return os.path.join(get_project_root(), "models", "best_student_performance_model.pkl")


def get_dataset_path():
    """Get the path to the dataset CSV file."""
    return os.path.join(get_project_root(), "dataset", "student_performance.csv")


def get_results_path():
    """Get the path to the results directory."""
    return os.path.join(get_project_root(), "results")


# --- Run dataset generation when executed directly ---
if __name__ == "__main__":
    output = get_dataset_path()
    print("Generating synthetic student performance dataset...")
    df = generate_synthetic_dataset(n_samples=500, output_path=output)
    print(f"\nDataset preview:\n{df.head(10)}")
    print(f"\nDataset shape: {df.shape}")

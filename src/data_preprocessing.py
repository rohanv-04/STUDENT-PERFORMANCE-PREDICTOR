"""
Data Preprocessing Module for AI-Based Student Performance Prediction System.

This module handles:
- Loading the dataset
- Displaying dataset information
- Checking and handling missing values
- Checking and removing duplicates
- Validating value ranges
- Separating features and target
- Splitting into training and testing sets
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import print_section_header, get_dataset_path


def load_dataset(filepath=None):
    """
    Load the student performance dataset from a CSV file.

    Parameters:
        filepath (str): Path to the CSV file. Uses default if None.

    Returns:
        pd.DataFrame: The loaded dataset.
    """
    if filepath is None:
        filepath = get_dataset_path()

    print(f"Loading dataset from: {filepath}")
    df = pd.read_csv(filepath)
    print(f"Dataset loaded successfully! Shape: {df.shape}")
    return df


def display_dataset_info(df):
    """
    Display comprehensive information about the dataset.

    Parameters:
        df (pd.DataFrame): The dataset to inspect.
    """
    print_section_header("DATASET OVERVIEW")

    print("--- First 5 Rows ---")
    print(df.head())
    print()

    print("--- Last 5 Rows ---")
    print(df.tail())
    print()

    print(f"--- Shape ---\nRows: {df.shape[0]}, Columns: {df.shape[1]}\n")

    print("--- Column Names ---")
    for col in df.columns:
        print(f"  • {col}")
    print()

    print("--- Data Types ---")
    print(df.dtypes)
    print()

    print("--- Statistical Summary ---")
    print(df.describe())
    print()


def check_missing_values(df):
    """
    Check and report missing values in the dataset.

    Parameters:
        df (pd.DataFrame): The dataset to check.

    Returns:
        pd.Series: Count of missing values per column.
    """
    print_section_header("MISSING VALUE ANALYSIS")

    missing = df.isnull().sum()
    missing_pct = (df.isnull().sum() / len(df) * 100).round(2)

    missing_report = pd.DataFrame({
        "Missing_Count": missing,
        "Missing_Percentage": missing_pct
    })

    print(missing_report)
    print(f"\nTotal missing values: {missing.sum()}")
    return missing


def check_duplicates(df):
    """
    Check and report duplicate rows in the dataset.

    Parameters:
        df (pd.DataFrame): The dataset to check.

    Returns:
        int: Number of duplicate rows found.
    """
    print_section_header("DUPLICATE ANALYSIS")

    n_duplicates = df.duplicated().sum()
    print(f"Number of duplicate rows: {n_duplicates}")

    if n_duplicates > 0:
        print("\nSample duplicate rows:")
        print(df[df.duplicated(keep=False)].head(10))

    return n_duplicates


def remove_duplicates(df):
    """
    Remove duplicate rows from the dataset.

    Parameters:
        df (pd.DataFrame): The dataset with potential duplicates.

    Returns:
        pd.DataFrame: The cleaned dataset without duplicates.
    """
    n_before = len(df)
    df_clean = df.drop_duplicates().reset_index(drop=True)
    n_after = len(df_clean)
    print(f"Removed {n_before - n_after} duplicate rows. Shape: {n_before} -> {n_after}")
    return df_clean


def handle_missing_values(df):
    """
    Handle missing values using median imputation for numerical columns.

    Median is preferred over mean because it is robust to outliers.

    Parameters:
        df (pd.DataFrame): The dataset with missing values.

    Returns:
        pd.DataFrame: The dataset with missing values imputed.
    """
    print_section_header("HANDLING MISSING VALUES")

    numerical_cols = df.select_dtypes(include=[np.number]).columns.tolist()

    for col in numerical_cols:
        n_missing = df[col].isnull().sum()
        if n_missing > 0:
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            print(f"  {col}: Filled {n_missing} missing values with median = {median_val}")

    print(f"\nRemaining missing values: {df.isnull().sum().sum()}")
    return df


def validate_ranges(df):
    """
    Check for invalid or out-of-range values and clip them.

    Parameters:
        df (pd.DataFrame): The dataset to validate.

    Returns:
        pd.DataFrame: The dataset with corrected value ranges.
    """
    print_section_header("VALUE RANGE VALIDATION")

    range_rules = {
        "Attendance": (0, 100),
        "Study_Hours": (0, 50),
        "Previous_Score": (0, 100),
        "Assignment_Performance": (0, 100),
        "Internal_Assessment": (0, 100),
        "Participation": (0, 100),
        "Final_Score": (0, 100),
    }

    for col, (min_val, max_val) in range_rules.items():
        if col in df.columns:
            out_of_range = ((df[col] < min_val) | (df[col] > max_val)).sum()
            if out_of_range > 0:
                print(f"  {col}: {out_of_range} values outside [{min_val}, {max_val}] - clipping.")
                df[col] = df[col].clip(min_val, max_val)
            else:
                print(f"  {col}: All values within [{min_val}, {max_val}] [OK]")

    return df


def prepare_features_target(df):
    """
    Separate the dataset into feature matrix X and target vector y.

    Student_ID is excluded from features to prevent data leakage.

    Parameters:
        df (pd.DataFrame): The cleaned dataset.

    Returns:
        tuple: (X, y) where X is the feature DataFrame and y is the target Series.
    """
    print_section_header("FEATURE-TARGET SEPARATION")

    feature_columns = [
        "Attendance", "Study_Hours", "Previous_Score",
        "Assignment_Performance", "Internal_Assessment", "Participation"
    ]

    X = df[feature_columns].copy()
    y = df["Final_Score"].copy()

    print(f"Features (X): {X.shape} - Columns: {list(X.columns)}")
    print(f"Target  (y): {y.shape} - Column: Final_Score")
    print("\nNote: Student_ID is excluded from features to prevent data leakage.")

    return X, y


def split_data(X, y, test_size=0.2, random_state=42):
    """
    Split the data into training and testing sets.

    Parameters:
        X (pd.DataFrame): Feature matrix.
        y (pd.Series): Target vector.
        test_size (float): Proportion for the test set (default: 0.2).
        random_state (int): Seed for reproducibility.

    Returns:
        tuple: (X_train, X_test, y_train, y_test)
    """
    print_section_header("TRAIN-TEST SPLIT")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    print(f"Training set: X_train={X_train.shape}, y_train={y_train.shape}")
    print(f"Testing set:  X_test={X_test.shape}, y_test={y_test.shape}")
    print(f"Test size: {test_size * 100:.0f}% | Random state: {random_state}")

    return X_train, X_test, y_train, y_test


def run_preprocessing_pipeline(filepath=None):
    """
    Execute the full data preprocessing pipeline.

    Parameters:
        filepath (str): Path to the dataset CSV. Uses default if None.

    Returns:
        tuple: (X_train, X_test, y_train, y_test, df_clean)
    """
    print_section_header("DATA PREPROCESSING PIPELINE", char="*", width=60)

    # Step 1: Load data
    df = load_dataset(filepath)

    # Step 2: Display overview
    display_dataset_info(df)

    # Step 3: Check missing values
    check_missing_values(df)

    # Step 4: Check duplicates
    check_duplicates(df)

    # Step 5: Remove duplicates
    df = remove_duplicates(df)

    # Step 6: Handle missing values (median imputation)
    df = handle_missing_values(df)

    # Step 7: Validate ranges
    df = validate_ranges(df)

    # Step 8: Separate features and target
    X, y = prepare_features_target(df)

    # Step 9: Split data
    X_train, X_test, y_train, y_test = split_data(X, y)

    print_section_header("PREPROCESSING COMPLETE", char="*", width=60)
    return X_train, X_test, y_train, y_test, df


# --- Run preprocessing pipeline when executed directly ---
if __name__ == "__main__":
    X_train, X_test, y_train, y_test, df_clean = run_preprocessing_pipeline()
    print(f"\nFinal cleaned dataset shape: {df_clean.shape}")

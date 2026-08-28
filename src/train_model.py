"""
Model Training Module for AI-Based Student Performance Prediction System.

This module handles:
- Training multiple regression models (Linear Regression, Decision Tree, Random Forest)
- Evaluating each model using MAE, MSE, RMSE, R² Score
- Comparing model performance
- Selecting the best model
- Saving the best model and results
- Generating visualizations (model comparison, actual vs predicted, residuals, feature importance)
"""

import pandas as pd
import numpy as np
import os
import sys
import joblib
import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for saving figures
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.utils import (
    print_section_header, categorize_performance,
    get_project_root, get_model_path
)
from src.data_preprocessing import run_preprocessing_pipeline


def get_models():
    """
    Define and return a dictionary of regression models to train.

    Returns:
        dict: {model_name: model_instance}
    """
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42, max_depth=5),
        "Random Forest": RandomForestRegressor(
            n_estimators=200, random_state=42, max_depth=10
        ),
    }
    return models


def evaluate_model(model, X_test, y_test):
    """
    Evaluate a trained model using standard regression metrics.

    Parameters:
        model: The trained model.
        X_test (pd.DataFrame): Test features.
        y_test (pd.Series): Actual test target values.

    Returns:
        dict: Evaluation metrics {MAE, MSE, RMSE, R2_Score}.
    """
    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    return {
        "MAE": round(mae, 4),
        "MSE": round(mse, 4),
        "RMSE": round(rmse, 4),
        "R2_Score": round(r2, 4),
    }


def train_and_evaluate_all(X_train, X_test, y_train, y_test):
    """
    Train all models and evaluate their performance.

    Parameters:
        X_train, X_test: Training and test feature matrices.
        y_train, y_test: Training and test target vectors.

    Returns:
        tuple: (results_dict, trained_models_dict)
    """
    print_section_header("MODEL TRAINING & EVALUATION")

    models = get_models()
    results = {}
    trained_models = {}

    for name, model in models.items():
        print(f"\nTraining: {name}...")
        model.fit(X_train, y_train)
        metrics = evaluate_model(model, X_test, y_test)
        results[name] = metrics
        trained_models[name] = model

        print(f"  MAE:  {metrics['MAE']}")
        print(f"  MSE:  {metrics['MSE']}")
        print(f"  RMSE: {metrics['RMSE']}")
        print(f"  R²:   {metrics['R2_Score']}")

    return results, trained_models


def compare_models(results):
    """
    Create a comparison table of all model results.

    Parameters:
        results (dict): {model_name: {metrics}} dictionary.

    Returns:
        pd.DataFrame: Comparison table.
    """
    print_section_header("MODEL COMPARISON")

    comparison = pd.DataFrame(results).T
    comparison.index.name = "Model"
    comparison = comparison.reset_index()
    comparison.columns = ["Model", "MAE", "MSE", "RMSE", "R2_Score"]

    print(comparison.to_string(index=False))
    return comparison


def select_best_model(results, trained_models):
    """
    Select the best model based on R² score (primary) and RMSE (secondary).

    Parameters:
        results (dict): Evaluation results for all models.
        trained_models (dict): Trained model instances.

    Returns:
        tuple: (best_model_name, best_model_instance, best_metrics)
    """
    print_section_header("BEST MODEL SELECTION")

    # Sort by R² (descending), then by RMSE (ascending)
    best_name = max(results, key=lambda k: results[k]["R2_Score"])
    best_model = trained_models[best_name]
    best_metrics = results[best_name]

    print(f"Best Model: {best_name}")
    print(f"  R² Score: {best_metrics['R2_Score']}")
    print(f"  RMSE:     {best_metrics['RMSE']}")
    print(f"  MAE:      {best_metrics['MAE']}")

    return best_name, best_model, best_metrics


def save_model(model, model_name, filepath=None):
    """
    Save the trained model to a .pkl file using joblib.

    Parameters:
        model: The trained model to save.
        model_name (str): Name of the model (for metadata).
        filepath (str): Path to save. Uses default if None.
    """
    if filepath is None:
        filepath = get_model_path()

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    joblib.dump(model, filepath)
    print(f"\nModel saved: {filepath}")
    print(f"Model type:  {model_name}")


def save_comparison_csv(comparison_df, filepath=None):
    """Save model comparison results to CSV."""
    if filepath is None:
        filepath = os.path.join(get_project_root(), "results", "model_comparison.csv")

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    comparison_df.to_csv(filepath, index=False)
    print(f"Model comparison saved to: {filepath}")


def save_predictions_csv(X_test, y_test, best_model, df_clean, filepath=None):
    """
    Generate predictions on the test set and save to CSV.

    Parameters:
        X_test: Test feature matrix.
        y_test: Actual test target values.
        best_model: Trained best model.
        df_clean: Cleaned dataset for Student_ID mapping.
        filepath: Output CSV path.
    """
    if filepath is None:
        filepath = os.path.join(get_project_root(), "results", "predictions.csv")

    y_pred = best_model.predict(X_test)

    predictions_df = pd.DataFrame({
        "Student_ID": [f"TEST_{str(i).zfill(4)}" for i in range(1, len(y_test) + 1)],
        "Actual_Final_Score": y_test.values.round(2),
        "Predicted_Final_Score": y_pred.round(2),
        "Prediction_Error": (y_test.values - y_pred).round(2),
        "Performance_Category": [categorize_performance(s) for s in y_pred],
    })

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    predictions_df.to_csv(filepath, index=False)
    print(f"Predictions saved to: {filepath}")
    return predictions_df


def save_feature_importance(model, feature_names, filepath=None):
    """
    Save feature importance from Random Forest model.

    Parameters:
        model: Trained Random Forest model (must have feature_importances_).
        feature_names (list): List of feature names.
        filepath: Output CSV path.
    """
    if filepath is None:
        filepath = os.path.join(get_project_root(), "results", "feature_importance.csv")

    importance_df = pd.DataFrame({
        "Feature": feature_names,
        "Importance": model.feature_importances_
    }).sort_values("Importance", ascending=False).reset_index(drop=True)

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    importance_df.to_csv(filepath, index=False)
    print(f"Feature importance saved to: {filepath}")
    return importance_df


# ==================== VISUALIZATION FUNCTIONS ====================


def plot_model_comparison(comparison_df, save_dir=None):
    """Create a bar chart comparing model performance metrics."""
    if save_dir is None:
        save_dir = os.path.join(get_project_root(), "results", "figures")
    os.makedirs(save_dir, exist_ok=True)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # R² Score comparison
    colors = ["#2ecc71", "#3498db", "#e74c3c"]
    axes[0].bar(comparison_df["Model"], comparison_df["R2_Score"], color=colors, edgecolor="black")
    axes[0].set_title("Model Comparison — R² Score", fontsize=14, fontweight="bold")
    axes[0].set_xlabel("Model", fontsize=12)
    axes[0].set_ylabel("R² Score", fontsize=12)
    axes[0].set_ylim(0, 1.05)
    for i, v in enumerate(comparison_df["R2_Score"]):
        axes[0].text(i, v + 0.02, f"{v:.4f}", ha="center", fontsize=10, fontweight="bold")

    # RMSE comparison
    axes[1].bar(comparison_df["Model"], comparison_df["RMSE"], color=colors, edgecolor="black")
    axes[1].set_title("Model Comparison — RMSE", fontsize=14, fontweight="bold")
    axes[1].set_xlabel("Model", fontsize=12)
    axes[1].set_ylabel("RMSE", fontsize=12)
    for i, v in enumerate(comparison_df["RMSE"]):
        axes[1].text(i, v + 0.1, f"{v:.4f}", ha="center", fontsize=10, fontweight="bold")

    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "model_comparison.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: model_comparison.png")


def plot_actual_vs_predicted(y_test, best_model, X_test, best_name, save_dir=None):
    """Create an actual vs predicted scatter plot for the best model."""
    if save_dir is None:
        save_dir = os.path.join(get_project_root(), "results", "figures")
    os.makedirs(save_dir, exist_ok=True)

    y_pred = best_model.predict(X_test)

    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(y_test, y_pred, alpha=0.6, color="#3498db", edgecolor="black", s=50, label="Predictions")

    # Perfect prediction line
    min_val = min(y_test.min(), y_pred.min()) - 2
    max_val = max(y_test.max(), y_pred.max()) + 2
    ax.plot([min_val, max_val], [min_val, max_val], "r--", linewidth=2, label="Perfect Prediction")

    ax.set_title(f"Actual vs Predicted Final Score ({best_name})", fontsize=14, fontweight="bold")
    ax.set_xlabel("Actual Final Score", fontsize=12)
    ax.set_ylabel("Predicted Final Score", fontsize=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "actual_vs_predicted.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: actual_vs_predicted.png")


def plot_residuals(y_test, best_model, X_test, best_name, save_dir=None):
    """Create a residual plot for the best model."""
    if save_dir is None:
        save_dir = os.path.join(get_project_root(), "results", "figures")
    os.makedirs(save_dir, exist_ok=True)

    y_pred = best_model.predict(X_test)
    residuals = y_test - y_pred

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    # Residual scatter plot
    axes[0].scatter(y_pred, residuals, alpha=0.6, color="#e74c3c", edgecolor="black", s=50)
    axes[0].axhline(y=0, color="black", linestyle="--", linewidth=1.5)
    axes[0].set_title(f"Residual Plot ({best_name})", fontsize=14, fontweight="bold")
    axes[0].set_xlabel("Predicted Final Score", fontsize=12)
    axes[0].set_ylabel("Residual (Actual - Predicted)", fontsize=12)
    axes[0].grid(True, alpha=0.3)

    # Residual distribution
    axes[1].hist(residuals, bins=25, color="#9b59b6", edgecolor="black", alpha=0.7)
    axes[1].set_title(f"Residual Distribution ({best_name})", fontsize=14, fontweight="bold")
    axes[1].set_xlabel("Residual", fontsize=12)
    axes[1].set_ylabel("Frequency", fontsize=12)
    axes[1].axvline(x=0, color="red", linestyle="--", linewidth=1.5)
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "residual_analysis.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: residual_analysis.png")


def plot_feature_importance(importance_df, save_dir=None):
    """Create a feature importance bar chart from Random Forest."""
    if save_dir is None:
        save_dir = os.path.join(get_project_root(), "results", "figures")
    os.makedirs(save_dir, exist_ok=True)

    fig, ax = plt.subplots(figsize=(10, 6))
    colors = sns.color_palette("viridis", len(importance_df))

    bars = ax.barh(
        importance_df["Feature"], importance_df["Importance"],
        color=colors, edgecolor="black"
    )

    ax.set_title("Feature Importance (Random Forest)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Importance Score", fontsize=12)
    ax.set_ylabel("Feature", fontsize=12)
    ax.invert_yaxis()

    # Add value labels
    for bar, val in zip(bars, importance_df["Importance"]):
        ax.text(bar.get_width() + 0.005, bar.get_y() + bar.get_height() / 2,
                f"{val:.4f}", va="center", fontsize=10)

    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "feature_importance.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: feature_importance.png")


# ==================== EDA VISUALIZATION FUNCTIONS ====================


def plot_eda_visualizations(df, save_dir=None):
    """
    Generate all EDA visualizations and save to the figures directory.

    Parameters:
        df (pd.DataFrame): Cleaned dataset.
        save_dir (str): Directory to save figures.
    """
    if save_dir is None:
        save_dir = os.path.join(get_project_root(), "results", "figures")
    os.makedirs(save_dir, exist_ok=True)

    print_section_header("GENERATING EDA VISUALIZATIONS")

    # --- Target Distribution ---
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    axes[0].hist(df["Final_Score"], bins=25, color="#3498db", edgecolor="black", alpha=0.7)
    axes[0].set_title("Distribution of Final Score", fontsize=14, fontweight="bold")
    axes[0].set_xlabel("Final Score", fontsize=12)
    axes[0].set_ylabel("Frequency", fontsize=12)

    axes[1].boxplot(df["Final_Score"], patch_artist=True,
                    boxprops=dict(facecolor="#3498db", color="black"),
                    medianprops=dict(color="red", linewidth=2))
    axes[1].set_title("Boxplot of Final Score", fontsize=14, fontweight="bold")
    axes[1].set_ylabel("Final Score", fontsize=12)

    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "target_distribution.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: target_distribution.png")

    # --- Feature Distributions ---
    features = ["Attendance", "Study_Hours", "Previous_Score",
                "Assignment_Performance", "Internal_Assessment", "Participation"]

    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    colors = ["#2ecc71", "#e74c3c", "#9b59b6", "#f39c12", "#1abc9c", "#e67e22"]

    for idx, (feat, color) in enumerate(zip(features, colors)):
        row, col = divmod(idx, 3)
        axes[row, col].hist(df[feat], bins=25, color=color, edgecolor="black", alpha=0.7)
        axes[row, col].set_title(f"Distribution of {feat}", fontsize=12, fontweight="bold")
        axes[row, col].set_xlabel(feat, fontsize=10)
        axes[row, col].set_ylabel("Frequency", fontsize=10)

    plt.suptitle("Feature Distributions", fontsize=16, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "feature_distributions.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: feature_distributions.png")

    # --- Scatter Plots: Features vs Final Score ---
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))

    for idx, (feat, color) in enumerate(zip(features, colors)):
        row, col = divmod(idx, 3)
        axes[row, col].scatter(df[feat], df["Final_Score"], alpha=0.4, color=color, edgecolor="black", s=30)
        axes[row, col].set_title(f"{feat} vs Final Score", fontsize=12, fontweight="bold")
        axes[row, col].set_xlabel(feat, fontsize=10)
        axes[row, col].set_ylabel("Final Score", fontsize=10)
        axes[row, col].grid(True, alpha=0.3)

    plt.suptitle("Feature vs Final Score Relationships", fontsize=16, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "feature_vs_target_scatter.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: feature_vs_target_scatter.png")

    # --- Correlation Heatmap ---
    numerical_cols = features + ["Final_Score"]
    corr_matrix = df[numerical_cols].corr()

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm",
                center=0, square=True, linewidths=1,
                cbar_kws={"shrink": 0.8}, ax=ax)
    ax.set_title("Correlation Matrix Heatmap", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "correlation_heatmap.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: correlation_heatmap.png")

    # --- Feature Boxplots ---
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    for idx, (feat, color) in enumerate(zip(features, colors)):
        row, col = divmod(idx, 3)
        axes[row, col].boxplot(df[feat].dropna(), patch_artist=True,
                               boxprops=dict(facecolor=color, color="black"),
                               medianprops=dict(color="red", linewidth=2))
        axes[row, col].set_title(f"Boxplot of {feat}", fontsize=12, fontweight="bold")
        axes[row, col].set_ylabel(feat, fontsize=10)

    plt.suptitle("Feature Boxplots", fontsize=16, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(os.path.join(save_dir, "feature_boxplots.png"), dpi=150, bbox_inches="tight")
    plt.close()
    print("Saved: feature_boxplots.png")


# ==================== MAIN TRAINING PIPELINE ====================


def run_training_pipeline():
    """
    Execute the complete model training pipeline:
    1. Preprocess data
    2. Generate EDA visualizations
    3. Train models
    4. Evaluate and compare
    5. Select best model
    6. Save model, results, and visualizations
    """
    print_section_header("FULL TRAINING PIPELINE", char="*", width=60)

    # Step 1: Preprocessing
    X_train, X_test, y_train, y_test, df_clean = run_preprocessing_pipeline()

    # Step 2: EDA Visualizations
    plot_eda_visualizations(df_clean)

    # Step 3: Train and evaluate models
    results, trained_models = train_and_evaluate_all(X_train, X_test, y_train, y_test)

    # Step 4: Compare models
    comparison_df = compare_models(results)

    # Step 5: Select best model
    best_name, best_model, best_metrics = select_best_model(results, trained_models)

    # Step 6: Save comparison CSV
    save_comparison_csv(comparison_df)

    # Step 7: Save best model
    save_model(best_model, best_name)

    # Step 8: Save predictions
    save_predictions_csv(X_test, y_test, best_model, df_clean)

    # Step 9: Feature importance (from Random Forest model)
    rf_model = trained_models["Random Forest"]
    feature_names = X_train.columns.tolist()
    importance_df = save_feature_importance(rf_model, feature_names)

    # Step 10: Generate model visualizations
    print_section_header("GENERATING MODEL VISUALIZATIONS")
    plot_model_comparison(comparison_df)
    plot_actual_vs_predicted(y_test, best_model, X_test, best_name)
    plot_residuals(y_test, best_model, X_test, best_name)
    plot_feature_importance(importance_df)

    # Final summary
    print_section_header("TRAINING PIPELINE COMPLETE", char="*", width=60)
    print(f"Best Model:      {best_name}")
    print(f"R² Score:        {best_metrics['R2_Score']}")
    print(f"RMSE:            {best_metrics['RMSE']}")
    print(f"MAE:             {best_metrics['MAE']}")
    print(f"Model saved at:  {get_model_path()}")

    return results, trained_models, best_name, best_model, comparison_df, importance_df


if __name__ == "__main__":
    run_training_pipeline()

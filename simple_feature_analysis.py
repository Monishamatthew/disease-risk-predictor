import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.inspection import permutation_importance

def analyze_feature_importance():
    """Comprehensive feature importance analysis"""
    print("=== FEATURE IMPORTANCE ANALYSIS ===")
    
    # Load data and models
    print("Loading models and test data...")
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    # Load models
    lr_model = joblib.load('models/logistic_regression_model.pkl')
    rf_model = joblib.load('models/randomforest_model.pkl')
    
    feature_names = X_test.columns
    print(f"Features: {list(feature_names)}")
    
    # === LOGISTIC REGRESSION ANALYSIS ===
    print("\n=== LOGISTIC REGRESSION FEATURE IMPORTANCE ===")
    
    # Get coefficients
    lr_coefficients = lr_model.coef_[0]
    lr_df = pd.DataFrame({
        'Feature': feature_names,
        'Coefficient': lr_coefficients,
        'Abs_Coefficient': np.abs(lr_coefficients)
    }).sort_values('Abs_Coefficient', ascending=False)
    
    print("Feature Coefficients (sorted by absolute value):")
    for idx, row in lr_df.iterrows():
        direction = "(increases risk)" if row['Coefficient'] > 0 else "(decreases risk)"
        print(f"{row['Feature']}: {row['Coefficient']:.4f} {direction}")
    
    # Top risk factors and protective factors
    print(f"\nTop 3 Risk Factors (positive coefficients):")
    risk_factors = lr_df[lr_df['Coefficient'] > 0].head(3)
    for _, row in risk_factors.iterrows():
        print(f"  {row['Feature']}: +{row['Coefficient']:.4f}")
    
    print(f"\nTop 3 Protective Factors (negative coefficients):")
    protective_factors = lr_df[lr_df['Coefficient'] < 0].tail(3)
    for _, row in protective_factors.iterrows():
        print(f"  {row['Feature']}: {row['Coefficient']:.4f}")
    
    # === RANDOM FOREST ANALYSIS ===
    print("\n=== RANDOM FOREST FEATURE IMPORTANCE ===")
    
    # Get feature importances
    rf_importances = rf_model.feature_importances_
    rf_df = pd.DataFrame({
        'Feature': feature_names,
        'Importance': rf_importances
    }).sort_values('Importance', ascending=False)
    
    print("Feature Importances (Gini importance):")
    for idx, row in rf_df.iterrows():
        print(f"{row['Feature']}: {row['Importance']:.4f}")
    
    # Permutation importance (more reliable)
    print(f"\nPermutation Importance (more reliable):")
    perm_importance = permutation_importance(rf_model, X_test, y_test, n_repeats=10, random_state=42)
    
    perm_df = pd.DataFrame({
        'Feature': feature_names,
        'Permutation_Importance': perm_importance.importances_mean,
        'Permutation_Std': perm_importance.importances_std
    }).sort_values('Permutation_Importance', ascending=False)
    
    for idx, row in perm_df.iterrows():
        print(f"{row['Feature']}: {row['Permutation_Importance']:.4f} ± {row['Permutation_Std']:.4f}")
    
    # === COMPARISON ANALYSIS ===
    print("\n=== FEATURE IMPORTANCE COMPARISON ===")
    
    # Normalize importance scores for comparison
    lr_normalized = lr_df['Abs_Coefficient'] / lr_df['Abs_Coefficient'].sum()
    rf_normalized = rf_df['Importance'] / rf_df['Importance'].sum()
    
    comparison_df = pd.DataFrame({
        'Feature': feature_names,
        'Logistic_Regression': lr_normalized.values,
        'Random_Forest': rf_normalized.values
    }).sort_values('Logistic_Regression', ascending=False)
    
    print("Normalized Feature Importance Comparison:")
    print(comparison_df.round(4))
    
    # Calculate correlation between model rankings
    lr_rank = lr_df['Abs_Coefficient'].rank(ascending=False)
    rf_rank = rf_df['Importance'].rank(ascending=False)
    
    rank_correlation = np.corrcoef(lr_rank, rf_rank)[0, 1]
    print(f"\nRank Correlation between models: {rank_correlation:.3f}")
    
    # === FEATURE INTERPRETATION ===
    print("\n=== FEATURE INTERPRETATION ===")
    
    print("Medical Interpretation of Top Features:")
    
    # Get top 5 features from both models
    top_lr = lr_df.head(5)['Feature'].tolist()
    top_rf = rf_df.head(5)['Feature'].tolist()
    
    # Combine and get unique top features
    top_features = list(set(top_lr + top_rf))
    
    feature_descriptions = {
        'Glucose': 'Blood glucose level - Primary indicator of diabetes',
        'BMI': 'Body Mass Index - Measure of body fat based on height and weight',
        'Age': 'Patient age - Risk increases with age',
        'DiabetesPedigreeFunction': 'Genetic predisposition based on family history',
        'Pregnancies': 'Number of pregnancies - Affects glucose metabolism',
        'BloodPressure': 'Blood pressure - Cardiovascular health indicator',
        'SkinThickness': 'Skin fold thickness - Body composition measure',
        'Insulin': 'Insulin level - Hormone for blood sugar regulation'
    }
    
    for feature in top_features:
        description = feature_descriptions.get(feature, 'Medical measurement')
        lr_imp = lr_df[lr_df['Feature'] == feature]['Abs_Coefficient'].iloc[0]
        rf_imp = rf_df[rf_df['Feature'] == feature]['Importance'].iloc[0]
        
        print(f"\n{feature}:")
        print(f"  Description: {description}")
        print(f"  LR Importance: {lr_imp:.4f}")
        print(f"  RF Importance: {rf_imp:.4f}")
    
    # === SAVE RESULTS ===
    print("\n=== SAVING RESULTS ===")
    
    # Save comparison table
    comparison_df.to_csv('feature_importance_comparison.csv', index=False)
    print("Comparison saved to: feature_importance_comparison.csv")
    
    # Save individual model results
    lr_df.to_csv('logistic_regression_importance.csv', index=False)
    rf_df.to_csv('random_forest_importance.csv', index=False)
    perm_df.to_csv('permutation_importance.csv', index=False)
    
    print("Individual results saved:")
    print("- logistic_regression_importance.csv")
    print("- random_forest_importance.csv")
    print("- permutation_importance.csv")
    
    # === CREATE VISUALIZATION ===
    print("\n=== CREATING VISUALIZATION ===")
    
    try:
        # Create comparison plot
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Logistic Regression coefficients
        lr_plot = lr_df.sort_values('Coefficient', ascending=True)
        colors = ['red' if x > 0 else 'blue' for x in lr_plot['Coefficient']]
        ax1.barh(lr_plot['Feature'], lr_plot['Coefficient'], color=colors, alpha=0.7)
        ax1.set_xlabel('Coefficient Value')
        ax1.set_title('Logistic Regression - Feature Coefficients')
        ax1.axvline(x=0, color='black', linestyle='-', alpha=0.3)
        
        # Add legend
        import matplotlib.patches as mpatches
        red_patch = mpatches.Patch(color='red', alpha=0.7, label='Increases Risk')
        blue_patch = mpatches.Patch(color='blue', alpha=0.7, label='Decreases Risk')
        ax1.legend(handles=[red_patch, blue_patch])
        
        # Random Forest importance
        rf_plot = rf_df.sort_values('Importance', ascending=True)
        ax2.barh(rf_plot['Feature'], rf_plot['Importance'], color='green', alpha=0.7)
        ax2.set_xlabel('Feature Importance')
        ax2.set_title('Random Forest - Feature Importance')
        
        plt.tight_layout()
        plt.savefig('feature_importance_comparison.png', dpi=300, bbox_inches='tight')
        print("Visualization saved as: feature_importance_comparison.png")
        
    except Exception as e:
        print(f"Error creating visualization: {e}")
    
    # === SUMMARY ===
    print("\n=== FEATURE IMPORTANCE SUMMARY ===")
    
    print("Key Findings:")
    print(f"1. Most Important Feature (LR): {lr_df.iloc[0]['Feature']} ({lr_df.iloc[0]['Abs_Coefficient']:.4f})")
    print(f"2. Most Important Feature (RF): {rf_df.iloc[0]['Feature']} ({rf_df.iloc[0]['Importance']:.4f})")
    print(f"3. Model Agreement: {rank_correlation:.1%} correlation in feature rankings")
    print(f"4. Top Risk Factor: {lr_df[lr_df['Coefficient'] > 0].iloc[0]['Feature']}")
    print(f"5. Top Protective Factor: {lr_df[lr_df['Coefficient'] < 0].iloc[0]['Feature']}")
    
    print(f"\nModel Explainability:")
    print(f"- Logistic Regression: Highly interpretable (coefficients show direction)")
    print(f"- Random Forest: Less interpretable but captures non-linear relationships")
    print(f"- Both models agree on importance of: {set(top_lr[:3]) & set(top_rf[:3])}")
    
    return comparison_df, lr_df, rf_df

if __name__ == "__main__":
    try:
        results = analyze_feature_importance()
        print(f"\nFeature importance analysis completed successfully!")
    except FileNotFoundError:
        print("Error: Model files not found. Please train models first.")
    except Exception as e:
        print(f"Error during analysis: {e}")

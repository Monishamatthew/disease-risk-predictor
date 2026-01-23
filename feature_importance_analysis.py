import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.inspection import permutation_importance
import warnings
warnings.filterwarnings('ignore')

def load_models_and_data():
    """Load all trained models and test data"""
    print("=== FEATURE IMPORTANCE ANALYSIS ===")
    print("Loading models and data...")
    
    # Load test data
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    models = {}
    
    # Load Logistic Regression
    try:
        lr_model = joblib.load('models/logistic_regression_model.pkl')
        models['Logistic Regression'] = lr_model
        print("Loaded Logistic Regression model")
    except FileNotFoundError:
        print("Logistic Regression model not found")
    
    # Load Random Forest
    try:
        rf_model = joblib.load('models/randomforest_model.pkl')
        models['Random Forest'] = rf_model
        print("Loaded Random Forest model")
    except FileNotFoundError:
        print("Random Forest model not found")
    
    print(f"Test data shape: {X_test.shape}")
    print(f"Feature names: {list(X_test.columns)}")
    
    return models, X_test, y_test

def analyze_logistic_regression_importance(model, X_test, y_test):
    """Analyze feature importance for Logistic Regression"""
    print("\n=== LOGISTIC REGRESSION FEATURE IMPORTANCE ===")
    
    # Get coefficients
    coefficients = model.coef_[0]
    feature_names = X_test.columns
    
    # Create DataFrame
    coef_df = pd.DataFrame({
        'Feature': feature_names,
        'Coefficient': coefficients,
        'Abs_Coefficient': np.abs(coefficients)
    }).sort_values('Abs_Coefficient', ascending=False)
    
    print("Feature Coefficients (sorted by absolute value):")
    for idx, row in coef_df.iterrows():
        direction = "↑" if row['Coefficient'] > 0 else "↓"
        print(f"{row['Feature']}: {row['Coefficient']:.4f} {direction}")
    
    # Interpretation
    print(f"\nInterpretation:")
    print(f"- Positive coefficients increase diabetes risk")
    print(f"- Negative coefficients decrease diabetes risk")
    print(f"- Higher absolute values = stronger impact")
    
    return coef_df

def analyze_random_forest_importance(model, X_test, y_test):
    """Analyze feature importance for Random Forest"""
    print("\n=== RANDOM FOREST FEATURE IMPORTANCE ===")
    
    # Get feature importances
    importances = model.feature_importances_
    feature_names = X_test.columns
    
    # Create DataFrame
    importance_df = pd.DataFrame({
        'Feature': feature_names,
        'Importance': importances
    }).sort_values('Importance', ascending=False)
    
    print("Feature Importances (Gini importance):")
    for idx, row in importance_df.iterrows():
        print(f"{row['Feature']}: {row['Importance']:.4f}")
    
    # Permutation importance
    print(f"\nPermutation Importance (more reliable):")
    perm_importance = permutation_importance(model, X_test, y_test, n_repeats=10, random_state=42)
    
    perm_df = pd.DataFrame({
        'Feature': feature_names,
        'Permutation_Importance': perm_importance.importances_mean,
        'Permutation_Std': perm_importance.importances_std
    }).sort_values('Permutation_Importance', ascending=False)
    
    for idx, row in perm_df.iterrows():
        print(f"{row['Feature']}: {row['Permutation_Importance']:.4f} ± {row['Permutation_Std']:.4f}")
    
    return importance_df, perm_df

def create_feature_comparison_table(models, X_test, y_test):
    """Create comparison table of feature importance across models"""
    print("\n=== FEATURE IMPORTANCE COMPARISON ===")
    
    feature_names = X_test.columns
    comparison_data = []
    
    for model_name, model in models.items():
        if model_name == 'Logistic Regression':
            # Use absolute coefficients
            coefficients = np.abs(model.coef_[0])
            importance_scores = coefficients / coefficients.sum()  # Normalize
            metric_type = "Abs Coefficient"
        elif model_name == 'Random Forest':
            # Use feature importances
            importance_scores = model.feature_importances_
            metric_type = "Gini Importance"
        
        for i, feature in enumerate(feature_names):
            comparison_data.append({
                'Feature': feature,
                'Model': model_name,
                'Importance': importance_scores[i],
                'Metric_Type': metric_type
            })
    
    comparison_df = pd.DataFrame(comparison_data)
    
    # Create pivot table for better visualization
    pivot_df = comparison_df.pivot_table(
        index='Feature', 
        columns='Model', 
        values='Importance', 
        fill_value=0
    ).sort_values(by='Logistic Regression', ascending=False)
    
    print("Feature Importance Comparison:")
    print(pivot_df.round(4))
    
    return comparison_df, pivot_df

def analyze_feature_interactions(model, X_test, feature_names):
    """Analyze feature interactions for Random Forest"""
    print("\n=== FEATURE INTERACTION ANALYSIS ===")
    
    if hasattr(model, 'feature_importances_'):
        # Get top features for interaction analysis
        importances = model.feature_importances_
        top_indices = np.argsort(importances)[-3:]  # Top 3 features
        top_features = [feature_names[i] for i in top_indices]
        
        print(f"Top 3 features for interaction analysis: {top_features}")
        
        # Create interaction features (simple approach)
        interaction_analysis = {}
        
        for i, feat1 in enumerate(top_features):
            for feat2 in top_features[i+1:]:
                # Create interaction term
                interaction = X_test[feat1] * X_test[feat2]
                
                # Calculate correlation with target
                correlation = np.corrcoef(interaction, y_test)[0, 1]
                interaction_analysis[f"{feat1} × {feat2}"] = abs(correlation)
        
        print("Feature Interaction Strengths:")
        sorted_interactions = sorted(interaction_analysis.items(), key=lambda x: x[1], reverse=True)
        for interaction, strength in sorted_interactions:
            print(f"{interaction}: {strength:.4f}")
        
        return interaction_analysis
    
    return {}

def create_explanation_summary(models, X_test, y_test):
    """Create summary of model explainability"""
    print("\n=== MODEL EXPLAINABILITY SUMMARY ===")
    
    feature_names = X_test.columns
    
    for model_name, model in models.items():
        print(f"\n{model_name}:")
        
        if model_name == 'Logistic Regression':
            # Get top positive and negative coefficients
            coefficients = model.coef_[0]
            coef_df = pd.DataFrame({
                'Feature': feature_names,
                'Coefficient': coefficients
            })
            
            # Top positive (increase risk)
            positive_features = coef_df[coef_df['Coefficient'] > 0].sort_values('Coefficient', ascending=False).head(3)
            print("  Top Risk Factors (increase diabetes risk):")
            for _, row in positive_features.iterrows():
                print(f"    {row['Feature']}: +{row['Coefficient']:.3f}")
            
            # Top negative (decrease risk)
            negative_features = coef_df[coef_df['Coefficient'] < 0].sort_values('Coefficient').head(3)
            print("  Protective Factors (decrease diabetes risk):")
            for _, row in negative_features.iterrows():
                print(f"    {row['Feature']}: {row['Coefficient']:.3f}")
        
        elif model_name == 'Random Forest':
            # Get top features by importance
            importances = model.feature_importances_
            importance_df = pd.DataFrame({
                'Feature': feature_names,
                'Importance': importances
            }).sort_values('Importance', ascending=False)
            
            print("  Most Important Features:")
            for _, row in importance_df.head(5).iterrows():
                print(f"    {row['Feature']}: {row['Importance']:.3f}")

def save_importance_results(comparison_df, pivot_df, interaction_analysis):
    """Save feature importance results"""
    print("\n=== SAVING RESULTS ===")
    
    # Save comparison table
    comparison_df.to_csv('feature_importance_comparison.csv', index=False)
    print("Feature importance comparison saved to: feature_importance_comparison.csv")
    
    # Save pivot table
    pivot_df.to_csv('feature_importance_pivot.csv')
    print("Feature importance pivot table saved to: feature_importance_pivot.csv")
    
    # Save interaction analysis
    if interaction_analysis:
        interaction_df = pd.DataFrame(list(interaction_analysis.items()), 
                                   columns=['Interaction', 'Strength'])
        interaction_df.to_csv('feature_interactions.csv', index=False)
        print("Feature interactions saved to: feature_interactions.csv")

def create_visualization(pivot_df):
    """Create visualization of feature importance"""
    print("\n=== CREATING VISUALIZATION ===")
    
    try:
        # Create bar plot
        plt.figure(figsize=(12, 8))
        
        # Plot for Logistic Regression
        plt.subplot(1, 2, 1)
        lr_importance = pivot_df['Logistic Regression'].sort_values(ascending=False)
        plt.barh(range(len(lr_importance)), lr_importance.values)
        plt.yticks(range(len(lr_importance)), lr_importance.index)
        plt.xlabel('Absolute Coefficient (Normalized)')
        plt.title('Logistic Regression - Feature Importance')
        plt.gca().invert_yaxis()
        
        # Plot for Random Forest
        if 'Random Forest' in pivot_df.columns:
            plt.subplot(1, 2, 2)
            rf_importance = pivot_df['Random Forest'].sort_values(ascending=False)
            plt.barh(range(len(rf_importance)), rf_importance.values)
            plt.yticks(range(len(rf_importance)), rf_importance.index)
            plt.xlabel('Gini Importance')
            plt.title('Random Forest - Feature Importance')
            plt.gca().invert_yaxis()
        
        plt.tight_layout()
        plt.savefig('feature_importance_comparison.png', dpi=300, bbox_inches='tight')
        print("Visualization saved as: feature_importance_comparison.png")
        
    except Exception as e:
        print(f"Error creating visualization: {e}")

def main():
    """Main analysis function"""
    try:
        # Load models and data
        models, X_test, y_test = load_models_and_data()
        
        if not models:
            print("No models found for analysis!")
            return
        
        # Analyze each model
        results = {}
        
        for model_name, model in models.items():
            if model_name == 'Logistic Regression':
                results['lr'] = analyze_logistic_regression_importance(model, X_test, y_test)
            elif model_name == 'Random Forest':
                importance_df, perm_df = analyze_random_forest_importance(model, X_test, y_test)
                results['rf_importance'] = importance_df
                results['rf_permutation'] = perm_df
        
        # Create comparison table
        comparison_df, pivot_df = create_feature_comparison_table(models, X_test, y_test)
        
        # Analyze feature interactions (for Random Forest)
        interaction_analysis = {}
        if 'Random Forest' in models:
            interaction_analysis = analyze_feature_interactions(models['Random Forest'], X_test, X_test.columns)
        
        # Create explanation summary
        create_explanation_summary(models, X_test, y_test)
        
        # Save results
        save_importance_results(comparison_df, pivot_df, interaction_analysis)
        
        # Create visualization
        create_visualization(pivot_df)
        
        print(f"\n=== FEATURE IMPORTANCE ANALYSIS COMPLETE ===")
        print("Results saved:")
        print("- feature_importance_comparison.csv")
        print("- feature_importance_pivot.csv")
        print("- feature_interactions.csv")
        print("- feature_importance_comparison.png")
        
    except FileNotFoundError:
        print("Error: Model files or data not found")
    except Exception as e:
        print(f"Error during analysis: {e}")

if __name__ == "__main__":
    main()

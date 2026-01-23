import pandas as pd
import numpy as np
import joblib
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import matplotlib.pyplot as plt
import seaborn as sns

def load_all_models():
    """Load all trained models and their metrics"""
    print("=== COMPREHENSIVE MODEL COMPARISON ===")
    print("Loading all models...")
    
    models = {}
    metrics = {}
    
    # Load Logistic Regression
    try:
        models['Logistic Regression'] = joblib.load('models/logistic_regression_model.pkl')
        metrics['Logistic Regression'] = joblib.load('models/model_metrics.pkl')
        print("Loaded Logistic Regression")
    except FileNotFoundError:
        print("Logistic Regression not found")
    
    # Load Random Forest
    try:
        models['Random Forest'] = joblib.load('models/randomforest_model.pkl')
        metrics['Random Forest'] = joblib.load('models/randomforest_metrics.pkl')
        print("Loaded Random Forest")
    except FileNotFoundError:
        print("Random Forest not found")
    
    # Load XGBoost
    try:
        models['XGBoost'] = joblib.load('models/xgboost_model.pkl')
        metrics['XGBoost'] = joblib.load('models/xgboost_metrics.pkl')
        print("Loaded XGBoost")
    except FileNotFoundError:
        print("XGBoost not found")
    
    return models, metrics

def evaluate_all_models(models):
    """Evaluate all models on test set"""
    print("\n=== EVALUATING ALL MODELS ===")
    
    # Load test data
    X_test = pd.read_csv('data/X_test.csv')
    y_test = pd.read_csv('data/y_test.csv').iloc[:, 0]
    
    results = {}
    
    for model_name, model in models.items():
        print(f"\nEvaluating {model_name}...")
        
        # Make predictions
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_proba)
        
        results[model_name] = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'roc_auc': roc_auc
        }
        
        print(f"  Accuracy: {accuracy:.1%}")
        print(f"  Precision: {precision:.1%}")
        print(f"  Recall: {recall:.1%}")
        print(f"  F1-Score: {f1:.1%}")
        print(f"  ROC AUC: {roc_auc:.1%}")
    
    return results

def create_comparison_table(results):
    """Create detailed comparison table"""
    print("\n=== MODEL COMPARISON TABLE ===")
    
    # Create DataFrame
    comparison_df = pd.DataFrame(results).T
    
    # Format as percentages
    formatted_df = comparison_df.copy()
    for col in formatted_df.columns:
        formatted_df[col] = formatted_df[col].apply(lambda x: f"{x:.1%}")
    
    print("Performance Comparison:")
    print(formatted_df)
    
    # Find best model for each metric
    best_models = {}
    for metric in comparison_df.columns:
        best_model = comparison_df[metric].idxmax()
        best_value = comparison_df[metric].max()
        best_models[metric] = (best_model, best_value)
    
    print(f"\nBest Models by Metric:")
    for metric, (model, value) in best_models.items():
        print(f"{metric.upper()}: {model} ({value:.1%})")
    
    return comparison_df, best_models

def analyze_model_strengths_weaknesses(results):
    """Analyze strengths and weaknesses of each model"""
    print("\n=== MODEL STRENGTHS AND WEAKNESSES ===")
    
    for model_name, metrics in results.items():
        print(f"\n{model_name}:")
        
        # Strengths (metrics > 75%)
        strengths = []
        weaknesses = []
        
        for metric, value in metrics.items():
            if value >= 0.75:
                strengths.append(f"{metric.upper()} ({value:.1%})")
            elif value < 0.70:
                weaknesses.append(f"{metric.upper()} ({value:.1%})")
        
        if strengths:
            print(f"  Strengths: {', '.join(strengths)}")
        if weaknesses:
            print(f"  Weaknesses: {', '.join(weaknesses)}")
        
        # Overall assessment
        avg_score = np.mean(list(metrics.values()))
        if avg_score >= 0.80:
            assessment = "EXCELLENT"
        elif avg_score >= 0.75:
            assessment = "GOOD"
        elif avg_score >= 0.70:
            assessment = "FAIR"
        else:
            assessment = "POOR"
        
        print(f"  Overall: {assessment} (Average: {avg_score:.1%})")

def create_visualization(results):
    """Create visualization of model comparison"""
    print("\n=== CREATING VISUALIZATION ===")
    
    try:
        # Create figure with subplots
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        axes = axes.flatten()
        
        metrics = ['accuracy', 'precision', 'recall', 'f1_score', 'roc_auc']
        model_names = list(results.keys())
        
        # Create bar plots for each metric
        for i, metric in enumerate(metrics):
            values = [results[model][metric] for model in model_names]
            
            bars = axes[i].bar(model_names, values, alpha=0.7)
            axes[i].set_title(f'{metric.upper().replace("_", " ")}', fontsize=14, fontweight='bold')
            axes[i].set_ylabel('Score', fontsize=12)
            axes[i].set_ylim(0, 1)
            
            # Add value labels on bars
            for bar, value in zip(bars, values):
                height = bar.get_height()
                axes[i].text(bar.get_x() + bar.get_width()/2., height + 0.01,
                           f'{value:.1%}', ha='center', va='bottom', fontweight='bold')
            
            # Rotate x-axis labels if needed
            axes[i].tick_params(axis='x', rotation=45)
        
        # Remove empty subplot
        axes[5].remove()
        
        plt.tight_layout()
        plt.savefig('model_comparison.png', dpi=300, bbox_inches='tight')
        print("Visualization saved as: model_comparison.png")
        
        # Create radar chart
        create_radar_chart(results)
        
    except Exception as e:
        print(f"Error creating visualization: {e}")

def create_radar_chart(results):
    """Create radar chart for model comparison"""
    try:
        from math import pi
        
        # Prepare data
        metrics = ['accuracy', 'precision', 'recall', 'f1_score', 'roc_auc']
        model_names = list(results.keys())
        
        # Number of variables
        N = len(metrics)
        
        # Compute angle for each axis
        angles = [n / float(N) * 2 * pi for n in range(N)]
        angles += angles[:1]  # Complete the loop
        
        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))
        
        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
        
        for i, model_name in enumerate(model_names):
            values = [results[model_name][metric] for metric in metrics]
            values += values[:1]  # Complete the loop
            
            ax.plot(angles, values, 'o-', linewidth=2, label=model_name, color=colors[i])
            ax.fill(angles, values, alpha=0.25, color=colors[i])
        
        # Add labels
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels([m.upper().replace('_', ' ') for m in metrics])
        ax.set_ylim(0, 1)
        ax.set_title('Model Performance Radar Chart', size=16, fontweight='bold', pad=20)
        ax.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
        
        plt.tight_layout()
        plt.savefig('model_radar_chart.png', dpi=300, bbox_inches='tight')
        print("Radar chart saved as: model_radar_chart.png")
        
    except Exception as e:
        print(f"Error creating radar chart: {e}")

def create_recommendations(results, best_models):
    """Create recommendations for model selection"""
    print("\n=== MODEL SELECTION RECOMMENDATIONS ===")
    
    print("\nBased on Different Use Cases:")
    
    # Best overall performance
    best_overall = max(best_models.items(), key=lambda x: x[1][1])[0]
    print(f"\n1. BEST OVERALL PERFORMANCE: {best_overall}")
    print(f"   - Highest average score across all metrics")
    print(f"   - Recommended for general use")
    
    # Best for accuracy
    best_accuracy = best_models['accuracy'][0]
    print(f"\n2. HIGHEST ACCURACY: {best_accuracy}")
    print(f"   - Most correct predictions overall")
    print(f"   - Good for balanced classification")
    
    # Best for recall (sensitivity)
    best_recall = best_models['recall'][0]
    print(f"\n3. HIGHEST RECALL: {best_recall}")
    print(f"   - Best at detecting positive cases (diabetes)")
    print(f"   - Recommended for medical screening")
    
    # Best for precision
    best_precision = best_models['precision'][0]
    print(f"\n4. HIGHEST PRECISION: {best_precision}")
    print(f"   - Fewest false positives")
    print(f"   - Good when false positives are costly")
    
    # Clinical considerations
    print(f"\n5. CLINICAL CONSIDERATIONS:")
    print(f"   - For medical diagnosis: {best_recall} (highest recall)")
    print(f"   - For health screening: {best_overall} (balanced performance)")
    print(f"   - For research: {best_overall} (reliable all-around)")
    
    # Model complexity considerations
    print(f"\n6. PRACTICAL CONSIDERATIONS:")
    print(f"   - Logistic Regression: Most interpretable, fast training")
    print(f"   - Random Forest: Good balance of performance and interpretability")
    print(f"   - XGBoost: Most complex, best for large datasets")

def save_comparison_results(results, comparison_df):
    """Save comparison results"""
    print("\n=== SAVING COMPARISON RESULTS ===")
    
    # Save detailed comparison
    comparison_df.to_csv('model_comparison_detailed.csv')
    print("Detailed comparison saved to: model_comparison_detailed.csv")
    
    # Save summary results
    summary_df = pd.DataFrame(results).T
    summary_df.to_csv('model_comparison_summary.csv')
    print("Summary comparison saved to: model_comparison_summary.csv")
    
    # Create ranking table
    ranking_df = comparison_df.rank(ascending=False).astype(int)
    ranking_df.to_csv('model_rankings.csv')
    print("Model rankings saved to: model_rankings.csv")

def main():
    """Main comparison function"""
    try:
        # Load all models
        models, loaded_metrics = load_all_models()
        
        if not models:
            print("No models found for comparison!")
            return
        
        # Evaluate all models
        results = evaluate_all_models(models)
        
        # Create comparison table
        comparison_df, best_models = create_comparison_table(results)
        
        # Analyze strengths and weaknesses
        analyze_model_strengths_weaknesses(results)
        
        # Create visualization
        create_visualization(results)
        
        # Create recommendations
        create_recommendations(results, best_models)
        
        # Save results
        save_comparison_results(results, comparison_df)
        
        print(f"\n=== MODEL COMPARISON COMPLETE ===")
        print("Files created:")
        print("- model_comparison_detailed.csv")
        print("- model_comparison_summary.csv")
        print("- model_rankings.csv")
        print("- model_comparison.png")
        print("- model_radar_chart.png")
        
        print(f"\nFinal Recommendation: {max(best_models.items(), key=lambda x: x[1][1])[0]}")
        
    except FileNotFoundError:
        print("Error: Model files not found. Please train models first.")
    except Exception as e:
        print(f"Error during comparison: {e}")

if __name__ == "__main__":
    main()

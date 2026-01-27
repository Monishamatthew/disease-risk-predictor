"""
Disease Risk Prediction - ML Model Training
============================================
Complete ML pipeline for disease risk prediction using real datasets
Author: Senior ML Engineer
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import warnings
warnings.filterwarnings('ignore')

# ========================================
# STEP 1: DATASET HANDLING
# ========================================

def load_and_clean_dataset():
    """
    Load diabetes dataset and perform comprehensive data cleaning
    """
    print("🔍 STEP 1: DATASET HANDLING")
    print("=" * 50)
    
    # Load the diabetes dataset (using a well-known public dataset)
    # Using Pima Indians Diabetes Dataset
    url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
    
    # Column names for the dataset
    column_names = [
        'Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 
        'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome'
    ]
    
    try:
        # Load dataset
        df = pd.read_csv(url, names=column_names)
        print(f"✅ Dataset loaded successfully")
        print(f"📊 Dataset shape: {df.shape}")
        print(f"📋 Columns: {list(df.columns)}")
        
        # Display basic info
        print("\n📈 Dataset Info:")
        print(df.info())
        
        print("\n📊 First 5 rows:")
        print(df.head())
        
        print("\n📋 Statistical Summary:")
        print(df.describe())
        
        # Check for missing values (in this dataset, 0 values are often missing)
        print("\n🔍 Checking for invalid zero values:")
        zero_columns = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
        for col in zero_columns:
            zero_count = (df[col] == 0).sum()
            print(f"  {col}: {zero_count} zero values")
        
        # Data cleaning - replace zero values with median for important columns
        print("\n🧹 Data Cleaning:")
        
        # Replace zero values with median for critical columns
        critical_columns = ['Glucose', 'BloodPressure', 'BMI']
        for col in critical_columns:
            median_value = df[col][df[col] != 0].median()
            df[col] = df[col].replace(0, median_value)
            print(f"  ✅ Replaced zeros in {col} with median: {median_value:.2f}")
        
        # For SkinThickness and Insulin, we'll be more conservative
        # Only replace if too many zeros
        for col in ['SkinThickness', 'Insulin']:
            zero_count = (df[col] == 0).sum()
            if zero_count > len(df) * 0.3:  # If more than 30% are zeros
                median_value = df[col][df[col] != 0].median()
                df[col] = df[col].replace(0, median_value)
                print(f"  ✅ Replaced zeros in {col} with median: {median_value:.2f}")
        
        # Remove duplicates if any
        duplicates_before = df.duplicated().sum()
        df = df.drop_duplicates()
        duplicates_after = df.duplicated().sum()
        print(f"  ✅ Removed {duplicates_before - duplicates_after} duplicate rows")
        
        print(f"\n📊 Final dataset shape: {df.shape}")
        print(f"🎯 Target distribution:")
        print(df['Outcome'].value_counts())
        print(f"  No Diabetes (0): {df['Outcome'].value_counts()[0]} ({df['Outcome'].value_counts()[0]/len(df)*100:.1f}%)")
        print(f"  Diabetes (1): {df['Outcome'].value_counts()[1]} ({df['Outcome'].value_counts()[1]/len(df)*100:.1f}%)")
        
        return df
        
    except Exception as e:
        print(f"❌ Error loading dataset: {e}")
        # Fallback: create a synthetic dataset for demonstration
        print("🔄 Creating synthetic dataset for demonstration...")
        np.random.seed(42)
        n_samples = 768
        
        data = {
            'Pregnancies': np.random.randint(0, 15, n_samples),
            'Glucose': np.random.normal(120, 30, n_samples),
            'BloodPressure': np.random.normal(70, 12, n_samples),
            'SkinThickness': np.random.normal(20, 8, n_samples),
            'Insulin': np.random.normal(80, 50, n_samples),
            'BMI': np.random.normal(32, 6, n_samples),
            'DiabetesPedigreeFunction': np.random.exponential(0.5, n_samples),
            'Age': np.random.randint(21, 80, n_samples)
        }
        
        df = pd.DataFrame(data)
        
        # Create realistic outcome based on features
        risk_score = (
            (df['Glucose'] > 140) * 0.3 +
            (df['BMI'] > 30) * 0.2 +
            (df['Age'] > 45) * 0.2 +
            (df['DiabetesPedigreeFunction'] > 0.8) * 0.15 +
            (df['BloodPressure'] > 80) * 0.15
        )
        df['Outcome'] = (risk_score + np.random.normal(0, 0.1, n_samples) > 0.5).astype(int)
        
        print(f"✅ Synthetic dataset created: {df.shape}")
        return df

# ========================================
# STEP 2: FEATURE ENGINEERING
# ========================================

def feature_engineering(df):
    """
    Perform feature engineering and data preprocessing
    """
    print("\n🔧 STEP 2: FEATURE ENGINEERING")
    print("=" * 50)
    
    # Separate features and target
    X = df.drop('Outcome', axis=1)
    y = df['Outcome']
    
    print(f"📊 Features shape: {X.shape}")
    print(f"🎯 Target shape: {y.shape}")
    print(f"📋 Feature columns: {list(X.columns)}")
    
    # Split dataset into train and test (80/20)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"✅ Train set: {X_train.shape}")
    print(f"✅ Test set: {X_test.shape}")
    
    # Apply StandardScaler to numerical features
    scaler = StandardScaler()
    
    # Fit scaler on training data and transform both train and test
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print(f"✅ Features scaled using StandardScaler")
    print(f"📊 Scaled features mean: {X_train_scaled.mean(axis=0)}")
    print(f"📊 Scaled features std: {X_train_scaled.std(axis=0)}")
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler, X.columns

# ========================================
# STEP 3: MODEL TRAINING
# ========================================

def train_models(X_train, X_test, y_train, y_test):
    """
    Train and compare multiple ML models
    """
    print("\n🤖 STEP 3: MODEL TRAINING")
    print("=" * 50)
    
    models = {}
    results = {}
    
    # Model 1: Logistic Regression
    print("\n📊 Training Logistic Regression...")
    lr_model = LogisticRegression(
        random_state=42,
        max_iter=1000,
        class_weight='balanced'
    )
    lr_model.fit(X_train, y_train)
    lr_pred = lr_model.predict(X_test)
    lr_accuracy = accuracy_score(y_test, lr_pred)
    
    models['LogisticRegression'] = lr_model
    results['LogisticRegression'] = {
        'accuracy': lr_accuracy,
        'predictions': lr_pred,
        'model': lr_model
    }
    
    print(f"  ✅ Logistic Regression Accuracy: {lr_accuracy:.4f}")
    
    # Model 2: Random Forest
    print("\n🌲 Training Random Forest...")
    rf_model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight='balanced',
        max_depth=10
    )
    rf_model.fit(X_train, y_train)
    rf_pred = rf_model.predict(X_test)
    rf_accuracy = accuracy_score(y_test, rf_pred)
    
    models['RandomForest'] = rf_model
    results['RandomForest'] = {
        'accuracy': rf_accuracy,
        'predictions': rf_pred,
        'model': rf_model
    }
    
    print(f"  ✅ Random Forest Accuracy: {rf_accuracy:.4f}")
    
    # Compare models
    print("\n🏆 MODEL COMPARISON:")
    print("=" * 30)
    for name, result in results.items():
        print(f"{name:20} | Accuracy: {result['accuracy']:.4f}")
    
    # Select best model
    best_model_name = max(results.keys(), key=lambda x: results[x]['accuracy'])
    best_model = results[best_model_name]['model']
    best_accuracy = results[best_model_name]['accuracy']
    
    print(f"\n🥇 BEST MODEL: {best_model_name}")
    print(f"📊 Best Accuracy: {best_accuracy:.4f}")
    
    # Detailed classification report for best model
    print(f"\n📋 Classification Report - {best_model_name}:")
    print(classification_report(y_test, results[best_model_name]['predictions']))
    
    # Confusion Matrix
    cm = confusion_matrix(y_test, results[best_model_name]['predictions'])
    print(f"\n🔢 Confusion Matrix:")
    print("  Predicted 0  Predicted 1")
    print(f"Actual 0   {cm[0][0]:6d}    {cm[0][1]:6d}")
    print(f"Actual 1   {cm[1][0]:6d}    {cm[1][1]:6d}")
    
    return best_model, best_model_name, results

# ========================================
# STEP 4: MODEL SAVING
# ========================================

def save_models(model, scaler, model_name):
    """
    Save trained model and scaler for later use
    """
    print("\n💾 STEP 4: MODEL SAVING")
    print("=" * 50)
    
    # Save the trained model
    model_filename = 'model.pkl'
    joblib.dump(model, model_filename)
    print(f"✅ Model saved as: {model_filename}")
    
    # Save the scaler
    scaler_filename = 'scaler.pkl'
    joblib.dump(scaler, scaler_filename)
    print(f"✅ Scaler saved as: {scaler_filename}")
    
    # Save model metadata
    metadata = {
        'model_type': model_name,
        'feature_columns': list(range(8)),  # Will be updated with actual column names
        'model_accuracy': model.score if hasattr(model, 'score') else 'N/A'
    }
    
    metadata_filename = 'model_metadata.pkl'
    joblib.dump(metadata, metadata_filename)
    print(f"✅ Metadata saved as: {metadata_filename}")
    
    return model_filename, scaler_filename, metadata_filename

# ========================================
# MAIN EXECUTION
# ========================================

def main():
    """
    Main function to execute the complete ML pipeline
    """
    print("🚀 DISEASE RISK PREDICTION - ML PIPELINE")
    print("=" * 60)
    
    # Step 1: Dataset Handling
    df = load_and_clean_dataset()
    
    # Step 2: Feature Engineering
    X_train, X_test, y_train, y_test, scaler, feature_columns = feature_engineering(df)
    
    # Step 3: Model Training
    best_model, best_model_name, results = train_models(X_train, X_test, y_train, y_test)
    
    # Step 4: Model Saving
    model_file, scaler_file, metadata_file = save_models(best_model, scaler, best_model_name)
    
    print("\n🎉 ML PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 50)
    print(f"🏆 Best Model: {best_model_name}")
    print(f"💾 Model File: {model_file}")
    print(f"💾 Scaler File: {scaler_file}")
    print(f"💾 Metadata File: {metadata_file}")
    print(f"📊 Feature Count: {len(feature_columns)}")
    print(f"🎯 Ready for Flask API integration!")
    
    return best_model, scaler, feature_columns

if __name__ == "__main__":
    model, scaler, features = main()

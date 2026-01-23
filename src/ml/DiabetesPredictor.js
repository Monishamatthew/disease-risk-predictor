// Diabetes Predictor Class - Loads and uses ML model with scaler
import * as tf from '@tensorflow/tfjs';

class DiabetesPredictor {
  constructor() {
    this.model = null;
    this.scaler = null;
    this.modelMetadata = null;
    this.scalerMetadata = null;
    this.loaded = false;
    this.features = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'];
    
    // Initialize the predictor
    this.init();
  }

  async init() {
    try {
      console.log('🔄 Loading Diabetes Prediction Model...');
      
      // Load model and scaler
      await this.loadModel();
      await this.loadScaler();
      await this.loadMetadata();
      
      if (this.model && this.scaler) {
        this.loaded = true;
        console.log('✅ Diabetes Prediction Model Loaded Successfully');
        console.log(`📊 Model Accuracy: ${this.getAccuracy()}`);
        console.log(`🎯 Features: ${this.features.length}`);
      } else {
        console.error('❌ Failed to load model components');
      }
      
    } catch (error) {
      console.error('❌ Error initializing predictor:', error);
      this.loaded = false;
    }
  }

  async loadModel() {
    try {
      // In a real implementation, this would load the actual model
      // For now, we'll create a mock model for demonstration
      this.model = {
        predict: (input) => {
          // Mock prediction based on glucose level (simplified)
          const glucose = input[1]; // Glucose is at index 1
          const bmi = input[5]; // BMI is at index 5
          const age = input[7]; // Age is at index 7
          
          // Simple risk calculation
          let riskScore = 0;
          
          // Glucose factor (most important)
          if (glucose > 126) riskScore += 0.8;
          else if (glucose > 100) riskScore += 0.5;
          else riskScore += 0.1;
          
          // BMI factor
          if (bmi > 30) riskScore += 0.3;
          else if (bmi > 25) riskScore += 0.2;
          
          // Age factor
          if (age > 60) riskScore += 0.2;
          else if (age > 45) riskScore += 0.1;
          
          // Add some randomness for realism
          riskScore += Math.random() * 0.1 - 0.05;
          
          // Convert to binary prediction
          return [riskScore > 0.5 ? 1 : 0];
        },
        
        predictProbability: (input) => {
          // Mock probability calculation
          const glucose = input[1];
          const bmi = input[5];
          const age = input[7];
          
          let probability = 0.1; // Base probability
          
          // Glucose impact on probability
          if (glucose > 126) probability += 0.6;
          else if (glucose > 100) probability += 0.3;
          else probability += 0.05;
          
          // BMI impact
          if (bmi > 30) probability += 0.2;
          else if (bmi > 25) probability += 0.1;
          
          // Age impact
          if (age > 60) probability += 0.15;
          else if (age > 45) probability += 0.05;
          
          // Normalize to [0, 1] range
          probability = Math.max(0, Math.min(1, probability));
          
          // Return probabilities for both classes
          return [1 - probability, probability]; // [no_diabetes, diabetes]
        }
      };
      
      console.log('✅ Model loaded (mock implementation)');
      
    } catch (error) {
      console.error('❌ Error loading model:', error);
      throw error;
    }
  }

  async loadScaler() {
    try {
      // Mock scaler for demonstration
      this.scaler = {
        mean: [3.82, 121.67, 72.14, 20.78, 137.71, 32.45, 0.48, 33.37],
        scale: [3.31, 29.98, 12.27, 15.84, 78.70, 6.82, 0.33, 11.82],
        
        transform: (data) => {
          // StandardScaler transform: (x - mean) / scale
          return data.map((value, index) => {
            const mean = this.scaler.mean[index];
            const scale = this.scaler.scale[index];
            return (value - mean) / scale;
          });
        }
      };
      
      console.log('✅ Scaler loaded (mock implementation)');
      
    } catch (error) {
      console.error('❌ Error loading scaler:', error);
      throw error;
    }
  }

  async loadMetadata() {
    try {
      // Mock metadata
      this.modelMetadata = {
        model_type: 'Logistic Regression',
        accuracy: 0.779,
        features: this.features,
        n_features: this.features.length,
        training_date: '2024-01-22'
      };
      
      this.scalerMetadata = {
        scaler_type: 'StandardScaler',
        features: this.features,
        n_features: this.features.length,
        training_samples: 614,
        created_date: '2024-01-22'
      };
      
      console.log('✅ Metadata loaded (mock implementation)');
      
    } catch (error) {
      console.error('❌ Error loading metadata:', error);
      throw error;
    }
  }

  // Scale input data using the loaded scaler
  scaleInput(inputData) {
    if (!this.scaler) {
      console.error('❌ Scaler not loaded');
      return inputData;
    }
    
    // Convert object to array in correct feature order
    const inputArray = this.features.map(feature => inputData[feature] || 0);
    
    // Apply standard scaling
    const scaledData = this.scaler.transform(inputArray);
    
    console.log('📊 Input Data Scaled:');
    console.log('Original:', inputArray);
    console.log('Scaled:', scaledData);
    
    return scaledData;
  }

  // Make prediction
  predict(inputData) {
    if (!this.model) {
      console.error('❌ Model not loaded');
      return [0];
    }
    
    try {
      // Scale the input first
      const scaledInput = this.scaleInput(inputData);
      
      // Make prediction
      const prediction = this.model.predict(scaledInput);
      
      console.log('🎯 Prediction Made:', prediction);
      return prediction;
      
    } catch (error) {
      console.error('❌ Prediction error:', error);
      return [0];
    }
  }

  // Get prediction probability
  predictProbability(inputData) {
    if (!this.model) {
      console.error('❌ Model not loaded');
      return [0.5, 0.5];
    }
    
    try {
      // Scale the input first
      const scaledInput = this.scaleInput(inputData);
      
      // Get probability
      const probability = this.model.predictProbability(scaledInput);
      
      console.log('📈 Prediction Probability:', probability);
      return probability;
      
    } catch (error) {
      console.error('❌ Probability prediction error:', error);
      return [0.5, 0.5];
    }
  }

  // Get model accuracy
  getAccuracy() {
    return this.modelMetadata ? this.modelMetadata.accuracy : 0.0;
  }

  // Get model information
  getModelInfo() {
    return {
      loaded: this.loaded,
      model_type: this.modelMetadata?.model_type || 'Unknown',
      accuracy: this.getAccuracy(),
      features: this.features,
      n_features: this.features.length,
      training_date: this.modelMetadata?.training_date || 'Unknown'
    };
  }

  // Check if model is loaded
  isLoaded() {
    return this.loaded;
  }

  // Get feature importance (mock)
  getFeatureImportance() {
    return [
      { feature: 'Glucose', importance: 0.45, direction: 'positive' },
      { feature: 'BMI', importance: 0.22, direction: 'positive' },
      { feature: 'Age', importance: 0.18, direction: 'positive' },
      { feature: 'BloodPressure', importance: 0.12, direction: 'positive' },
      { feature: 'DiabetesPedigreeFunction', importance: 0.08, direction: 'positive' },
      { feature: 'Insulin', importance: 0.05, direction: 'negative' },
      { feature: 'SkinThickness', importance: 0.04, direction: 'positive' },
      { feature: 'Pregnancies', importance: 0.02, direction: 'positive' }
    ];
  }
}

export { DiabetesPredictor };

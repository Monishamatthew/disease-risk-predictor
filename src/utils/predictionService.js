// Prediction Service - Scales input data and uses ML model for prediction

// Feature scaling function
export const scaleInputData = (formData) => {
  // Map form data to model features
  const features = {
    'Pregnancies': 0, // Default for non-pregnant patients
    'Glucose': parseFloat(formData.bloodSugar) || 0,
    'BloodPressure': parseFloat(formData.bloodPressure) || 0,
    'SkinThickness': 20, // Default average
    'Insulin': 80, // Default average
    'BMI': parseFloat(calculateBMI(formData.height, formData.weight)) || 0,
    'DiabetesPedigreeFunction': 0.5, // Default average
    'Age': parseInt(formData.age) || 0
  };

  console.log('=== RAW INPUT DATA ===');
  console.log('Form Data:', formData);
  console.log('Mapped Features:', features);
  console.log('========================');

  return features;
};

// BMI calculation helper
const calculateBMI = (height, weight) => {
  if (height && weight) {
    const heightInMeters = height / 100;
    return weight / (heightInMeters * heightInMeters);
  }
  return 0;
};

// Standard Scaler (mock implementation for demonstration)
class MockStandardScaler {
  constructor() {
    this.mean = [3.82, 121.67, 72.14, 20.78, 137.71, 32.45, 0.48, 33.37];
    this.scale = [3.31, 29.98, 12.27, 15.84, 78.70, 6.82, 0.33, 11.82];
  }

  transform(data) {
    // StandardScaler transform: (x - mean) / scale
    return data.map((value, index) => {
      const mean = this.mean[index];
      const scale = this.scale[index];
      return (value - mean) / scale;
    });
  }
}

// Mock Logistic Regression Model
class MockLogisticRegression {
  constructor() {
    this.scaler = new MockStandardScaler();
    this.accuracy = 0.779; // 77.9% accuracy
    this.coefficients = [
      -0.045, // Pregnancies
      0.032,  // Glucose
      0.018,  // BloodPressure
      0.001,  // SkinThickness
      -0.001, // Insulin
      0.089,  // BMI
      0.141,  // DiabetesPedigreeFunction
      0.023   // Age
    ];
    this.intercept = -0.712;
  }

  predict(scaledFeatures) {
    // Logistic regression: sigmoid(sum(coefficients * features + intercept))
    let linearSum = this.intercept;
    for (let i = 0; i < scaledFeatures.length; i++) {
      linearSum += this.coefficients[i] * scaledFeatures[i];
    }
    
    // Sigmoid function
    const probability = 1 / (1 + Math.exp(-linearSum));
    return [probability > 0.5 ? 1 : 0];
  }

  predictProbability(scaledFeatures) {
    let linearSum = this.intercept;
    for (let i = 0; i < scaledFeatures.length; i++) {
      linearSum += this.coefficients[i] * scaledFeatures[i];
    }
    
    // Sigmoid function
    const probability = 1 / (1 + Math.exp(-linearSum));
    return [1 - probability, probability]; // [no_diabetes, diabetes]
  }

  getAccuracy() {
    return this.accuracy;
  }
}

// Main prediction function
export const predictDiseaseRisk = async (formData) => {
  try {
    console.log('🔮 Starting Disease Risk Prediction...');
    
    // Scale input data
    const features = scaleInputData(formData);
    
    // Initialize model
    const model = new MockLogisticRegression();
    
    // Prepare data for model (convert to array in correct order)
    const featureOrder = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age'];
    const modelInput = featureOrder.map(feature => features[feature]);
    
    console.log('📊 Model Input (Raw):', modelInput);
    
    // Scale the input using mock scaler
    const scaledInput = model.scaler.transform(modelInput);
    console.log('📊 Model Input (Scaled):', scaledInput);
    
    // Make prediction
    const prediction = model.predict(scaledInput);
    
    console.log('🎯 Raw Prediction:', prediction);
    
    // Get prediction probability
    const probability = model.predictProbability(scaledInput);
    const confidence = Math.max(...probability) * 100;
    
    console.log('📈 Prediction Probability:', probability);
    console.log('🎲 Confidence:', confidence.toFixed(1) + '%');
    
    // Determine risk level
    let riskLevel = 'Low';
    let riskColor = '#10b981';
    
    if (confidence > 70) {
      riskLevel = 'High';
      riskColor = '#dc2626';
    } else if (confidence > 40) {
      riskLevel = 'Medium';
      riskColor = '#f59e0b';
    }
    
    // Generate risk factors based on input
    const riskFactors = analyzeRiskFactors(formData);
    
    // Generate recommendations
    const recommendations = generateRecommendations(formData, prediction[0], confidence);
    
    const result = {
      prediction: prediction[0], // 0 = No Diabetes, 1 = Diabetes
      probability: probability,
      confidence: confidence,
      riskLevel: riskLevel,
      riskColor: riskColor,
      riskFactors: riskFactors,
      recommendations: recommendations,
      modelAccuracy: model.getAccuracy(),
      inputFeatures: features,
      scaledInput: scaledInput,
      timestamp: new Date().toISOString()
    };
    
    console.log('✅ Prediction Result:', result);
    console.log('========================');
    
    return result;
    
  } catch (error) {
    console.error('❌ Prediction Error:', error);
    return {
      error: error.message,
      prediction: null,
      confidence: 0,
      riskLevel: 'Error',
      riskFactors: [],
      recommendations: ['Please try again later']
    };
  }
};

// Analyze risk factors from input data
const analyzeRiskFactors = (formData) => {
  const factors = [];
  
  // Age analysis
  const age = parseInt(formData.age) || 0;
  if (age > 60) factors.push('Age over 60 increases risk');
  else if (age > 45) factors.push('Age over 45 moderately increases risk');
  
  // BMI analysis
  const bmi = calculateBMI(formData.height, formData.weight);
  if (bmi > 30) factors.push('Obesity (BMI > 30) significantly increases risk');
  else if (bmi > 25) factors.push('Overweight (BMI > 25) increases risk');
  
  // Blood sugar analysis
  const glucose = parseFloat(formData.bloodSugar) || 0;
  if (glucose > 126) factors.push('High glucose level (>126 mg/dL)');
  else if (glucose > 100) factors.push('Elevated glucose level (>100 mg/dL)');
  
  // Blood pressure analysis
  const bp = parseFloat(formData.bloodPressure) || 0;
  if (bp > 140) factors.push('High blood pressure (>140 mmHg)');
  else if (bp > 120) factors.push('Elevated blood pressure (>120 mmHg)');
  
  // Lifestyle factors
  if (formData.exercise === 'none') factors.push('Sedentary lifestyle');
  if (formData.smoking === 'current') factors.push('Current smoking status');
  if (formData.familyHistory === 'diabetes') factors.push('Family history of diabetes');
  
  return factors.length > 0 ? factors : ['No specific risk factors identified'];
};

// Generate personalized recommendations
const generateRecommendations = (formData, prediction, confidence) => {
  const recommendations = [];
  const hasDiabetes = prediction === 1;
  
  // High-risk recommendations
  if (confidence > 70) {
    if (hasDiabetes) {
      recommendations.push('🏥 Consult healthcare provider immediately');
      recommendations.push('🩺 Get comprehensive diabetes screening');
      recommendations.push('💊 Start diabetes management plan');
      recommendations.push('📊 Monitor blood glucose daily');
    } else {
      recommendations.push('⚠️ High risk detected - seek medical evaluation');
      recommendations.push('🩺 Get diabetes screening test');
      recommendations.push('🥗 Implement preventive lifestyle changes');
    }
  }
  
  // Medium-risk recommendations
  else if (confidence > 40) {
    if (hasDiabetes) {
      recommendations.push('👨‍⚕️ Follow up with endocrinologist');
      recommendations.push('🍎 Modify diet for blood sugar control');
      recommendations.push('🏃 Increase physical activity');
    } else {
      recommendations.push('📅 Schedule regular health check-ups');
      recommendations.push('🥗 Adopt healthier eating habits');
      recommendations.push('🏃 Start regular exercise routine');
    }
  }
  
  // Low-risk recommendations
  else {
    recommendations.push('✅ Maintain current healthy lifestyle');
    recommendations.push('📅 Continue regular medical check-ups');
    recommendations.push('🥗 Eat balanced diet rich in vegetables');
    recommendations.push('🏃 Stay physically active');
  }
  
  // Specific recommendations based on input
  const bmi = calculateBMI(formData.height, formData.weight);
  if (bmi > 25) {
    recommendations.push('⚖️ Focus on weight management');
  }
  
  const glucose = parseFloat(formData.bloodSugar) || 0;
  if (glucose > 100) {
    recommendations.push('🩺 Monitor and manage blood sugar levels');
  }
  
  if (formData.exercise === 'none' || formData.exercise === 'light') {
    recommendations.push('🏃 Increase physical activity to moderate levels');
  }
  
  return recommendations.slice(0, 6); // Limit to top 6 recommendations
};

// Export helper functions for testing
export { calculateBMI };

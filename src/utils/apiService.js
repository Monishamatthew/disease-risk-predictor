// Real API Service for Disease Risk Prediction
// ==========================================
// Connects frontend to the real ML backend

// API Configuration
const API_BASE_URL = 'http://127.0.0.1:5000';

/**
 * Validate form data before sending to API
 * @param {Object} formData - Form data from frontend
 * @returns {Array} Array of validation errors
 */
const validateFormData = (formData) => {
  const errors = [];
  
  // Required fields validation
  const requiredFields = [
    'age', 'gender', 'height', 'weight', 'bloodPressure', 
    'bloodSugar', 'cholesterol', 'heartRate', 'temperature', 
    'oxygenSaturation', 'smoking', 'alcohol', 'exercise', 
    'familyHistory'
  ];
  
  requiredFields.forEach(field => {
    if (!formData[field] || formData[field] === '') {
      errors.push(`${field} is required`);
    }
  });
  
  // Numeric validation
  const numericFields = {
    age: { min: 1, max: 120, name: 'Age' },
    height: { min: 50, max: 250, name: 'Height' },
    weight: { min: 20, max: 300, name: 'Weight' },
    bloodPressure: { min: 60, max: 200, name: 'Blood Pressure' },
    bloodSugar: { min: 50, max: 500, name: 'Blood Sugar' },
    cholesterol: { min: 100, max: 400, name: 'Cholesterol' },
    heartRate: { min: 40, max: 200, name: 'Heart Rate' },
    temperature: { min: 95.0, max: 104.0, name: 'Temperature' },
    oxygenSaturation: { min: 70, max: 100, name: 'Oxygen Saturation' }
  };
  
  Object.keys(numericFields).forEach(field => {
    const value = parseFloat(formData[field]);
    const { min, max, name } = numericFields[field];
    
    if (isNaN(value) || value < min || value > max) {
      errors.push(`${name} must be between ${min} and ${max}`);
    }
  });
  
  // Categorical validation
  const validGenders = ['male', 'female', 'other'];
  if (!validGenders.includes(formData.gender)) {
    errors.push('Invalid gender selection');
  }
  
  const validSmoking = ['never', 'former', 'current'];
  if (!validSmoking.includes(formData.smoking)) {
    errors.push('Invalid smoking status');
  }
  
  const validAlcohol = ['none', 'occasional', 'moderate', 'heavy'];
  if (!validAlcohol.includes(formData.alcohol)) {
    errors.push('Invalid alcohol consumption');
  }
  
  const validExercise = ['none', 'light', 'moderate', 'frequent', 'regular'];
  if (!validExercise.includes(formData.exercise)) {
    errors.push('Invalid exercise frequency');
  }
  
  const validFamilyHistory = ['none', 'diabetes', 'cardiovascular', 'multiple'];
  if (!validFamilyHistory.includes(formData.familyHistory)) {
    errors.push('Invalid family history');
  }
  
  return errors;
};

/**
 * Check if the backend API is healthy
 * @returns {Promise<Object>} Health check result
 */
export const checkApiHealth = async () => {
  try {
    console.log('🏥 Checking API health...');
    
    const response = await fetch(`${API_BASE_URL}/health`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    
    if (!response.ok) {
      throw new Error(`Health check failed: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('✅ API Health Check Result:', result);
    
    return result;
  } catch (error) {
    console.error('❌ API Health Check Error:', error);
    throw error;
  }
};

/**
 * Make disease risk prediction using real ML backend
 * @param {Object} formData - Form data from frontend
 * @returns {Promise<Object>} Prediction result from backend
 */
export const predictDiseaseRisk = async (formData) => {
  try {
    console.log('🔮 Starting Real ML Prediction...');
    console.log('📤 Form Data:', formData);
    
    // Step 1: Validate input data
    const validationErrors = validateFormData(formData);
    if (validationErrors.length > 0) {
      console.error('❌ Validation Errors:', validationErrors);
      throw new Error(`Validation failed: ${validationErrors.join(', ')}`);
    }
    
    // Step 2: Prepare data for backend API
    const apiData = {
      age: formData.age.toString(),
      gender: formData.gender,
      height: formData.height.toString(),
      weight: formData.weight.toString(),
      bloodPressure: formData.bloodPressure.toString(),
      bloodSugar: formData.bloodSugar.toString(),
      cholesterol: formData.cholesterol.toString(),
      heartRate: formData.heartRate.toString(),
      temperature: formData.temperature.toString(),
      oxygenSaturation: formData.oxygenSaturation.toString(),
      smoking: formData.smoking,
      alcohol: formData.alcohol,
      exercise: formData.exercise,
      familyHistory: formData.familyHistory,
      symptoms: formData.symptoms || []
    };
    
    console.log('📋 Prepared API Data:', apiData);
    
    // Step 3: Make API call to backend
    console.log('🌐 Calling Backend API...');
    
    const response = await fetch(`${API_BASE_URL}/predict`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(apiData),
    });
    
    console.log('📡 API Response Status:', response.status);
    
    if (!response.ok) {
      const errorData = await response.json();
      console.error('❌ API Error Response:', errorData);
      
      // Handle different error types
      if (response.status === 400) {
        throw new Error(`Invalid input: ${errorData.details?.join(', ') || 'Please check your input values'}`);
      } else if (response.status === 500) {
        throw new Error('Server error. Please try again later.');
      } else {
        throw new Error(`Prediction failed: ${errorData.error || 'Unknown error'}`);
      }
    }
    
    // Step 4: Parse and process response
    const result = await response.json();
    console.log('✅ Backend Prediction Result:', result);
    
    // Step 5: Transform backend response to frontend format
    const frontendResult = {
      prediction: result.prediction ?? null,
      probability: [1 - (result.risk_percentage / 100), result.risk_percentage / 100],
      confidence: result.risk_percentage,
      riskLevel: result.risk_level,
      riskSummary: result.risk_summary,
      riskColor: getRiskColor(result.risk_level),
      riskFactors: (result.contributing_factors || []).map(f => `${f.factor}: ${f.status}`),
      contributingFactors: result.contributing_factors || [],
      recommendations: result.recommendations || [],
      healthScore: result.health_score,
      healthScoreInfo: result.health_score_info,
      modelAccuracy: parseFloat(result?.model_info?.accuracy) || 0.75,
      inputFeatures: extractInputFeatures(formData),
      inputValues: result.input_values || formData,
      timestamp: new Date().toISOString(),
      modelInfo: result.model_info
    };
    
    console.log('🎯 Transformed Frontend Result:', frontendResult);
    console.log('========================');
    
    return frontendResult;
    
  } catch (error) {
    console.error('❌ Prediction Error:', error);
    
    // Return error result in consistent format
    return {
      error: error.message,
      prediction: null,
      probability: [0, 0],
      confidence: 0,
      riskLevel: 'Error',
      riskColor: '#dc2626',
      riskFactors: [],
      recommendations: ['Please try again later'],
      modelAccuracy: 0,
      inputFeatures: {},
      timestamp: new Date().toISOString()
    };
  }
};

/**
 * Get risk color based on risk level
 * @param {string} riskLevel - Risk level (Low, Medium, High)
 * @returns {string} Color code
 */
const getRiskColor = (riskLevel) => {
  switch (riskLevel.toLowerCase()) {
    case 'low':
      return '#10b981'; // Green
    case 'medium':
      return '#f59e0b'; // Amber
    case 'high':
      return '#dc2626'; // Red
    default:
      return '#6b7280'; // Gray
  }
};

/**
 * Extract input features for display
 * @param {Object} formData - Form data
 * @returns {Object} Input features object
 */
const extractInputFeatures = (formData) => {
  return {
    Age: parseInt(formData.age) || 0,
    Gender: formData.gender,
    Height: parseFloat(formData.height) || 0,
    Weight: parseFloat(formData.weight) || 0,
    BMI: calculateBMI(formData.height, formData.weight),
    BloodPressure: parseFloat(formData.bloodPressure) || 0,
    Glucose: parseFloat(formData.bloodSugar) || 0,
    Cholesterol: parseFloat(formData.cholesterol) || 0,
    HeartRate: parseFloat(formData.heartRate) || 0,
    Temperature: parseFloat(formData.temperature) || 0,
    OxygenSaturation: parseFloat(formData.oxygenSaturation) || 0,
    Smoking: formData.smoking,
    Alcohol: formData.alcohol,
    Exercise: formData.exercise,
    FamilyHistory: formData.familyHistory,
    Symptoms: formData.symptoms || []
  };
};

/**
 * Calculate BMI from height and weight
 * @param {number} height - Height in cm
 * @param {number} weight - Weight in kg
 * @returns {number} BMI value
 */
const calculateBMI = (height, weight) => {
  if (height && weight) {
    const heightInMeters = height / 100;
    return parseFloat((weight / (heightInMeters * heightInMeters)).toFixed(1));
  }
  return 0;
};

/**
 * Handle API errors with user-friendly messages
 * @param {Error} error - Error object
 * @returns {string} User-friendly error message
 */
export const handleApiError = (error) => {
  if (error.message.includes('Failed to fetch')) {
    return 'Unable to connect to the prediction service. Please check your internet connection.';
  } else if (error.message.includes('Validation failed')) {
    return error.message;
  } else if (error.message.includes('Server error')) {
    return 'The prediction service is temporarily unavailable. Please try again later.';
  } else {
    return 'An unexpected error occurred. Please try again.';
  }
};

// Export the BMI calculation function for use in other components
export { calculateBMI };

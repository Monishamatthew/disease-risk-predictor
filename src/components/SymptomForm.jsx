import React, { useState } from 'react';
import { User, Calendar, Activity, Droplets, Weight, Ruler, ChevronRight, Check, Heart, AlertTriangle } from 'lucide-react';
import { predictDiseaseRisk, checkApiHealth, handleApiError } from '../utils/apiService';

const SymptomForm = ({ onSubmit, onReset, isAnalyzing, hasResults }) => {
  const [formData, setFormData] = useState({
    age: '',
    gender: '',
    height: '',
    weight: '',
    bloodPressure: '',
    bloodSugar: '',
    cholesterol: '',
    heartRate: '',
    temperature: '',
    oxygenSaturation: '',
    smoking: '',
    alcohol: '',
    exercise: '',
    familyHistory: '',
    symptoms: []
  });
  
  const [apiError, setApiError] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const symptomsList = [
    'Chest Pain', 'Shortness of Breath', 'Fatigue', 'Dizziness',
    'Headache', 'Nausea', 'Swelling', 'Palpitations',
    'Cough', 'Fever', 'Weight Loss', 'Increased Thirst'
  ];

  const ageGroups = [
    { value: '18-30', label: '18-30 years', description: 'Young adult' },
    { value: '31-45', label: '31-45 years', description: 'Adult' },
    { value: '46-60', label: '46-60 years', description: 'Middle-aged' },
    { value: '60+', label: '60+ years', description: 'Senior' }
  ];

  const exerciseLevels = [
    { value: 'none', label: 'Rarely or never', description: 'Not active' },
    { value: 'light', label: '1-2 times per week', description: 'Light activity' },
    { value: 'moderate', label: '3-4 times per week', description: 'Moderate activity' },
    { value: 'regular', label: '5+ times per week', description: 'Very active' }
  ];

  const handleInputChange = (e) => {
    const { name, value, type, checked } = e.target;
    if (type === 'checkbox') {
      setFormData(prev => ({
        ...prev,
        symptoms: checked 
          ? [...prev.symptoms, value]
          : prev.symptoms.filter(s => s !== value)
      }));
    } else {
      setFormData(prev => ({
        ...prev,
        [name]: value
      }));
    }
  };

  const getInputValues = () => {
    const inputValues = {
      personalInfo: {
        age: formData.age,
        gender: formData.gender
      },
      physicalMeasurements: {
        height: formData.height,
        weight: formData.weight,
        bmi: calculateBMI()
      },
      healthMetrics: {
        bloodPressure: formData.bloodPressure,
        bloodSugar: formData.bloodSugar,
        cholesterol: formData.cholesterol,
        heartRate: formData.heartRate,
        temperature: formData.temperature,
        oxygenSaturation: formData.oxygenSaturation
      },
      lifestyleFactors: {
        smoking: formData.smoking,
        alcohol: formData.alcohol,
        exercise: formData.exercise,
        familyHistory: formData.familyHistory
      },
      symptoms: formData.symptoms
    };
    
    console.log('=== CURRENT INPUT VALUES ===');
    console.log('Personal Info:', inputValues.personalInfo);
    console.log('Physical Measurements:', inputValues.physicalMeasurements);
    console.log('Health Metrics:', inputValues.healthMetrics);
    console.log('Lifestyle Factors:', inputValues.lifestyleFactors);
    console.log('Symptoms:', inputValues.symptoms);
    console.log('All Form Data:', formData);
    console.log('==========================');
    
    return inputValues;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    // Clear previous errors
    setApiError('');
    
    // Set loading state
    setIsLoading(true);
    
    console.log('🔮 Starting Real ML Prediction...');
    console.log('📤 Form Data:', formData);
    
    try {
      // First, check if API is healthy
      await checkApiHealth();
      
      // Call the real prediction service
      const predictionResult = await predictDiseaseRisk(formData);
      
      // Check if prediction returned an error
      if (predictionResult.error) {
        throw new Error(predictionResult.error);
      }
      
      console.log('✅ Prediction Successful:', predictionResult);
      
      // Call parent onSubmit function with prediction results
      onSubmit(predictionResult, formData);
      
    } catch (error) {
      console.error('❌ Prediction failed:', error);
      
      // Handle API error with user-friendly message
      const userFriendlyError = handleApiError(error);
      setApiError(userFriendlyError);
      
      // Call parent with error result
      onSubmit({
        error: userFriendlyError,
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
      }, formData);
    } finally {
      // Clear loading state
      setIsLoading(false);
    }
  };

  const handleResetForm = () => {
    setFormData({
      age: '',
      gender: '',
      height: '',
      weight: '',
      bloodPressure: '',
      bloodSugar: '',
      cholesterol: '',
      heartRate: '',
      temperature: '',
      oxygenSaturation: '',
      smoking: '',
      alcohol: '',
      exercise: '',
      familyHistory: '',
      symptoms: []
    });
    onReset();
  };

  const calculateBMI = () => {
    if (formData.height && formData.weight) {
      const heightInMeters = formData.height / 100;
      return (formData.weight / (heightInMeters * heightInMeters)).toFixed(1);
    }
    return '';
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-8">
      {/* Personal Information */}
      <div className="space-y-6">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <User className="h-5 w-5 mr-2 text-red-600" />
          Personal Information
        </h3>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Age
            </label>
            <input
              type="number"
              name="age"
              value={formData.age}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all duration-200 hover:border-gray-300"
              placeholder="Enter your age"
              min="1"
              max="120"
              required
            />
          </div>
          
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Gender
            </label>
            <select
              name="gender"
              value={formData.gender}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-all duration-200 hover:border-gray-300"
              required
            >
              <option value="">Select gender</option>
              <option value="male">Male</option>
              <option value="female">Female</option>
              <option value="other">Other</option>
            </select>
          </div>
        </div>
      </div>

      {/* Physical Measurements */}
      <div className="space-y-6">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <Ruler className="h-5 w-5 mr-2 text-red-600" />
          Physical Measurements
        </h3>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Height (cm)
            </label>
            <input
              type="number"
              name="height"
              value={formData.height}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-green-500 focus:border-green-500 transition-all duration-200 hover:border-gray-300"
              placeholder="170"
              min="50"
              max="250"
              step="0.1"
            />
          </div>
          
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Weight (kg)
            </label>
            <input
              type="number"
              name="weight"
              value={formData.weight}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-green-500 focus:border-green-500 transition-all duration-200 hover:border-gray-300"
              placeholder="70"
              min="20"
              max="300"
              step="0.1"
            />
          </div>
          
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              BMI
            </label>
            <div className="relative">
              <input
                type="text"
                value={calculateBMI()}
                readOnly
                className="w-full px-4 py-3 bg-gradient-to-r from-blue-50 to-green-50 border-2 border-green-200 rounded-xl font-semibold text-green-800"
                placeholder="Auto-calculated"
              />
              {calculateBMI() && (
                <div className="absolute right-3 top-1/2 transform -translate-y-1/2">
                  <Check className="h-5 w-5 text-green-600" />
                </div>
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Health Metrics */}
      <div className="space-y-6">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <Activity className="h-5 w-5 mr-2 text-red-600" />
          Health Metrics
        </h3>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Blood Pressure (mmHg)
            </label>
            <input
              type="number"
              name="bloodPressure"
              value={formData.bloodPressure}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-orange-500 transition-all duration-200 hover:border-gray-300"
              placeholder="120"
              min="60"
              max="200"
            />
          </div>
          
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Blood Sugar (mg/dL)
            </label>
            <input
              type="number"
              name="bloodSugar"
              value={formData.bloodSugar}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-orange-500 transition-all duration-200 hover:border-gray-300"
              placeholder="100"
              min="50"
              max="400"
              step="0.1"
            />
          </div>
          
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Cholesterol (mg/dL)
            </label>
            <input
              type="number"
              name="cholesterol"
              value={formData.cholesterol}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-orange-500 transition-all duration-200 hover:border-gray-300"
              placeholder="200"
              min="100"
              max="500"
              step="0.1"
            />
          </div>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-6">
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Heart Rate (bpm)
            </label>
            <input
              type="number"
              name="heartRate"
              value={formData.heartRate || ''}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-orange-500 transition-all duration-200 hover:border-gray-300"
              placeholder="72"
              min="40"
              max="200"
            />
          </div>
          
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Body Temperature (°F)
            </label>
            <input
              type="number"
              name="temperature"
              value={formData.temperature || ''}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-orange-500 transition-all duration-200 hover:border-gray-300"
              placeholder="98.6"
              min="95"
              max="106"
              step="0.1"
            />
          </div>
          
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Oxygen Saturation (%)
            </label>
            <input
              type="number"
              name="oxygenSaturation"
              value={formData.oxygenSaturation || ''}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-orange-500 transition-all duration-200 hover:border-gray-300"
              placeholder="98"
              min="70"
              max="100"
            />
          </div>
        </div>
      </div>

      {/* Lifestyle Factors */}
      <div className="space-y-4">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <Calendar className="h-5 w-5 mr-2 text-red-600" />
          Lifestyle Factors
        </h3>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Smoking Status
            </label>
            <select
              name="smoking"
              value={formData.smoking}
              onChange={handleInputChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            >
              <option value="">Select status</option>
              <option value="never">Never</option>
              <option value="former">Former</option>
              <option value="current">Current</option>
            </select>
          </div>
          
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Alcohol Consumption
            </label>
            <select
              name="alcohol"
              value={formData.alcohol}
              onChange={handleInputChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            >
              <option value="">Select frequency</option>
              <option value="never">Never</option>
              <option value="occasional">Occasional</option>
              <option value="regular">Regular</option>
              <option value="heavy">Heavy</option>
            </select>
          </div>
          
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Exercise Frequency
            </label>
            <select
              name="exercise"
              value={formData.exercise}
              onChange={handleInputChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            >
              <option value="">Select frequency</option>
              <option value="none">None</option>
              <option value="rare">Rare (1-2x/month)</option>
              <option value="moderate">Moderate (1-3x/week)</option>
              <option value="frequent">Frequent (4+x/week)</option>
            </select>
          </div>
        </div>
      </div>

      {/* Family History */}
      <div className="space-y-4">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <Calendar className="h-5 w-5 mr-2 text-red-600" />
          Family History
        </h3>
        
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Family History of Chronic Diseases
          </label>
          <select
            name="familyHistory"
            value={formData.familyHistory}
            onChange={handleInputChange}
            className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
          >
            <option value="">Select option</option>
            <option value="none">None</option>
            <option value="diabetes">Diabetes</option>
            <option value="cardiovascular">Cardiovascular Disease</option>
            <option value="multiple">Multiple Conditions</option>
          </select>
        </div>
      </div>

      {/* Current Symptoms */}
      <div className="space-y-4">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <Activity className="h-5 w-5 mr-2 text-red-600" />
          Current Symptoms
        </h3>
        
        <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
          {symptomsList.map((symptom) => (
            <label key={symptom} className="flex items-center space-x-2 cursor-pointer">
              <input
                type="checkbox"
                name="symptoms"
                value={symptom}
                checked={formData.symptoms.includes(symptom)}
                onChange={handleInputChange}
                className="w-4 h-4 text-primary-600 border-gray-300 rounded focus:ring-primary-500"
              />
              <span className="text-sm text-gray-700">{symptom}</span>
            </label>
          ))}
        </div>
      </div>

      {/* Action Buttons */}
      <div className="flex flex-col sm:flex-row space-y-4 sm:space-y-0 sm:space-x-6 pt-8">
        <button
          type="submit"
          disabled={isAnalyzing || isLoading}
          className="flex-1 bg-gradient-to-r from-red-600 to-rose-600 text-white px-8 py-4 rounded-xl font-bold text-lg hover:from-red-700 hover:to-rose-700 transition-all duration-300 shadow-lg hover:shadow-xl disabled:opacity-50 disabled:cursor-not-allowed transform hover:scale-105 flex items-center justify-center space-x-3"
        >
          {(isAnalyzing || isLoading) ? (
            <>
              <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
              <span>Analyzing with ML Model...</span>
            </>
          ) : (
            <>
              <span>Predict Risk</span>
              <ChevronRight className="h-5 w-5" />
            </>
          )}
        </button>
        
        <button
          type="button"
          onClick={getInputValues}
          disabled={isAnalyzing || isLoading}
          className="px-8 py-4 bg-blue-100 text-blue-700 rounded-xl font-bold text-lg hover:bg-blue-200 transition-all duration-300 border-2 border-blue-200 hover:border-blue-300 disabled:opacity-50 disabled:cursor-not-allowed transform hover:scale-105 flex items-center space-x-2"
        >
          <span>Get Values</span>
        </button>
        
        {hasResults && (
          <button
            type="button"
            onClick={handleResetForm}
            disabled={isAnalyzing || isLoading}
            className="px-8 py-4 bg-gray-100 text-gray-700 rounded-xl font-bold text-lg hover:bg-gray-200 transition-all duration-300 border-2 border-gray-200 hover:border-gray-300 disabled:opacity-50 disabled:cursor-not-allowed transform hover:scale-105"
          >
            Reset
          </button>
        )}
      </div>
      
      {/* Error Display */}
      {apiError && (
        <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-xl">
          <div className="flex items-center space-x-3">
            <AlertTriangle className="h-5 w-5 text-red-600 flex-shrink-0" />
            <div className="flex-1">
              <h4 className="text-sm font-medium text-red-800">Prediction Error</h4>
              <p className="text-sm text-red-700 mt-1">{apiError}</p>
            </div>
          </div>
        </div>
      )}
      
      {/* Medical Disclaimer */}
      <div className="mt-6 p-4 bg-amber-50 border border-amber-200 rounded-xl">
        <div className="flex items-start space-x-3">
          <AlertTriangle className="h-5 w-5 text-amber-600 flex-shrink-0 mt-0.5" />
          <div className="flex-1">
            <h4 className="text-sm font-medium text-amber-800">Medical Disclaimer</h4>
            <p className="text-sm text-amber-700 mt-1">
              This tool is for educational purposes only and not a medical diagnosis. 
              Always consult qualified healthcare professionals for medical concerns and decisions.
            </p>
          </div>
        </div>
      </div>
    </form>
  );
};

export default SymptomForm;

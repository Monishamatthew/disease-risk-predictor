import React, { useState } from 'react';
import { User, Calendar, Activity, Droplets, Weight, Ruler, ChevronRight, Check, Heart } from 'lucide-react';

const SymptomForm = ({ onSubmit, onReset, isAnalyzing, hasResults }) => {
  const [formData, setFormData] = useState({
    age: '',
    gender: '',
    height: '',
    weight: '',
    bloodPressure: '',
    bloodSugar: '',
    cholesterol: '',
    smoking: '',
    alcohol: '',
    exercise: '',
    familyHistory: '',
    symptoms: []
  });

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

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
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
        <div className="flex items-center space-x-3 pb-2 border-b border-gray-200">
          <div className="bg-gradient-to-r from-blue-500 to-purple-600 p-2 rounded-lg">
            <User className="h-5 w-5 text-white" />
          </div>
          <h3 className="text-xl font-bold text-gray-900">Personal Information</h3>
        </div>
        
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
        <div className="flex items-center space-x-3 pb-2 border-b border-gray-200">
          <div className="bg-gradient-to-r from-green-500 to-teal-600 p-2 rounded-lg">
            <Ruler className="h-5 w-5 text-white" />
          </div>
          <h3 className="text-xl font-bold text-gray-900">Physical Measurements</h3>
        </div>
        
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
        <div className="flex items-center space-x-3 pb-2 border-b border-gray-200">
          <div className="bg-gradient-to-r from-orange-500 to-red-600 p-2 rounded-lg">
            <Activity className="h-5 w-5 text-white" />
          </div>
          <h3 className="text-xl font-bold text-gray-900">Health Metrics</h3>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="space-y-2">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Blood Pressure (mmHg)
            </label>
            <input
              type="text"
              name="bloodPressure"
              value={formData.bloodPressure}
              onChange={handleInputChange}
              className="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-orange-500 transition-all duration-200 hover:border-gray-300"
              placeholder="120/80"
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
            />
          </div>
        </div>
      </div>

      {/* Lifestyle Factors */}
      <div className="space-y-4">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <Calendar className="h-5 w-5 mr-2 text-primary-600" />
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
          <Droplets className="h-5 w-5 mr-2 text-primary-600" />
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
            <option value="cardiovascular">Cardiovascular Disease</option>
            <option value="diabetes">Diabetes</option>
            <option value="respiratory">Respiratory Disease</option>
            <option value="multiple">Multiple Conditions</option>
          </select>
        </div>
      </div>

      {/* Current Symptoms */}
      <div className="space-y-4">
        <h3 className="text-lg font-medium text-gray-900 flex items-center">
          <Activity className="h-5 w-5 mr-2 text-primary-600" />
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
          disabled={isAnalyzing}
          className="flex-1 bg-gradient-to-r from-blue-600 to-purple-600 text-white px-8 py-4 rounded-xl font-bold text-lg hover:from-blue-700 hover:to-purple-700 transition-all duration-300 shadow-lg hover:shadow-xl disabled:opacity-50 disabled:cursor-not-allowed transform hover:scale-105 flex items-center justify-center space-x-3"
        >
          {isAnalyzing ? (
            <>
              <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white"></div>
              <span>Analyzing...</span>
            </>
          ) : (
            <>
              <span>Analyze Risk</span>
              <ChevronRight className="h-5 w-5" />
            </>
          )}
        </button>
        
        {hasResults && (
          <button
            type="button"
            onClick={handleResetForm}
            className="px-8 py-4 bg-gray-100 text-gray-700 rounded-xl font-bold text-lg hover:bg-gray-200 transition-all duration-300 border-2 border-gray-200 hover:border-gray-300 transform hover:scale-105"
          >
            Reset
          </button>
        )}
      </div>
    </form>
  );
};

export default SymptomForm;

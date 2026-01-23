// Test file to demonstrate RiskResults display functionality

// Mock prediction results for testing
const testResults = {
  // High Risk Result
  highRisk: {
    prediction: 1,
    probability: [0.3, 0.7],
    confidence: 70.5,
    riskLevel: 'High',
    riskColor: '#dc2626',
    riskFactors: [
      'Age over 60 increases risk',
      'High glucose level (>126 mg/dL)',
      'Obesity (BMI > 30) significantly increases risk',
      'Family history of diabetes'
    ],
    recommendations: [
      '🏥 Consult healthcare provider immediately',
      '🩺 Get comprehensive diabetes screening',
      '💊 Start diabetes management plan',
      '📊 Monitor blood glucose daily',
      '⚖️ Focus on weight management',
      '🩺 Monitor and manage blood sugar levels'
    ],
    modelAccuracy: 0.779,
    inputFeatures: {
      Pregnancies: 0,
      Glucose: 180,
      BloodPressure: 150,
      SkinThickness: 20,
      Insulin: 80,
      BMI: 31.0,
      DiabetesPedigreeFunction: 0.5,
      Age: 65
    },
    timestamp: '2026-01-23T09:10:00.000Z'
  },

  // Low Risk Result
  lowRisk: {
    prediction: 0,
    probability: [0.85, 0.15],
    confidence: 85.2,
    riskLevel: 'Low',
    riskColor: '#10b981',
    riskFactors: [
      'No specific risk factors identified'
    ],
    recommendations: [
      '✅ Maintain current healthy lifestyle',
      '📅 Continue regular medical check-ups',
      '🥗 Eat balanced diet rich in vegetables',
      '🏃 Stay physically active',
      '📅 Schedule regular health check-ups',
      '🥗 Eat balanced diet rich in vegetables'
    ],
    modelAccuracy: 0.779,
    inputFeatures: {
      Pregnancies: 0,
      Glucose: 85,
      BloodPressure: 110,
      SkinThickness: 20,
      Insulin: 80,
      BMI: 22.0,
      DiabetesPedigreeFunction: 0.5,
      Age: 25
    },
    timestamp: '2026-01-23T09:10:00.000Z'
  },

  // Medium Risk Result
  mediumRisk: {
    prediction: 0,
    probability: [0.65, 0.35],
    confidence: 65.0,
    riskLevel: 'Medium',
    riskColor: '#f59e0b',
    riskFactors: [
      'Age over 45 moderately increases risk',
      'Overweight (BMI > 25) increases risk',
      'Elevated glucose level (>100 mg/dL)'
    ],
    recommendations: [
      '📅 Schedule regular health check-ups',
      '🥗 Adopt healthier eating habits',
      '🏃 Start regular exercise routine',
      '⚖️ Focus on weight management',
      '🩺 Monitor and manage blood sugar levels',
      '🏃 Increase physical activity to moderate levels'
    ],
    modelAccuracy: 0.779,
    inputFeatures: {
      Pregnancies: 0,
      Glucose: 110,
      BloodPressure: 130,
      SkinThickness: 20,
      Insulin: 80,
      BMI: 27.7,
      DiabetesPedigreeFunction: 0.5,
      Age: 45
    },
    timestamp: '2026-01-23T09:10:00.000Z'
  },

  // Error Result
  error: {
    error: 'Model not available',
    prediction: null,
    confidence: 0,
    riskLevel: 'Error',
    riskFactors: [],
    recommendations: ['Please try again later']
  }
};

// Mock symptoms data
const mockSymptoms = {
  symptoms: ['Fatigue', 'Increased Thirst', 'Weight Loss']
};

// Display function to simulate RiskResults component
const displayRiskResults = (results, symptoms) => {
  console.log('\n' + '='.repeat(80));
  console.log('🏥 DISEASE RISK ASSESSMENT RESULTS');
  console.log('='.repeat(80));

  // Handle error case
  if (results.error) {
    console.log('\n❌ PREDICTION ERROR');
    console.log('Error:', results.error);
    console.log('Unable to complete risk assessment');
    return;
  }

  // Main Risk Result
  const riskLevel = results.riskLevel || 'Unknown';
  const confidence = results.confidence || 0;
  const riskColor = results.riskColor || '#666666';
  
  console.log('\n🎯 MAIN RISK RESULT');
  console.log('Risk Level:', riskLevel.toUpperCase());
  console.log('Confidence:', confidence.toFixed(1) + '%');
  console.log('Risk Color:', riskColor);
  
  // Progress bar visualization
  const barLength = 30;
  const filledLength = Math.round((confidence / 100) * barLength);
  const progressBar = '█'.repeat(filledLength) + '░'.repeat(barLength - filledLength);
  console.log('Progress: [' + progressBar + ']');
  
  // Risk message
  let message = '';
  if (confidence <= 30) {
    message = 'Your health indicators look good! Keep maintaining your healthy lifestyle.';
  } else if (confidence <= 70) {
    message = 'Some areas need attention. Consider making positive lifestyle changes.';
  } else {
    message = 'Please consult with a healthcare professional for personalized care.';
  }
  console.log('Message:', message);

  // Model Accuracy
  if (results.modelAccuracy) {
    console.log('Model Accuracy:', (results.modelAccuracy * 100).toFixed(1) + '%');
  }

  // Disease-Specific Risks
  console.log('\n📊 HEALTH ANALYSIS');
  
  // Diabetes Risk
  const diabetesRisk = results.prediction === 1 ? 'Diabetes Risk Detected' : 'No Diabetes Risk';
  console.log('Diabetes Risk:', diabetesRisk);
  console.log('Confidence:', confidence.toFixed(1) + '%');
  console.log('Level:', riskLevel);
  
  // Overall Health
  console.log('Overall Health:', confidence.toFixed(1) + '%');
  console.log('Level:', riskLevel);

  // Risk Factors
  if (results.riskFactors && results.riskFactors.length > 0) {
    console.log('\n⚠️ IDENTIFIED RISK FACTORS');
    results.riskFactors.forEach((factor, index) => {
      console.log(`${index + 1}. ${factor}`);
    });
  }

  // Recommendations
  if (results.recommendations && results.recommendations.length > 0) {
    console.log('\n💡 HEALTH RECOMMENDATIONS');
    results.recommendations.forEach((rec, index) => {
      console.log(`${index + 1}. ${rec}`);
    });
  }

  // Symptoms Summary
  if (symptoms && symptoms.symptoms && symptoms.symptoms.length > 0) {
    console.log('\n🩺 REPORTED SYMPTOMS');
    console.log('Symptoms:', symptoms.symptoms.join(', '));
  }

  // Technical Details
  console.log('\n🔧 TECHNICAL DETAILS');
  console.log('Prediction:', results.prediction === 1 ? 'Diabetes (1)' : 'No Diabetes (0)');
  console.log('Probability:', results.probiciency ? 
    `No Diabetes: ${(results.probability[0] * 100).toFixed(1)}%, Diabetes: ${(results.probability[1] * 100).toFixed(1)}%` : 
    'Not available');
  console.log('Timestamp:', results.timestamp || 'Not available');

  // Input Features Summary
  if (results.inputFeatures) {
    console.log('\n📈 INPUT FEATURES SUMMARY');
    console.log('Age:', results.inputFeatures.Age + ' years');
    console.log('BMI:', results.inputFeatures.BMI.toFixed(1));
    console.log('Glucose:', results.inputFeatures.Glucose + ' mg/dL');
    console.log('Blood Pressure:', results.inputFeatures.BloodPressure + ' mmHg');
  }

  console.log('\n' + '='.repeat(80));
  console.log('✅ END OF ASSESSMENT');
  console.log('='.repeat(80) + '\n');
};

// Test all result types
console.log('🧪 Testing Risk Results Display...\n');

// Test High Risk
console.log('📋 Testing: HIGH RISK RESULT');
displayRiskResults(testResults.highRisk, mockSymptoms);

// Test Low Risk
console.log('📋 Testing: LOW RISK RESULT');
displayRiskResults(testResults.lowRisk, { symptoms: [] });

// Test Medium Risk
console.log('📋 Testing: MEDIUM RISK RESULT');
displayRiskResults(testResults.mediumRisk, { symptoms: ['Fatigue'] });

// Test Error
console.log('📋 Testing: ERROR RESULT');
displayRiskResults(testResults.error, { symptoms: [] });

console.log('✅ All Risk Results Display Tests Completed!');
console.log('\n📝 Summary:');
console.log('- High Risk: Displays "HIGH RISK" with red color scheme');
console.log('- Low Risk: Displays "LOW RISK" with green color scheme');
console.log('- Medium Risk: Displays "MEDIUM RISK" with amber color scheme');
console.log('- Error: Displays error message with gray color scheme');
console.log('- All results include confidence percentage and recommendations');
console.log('- Risk factors and symptoms are displayed when available');
console.log('- Model accuracy and technical details are shown');

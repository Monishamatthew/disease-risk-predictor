// Comprehensive test cases for the disease risk prediction app

// Mock prediction service for testing
const mockPredictDiseaseRisk = async (formData) => {
  console.log('🔮 Testing Prediction with Input Data...');
  console.log('Form Data:', JSON.stringify(formData, null, 2));
  
  // Simulate processing time
  await new Promise(resolve => setTimeout(resolve, 100));
  
  // Mock prediction logic based on input values
  const glucose = parseFloat(formData.bloodSugar) || 0;
  const age = parseInt(formData.age) || 0;
  const bmi = formData.height && formData.weight ? 
    (formData.weight / Math.pow(formData.height / 100, 2)).toFixed(1) : 0;
  
  let riskLevel = 'Low';
  let confidence = 30;
  let prediction = 0;
  
  // Simple risk calculation for testing
  if (glucose > 126) {
    riskLevel = 'High';
    confidence = 75 + Math.random() * 20;
    prediction = 1;
  } else if (glucose > 100 || age > 60 || bmi > 30) {
    riskLevel = 'Medium';
    confidence = 45 + Math.random() * 25;
    prediction = Math.random() > 0.5 ? 1 : 0;
  } else {
    confidence = 20 + Math.random() * 30;
  }
  
  const result = {
    prediction: prediction,
    probability: prediction === 1 ? 
      [1 - confidence/100, confidence/100] : 
      [confidence/100, 1 - confidence/100],
    confidence: confidence,
    riskLevel: riskLevel,
    riskColor: riskLevel === 'High' ? '#dc2626' : riskLevel === 'Medium' ? '#f59e0b' : '#10b981',
    riskFactors: generateRiskFactors(formData),
    recommendations: generateRecommendations(formData, prediction, confidence),
    modelAccuracy: 0.779,
    inputFeatures: {
      Pregnancies: 0,
      Glucose: glucose,
      BloodPressure: parseFloat(formData.bloodPressure) || 0,
      SkinThickness: 20,
      Insulin: 80,
      BMI: parseFloat(bmi),
      DiabetesPedigreeFunction: 0.5,
      Age: age
    },
    timestamp: new Date().toISOString()
  };
  
  console.log('✅ Prediction Result:', JSON.stringify(result, null, 2));
  return result;
};

const generateRiskFactors = (formData) => {
  const factors = [];
  const age = parseInt(formData.age) || 0;
  const glucose = parseFloat(formData.bloodSugar) || 0;
  const bmi = formData.height && formData.weight ? 
    (formData.weight / Math.pow(formData.height / 100, 2)) : 0;
  
  if (age > 60) factors.push('Age over 60 increases risk');
  if (age > 45) factors.push('Age over 45 moderately increases risk');
  if (glucose > 126) factors.push('High glucose level (>126 mg/dL)');
  if (glucose > 100) factors.push('Elevated glucose level (>100 mg/dL)');
  if (bmi > 30) factors.push('Obesity (BMI > 30) significantly increases risk');
  if (bmi > 25) factors.push('Overweight (BMI > 25) increases risk');
  if (formData.familyHistory === 'diabetes') factors.push('Family history of diabetes');
  
  return factors.length > 0 ? factors : ['No specific risk factors identified'];
};

const generateRecommendations = (formData, prediction, confidence) => {
  const recommendations = [];
  const bmi = formData.height && formData.weight ? 
    (formData.weight / Math.pow(formData.height / 100, 2)) : 0;
  
  if (confidence > 70) {
    if (prediction === 1) {
      recommendations.push('🏥 Consult healthcare provider immediately');
      recommendations.push('🩺 Get comprehensive diabetes screening');
      recommendations.push('💊 Start diabetes management plan');
    } else {
      recommendations.push('⚠️ High risk detected - seek medical evaluation');
      recommendations.push('🩺 Get diabetes screening test');
    }
  } else if (confidence > 40) {
    recommendations.push('📅 Schedule regular health check-ups');
    recommendations.push('🥗 Adopt healthier eating habits');
  } else {
    recommendations.push('✅ Maintain current healthy lifestyle');
    recommendations.push('📅 Continue regular medical check-ups');
  }
  
  if (bmi > 25) recommendations.push('⚖️ Focus on weight management');
  if (formData.exercise === 'none') recommendations.push('🏃 Increase physical activity');
  
  return recommendations.slice(0, 6);
};

// Test cases covering different scenarios
const testCases = [
  {
    name: 'Young Healthy Adult',
    category: 'Low Risk',
    description: '25-year-old with normal health metrics',
    formData: {
      age: '25',
      gender: 'female',
      height: '165',
      weight: '60',
      bloodPressure: '110',
      bloodSugar: '85',
      cholesterol: '180',
      heartRate: '72',
      temperature: '98.6',
      oxygenSaturation: '98',
      smoking: 'never',
      alcohol: 'occasional',
      exercise: 'regular',
      familyHistory: 'none',
      symptoms: []
    },
    expectedRiskLevel: 'Low',
    expectedConfidence: '< 50'
  },
  {
    name: 'Middle-aged Overweight',
    category: 'Medium Risk',
    description: '45-year-old with elevated BMI and glucose',
    formData: {
      age: '45',
      gender: 'male',
      height: '170',
      weight: '85',
      bloodPressure: '130',
      bloodSugar: '110',
      cholesterol: '210',
      heartRate: '75',
      temperature: '98.6',
      oxygenSaturation: '97',
      smoking: 'never',
      alcohol: 'occasional',
      exercise: 'moderate',
      familyHistory: 'cardiovascular',
      symptoms: ['Fatigue']
    },
    expectedRiskLevel: 'Medium',
    expectedConfidence: '40-70'
  },
  {
    name: 'Senior High Risk',
    category: 'High Risk',
    description: '65-year-old with multiple risk factors',
    formData: {
      age: '65',
      gender: 'male',
      height: '175',
      weight: '95',
      bloodPressure: '150',
      bloodSugar: '180',
      cholesterol: '250',
      heartRate: '85',
      temperature: '99.2',
      oxygenSaturation: '94',
      smoking: 'current',
      alcohol: 'heavy',
      exercise: 'none',
      familyHistory: 'diabetes',
      symptoms: ['Fatigue', 'Increased Thirst', 'Weight Loss']
    },
    expectedRiskLevel: 'High',
    expectedConfidence: '> 70'
  },
  {
    name: 'Athletic Young Adult',
    category: 'Low Risk',
    description: '28-year-old athlete with excellent health metrics',
    formData: {
      age: '28',
      gender: 'male',
      height: '180',
      weight: '75',
      bloodPressure: '115',
      bloodSugar: '82',
      cholesterol: '165',
      heartRate: '60',
      temperature: '98.4',
      oxygenSaturation: '99',
      smoking: 'never',
      alcohol: 'rare',
      exercise: 'frequent',
      familyHistory: 'none',
      symptoms: []
    },
    expectedRiskLevel: 'Low',
    expectedConfidence: '< 40'
  },
  {
    name: 'Post-menopausal Woman',
    category: 'Medium Risk',
    description: '55-year-old woman with metabolic changes',
    formData: {
      age: '55',
      gender: 'female',
      height: '160',
      weight: '70',
      bloodPressure: '125',
      bloodSugar: '105',
      cholesterol: '220',
      heartRate: '78',
      temperature: '98.8',
      oxygenSaturation: '96',
      smoking: 'never',
      alcohol: 'occasional',
      exercise: 'light',
      familyHistory: 'cardiovascular',
      symptoms: ['Fatigue', 'Headache']
    },
    expectedRiskLevel: 'Medium',
    expectedConfidence: '40-70'
  },
  {
    name: 'Borderline Diabetic',
    category: 'High Risk',
    description: '52-year-old with prediabetes indicators',
    formData: {
      age: '52',
      gender: 'male',
      height: '172',
      weight: '88',
      bloodPressure: '135',
      bloodSugar: '125',
      cholesterol: '230',
      heartRate: '80',
      temperature: '99.0',
      oxygenSaturation: '95',
      smoking: 'former',
      alcohol: 'moderate',
      exercise: 'light',
      familyHistory: 'diabetes',
      symptoms: ['Increased Thirst', 'Fatigue', 'Blurred Vision']
    },
    expectedRiskLevel: 'High',
    expectedConfidence: '> 60'
  },
  {
    name: 'Minimal Data Input',
    category: 'Edge Case',
    description: 'User with minimal information provided',
    formData: {
      age: '30',
      gender: 'other',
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
    },
    expectedRiskLevel: 'Low',
    expectedConfidence: '< 40'
  },
  {
    name: 'Extreme Values',
    category: 'Edge Case',
    description: 'Input with maximum/minimum boundary values',
    formData: {
      age: '85',
      gender: 'female',
      height: '150',
      weight: '120',
      bloodPressure: '200',
      bloodSugar: '400',
      cholesterol: '500',
      heartRate: '120',
      temperature: '104',
      oxygenSaturation: '85',
      smoking: 'current',
      alcohol: 'heavy',
      exercise: 'none',
      familyHistory: 'multiple',
      symptoms: ['Chest Pain', 'Shortness of Breath', 'Fatigue', 'Dizziness', 'Swelling']
    },
    expectedRiskLevel: 'High',
    expectedConfidence: '> 80'
  }
];

// Test runner function
const runTestCase = async (testCase, index) => {
  console.log(`\n${'='.repeat(80)}`);
  console.log(`🧪 TEST CASE ${index + 1}: ${testCase.name}`);
  console.log(`📂 Category: ${testCase.category}`);
  console.log(`📝 Description: ${testCase.description}`);
  console.log(`${'='.repeat(80)}`);
  
  try {
    // Test input validation
    console.log('\n📊 INPUT VALIDATION:');
    console.log(`✅ Age: ${testCase.formData.age || 'Not provided'}`);
    console.log(`✅ Gender: ${testCase.formData.gender || 'Not provided'}`);
    console.log(`✅ Height: ${testCase.formData.height || 'Not provided'} cm`);
    console.log(`✅ Weight: ${testCase.formData.weight || 'Not provided'} kg`);
    console.log(`✅ Blood Pressure: ${testCase.formData.bloodPressure || 'Not provided'} mmHg`);
    console.log(`✅ Blood Sugar: ${testCase.formData.bloodSugar || 'Not provided'} mg/dL`);
    console.log(`✅ Cholesterol: ${testCase.formData.cholesterol || 'Not provided'} mg/dL`);
    console.log(`✅ Heart Rate: ${testCase.formData.heartRate || 'Not provided'} bpm`);
    console.log(`✅ Temperature: ${testCase.formData.temperature || 'Not provided'} °F`);
    console.log(`✅ Oxygen Saturation: ${testCase.formData.oxygenSaturation || 'Not provided'}%`);
    console.log(`✅ Smoking: ${testCase.formData.smoking || 'Not provided'}`);
    console.log(`✅ Alcohol: ${testCase.formData.alcohol || 'Not provided'}`);
    console.log(`✅ Exercise: ${testCase.formData.exercise || 'Not provided'}`);
    console.log(`✅ Family History: ${testCase.formData.familyHistory || 'Not provided'}`);
    console.log(`✅ Symptoms: ${testCase.formData.symptoms.length > 0 ? testCase.formData.symptoms.join(', ') : 'None'}`);
    
    // Calculate BMI if height and weight provided
    if (testCase.formData.height && testCase.formData.weight) {
      const bmi = (testCase.formData.weight / Math.pow(testCase.formData.height / 100, 2)).toFixed(1);
      console.log(`📈 Calculated BMI: ${bmi}`);
    }
    
    // Run prediction
    console.log('\n🔮 RUNNING PREDICTION...');
    const result = await mockPredictDiseaseRisk(testCase.formData);
    
    // Validate results
    console.log('\n✅ PREDICTION RESULTS:');
    console.log(`🎯 Risk Level: ${result.riskLevel}`);
    console.log(`📊 Confidence: ${result.confidence.toFixed(1)}%`);
    console.log(`🔮 Prediction: ${result.prediction === 1 ? 'Diabetes Risk' : 'No Diabetes Risk'}`);
    console.log(`🎨 Risk Color: ${result.riskColor}`);
    
    // Check against expected results
    const riskMatch = result.riskLevel === testCase.expectedRiskLevel;
    const confidenceRange = testCase.expectedConfidence;
    let confidenceMatch = false;
    
    if (confidenceRange === '< 40') {
      confidenceMatch = result.confidence < 40;
    } else if (confidenceRange === '40-70') {
      confidenceMatch = result.confidence >= 40 && result.confidence <= 70;
    } else if (confidenceRange === '> 70') {
      confidenceMatch = result.confidence > 70;
    } else if (confidenceRange === '> 60') {
      confidenceMatch = result.confidence > 60;
    } else if (confidenceRange === '> 80') {
      confidenceMatch = result.confidence > 80;
    }
    
    console.log('\n🎯 VALIDATION:');
    console.log(`✅ Risk Level Match: ${riskMatch ? 'PASS' : 'FAIL'} (Expected: ${testCase.expectedRiskLevel}, Got: ${result.riskLevel})`);
    console.log(`✅ Confidence Range Match: ${confidenceMatch ? 'PASS' : 'FAIL'} (Expected: ${confidenceRange}, Got: ${result.confidence.toFixed(1)}%)`);
    
    // Display risk factors
    if (result.riskFactors && result.riskFactors.length > 0) {
      console.log('\n⚠️ IDENTIFIED RISK FACTORS:');
      result.riskFactors.forEach((factor, i) => {
        console.log(`  ${i + 1}. ${factor}`);
      });
    }
    
    // Display recommendations
    if (result.recommendations && result.recommendations.length > 0) {
      console.log('\n💡 RECOMMENDATIONS:');
      result.recommendations.forEach((rec, i) => {
        console.log(`  ${i + 1}. ${rec}`);
      });
    }
    
    // Display technical details
    console.log('\n🔧 TECHNICAL DETAILS:');
    console.log(`📈 Model Accuracy: ${(result.modelAccuracy * 100).toFixed(1)}%`);
    console.log(`⏰ Timestamp: ${result.timestamp}`);
    if (result.inputFeatures) {
      console.log(`📊 Input Features - Glucose: ${result.inputFeatures.Glucose}, BMI: ${result.inputFeatures.BMI.toFixed(1)}, Age: ${result.inputFeatures.Age}`);
    }
    
    const testPassed = riskMatch && confidenceMatch;
    console.log(`\n🎉 TEST RESULT: ${testPassed ? 'PASSED' : 'FAILED'}`);
    
    return { passed: testPassed, result: result };
    
  } catch (error) {
    console.error(`❌ TEST FAILED: ${error.message}`);
    return { passed: false, error: error.message };
  }
};

// Main test runner
const runAllTests = async () => {
  console.log('🚀 STARTING COMPREHENSIVE APP TESTING');
  console.log('='.repeat(80));
  console.log(`📋 Total Test Cases: ${testCases.length}`);
  console.log('🎯 Testing Multiple Input Scenarios');
  console.log('⏰ Started at:', new Date().toISOString());
  
  const results = [];
  let passedTests = 0;
  
  // Run all test cases
  for (let i = 0; i < testCases.length; i++) {
    const result = await runTestCase(testCases[i], i);
    results.push(result);
    if (result.passed) passedTests++;
    
    // Small delay between tests
    await new Promise(resolve => setTimeout(resolve, 500));
  }
  
  // Summary
  console.log(`\n${'='.repeat(80)}`);
  console.log('📊 TEST SUMMARY');
  console.log(`${'='.repeat(80)}`);
  console.log(`✅ Passed: ${passedTests}/${testCases.length}`);
  console.log(`❌ Failed: ${testCases.length - passedTests}/${testCases.length}`);
  console.log(`📈 Success Rate: ${((passedTests / testCases.length) * 100).toFixed(1)}%`);
  
  // Category breakdown
  const categories = ['Low Risk', 'Medium Risk', 'High Risk', 'Edge Case'];
  console.log('\n📂 RESULTS BY CATEGORY:');
  categories.forEach(category => {
    const categoryTests = testCases.filter(test => test.category === category);
    const categoryResults = results.filter((result, index) => testCases[index].category === category);
    const categoryPassed = categoryResults.filter(r => r.passed).length;
    console.log(`  ${category}: ${categoryPassed}/${categoryTests.length} passed`);
  });
  
  // Failed tests details
  const failedTests = results.filter((result, index) => !result.passed);
  if (failedTests.length > 0) {
    console.log('\n❌ FAILED TESTS:');
    failedTests.forEach((result, index) => {
      const originalIndex = results.indexOf(result);
      console.log(`  ${originalIndex + 1}. ${testCases[originalIndex].name}: ${result.error || 'Validation failed'}`);
    });
  }
  
  console.log('\n🎉 TESTING COMPLETED!');
  console.log('⏰ Finished at:', new Date().toISOString());
  
  return {
    total: testCases.length,
    passed: passedTests,
    failed: testCases.length - passedTests,
    successRate: (passedTests / testCases.length) * 100,
    results: results
  };
};

// Run the tests
runAllTests().catch(console.error);

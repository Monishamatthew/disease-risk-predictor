// Test file to demonstrate form input functionality
// This shows how the getInputValues function works

const sampleFormData = {
  age: '35',
  gender: 'male',
  height: '175',
  weight: '75',
  bloodPressure: '120',
  bloodSugar: '95',
  cholesterol: '180',
  heartRate: '72',
  temperature: '98.6',
  oxygenSaturation: '98',
  smoking: 'never',
  alcohol: 'occasional',
  exercise: 'moderate',
  familyHistory: 'none',
  symptoms: ['Fatigue', 'Headache']
};

// Simulate the getInputValues function
const getInputValues = (formData) => {
  const inputValues = {
    personalInfo: {
      age: formData.age,
      gender: formData.gender
    },
    physicalMeasurements: {
      height: formData.height,
      weight: formData.weight,
      bmi: calculateBMI(formData.height, formData.weight)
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
  
  console.log('=== FORM INPUT VALUES ===');
  console.log('Personal Info:', inputValues.personalInfo);
  console.log('Physical Measurements:', inputValues.physicalMeasurements);
  console.log('Health Metrics:', inputValues.healthMetrics);
  console.log('Lifestyle Factors:', inputValues.lifestyleFactors);
  console.log('Symptoms:', inputValues.symptoms);
  console.log('All Form Data:', formData);
  console.log('========================');
  
  return inputValues;
};

const calculateBMI = (height, weight) => {
  if (height && weight) {
    const heightInMeters = height / 100;
    return (weight / (heightInMeters * heightInMeters)).toFixed(1);
  }
  return '';
};

// Test the function
console.log('Testing form input functionality...\n');
const result = getInputValues(sampleFormData);

console.log('\n=== SUMMARY ===');
console.log(`Patient: ${result.personalInfo.age} years old, ${result.personalInfo.gender}`);
console.log(`BMI: ${result.physicalMeasurements.bmi}`);
console.log(`Key Metrics: BP ${result.healthMetrics.bloodPressure}, Glucose ${result.healthMetrics.bloodSugar}, HR ${result.healthMetrics.heartRate}`);
console.log(`Lifestyle: ${result.lifestyleFactors.exercise} exercise, ${result.lifestyleFactors.smoking} smoking`);
console.log(`Symptoms: ${result.symptoms.length} reported`);
console.log('================\n');

console.log('Form input functionality test completed successfully!');
console.log('Open browser console to see detailed input values when using the form.');

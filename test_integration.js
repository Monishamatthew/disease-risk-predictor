// Frontend-Backend Integration Test
// =================================
// Test the complete integration between React frontend and Flask backend

// Test data matching the frontend form structure
const testData = {
  age: "45",
  gender: "male",
  height: "175",
  weight: "80",
  bloodPressure: "130",
  bloodSugar: "110",
  cholesterol: "210",
  heartRate: "75",
  temperature: "98.6",
  oxygenSaturation: "97",
  smoking: "never",
  alcohol: "occasional",
  exercise: "moderate",
  familyHistory: "cardiovascular",
  symptoms: ["Fatigue"]
};

async function testIntegration() {
  console.log('🔗 TESTING FRONTEND-BACKEND INTEGRATION');
  console.log('='.repeat(50));
  
  try {
    // Step 1: Test API health
    console.log('🏥 Testing API Health...');
    const healthResponse = await fetch('http://127.0.0.1:5000/health');
    const healthData = await healthResponse.json();
    console.log('✅ Health Check:', healthData);
    
    // Step 2: Test prediction endpoint
    console.log('\n🔮 Testing Prediction Endpoint...');
    console.log('📤 Sending test data:', testData);
    
    const predictResponse = await fetch('http://127.0.0.1:5000/predict', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(testData),
    });
    
    console.log('📡 Response Status:', predictResponse.status);
    
    if (!predictResponse.ok) {
      const errorData = await predictResponse.json();
      console.error('❌ API Error:', errorData);
      return false;
    }
    
    const predictionData = await predictResponse.json();
    console.log('✅ Prediction Result:', predictionData);
    
    // Step 3: Validate response structure
    console.log('\n🔍 Validating Response Structure...');
    const requiredFields = ['prediction', 'risk_percentage', 'risk_level', 'risk_factors', 'recommendations'];
    const missingFields = requiredFields.filter(field => !(field in predictionData));
    
    if (missingFields.length > 0) {
      console.error('❌ Missing fields:', missingFields);
      return false;
    }
    
    console.log('✅ All required fields present');
    
    // Step 4: Validate data types
    console.log('\n📊 Validating Data Types...');
    const validations = [
      { field: 'prediction', type: 'number' },
      { field: 'risk_percentage', type: 'number' },
      { field: 'risk_level', type: 'string' },
      { field: 'risk_factors', type: 'object' },
      { field: 'recommendations', type: 'object' }
    ];
    
    let allValidationsPassed = true;
    
    validations.forEach(({ field, type }) => {
      const value = predictionData[field];
      let isValid = false;
      
      switch (type) {
        case 'number':
          isValid = typeof value === 'number';
          break;
        case 'string':
          isValid = typeof value === 'string';
          break;
        case 'object':
          isValid = Array.isArray(value);
          break;
      }
      
      console.log(`${isValid ? '✅' : '❌'} ${field}: ${typeof value} (expected ${type})`);
      
      if (!isValid) {
        allValidationsPassed = false;
      }
    });
    
    // Step 5: Test edge cases
    console.log('\n🧪 Testing Edge Cases...');
    
    // Test with invalid data
    const invalidData = {
      age: "invalid",
      gender: "invalid",
      height: "-100",
      weight: "1000"
    };
    
    try {
      const invalidResponse = await fetch('http://127.0.0.1:5000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(invalidData),
      });
      
      if (invalidResponse.status === 400) {
        console.log('✅ Invalid data properly rejected');
      } else {
        console.log('⚠️ Invalid data should return 400 status');
      }
    } catch (error) {
      console.log('❌ Error testing invalid data:', error.message);
    }
    
    // Final result
    console.log('\n' + '='.repeat(50));
    console.log('🎉 INTEGRATION TEST SUMMARY');
    console.log('='.repeat(50));
    
    if (allValidationsPassed) {
      console.log('✅ All validations passed!');
      console.log('✅ Frontend-Backend integration is working correctly!');
      console.log(`📊 Risk Level: ${predictionData.risk_level}`);
      console.log(`📈 Risk Percentage: ${predictionData.risk_percentage}%`);
      console.log(`⚠️ Risk Factors: ${predictionData.risk_factors.length}`);
      console.log(`💡 Recommendations: ${predictionData.recommendations.length}`);
      return true;
    } else {
      console.log('❌ Some validations failed');
      return false;
    }
    
  } catch (error) {
    console.error('❌ Integration Test Failed:', error);
    return false;
  }
}

// Test the complete flow
testIntegration().then(success => {
  if (success) {
    console.log('\n🚀 READY FOR FRONTEND INTEGRATION!');
    console.log('The React app can now connect to the real ML backend.');
  } else {
    console.log('\n⚠️ INTEGRATION ISSUES DETECTED');
    console.log('Please check the backend server and try again.');
  }
});

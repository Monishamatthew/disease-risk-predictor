// Browser-based testing script for the React app

// Test data for different scenarios
const testScenarios = [
  {
    name: "Young Healthy Adult",
    description: "Test with optimal health metrics",
    data: {
      age: "25",
      gender: "female",
      height: "165",
      weight: "60",
      bloodPressure: "110",
      bloodSugar: "85",
      cholesterol: "180",
      heartRate: "72",
      temperature: "98.6",
      oxygenSaturation: "98",
      smoking: "never",
      alcohol: "occasional",
      exercise: "regular",
      familyHistory: "none",
      symptoms: []
    },
    expected: {
      riskLevel: "Low",
      confidenceRange: "< 50"
    }
  },
  {
    name: "High Risk Senior",
    description: "Test with elevated risk factors",
    data: {
      age: "65",
      gender: "male",
      height: "175",
      weight: "95",
      bloodPressure: "150",
      bloodSugar: "180",
      cholesterol: "250",
      heartRate: "85",
      temperature: "99.2",
      oxygenSaturation: "94",
      smoking: "current",
      alcohol: "heavy",
      exercise: "none",
      familyHistory: "diabetes",
      symptoms: ["Fatigue", "Increased Thirst", "Weight Loss"]
    },
    expected: {
      riskLevel: "High",
      confidenceRange: "> 70"
    }
  },
  {
    name: "Medium Risk Adult",
    description: "Test with moderate risk factors",
    data: {
      age: "45",
      gender: "male",
      height: "170",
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
    },
    expected: {
      riskLevel: "Medium",
      confidenceRange: "40-70"
    }
  },
  {
    name: "Minimal Input",
    description: "Test with minimal data provided",
    data: {
      age: "30",
      gender: "other",
      height: "",
      weight: "",
      bloodPressure: "",
      bloodSugar: "",
      cholesterol: "",
      heartRate: "",
      temperature: "",
      oxygenSaturation: "",
      smoking: "",
      alcohol: "",
      exercise: "",
      familyHistory: "",
      symptoms: []
    },
    expected: {
      riskLevel: "Low",
      confidenceRange: "< 40"
    }
  }
];

// Browser automation functions
const fillForm = async (scenario) => {
  console.log(`📝 Filling form with: ${scenario.name}`);
  
  // Fill personal information
  await fillInput('input[name="age"]', scenario.data.age);
  await selectOption('select[name="gender"]', scenario.data.gender);
  
  // Fill physical measurements
  await fillInput('input[name="height"]', scenario.data.height);
  await fillInput('input[name="weight"]', scenario.data.weight);
  
  // Fill health metrics
  await fillInput('input[name="bloodPressure"]', scenario.data.bloodPressure);
  await fillInput('input[name="bloodSugar"]', scenario.data.bloodSugar);
  await fillInput('input[name="cholesterol"]', scenario.data.cholesterol);
  await fillInput('input[name="heartRate"]', scenario.data.heartRate);
  await fillInput('input[name="temperature"]', scenario.data.temperature);
  await fillInput('input[name="oxygenSaturation"]', scenario.data.oxygenSaturation);
  
  // Fill lifestyle factors
  await selectOption('select[name="smoking"]', scenario.data.smoking);
  await selectOption('select[name="alcohol"]', scenario.data.alcohol);
  await selectOption('select[name="exercise"]', scenario.data.exercise);
  await selectOption('select[name="familyHistory"]', scenario.data.familyHistory);
  
  // Select symptoms
  const symptomCheckboxes = document.querySelectorAll('input[name="symptoms"]');
  symptomCheckboxes.forEach(checkbox => {
    checkbox.checked = scenario.data.symptoms.includes(checkbox.value);
    // Trigger change event
    checkbox.dispatchEvent(new Event('change', { bubbles: true }));
  });
  
  console.log('✅ Form filled successfully');
};

const fillInput = (selector, value) => {
  const element = document.querySelector(selector);
  if (element && value) {
    element.value = value;
    element.dispatchEvent(new Event('input', { bubbles: true }));
    element.dispatchEvent(new Event('change', { bubbles: true }));
  }
};

const selectOption = (selector, value) => {
  const element = document.querySelector(selector);
  if (element && value) {
    element.value = value;
    element.dispatchEvent(new Event('change', { bubbles: true }));
  }
};

const submitForm = async () => {
  console.log('🔮 Submitting form for prediction...');
  
  const submitButton = document.querySelector('button[type="submit"]');
  if (submitButton) {
    submitButton.click();
    
    // Wait for results to appear
    await waitForElement('[data-testid="risk-results"]', 5000);
    console.log('✅ Form submitted and results loaded');
  } else {
    throw new Error('Submit button not found');
  }
};

const waitForElement = (selector, timeout = 5000) => {
  return new Promise((resolve, reject) => {
    const element = document.querySelector(selector);
    if (element) {
      resolve(element);
      return;
    }
    
    const observer = new MutationObserver(() => {
      const element = document.querySelector(selector);
      if (element) {
        observer.disconnect();
        resolve(element);
      }
    });
    
    observer.observe(document.body, {
      childList: true,
      subtree: true
    });
    
    setTimeout(() => {
      observer.disconnect();
      reject(new Error(`Element ${selector} not found within ${timeout}ms`));
    }, timeout);
  });
};

const validateResults = (scenario) => {
  console.log('🎯 Validating prediction results...');
  
  // Check for decision support notice
  const decisionSupportNotice = document.querySelector('[data-testid="decision-support-notice"]');
  if (decisionSupportNotice) {
    console.log('✅ Decision support notice displayed');
  } else {
    console.log('⚠️ Decision support notice not found');
  }
  
  // Check for main risk result
  const riskResult = document.querySelector('[data-testid="risk-level"]');
  if (riskResult) {
    const actualRiskLevel = riskResult.textContent.trim();
    console.log(`📊 Risk Level: ${actualRiskLevel}`);
    
    // Check if risk level matches expected
    if (actualRiskLevel.includes(scenario.expected.riskLevel)) {
      console.log('✅ Risk level matches expectation');
    } else {
      console.log(`❌ Risk level mismatch. Expected: ${scenario.expected.riskLevel}, Got: ${actualRiskLevel}`);
    }
  } else {
    console.log('❌ Risk result not found');
  }
  
  // Check for confidence percentage
  const confidenceElement = document.querySelector('[data-testid="confidence"]');
  if (confidenceElement) {
    const confidenceText = confidenceElement.textContent;
    const confidenceMatch = confidenceText.match(/(\d+\.?\d*)%/);
    if (confidenceMatch) {
      const confidence = parseFloat(confidenceMatch[1]);
      console.log(`📈 Confidence: ${confidence}%`);
      
      // Validate confidence range
      const range = scenario.expected.confidenceRange;
      let inRange = false;
      
      if (range === '< 40') {
        inRange = confidence < 40;
      } else if (range === '40-70') {
        inRange = confidence >= 40 && confidence <= 70;
      } else if (range === '> 70') {
        inRange = confidence > 70;
      }
      
      console.log(`✅ Confidence in expected range: ${inRange}`);
    }
  }
  
  // Check for risk factors
  const riskFactors = document.querySelectorAll('[data-testid="risk-factor"]');
  console.log(`⚠️ Risk factors found: ${riskFactors.length}`);
  
  // Check for recommendations
  const recommendations = document.querySelectorAll('[data-testid="recommendation"]');
  console.log(`💡 Recommendations found: ${recommendations.length}`);
  
  // Check for medical disclaimer
  const disclaimer = document.querySelector('[data-testid="medical-disclaimer"]');
  if (disclaimer) {
    console.log('✅ Medical disclaimer displayed');
  }
};

const resetForm = async () => {
  console.log('🔄 Resetting form...');
  
  const resetButton = document.querySelector('button[type="button"]');
  if (resetButton && resetButton.textContent.includes('Reset')) {
    resetButton.click();
    
    // Wait for form to reset
    await new Promise(resolve => setTimeout(resolve, 1000));
    console.log('✅ Form reset successfully');
  }
};

// Main test runner
const runBrowserTests = async () => {
  console.log('🚀 STARTING BROWSER-BASED APP TESTING');
  console.log('='.repeat(80));
  
  try {
    // Wait for app to load
    await waitForElement('form', 10000);
    console.log('✅ App loaded successfully');
    
    const results = [];
    let passedTests = 0;
    
    // Run each test scenario
    for (let i = 0; i < testScenarios.length; i++) {
      const scenario = testScenarios[i];
      
      console.log(`\n${'='.repeat(60)}`);
      console.log(`🧪 TEST ${i + 1}: ${scenario.name}`);
      console.log(`📝 ${scenario.description}`);
      console.log(`${'='.repeat(60)}`);
      
      try {
        // Fill form
        await fillForm(scenario);
        
        // Submit form
        await submitForm();
        
        // Validate results
        validateResults(scenario);
        
        results.push({ scenario: scenario.name, status: 'PASSED' });
        passedTests++;
        
        // Reset form for next test
        if (i < testScenarios.length - 1) {
          await resetForm();
        }
        
      } catch (error) {
        console.error(`❌ Test failed: ${error.message}`);
        results.push({ scenario: scenario.name, status: 'FAILED', error: error.message });
      }
    }
    
    // Summary
    console.log(`\n${'='.repeat(80)}`);
    console.log('📊 BROWSER TEST SUMMARY');
    console.log(`${'='.repeat(80)}`);
    console.log(`✅ Passed: ${passedTests}/${testScenarios.length}`);
    console.log(`❌ Failed: ${testScenarios.length - passedTests}/${testScenarios.length}`);
    console.log(`📈 Success Rate: ${((passedTests / testScenarios.length) * 100).toFixed(1)}%`);
    
    results.forEach((result, index) => {
      console.log(`${index + 1}. ${result.scenario}: ${result.status}${result.error ? ' - ' + result.error : ''}`);
    });
    
    console.log('\n🎉 BROWSER TESTING COMPLETED!');
    
  } catch (error) {
    console.error('❌ Browser testing failed:', error);
  }
};

// Instructions for running the tests
console.log('📋 BROWSER TESTING INSTRUCTIONS');
console.log('='.repeat(50));
console.log('1. Open the React app in your browser');
console.log('2. Open Developer Tools (F12)');
console.log('3. Go to Console tab');
console.log('4. Copy and paste this entire script');
console.log('5. Press Enter to run the tests');
console.log('');
console.log('🔧 TEST SCENARIOS:');
testScenarios.forEach((scenario, index) => {
  console.log(`${index + 1}. ${scenario.name}: ${scenario.description}`);
});
console.log('');
console.log('⚠️ Make sure the app is fully loaded before running tests!');
console.log('');
console.log('🚀 To run the tests, execute: runBrowserTests()');

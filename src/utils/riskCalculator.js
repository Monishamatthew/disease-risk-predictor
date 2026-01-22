// Disease Risk Calculation Algorithm
// This is a simplified model for demonstration purposes

export const calculateDiseaseRisk = (formData) => {
  // Initialize base risks
  let cardiovascularRisk = 10;
  let diabetesRisk = 10;
  let respiratoryRisk = 10;

  // Age-based risk factors
  const age = parseInt(formData.age) || 0;
  if (age >= 65) {
    cardiovascularRisk += 20;
    diabetesRisk += 15;
    respiratoryRisk += 15;
  } else if (age >= 45) {
    cardiovascularRisk += 10;
    diabetesRisk += 8;
    respiratoryRisk += 8;
  } else if (age >= 35) {
    cardiovascularRisk += 5;
    diabetesRisk += 5;
    respiratoryRisk += 3;
  }

  // Gender-based risk factors
  if (formData.gender === 'male') {
    cardiovascularRisk += 5;
  } else if (formData.gender === 'female') {
    // Women have slightly lower cardiovascular risk but higher autoimmune risk
    cardiovascularRisk += 2;
  }

  // BMI calculation and risk
  if (formData.height && formData.weight) {
    const heightInMeters = formData.height / 100;
    const bmi = formData.weight / (heightInMeters * heightInMeters);
    
    if (bmi >= 30) {
      cardiovascularRisk += 15;
      diabetesRisk += 20;
      respiratoryRisk += 10;
    } else if (bmi >= 25) {
      cardiovascularRisk += 8;
      diabetesRisk += 10;
      respiratoryRisk += 5;
    } else if (bmi < 18.5) {
      respiratoryRisk += 5;
    }
  }

  // Blood pressure risk
  if (formData.bloodPressure) {
    const bp = formData.bloodPressure.split('/').map(s => parseInt(s.trim()));
    if (bp.length === 2) {
      const [systolic, diastolic] = bp;
      if (systolic >= 140 || diastolic >= 90) {
        cardiovascularRisk += 20;
        diabetesRisk += 5;
      } else if (systolic >= 130 || diastolic >= 80) {
        cardiovascularRisk += 10;
        diabetesRisk += 3;
      }
    }
  }

  // Blood sugar risk
  const bloodSugar = parseInt(formData.bloodSugar) || 0;
  if (bloodSugar >= 126) {
    diabetesRisk += 30;
    cardiovascularRisk += 10;
  } else if (bloodSugar >= 100) {
    diabetesRisk += 15;
    cardiovascularRisk += 5;
  }

  // Cholesterol risk
  const cholesterol = parseInt(formData.cholesterol) || 0;
  if (cholesterol >= 240) {
    cardiovascularRisk += 15;
  } else if (cholesterol >= 200) {
    cardiovascularRisk += 8;
  }

  // Lifestyle factors
  if (formData.smoking === 'current') {
    cardiovascularRisk += 25;
    respiratoryRisk += 30;
  } else if (formData.smoking === 'former') {
    cardiovascularRisk += 10;
    respiratoryRisk += 15;
  }

  if (formData.alcohol === 'heavy') {
    cardiovascularRisk += 10;
    respiratoryRisk += 5;
  } else if (formData.alcohol === 'regular') {
    cardiovascularRisk += 5;
  }

  if (formData.exercise === 'none') {
    cardiovascularRisk += 10;
    diabetesRisk += 10;
    respiratoryRisk += 5;
  } else if (formData.exercise === 'rare') {
    cardiovascularRisk += 5;
    diabetesRisk += 5;
  } else if (formData.exercise === 'frequent') {
    cardiovascularRisk = Math.max(0, cardiovascularRisk - 10);
    diabetesRisk = Math.max(0, diabetesRisk - 10);
    respiratoryRisk = Math.max(0, respiratoryRisk - 5);
  }

  // Family history
  if (formData.familyHistory === 'cardiovascular') {
    cardiovascularRisk += 15;
  } else if (formData.familyHistory === 'diabetes') {
    diabetesRisk += 15;
  } else if (formData.familyHistory === 'respiratory') {
    respiratoryRisk += 15;
  } else if (formData.familyHistory === 'multiple') {
    cardiovascularRisk += 10;
    diabetesRisk += 10;
    respiratoryRisk += 10;
  }

  // Symptom-based risk adjustments
  if (formData.symptoms && formData.symptoms.length > 0) {
    formData.symptoms.forEach(symptom => {
      switch (symptom) {
        case 'Chest Pain':
          cardiovascularRisk += 15;
          break;
        case 'Shortness of Breath':
          cardiovascularRisk += 10;
          respiratoryRisk += 15;
          break;
        case 'Fatigue':
          cardiovascularRisk += 5;
          diabetesRisk += 5;
          break;
        case 'Dizziness':
          cardiovascularRisk += 8;
          break;
        case 'Headache':
          cardiovascularRisk += 3;
          break;
        case 'Nausea':
          cardiovascularRisk += 3;
          break;
        case 'Swelling':
          cardiovascularRisk += 10;
          break;
        case 'Palpitations':
          cardiovascularRisk += 12;
          break;
        case 'Cough':
          respiratoryRisk += 10;
          break;
        case 'Fever':
          respiratoryRisk += 8;
          break;
        case 'Weight Loss':
          diabetesRisk += 8;
          respiratoryRisk += 5;
          break;
        case 'Increased Thirst':
          diabetesRisk += 15;
          break;
      }
    });
  }

  // Cap risks at 95%
  cardiovascularRisk = Math.min(95, Math.max(0, cardiovascularRisk));
  diabetesRisk = Math.min(95, Math.max(0, diabetesRisk));
  respiratoryRisk = Math.min(95, Math.max(0, respiratoryRisk));

  // Calculate overall risk (weighted average)
  const overallRisk = Math.round(
    (cardiovascularRisk * 0.4 + diabetesRisk * 0.35 + respiratoryRisk * 0.25)
  );

  // Generate risk factors and recommendations
  const riskFactors = [];
  const recommendations = [];

  // Identify key risk factors
  if (age >= 65) riskFactors.push('Age over 65 increases disease risk');
  if (formData.smoking === 'current') riskFactors.push('Current smoking significantly increases risk');
  if (formData.bloodPressure && formData.bloodPressure.includes('140') || formData.bloodPressure?.includes('90')) {
    riskFactors.push('High blood pressure detected');
  }
  if (bloodSugar >= 126) riskFactors.push('High blood sugar levels detected');
  if (formData.height && formData.weight) {
    const heightInMeters = formData.height / 100;
    const bmi = formData.weight / (heightInMeters * heightInMeters);
    if (bmi >= 30) riskFactors.push('Obesity detected (BMI ≥ 30)');
  }
  if (formData.exercise === 'none') riskFactors.push('Sedentary lifestyle');
  if (formData.familyHistory !== 'none' && formData.familyHistory !== '') {
    riskFactors.push('Family history of chronic diseases');
  }

  // Generate recommendations based on highest risks
  if (cardiovascularRisk >= 50) {
    recommendations.push('Consult a cardiologist for heart health evaluation');
    recommendations.push('Monitor blood pressure regularly');
    recommendations.push('Consider heart-healthy diet modifications');
  }
  if (diabetesRisk >= 50) {
    recommendations.push('Get blood sugar levels tested by healthcare provider');
    recommendations.push('Focus on weight management if overweight');
    recommendations.push('Reduce sugar and refined carbohydrate intake');
  }
  if (respiratoryRisk >= 50) {
    recommendations.push('Consider pulmonary function testing');
    if (formData.smoking === 'current') {
      recommendations.push('Quit smoking immediately - seek smoking cessation support');
    }
    recommendations.push('Avoid environmental pollutants and irritants');
  }

  // General recommendations
  if (formData.exercise === 'none' || formData.exercise === 'rare') {
    recommendations.push('Start with moderate exercise (30 minutes, 3-5 times per week)');
  }
  if (riskFactors.length > 3) {
    recommendations.push('Schedule comprehensive health check-up with primary care physician');
  }

  // Always include general health advice
  recommendations.push('Maintain regular medical check-ups');
  recommendations.push('Follow a balanced diet rich in fruits and vegetables');
  recommendations.push('Get adequate sleep (7-9 hours per night)');

  return {
    overallRisk,
    cardiovascular: Math.round(cardiovascularRisk),
    diabetes: Math.round(diabetesRisk),
    respiratory: Math.round(respiratoryRisk),
    riskFactors: riskFactors.length > 0 ? riskFactors : ['No major risk factors identified'],
    recommendations: recommendations.slice(0, 6) // Limit to top 6 recommendations
  };
};

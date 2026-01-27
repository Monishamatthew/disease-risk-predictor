
// Frontend Integration Code for React App
// =======================================

// API Configuration
const API_BASE_URL = 'http://localhost:5000';

// Prediction Service
export const predictDiseaseRisk = async (formData) => {
  try {
    const response = await fetch(`${API_BASE_URL}/predict`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(formData),
    });

    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }

    const result = await response.json();
    return result;
  } catch (error) {
    console.error('Prediction error:', error);
    throw error;
  }
};

// Health Check
export const checkApiHealth = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/health`);
    const result = await response.json();
    return result;
  } catch (error) {
    console.error('Health check error:', error);
    throw error;
  }
};

// Usage in React Component
/*
import { predictDiseaseRisk } from './api';

const handleSubmit = async (formData) => {
  setLoading(true);
  try {
    const result = await predictDiseaseRisk(formData);
    setResults(result);
  } catch (error) {
    setError('Prediction failed. Please try again.');
  } finally {
    setLoading(false);
  }
};
*/

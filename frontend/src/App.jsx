import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [predictionResult, setPredictionResult] = useState(null);
  const [chatMessages, setChatMessages] = useState([]);
  const [chatInput, setChatInput] = useState('');
  const [formData, setFormData] = useState({
    Pregnancies: '',
    Glucose: '',
    BloodPressure: '',
    SkinThickness: '',
    Insulin: '',
    BMI: '',
    DiabetesPedigreeFunction: '',
    Age: ''
  });

  // API base URL
  const API_BASE = 'http://localhost:5000';

  // Handle form input changes
  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  // Validate form inputs
  const validateForm = () => {
    const errors = [];
    
    for (const [key, value] of Object.entries(formData)) {
      if (!value || value === '') {
        errors.push(`${key} is required`);
      } else if (isNaN(value) || parseFloat(value) < 0) {
        errors.push(`${key} must be a valid non-negative number`);
      }
    }
    
    return errors;
  };

  // Handle diabetes prediction
  const handlePrediction = async () => {
    const validationErrors = validateForm();
    if (validationErrors.length > 0) {
      setError(validationErrors.join(', '));
      return;
    }

    setLoading(true);
    setError('');
    
    try {
      const response = await axios.post(`${API_BASE}/predict/diabetes`, formData);
      
      if (response.data.error) {
        setError(response.data.error);
      } else {
        setPredictionResult(response.data);
        setChatMessages([{
          type: 'bot',
          text: `I've analyzed your health data. Your diabetes risk is ${response.data.risk_level} (${response.data.risk_percentage}%). ${response.data.risk_summary} Feel free to ask me why your risk is at this level or how you can improve it!`
        }]);
      }
    } catch (err) {
      console.error('Prediction error:', err);
      setError('Prediction service unavailable. Please try again later.');
    } finally {
      setLoading(false);
    }
  };

  // Handle chatbot interaction
  const handleChatSubmit = async (e) => {
    e.preventDefault();
    if (!chatInput.trim()) return;

    const userMessage = chatInput.trim();
    setChatMessages(prev => [...prev, { type: 'user', text: userMessage }]);
    setChatInput('');
    setLoading(true);

    try {
      const response = await axios.post(`${API_BASE}/chatbot`, {
        message: userMessage
      });
      
      if (response.data.error) {
        setChatMessages(prev => [...prev, { 
          type: 'bot', 
          text: 'Sorry, I\'m having trouble responding right now. Please try again.' 
        }]);
      } else {
        setChatMessages(prev => [...prev, { 
          type: 'bot', 
          text: response.data.reply 
        }]);
      }
    } catch (err) {
      console.error('Chatbot error:', err);
      setChatMessages(prev => [...prev, { 
        type: 'bot', 
        text: 'Chatbot service unavailable. Please try again later.' 
      }]);
    } finally {
      setLoading(false);
    }
  };

  // Quick chat suggestions
  const quickQuestions = [
    "Why is my risk high?",
    "Which value is dangerous?",
    "How can I improve my health?",
    "Is my blood pressure the main issue?",
    "What happens if I reduce sugar?"
  ];

  return (
    <div className="app">
      <header className="app-header">
        <h1>🏥 Disease Risk Predictor</h1>
        <p>AI-powered health risk assessment with intelligent analysis</p>
      </header>

      <main className="main-content">
        {/* Medical Disclaimer */}
        <div className="disclaimer">
          <strong>⚠️ Medical Disclaimer:</strong> This application is for educational purposes only and not a medical diagnosis system. 
          Always consult healthcare professionals for medical advice.
        </div>

        {/* Input Form */}
        <section className="prediction-section">
          <h2>📊 Health Assessment Form</h2>
          
          <div className="form-grid">
            {Object.entries(formData).map(([key, value]) => (
              <div key={key} className="form-group">
                <label htmlFor={key}>
                  {key.replace(/([A-Z])/g, ' $1').trim()}
                </label>
                <input
                  type="number"
                  id={key}
                  name={key}
                  value={value}
                  onChange={handleInputChange}
                  placeholder={`Enter ${key.replace(/([A-Z])/g, ' $1').trim()}`}
                  min="0"
                  step="any"
                />
              </div>
            ))}
          </div>

          {error && <div className="error-message">{error}</div>}
          
          <button 
            className="predict-btn"
            onClick={handlePrediction}
            disabled={loading}
          >
            {loading ? '🔄 Analyzing...' : '🔮 Predict Diabetes Risk'}
          </button>
        </section>

        {/* Results Section */}
        {predictionResult && (
          <section className="results-section">
            <h2>📈 Your Risk Analysis</h2>
            
            <div className={`risk-card ${predictionResult.risk_level.toLowerCase()}`}>
              <div className="risk-header">
                <h3>Risk Level: {predictionResult.risk_level}</h3>
                <div className="risk-percentage">{predictionResult.risk_percentage}%</div>
              </div>
              
              <div className="risk-summary">
                <p><strong>Summary:</strong> {predictionResult.risk_summary}</p>
              </div>
              
              {predictionResult.contributing_factors && predictionResult.contributing_factors.length > 0 && (
                <div className="contributing-factors">
                  <h4>🎯 Top Contributing Factors:</h4>
                  {predictionResult.contributing_factors.map((factor, index) => (
                    <div key={index} className={`factor ${factor.impact.toLowerCase()}`}>
                      <span className="factor-name">{factor.factor}</span>
                      <span className="factor-value">{factor.value} {factor.unit}</span>
                      <span className="factor-impact">{factor.impact} Impact</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </section>
        )}

        {/* Chatbot Section */}
        {predictionResult && (
          <section className="chatbot-section">
            <h2>💬 Health Assistant Chatbot</h2>
            <p>Ask me about your results, risk factors, or how to improve your health!</p>
            
            <div className="chat-container">
              <div className="chat-messages">
                {chatMessages.map((message, index) => (
                  <div key={index} className={`message ${message.type}`}>
                    <strong>{message.type === 'user' ? '👤 You:' : '🤖 Health Assistant:'}</strong>
                    <p>{message.text}</p>
                  </div>
                ))}
              </div>
              
              <form onSubmit={handleChatSubmit} className="chat-input-form">
                <input
                  type="text"
                  value={chatInput}
                  onChange={(e) => setChatInput(e.target.value)}
                  placeholder="Ask about your health results..."
                  disabled={loading}
                />
                <button type="submit" disabled={loading || !chatInput.trim()}>
                  {loading ? '🤔' : '💬'}
                </button>
              </form>
              
              <div className="quick-questions">
                <p>💡 Quick Questions:</p>
                <div className="question-buttons">
                  {quickQuestions.map((question, index) => (
                    <button
                      key={index}
                      className="quick-question-btn"
                      onClick={() => setChatInput(question)}
                      disabled={loading}
                    >
                      {question}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </section>
        )}
      </main>

      <footer className="app-footer">
        <p>© 2024 Disease Risk Predictor | Educational Use Only</p>
      </footer>
    </div>
  );
}

export default App;

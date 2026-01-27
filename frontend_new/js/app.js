// Configuration
const API_BASE_URL = 'https://your-backend-url.vercel.app/api'; // Replace with your actual backend URL

let lastPrediction = null;

// Form submission
document.getElementById('healthForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const predictBtn = document.getElementById('predictBtn');
    const predictText = document.getElementById('predictText');
    const predictLoading = document.getElementById('predictLoading');
    
    // Show loading
    predictBtn.disabled = true;
    predictText.style.display = 'none';
    predictLoading.style.display = 'inline-block';
    
    const formData = {
        pregnancies: document.getElementById('pregnancies').value || 0,
        glucose: document.getElementById('glucose').value || 100,
        bloodPressure: document.getElementById('bloodPressure').value || 80,
        skinThickness: document.getElementById('skinThickness').value || 20,
        insulin: document.getElementById('insulin').value || 80,
        bmi: document.getElementById('bmi').value || 25,
        diabetesPedigreeFunction: document.getElementById('diabetesPedigreeFunction').value || 0.5,
        age: document.getElementById('age').value || 30
    };
    
    try {
        const response = await fetch(`${API_BASE_URL}/predict`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        lastPrediction = {
            risk_level: result.risk_level,
            risk_percentage: result.risk_percentage,
            main_reasons: result.main_reasons,
            input_values: formData
        };
        
        // Display results
        displayResults(result);
        
        // Load health plan
        loadHealthPlan(result.risk_level, formData);
        
        // Add success message to chat
        addChatMessage('bot', `✅ Health assessment complete! According to the ML model, you have ${result.risk_level} (${result.risk_percentage}% probability). Ask me questions about your results!`);
        
        // Smooth scroll to results
        setTimeout(() => {
            document.getElementById('results').scrollIntoView({
                behavior: 'smooth',
                block: 'center'
            });
        }, 300);
        
    } catch (error) {
        console.error('Prediction error:', error);
        addChatMessage('bot', `❌ Prediction failed: ${error.message}. Please check your internet connection and try again.`);
    } finally {
        // Hide loading
        predictBtn.disabled = false;
        predictText.style.display = 'inline';
        predictLoading.style.display = 'none';
    }
});

function displayResults(result) {
    const resultsDiv = document.getElementById('results');
    const riskDisplay = document.getElementById('risk-display');
    
    // Determine CSS class based on risk level
    let riskClass = 'low';
    if (result.risk_level === 'High Risk') {
        riskClass = 'high';
    } else if (result.risk_level === 'Medium Risk') {
        riskClass = 'medium';
    }
    
    resultsDiv.className = `card results ${riskClass}`;
    resultsDiv.style.display = 'block';
    
    const riskColor = riskClass === 'high' ? '#ef4444' : 
                     riskClass === 'medium' ? '#f59e0b' : '#22c55e';
    
    riskDisplay.innerHTML = `
        <div class="risk-percentage" style="color: ${riskColor}; font-size: 2.5rem;">
            ${result.risk_percentage}%
        </div>
        <div class="risk-level" style="color: ${riskColor};">
            ${result.risk_level}
        </div>
        <div class="risk-reasons">
            <strong>Main Factors:</strong> ${result.main_reasons.length > 0 ? result.main_reasons.join(', ') : 'No significant risk factors identified'}
        </div>
    `;
}

// Chat functionality
async function askChatbot() {
    const chatInput = document.getElementById('chatInput');
    const question = chatInput.value.trim();
    if (!question) return;
    
    const chatBtn = document.getElementById('chatBtn');
    const chatText = document.getElementById('chatText');
    const chatLoading = document.getElementById('chatLoading');
    
    // Show loading
    chatBtn.disabled = true;
    chatText.style.display = 'none';
    chatLoading.style.display = 'inline-block';
    
    // Add user message
    addChatMessage('user', question);
    chatInput.value = '';
    
    try {
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                user_question: question,
                latest_prediction: lastPrediction
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        addChatMessage('bot', result.reply);
        
    } catch (error) {
        console.error('Chat error:', error);
        addChatMessage('bot', `❌ Sorry, I encountered an error: ${error.message}. Please check your connection and try again.`);
    } finally {
        // Hide loading
        chatBtn.disabled = false;
        chatText.style.display = 'inline';
        chatLoading.style.display = 'none';
    }
}

function addChatMessage(type, message) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${type}`;
    
    if (type === 'user') {
        messageDiv.innerHTML = `<strong>You:</strong><br>${message}`;
    } else {
        messageDiv.innerHTML = `<strong>Health Assistant:</strong><br>${message.replace(/\n/g, '<br>')}`;
    }
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Enter key support for chat
document.getElementById('chatInput').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        askChatbot();
    }
});

// Load 30-day health plan
async function loadHealthPlan(riskLevel, inputValues) {
    try {
        const response = await fetch(`${API_BASE_URL}/health-plan`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                risk_level: riskLevel,
                input_values: inputValues
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const planData = await response.json();
        displayHealthPlan(planData);
        
    } catch (error) {
        console.error('Failed to load health plan:', error);
    }
}

function displayHealthPlan(planData) {
    const healthPlanDisplay = document.getElementById('health-plan-display');
    
    const planHTML = `
        <div class="health-plan">
            <h4 style="color: #dc2626; margin-bottom: 15px; text-align: center;">📅 Your Personalized 30-Day Health Improvement Plan</h4>
            
            <div class="week-section">
                <h5 class="week-title">📅 Week 1: Foundation</h5>
                <div class="week-content">${planData.week1}</div>
            </div>
            
            <div class="week-section">
                <h5 class="week-title">🥗 Week 2: Nutrition Focus</h5>
                <div class="week-content">${planData.week2}</div>
            </div>
            
            <div class="week-section">
                <h5 class="week-title">💪 Week 3: Physical Activity</h5>
                <div class="week-content">${planData.week3}</div>
            </div>
            
            <div class="week-section">
                <h5 class="week-title">📊 Week 4: Monitoring & Consistency</h5>
                <div class="week-content">${planData.week4}</div>
            </div>
            
            <button class="plan-button" onclick="window.print()">
                📋 View Full Plan
            </button>
            
            <div style="margin-top: 15px; padding: 10px; background: #fff3cd; border-radius: 5px; font-size: 12px; color: #856404; text-align: center;">
                <strong>⚠️ Disclaimer:</strong> This application is for educational purposes only and not a medical diagnosis. Always consult healthcare professionals for medical advice.
            </div>
        </div>
    `;
    
    healthPlanDisplay.innerHTML = planHTML;
}
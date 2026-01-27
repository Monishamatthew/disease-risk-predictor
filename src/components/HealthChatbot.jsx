import React, { useState, useRef, useEffect } from 'react';

const HealthChatbot = ({ riskData, userInputs }) => {
  const [messages, setMessages] = useState([
    { type: 'bot', text: 'Hello! I\'m your health assistant. I can help you understand:\n\n• Health risk assessments\n• Blood pressure readings\n• Blood sugar levels\n• BMI and weight management\n• General health factors\n\nComplete the health assessment for personalized advice, or ask me general health questions now!' }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom when messages change
  const scrollToBottom = () => {
    const chatContainer = messagesEndRef.current?.parentElement;
    if (chatContainer) {
      chatContainer.scrollTop = chatContainer.scrollHeight;
    }
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    
    if (!inputMessage.trim()) return;
    
    // Add user message
    const userMessage = { type: 'user', text: inputMessage };
    setMessages(prev => [...prev, userMessage]);
    
    // Clear input and set loading
    setInputMessage('');
    setIsLoading(true);
    
    try {
      // Send message to backend
      const response = await fetch('http://127.0.0.1:5000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          message: inputMessage,
          latest_prediction: {
            risk_percentage: riskData?.risk_percentage,
            risk_level: riskData?.risk_level,
            risk_summary: riskData?.riskSummary || riskData?.risk_summary,
            contributing_factors: riskData?.contributingFactors || riskData?.contributing_factors,
            input_values: userInputs || {}
          }
        }),
      });
      
      if (!response.ok) {
        throw new Error('Failed to get response');
      }
      
      const data = await response.json();
      
      // Add bot response
      const botMessage = { type: 'bot', text: data.reply };
      setMessages(prev => [...prev, botMessage]);
      
    } catch (error) {
      console.error('Chatbot error:', error);
      // Add error message
      const errorMessage = { 
        type: 'bot', 
        text: 'Sorry, I encountered an error. Please try again or consult your healthcare provider for specific medical questions.' 
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const suggestedQuestions = [
    'What can you help me with?',
    'What is normal blood pressure?',
    'How is blood sugar measured?',
    'What is a healthy BMI?',
    'What factors affect health risk?'
  ];

  const handleSuggestedQuestion = (question) => {
    setInputMessage(question);
  };

  return (
    <div className="bg-white border border-gray-300 rounded-lg p-4 h-[650px] flex flex-col">
      <h3 className="text-lg font-semibold text-gray-800 mb-3">Professional Health Assistant</h3>
      
      {/* Chat Messages */}
      <div className="bg-gray-50 rounded-lg p-3 h-64 overflow-y-auto mb-4 flex-shrink-0">
        {messages.map((message, index) => (
          <div
            key={index}
            className={`mb-3 ${message.type === 'user' ? 'text-right' : 'text-left'}`}
          >
            <div
              className={`inline-block px-3 py-2 rounded-lg text-sm ${
                message.type === 'user'
                  ? 'bg-red-500 text-white'
                  : 'bg-gray-200 text-gray-800'
              }`}
            >
              {message.text}
            </div>
          </div>
        ))}
        
        {isLoading && (
          <div className="text-left">
            <div className="inline-block px-3 py-2 rounded-lg text-sm bg-gray-200 text-gray-800">
              Analyzing your health data...
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>
      
      {/* Suggested Questions */}
      <div className="mb-3 flex-shrink-0">
        <p className="text-sm text-gray-600 mb-2">Ask about your health:</p>
        <div className="flex flex-wrap gap-2">
          {suggestedQuestions.map((question, index) => (
            <button
              key={index}
              onClick={() => handleSuggestedQuestion(question)}
              className="px-2 py-1 bg-red-100 text-red-700 rounded-full text-xs hover:bg-red-200"
            >
              {question}
            </button>
          ))}
        </div>
      </div>
      
      {/* Input Form */}
      <form onSubmit={handleSendMessage} className="flex gap-2 flex-shrink-0">
        <input
          type="text"
          value={inputMessage}
          onChange={(e) => setInputMessage(e.target.value)}
          placeholder="Ask about your health assessment results..."
          className="flex-1 px-2 py-2 text-sm border border-red-300 rounded-md focus:outline-none focus:ring-2 focus:ring-red-500"
          disabled={isLoading}
        />
        <button
          type="submit"
          disabled={isLoading || !inputMessage.trim()}
          className="px-3 py-2 bg-red-600 text-white text-sm rounded-md hover:bg-red-700 disabled:bg-red-300 disabled:cursor-not-allowed"
        >
          Ask
        </button>
      </form>
      
      {/* Disclaimer */}
      <div className="mt-3 p-2 bg-yellow-50 border border-yellow-200 rounded-md">
        <p className="text-xs text-yellow-800 leading-tight">
          <strong>Disclaimer:</strong> This health assistant is for educational purposes only and not a medical diagnosis.
        </p>
      </div>
    </div>
  );
};

export default HealthChatbot;

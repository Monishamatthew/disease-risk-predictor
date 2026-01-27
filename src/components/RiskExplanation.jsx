import React, { useState } from 'react';

const RiskExplanation = ({ riskData }) => {
  const [explanations, setExplanations] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const getExplanation = async () => {
    setIsLoading(true);
    setError('');
    
    try {
      const response = await fetch('http://127.0.0.1:5000/risk-explanation', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      });
      
      if (!response.ok) {
        throw new Error('Failed to get risk explanation');
      }
      
      const data = await response.json();
      setExplanations(data.explanations || []);
      
    } catch (error) {
      console.error('Risk explanation error:', error);
      setError('Failed to load risk explanation. Please try running a prediction first.');
    } finally {
      setIsLoading(false);
    }
  };

  const getRiskColor = () => {
    switch (riskData?.risk_level) {
      case 'Low':
        return 'text-green-600 border-green-200 bg-green-50';
      case 'Medium':
        return 'text-yellow-600 border-yellow-200 bg-yellow-50';
      case 'High':
        return 'text-red-600 border-red-200 bg-red-50';
      default:
        return 'text-gray-600 border-gray-200 bg-gray-50';
    }
  };

  return (
    <div className="bg-white border border-gray-300 rounded-lg p-6">
      <h3 className="text-lg font-semibold text-gray-800 mb-4">Why This Risk Was Predicted</h3>
      
      {!explanations.length && (
        <div className="text-center">
          <div className={`mb-4 p-4 rounded-lg border ${getRiskColor()}`}>
            <p className="text-gray-700 mb-2">
              Your risk level: <span className="font-bold">{riskData?.risk_level || 'Unknown'}</span>
            </p>
            <p className="text-sm text-gray-600">
              Understand the factors that contributed to your risk assessment.
            </p>
          </div>
          
          <button
            onClick={getExplanation}
            disabled={isLoading}
            className="px-6 py-3 bg-gray-800 text-white rounded-md hover:bg-gray-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            {isLoading ? 'Analyzing...' : 'Explain My Risk'}
          </button>
          
          {error && (
            <div className="mt-4 p-3 bg-red-50 border border-red-200 rounded-md">
              <p className="text-red-700 text-sm">{error}</p>
            </div>
          )}
        </div>
      )}
      
      {explanations.length > 0 && (
        <div className="space-y-4">
          <div className="text-center mb-6">
            <h3 className="text-xl font-bold text-gray-800 mb-2">🔍 WHY THIS RISK WAS PREDICTED</h3>
            <p className="text-gray-600">
              Specific problems identified and their associated risks:
            </p>
          </div>
          
          <div className="space-y-3">
            {explanations.map((explanation, index) => (
              <div
                key={index}
                className="flex items-start p-4 bg-gradient-to-r from-gray-50 to-blue-50 border border-gray-200 rounded-lg hover:shadow-md transition-all duration-300"
              >
                <div className="flex-shrink-0 w-8 h-8 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-xs font-semibold text-white mr-3 mt-0.5 shadow-lg">
                  {index + 1}
                </div>
                <div className="flex-1">
                  <p className="text-sm text-gray-700 leading-relaxed">
                    {explanation.split(/(\d+\.?\d*\s*(mmHg|mg\/dL|bpm|%|°F|years?|times?))/gi).map((part, i) => {
                      if (part.match(/\d+\.?\d*\s*(mmHg|mg\/dL|bpm|%|°F|years?|times?)/i)) {
                        return <span key={i} className="font-bold text-blue-600 bg-blue-50 px-1 rounded">{part}</span>;
                      }
                      return part;
                    })}
                  </p>
                </div>
              </div>
            ))}
          </div>
          
          {/* Summary */}
          <div className="mt-6 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
            <h4 className="font-semibold text-yellow-800 mb-2">⚠️ IMPORTANT REMINDER</h4>
            <p className="text-sm text-yellow-700 leading-relaxed">
              Each identified problem directly contributes to your health risk. Address these specific issues through lifestyle changes and medical consultation to reduce your overall risk level.
            </p>
          </div>
          
          {/* Action Button */}
          <div className="text-center mt-6">
            <button
              onClick={getExplanation}
              className="px-4 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300"
            >
              Refresh Explanation
            </button>
          </div>
        </div>
      )}
      
      {/* Disclaimer */}
      <div className="mt-6 p-3 bg-yellow-50 border border-yellow-200 rounded-md">
        <p className="text-xs text-yellow-800">
          <strong>Disclaimer:</strong> This explanation is for educational purposes only and not medical advice. Consult healthcare professionals for personalized health guidance.
        </p>
      </div>
    </div>
  );
};

export default RiskExplanation;

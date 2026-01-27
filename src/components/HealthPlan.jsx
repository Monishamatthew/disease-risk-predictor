import React, { useState } from 'react';

const HealthPlan = ({ riskLevel }) => {
  const [plan, setPlan] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const generatePlan = async () => {
    setIsLoading(true);
    setError('');
    
    try {
      // Debug logging
      console.log('Generating plan for risk level:', riskLevel);
      
      if (!riskLevel) {
        throw new Error('Risk level is required. Please complete the health assessment first.');
      }
      
      const response = await fetch('http://127.0.0.1:5000/health-plan', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ risk_level: riskLevel }),
      });
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to generate health plan');
      }
      
      const data = await response.json();
      console.log('Health plan data:', data);
      setPlan(data.plan || data);
      
    } catch (error) {
      console.error('Health plan error:', error);
      setError(error.message || 'Failed to generate health plan. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  const getPlanColor = () => {
    switch (riskLevel) {
      case 'Low':
        return 'border-green-200 bg-green-50';
      case 'Medium':
        return 'border-yellow-200 bg-yellow-50';
      case 'High':
        return 'border-red-200 bg-red-50';
      default:
        return 'border-gray-200 bg-gray-50';
    }
  };

  const phaseOrder = ['day_1_10', 'day_11_20', 'day_21_30'];

  return (
    <div className="bg-white border border-gray-300 rounded-lg p-6">
      <h3 className="text-lg font-semibold text-gray-800 mb-4">30-Day Health Improvement Plan</h3>
      
      {!plan && (
        <div className="text-center">
          <div className={`mb-4 p-4 rounded-lg ${getPlanColor()}`}>
            <p className="text-gray-700 mb-2">
              Your risk level is: <span className="font-bold">{riskLevel}</span>
            </p>
            <p className="text-sm text-gray-600">
              Get a personalized 30-day health plan based on your risk assessment.
            </p>
          </div>
          
          <button
            onClick={generatePlan}
            disabled={isLoading}
            className="px-6 py-3 bg-gray-800 text-white rounded-md hover:bg-gray-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
          >
            {isLoading ? 'Generating Plan...' : 'Generate My Health Plan'}
          </button>
          
          {error && (
            <div className="mt-4 p-3 bg-red-50 border border-red-200 rounded-md">
              <p className="text-red-700 text-sm">{error}</p>
            </div>
          )}
        </div>
      )}
      
      {plan && (
        <div className="space-y-4">
          <div className="text-center mb-6">
            <p className="text-gray-600">
              Your personalized 30-day plan for <span className="font-bold">{riskLevel}</span> risk level
            </p>
          </div>

          {phaseOrder.map((key) => {
            const phase = plan[key];
            if (!phase) return null;
            return (
              <div key={key} className="border rounded-lg p-6 bg-gray-50 transform transition-all duration-300 hover:scale-105 hover:shadow-lg">
                <h4 className="font-bold text-gray-800 mb-2 text-lg">{phase.title}</h4>
                <p className="text-sm text-gray-700 mb-3">{phase.description}</p>
                <ul className="space-y-2">
                  {phase.actions.map((action, idx) => (
                    <li key={idx} className="text-sm text-gray-800 flex items-start">
                      <span className="mr-2 text-green-600">•</span>{action}
                    </li>
                  ))}
                </ul>
              </div>
            );
          })}
          
          {/* Progress Tracker */}
          <div className="mt-6 p-4 bg-gray-50 rounded-lg border">
            <h5 className="font-semibold text-gray-800 mb-3 flex items-center">
              <span className="text-xl mr-2">📈</span>
              30-Day Progress Tracker
            </h5>
            <div className="space-y-2">
              <div className="flex justify-between items-center">
                <span className="text-sm text-gray-600">Overall Progress</span>
                <span className="text-sm font-medium text-gray-800">0%</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div className="bg-gradient-to-r from-blue-500 to-green-500 h-2 rounded-full transition-all duration-300" style={{width: '0%'}}></div>
              </div>
              <div className="grid grid-cols-4 gap-2 mt-3">
                {['Week 1', 'Week 2', 'Week 3', 'Week 4'].map((week, index) => (
                  <div key={week} className="text-center">
                    <div className={`w-8 h-8 rounded-full mx-auto mb-1 flex items-center justify-center text-xs font-medium ${
                      index === 0 ? 'bg-blue-500 text-white' : 'bg-gray-200 text-gray-500'
                    }`}>
                      {index === 0 ? '1' : index + 1}
                    </div>
                    <span className="text-xs text-gray-600">{week}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
          
          {/* Action Buttons */}
          <div className="flex gap-3 mt-6">
            <button
              onClick={generatePlan}
              className="flex-1 px-4 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300 transition-colors"
            >
              🔄 Regenerate Plan
            </button>
            <button
              onClick={() => {
                const planText = `My 30-Day Health Improvement Plan (${riskLevel} Risk)\n\n` +
                  phaseOrder.map(key => {
                    const phase = plan[key];
                    if (!phase) return '';
                    return `${phase.title}\n${phase.description}\n- ${phase.actions.join('\n- ')}\n`;
                  }).join('\n') +
                  `Generated on: ${new Date().toLocaleDateString()}\n` +
                  `Disclaimer: This plan is for educational purposes only. Consult healthcare professionals before starting any new health regimen.`;
                
                const blob = new Blob([planText], { type: 'text/plain' });
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = '30-day-health-plan.txt';
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                window.URL.revokeObjectURL(url);
              }}
              className="flex-1 px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 transition-colors"
            >
              📥 Download Plan
            </button>
          </div>
        </div>
      )}
      
      {/* Disclaimer */}
      <div className="mt-6 p-3 bg-yellow-50 border border-yellow-200 rounded-md">
        <p className="text-xs text-yellow-800">
          <strong>Disclaimer:</strong> This health plan is for educational purposes only and not medical advice. Consult healthcare professionals before starting any new health regimen.
        </p>
      </div>
    </div>
  );
};

export default HealthPlan;

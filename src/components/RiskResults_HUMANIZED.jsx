import React from 'react';

const RiskResults = ({ results }) => {
  if (!results) {
    return (
      <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border border-red-100 p-6">
        <h3 className="text-lg font-semibold text-gray-800 mb-4">Risk Assessment Results</h3>
        <p className="text-gray-600">Complete the form to see your risk assessment.</p>
      </div>
    );
  }

  const getRiskLevel = () => {
    if (results.risk_level) return results.risk_level;
    if (results.riskLevel) return results.riskLevel;
    const risk = results.risk_percentage || results.riskPercentage || 40;
    if (risk <= 30) return 'Low';
    if (risk <= 60) return 'Medium';
    return 'High';
  };

  const getRiskPercentage = () => {
    return results.risk_percentage || results.riskPercentage || 40;
  };

  const getRiskFactors = () => {
    return results.contributingFactors || results.contributing_factors || results.risk_factors || results.riskFactors || [];
  };

  const getRecommendations = () => {
    return results.recommendations || [];
  };

  const getHumanizedExplanation = () => {
    const riskLevel = getRiskLevel();
    const riskPercentage = getRiskPercentage();
    
    if (riskLevel === 'Low') {
      return `Good news! Based on your health information, your risk level appears to be low at ${riskPercentage}%. This suggests your current health metrics are within healthy ranges. Keep up the good work with your healthy habits!`;
    } else if (riskLevel === 'Medium') {
      return `Your health assessment shows a medium risk level of ${riskPercentage}%. This means some of your health metrics could use some attention. Don't worry - this is manageable with some lifestyle changes. Consider discussing these results with your doctor.`;
    } else {
      return `Your assessment indicates a high risk level of ${riskPercentage}%. This suggests several health factors that need attention. It would be a good idea to schedule an appointment with your healthcare provider to discuss these results and create a health improvement plan.`;
    }
  };

  const getSimpleAdvice = () => {
    const riskLevel = getRiskLevel();
    
    if (riskLevel === 'Low') {
      return "Continue your current healthy lifestyle and regular check-ups.";
    } else if (riskLevel === 'Medium') {
      return "Focus on improving diet, exercise, and stress management.";
    } else {
      return "Consult with a healthcare provider soon for personalized guidance.";
    }
  };

  return (
    <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border border-red-100 p-6">
      <h3 className="text-lg font-semibold text-gray-800 mb-4">Your Health Risk Analysis</h3>
      
      <div className="space-y-4">
        {/* Main Result */}
        <div className="bg-gradient-to-r from-red-50 to-rose-50 rounded-lg p-4 border border-red-100">
          <div className="text-center mb-4">
            <div className="text-2xl font-bold text-red-600 mb-2">
              {getRiskLevel()} Risk
            </div>
            <div className="text-3xl font-bold text-red-700">
              {getRiskPercentage()}%
            </div>
          </div>
          
          <div className="text-sm text-gray-700 leading-relaxed">
            {getHumanizedExplanation()}
          </div>
        </div>
        
        {/* Risk Summary */}
        {results.riskSummary && (
          <div className="border-t border-red-100 pt-4">
            <h4 className="font-medium text-gray-800 mb-2">Why this risk?</h4>
            <p className="text-sm text-gray-700">{results.riskSummary}</p>
          </div>
        )}

        {/* Health Score */}
        {results.healthScore && (
          <div className="border-t border-red-100 pt-4">
            <h4 className="font-medium text-gray-800 mb-2">Health Score</h4>
            <div className="flex items-center space-x-3">
              <div className="text-2xl font-bold text-gray-800">{results.healthScore}/100</div>
              <div className="text-sm text-gray-600">{results.healthScoreInfo?.category} - {results.healthScoreInfo?.message}</div>
            </div>
          </div>
        )}

        {/* Risk Factors */}
        {getRiskFactors().length > 0 && (
          <div className="border-t border-red-100 pt-4">
            <h4 className="font-medium text-gray-800 mb-3">Top contributors</h4>
            <div className="space-y-2">
              {getRiskFactors().map((factor, index) => {
                const label = typeof factor === 'string' ? factor : `${factor.factor}: ${factor.status || factor.impact || ''}`;
                return (
                  <div key={index} className="flex items-center">
                    <span className="w-2 h-2 bg-red-400 rounded-full mr-3"></span>
                    <span className="text-sm text-gray-700">{label}</span>
                  </div>
                );
              })}
            </div>
          </div>
        )}
        
        {/* Recommendations */}
        {getRecommendations().length > 0 && (
          <div className="border-t border-red-100 pt-4">
            <h4 className="font-medium text-gray-800 mb-3">What You Can Do</h4>
            <div className="space-y-2">
              {getRecommendations().map((rec, index) => (
                <div key={index} className="flex items-start">
                  <span className="w-2 h-2 bg-green-400 rounded-full mr-3 mt-2"></span>
                  <span className="text-sm text-gray-700">{rec}</span>
                </div>
              ))}
            </div>
          </div>
        )}
        
        {/* Simple Advice */}
        <div className="border-t border-red-100 pt-4">
          <h4 className="font-medium text-gray-800 mb-3">Quick Advice</h4>
          <p className="text-sm text-gray-700 bg-gradient-to-r from-red-50 to-rose-50 rounded p-3 border border-red-100">
            {getSimpleAdvice()}
          </p>
        </div>
        
        {/* Next Steps */}
        <div className="border-t border-red-100 pt-4">
          <h4 className="font-medium text-gray-800 mb-3">Next Steps</h4>
          <div className="space-y-2 text-sm text-gray-700">
            <div className="flex items-start">
              <span className="mr-2">1.</span>
              <span>Share these results with your healthcare provider</span>
            </div>
            <div className="flex items-start">
              <span className="mr-2">2.</span>
              <span>Keep track of your health metrics regularly</span>
            </div>
            <div className="flex items-start">
              <span className="mr-2">3.</span>
              <span>Make small, sustainable lifestyle changes</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RiskResults;

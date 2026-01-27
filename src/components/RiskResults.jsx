import React from 'react';
import { Heart, Activity, CheckCircle, AlertCircle, TrendingUp, Info, Shield, AlertTriangle, Target, Clock, User, BarChart3 } from 'lucide-react';

const RiskResults = ({ results, symptoms }) => {
  // Handle new prediction service results
  const getRiskLevel = () => {
    if (results.error) return 'Error';
    if (results.riskLevel) return results.riskLevel;
    
    // Fallback to old format for compatibility
    const risk = results.overallRisk || 40;
    if (risk <= 30) return 'Low Risk';
    if (risk <= 60) return 'Medium Risk';
    return 'High Risk';
  };

  const getRiskPercentage = () => {
    if (results.confidence) return results.confidence;
    if (results.overallRisk) return results.overallRisk;
    return 40; // Default
  };

  const getRiskColor = () => {
    if (results.riskColor) return results.riskColor;
    
    // Fallback to old format
    const risk = getRiskPercentage();
    if (risk <= 30) return 'text-emerald-600';
    if (risk <= 60) return 'text-amber-600';
    return 'text-red-600';
  };

  const getRiskBgColor = () => {
    if (results.error) return 'bg-gradient-to-r from-gray-100 to-slate-100 border-gray-300';
    
    const risk = getRiskPercentage();
    if (risk <= 30) return 'bg-gradient-to-r from-emerald-100 to-teal-100 border-emerald-200';
    if (risk <= 60) return 'bg-gradient-to-r from-amber-100 to-yellow-100 border-amber-200';
    return 'bg-gradient-to-r from-red-100 to-rose-100 border-red-200';
  };

  const getRiskGradient = () => {
    if (results.error) return 'from-gray-400 to-slate-600';
    
    const risk = getRiskPercentage();
    if (risk <= 30) return 'from-emerald-400 to-teal-600';
    if (risk <= 60) return 'from-amber-400 to-yellow-600';
    return 'from-red-400 to-rose-600';
  };

  const getRiskIcon = () => {
    if (results.error) return <AlertCircle className="h-6 w-6 text-gray-600" />;
    
    const risk = getRiskPercentage();
    if (risk <= 30) return <CheckCircle className="h-6 w-6 text-emerald-600" />;
    if (risk <= 60) return <AlertCircle className="h-6 w-6 text-amber-600" />;
    return <AlertCircle className="h-6 w-6 text-red-600" />;
  };

  const getRiskMessage = () => {
    if (results.error) return 'An error occurred during prediction. Please try again.';
    
    const risk = getRiskPercentage();
    if (risk <= 30) return 'Your health indicators look good! Keep maintaining your healthy lifestyle.';
    if (risk <= 60) return 'Some areas need attention. Consider making positive lifestyle changes.';
    return 'Please consult with a healthcare professional for personalized care.';
  };

  const getRecommendations = () => {
    if (results.recommendations && results.recommendations.length > 0) {
      return results.recommendations;
    }
    
    // Fallback to old format
    const risk = getRiskPercentage();
    if (risk <= 30) {
      return [
        'Continue regular cardiovascular exercise',
        'Maintain heart-healthy diet',
        'Get regular check-ups',
        'Monitor blood pressure'
      ];
    } else if (risk <= 60) {
      return [
        'Increase physical activity',
        'Monitor blood pressure regularly',
        'Reduce stress levels',
        'Improve sleep quality'
      ];
    } else {
      return [
        'Consult healthcare provider immediately',
        'Follow medical treatment plan',
        'Monitor symptoms closely',
        'Consider immediate lifestyle changes'
      ];
    }
  };

  const getRiskFactors = () => {
    if (results.riskFactors && results.riskFactors.length > 0) {
      return results.riskFactors;
    }
    return [];
  };

  const getModelAccuracy = () => {
    if (results.modelAccuracy) {
      return (results.modelAccuracy * 100).toFixed(1);
    }
    return null;
  };

  const getPrediction = () => {
    if (results.prediction !== undefined) {
      return results.prediction === 1 ? 'Diabetes Risk Detected' : 'No Diabetes Risk';
    }
    return null;
  };

  // Update disease risks based on new prediction results
  const diseaseRisks = [
    { 
      name: 'Diabetes Risk', 
      risk: getRiskPercentage(), 
      icon: Activity, 
      color: 'teal',
      prediction: getPrediction()
    },
    { 
      name: 'Overall Health', 
      risk: getRiskPercentage(), 
      icon: TrendingUp, 
      color: 'purple'
    }
  ];

  if (results.error) {
    return (
      <div className="space-y-6">
        <div className="bg-gradient-to-r from-gray-100 to-slate-100 rounded-xl p-6 border-2 border-gray-300">
          <div className="flex items-center space-x-3 mb-4">
            <AlertCircle className="h-6 w-6 text-gray-600" />
            <div>
              <h3 className="text-lg font-bold text-gray-900">Prediction Error</h3>
              <p className="text-sm text-gray-600">Unable to complete risk assessment</p>
            </div>
          </div>
          <p className="text-sm text-gray-700">{results.error}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-4 max-w-7xl mx-auto">
      {/* Quick Notice Banner */}
      <div className="bg-gradient-to-r from-amber-100 to-yellow-100 border border-amber-300 rounded-lg p-3">
        <div className="flex items-center space-x-3">
          <AlertTriangle className="h-4 w-4 text-amber-600 flex-shrink-0" />
          <div className="flex-1">
            <p className="text-xs font-medium text-gray-900">
              <strong>Decision Support System:</strong> This tool provides health insights to support discussions with healthcare providers, not medical advice.
            </p>
          </div>
        </div>
      </div>

      {/* Main Risk Result */}
      <div className={`rounded-xl p-6 border-2 ${getRiskBgColor()} shadow-xl`}>
        <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between mb-4">
          <div className="flex items-center space-x-3 mb-3 lg:mb-0">
            <div className={`p-2 rounded-full ${getRiskPercentage() <= 30 ? 'bg-emerald-100' : getRiskPercentage() <= 70 ? 'bg-amber-100' : 'bg-red-100'}`}>
              {getRiskIcon()}
            </div>
            <div>
              <h3 className="text-lg font-bold text-gray-900 mb-1">Comprehensive Health Assessment</h3>
              <p className="text-xs text-gray-600 flex items-center">
                <Clock className="h-3 w-3 mr-1" />
                Based on advanced AI analysis of your health data
              </p>
            </div>
          </div>
          <div className="text-center lg:text-right">
            <div className={`text-3xl font-bold ${getRiskColor()} mb-1`}>
              {getRiskLevel()}
            </div>
            <div className={`text-xs font-semibold ${getRiskColor()} mb-1`}>
              Confidence Level
            </div>
            <div className={`text-2xl font-bold ${getRiskColor()}`}>
              {getRiskPercentage().toFixed(1)}%
            </div>
          </div>
        </div>
        
        {/* Progress Bar with Labels */}
        <div className="mb-4">
          <div className="flex justify-between text-xs text-gray-600 mb-1">
            <span>Low Risk</span>
            <span>Medium Risk</span>
            <span>High Risk</span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-3 relative overflow-hidden">
            <div 
              className={`bg-gradient-to-r ${getRiskGradient()} h-3 rounded-full transition-all duration-700 ease-out relative`}
              style={{ width: `${getRiskPercentage()}%` }}
            >
              <div className="absolute right-2 top-1/2 transform -translate-y-1/2">
                <div className="w-1.5 h-1.5 bg-white rounded-full animate-pulse"></div>
              </div>
            </div>
          </div>
        </div>
        
        {/* Risk Message with Icon */}
        <div className={`p-3 rounded-lg ${getRiskPercentage() <= 30 ? 'bg-emerald-50 border-emerald-200' : getRiskPercentage() <= 70 ? 'bg-amber-50 border-amber-200' : 'bg-red-50 border-red-200'} border`}>
          <div className="flex items-start space-x-2">
            <div className={`mt-0.5 ${getRiskPercentage() <= 30 ? 'text-emerald-600' : getRiskPercentage() <= 70 ? 'text-amber-600' : 'text-red-600'}`}>
              {getRiskPercentage() <= 30 ? <Shield className="h-4 w-4" /> : getRiskPercentage() <= 70 ? <AlertTriangle className="h-4 w-4" /> : <AlertTriangle className="h-4 w-4" />}
            </div>
            <div>
              <h4 className={`font-semibold text-sm ${getRiskPercentage() <= 30 ? 'text-emerald-800' : getRiskPercentage() <= 70 ? 'text-amber-800' : 'text-red-800'} mb-1`}>
                {getRiskPercentage() <= 30 ? 'Excellent Health Profile' : getRiskPercentage() <= 70 ? 'Moderate Health Concerns' : 'Significant Health Risks Detected'}
              </h4>
              <p className="text-xs text-gray-700 leading-relaxed">
                {getRiskMessage()}
              </p>
            </div>
          </div>
        </div>

        {/* Model Accuracy and Technical Info */}
        <div className="mt-4 grid grid-cols-1 md:grid-cols-2 gap-3">
          {getModelAccuracy() && (
            <div className="bg-white/60 backdrop-blur-sm rounded-lg p-3 border border-gray-200">
              <div className="flex items-center space-x-2">
                <div className="p-1.5 bg-blue-100 rounded-lg">
                  <BarChart3 className="h-4 w-4 text-blue-600" />
                </div>
                <div>
                  <div className="text-xs text-gray-600">AI Model Accuracy</div>
                  <div className="text-sm font-bold text-gray-900">{getModelAccuracy()}%</div>
                </div>
              </div>
            </div>
          )}
          
          <div className="bg-white/60 backdrop-blur-sm rounded-lg p-3 border border-gray-200">
            <div className="flex items-center space-x-2">
              <div className="p-1.5 bg-purple-100 rounded-lg">
                <Target className="h-4 w-4 text-purple-600" />
              </div>
              <div>
                <div className="text-xs text-gray-600">Prediction Type</div>
                <div className="text-sm font-bold text-gray-900">
                  {getPrediction() || 'Health Risk Analysis'}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Disease-Specific Risks */}
      <div className="space-y-3">
        <div className="flex items-center space-x-3">
          <div className="p-2 bg-red-100 rounded-lg">
            <Heart className="h-5 w-5 text-red-600" />
          </div>
          <div>
            <h4 className="text-lg font-bold text-gray-900">Detailed Health Analysis</h4>
            <p className="text-xs text-gray-600">Comprehensive breakdown of your health risk factors</p>
          </div>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {diseaseRisks.map((disease, index) => {
            const Icon = disease.icon;
            return (
              <div key={index} className="bg-white/90 backdrop-blur-sm rounded-lg p-4 border border-gray-200 shadow-lg hover:shadow-xl transition-all duration-300">
                <div className="flex items-center justify-between mb-3">
                  <div className="flex items-center space-x-2">
                    <div className="bg-gradient-to-r from-red-500 to-rose-500 p-2 rounded-lg shadow-md">
                      <Icon className="h-4 w-4 text-white" />
                    </div>
                    <div>
                      <h5 className="font-bold text-gray-900 text-sm">{disease.name}</h5>
                      {disease.prediction && (
                        <div className="text-xs text-gray-600 font-medium">{disease.prediction}</div>
                      )}
                    </div>
                  </div>
                  <div className="text-right">
                    <div className={`text-xl font-bold ${getRiskColor()}`}>
                      {disease.risk.toFixed(1)}%
                    </div>
                    <div className={`text-xs px-2 py-1 rounded-full border font-medium ${
                      disease.risk <= 30 
                        ? 'bg-gradient-to-r from-emerald-500/20 to-teal-500/20 border-emerald-500/30 text-emerald-400' 
                        : disease.risk <= 60 
                          ? 'bg-gradient-to-r from-amber-500/20 to-yellow-500/20 border-amber-500/30 text-amber-400' 
                          : 'bg-gradient-to-r from-red-500/20 to-rose-500/20 border-red-500/30 text-red-400'
                    }`}>
                      {getRiskLevel()}
                    </div>
                  </div>
                </div>
                
                <div className="space-y-2">
                  <div className="flex justify-between text-xs text-gray-600">
                    <span>Risk Assessment</span>
                    <span className="font-medium">{disease.risk <= 30 ? 'Minimal' : disease.risk <= 60 ? 'Moderate' : 'Elevated'}</span>
                  </div>
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div 
                      className={`bg-gradient-to-r ${getRiskGradient()} h-2 rounded-full transition-all duration-700 ease-out relative`}
                      style={{ width: `${disease.risk}%` }}
                    >
                      <div className="absolute right-1 top-1/2 transform -translate-y-1/2">
                        <div className="w-1 h-1 bg-white rounded-full opacity-70"></div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Risk Factors */}
      {getRiskFactors().length > 0 && (
        <div className="space-y-3">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-orange-100 rounded-lg">
              <AlertCircle className="h-5 w-5 text-orange-600" />
            </div>
            <div>
              <h4 className="text-lg font-bold text-gray-900">Identified Risk Factors</h4>
              <p className="text-xs text-gray-600">Key health indicators that may require attention</p>
            </div>
          </div>
          
          <div className="bg-gradient-to-r from-orange-50 to-amber-50 rounded-lg p-4 border border-orange-200 shadow-lg">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {getRiskFactors().map((factor, index) => (
                <div key={index} className="flex items-start space-x-2 p-2 bg-white/60 rounded-lg border border-orange-100">
                  <div className="mt-0.5">
                    <AlertCircle className="h-4 w-4 text-orange-600 flex-shrink-0" />
                  </div>
                  <div>
                    <div className="font-medium text-gray-900 text-xs">{factor}</div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Recommendations */}
      <div className="space-y-3">
        <div className="flex items-center space-x-3">
          <div className="p-2 bg-green-100 rounded-lg">
            <Info className="h-5 w-5 text-green-600" />
          </div>
          <div>
            <h4 className="text-lg font-bold text-gray-900">Personalized Health Recommendations</h4>
            <p className="text-xs text-gray-600">Actionable advice based on your health assessment</p>
          </div>
        </div>
        
        <div className="bg-gradient-to-r from-green-50 to-emerald-50 rounded-lg p-4 border border-green-200 shadow-lg">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {getRecommendations().map((rec, index) => (
              <div key={index} className="flex items-start space-x-2 p-2 bg-white/60 rounded-lg border border-green-100 hover:bg-white/80 transition-colors duration-200">
                <div className="mt-0.5">
                  <CheckCircle className="h-4 w-4 text-green-600 flex-shrink-0" />
                </div>
                <div>
                  <div className="font-medium text-gray-900 text-xs leading-relaxed">{rec}</div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Symptoms Summary */}
      {symptoms && symptoms.symptoms && symptoms.symptoms.length > 0 && (
        <div className="space-y-3">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-purple-100 rounded-lg">
              <Heart className="h-5 w-5 text-purple-600" />
            </div>
            <div>
              <h4 className="text-lg font-bold text-gray-900">Reported Symptoms</h4>
              <p className="text-xs text-gray-600">Health concerns you mentioned in your assessment</p>
            </div>
          </div>
          
          <div className="bg-white/90 backdrop-blur-sm rounded-lg p-4 border border-purple-200 shadow-lg">
            <div className="flex flex-wrap gap-2">
              {symptoms.symptoms.map((symptom, index) => (
                <span 
                  key={index}
                  className="px-3 py-1 bg-gradient-to-r from-purple-100 to-indigo-100 text-purple-700 text-xs rounded-full border border-purple-200 font-medium hover:from-purple-200 hover:to-indigo-200 transition-colors duration-200"
                >
                  {symptom}
                </span>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Decision Support System Notice */}
      <div className="bg-gradient-to-r from-amber-50 to-yellow-50 border-2 border-amber-300 rounded-lg p-4 shadow-lg">
        <div className="flex items-start space-x-3">
          <div className="p-2 bg-amber-100 rounded-lg mt-0.5">
            <AlertTriangle className="h-5 w-5 text-amber-600" />
          </div>
          <div className="flex-1">
            <h5 className="text-base font-bold text-gray-900 mb-2">Important: Decision Support System</h5>
            <div className="space-y-2">
              <p className="text-xs text-gray-700 leading-relaxed">
                <strong>This is a decision-support system, not medical advice.</strong> This tool provides health insights and risk assessments based on the information you provide, but it cannot replace professional medical evaluation.
              </p>
              <div className="bg-white/70 rounded-lg p-3 border border-amber-200">
                <h6 className="font-semibold text-gray-900 mb-1 text-xs">What This System Does:</h6>
                <ul className="space-y-1 text-xs text-gray-700">
                  <li className="flex items-start space-x-2">
                    <CheckCircle className="h-3 w-3 text-green-600 mt-0.5 flex-shrink-0" />
                    <span>Analyzes health data to identify potential risk factors</span>
                  </li>
                  <li className="flex items-start space-x-2">
                    <CheckCircle className="h-3 w-3 text-green-600 mt-0.5 flex-shrink-0" />
                    <span>Provides general health insights and recommendations</span>
                  </li>
                  <li className="flex items-start space-x-2">
                    <CheckCircle className="h-3 w-3 text-green-600 mt-0.5 flex-shrink-0" />
                    <span>Supports informed health discussions with healthcare providers</span>
                  </li>
                </ul>
              </div>
              <div className="bg-white/70 rounded-lg p-3 border border-amber-200">
                <h6 className="font-semibold text-gray-900 mb-1 text-xs">What This System Does NOT Do:</h6>
                <ul className="space-y-1 text-xs text-gray-700">
                  <li className="flex items-start space-x-2">
                    <AlertCircle className="h-3 w-3 text-red-600 mt-0.5 flex-shrink-0" />
                    <span>Provide medical diagnosis or treatment plans</span>
                  </li>
                  <li className="flex items-start space-x-2">
                    <AlertCircle className="h-3 w-3 text-red-600 mt-0.5 flex-shrink-0" />
                    <span>Replace professional medical consultation</span>
                  </li>
                  <li className="flex items-start space-x-2">
                    <AlertCircle className="h-3 w-3 text-red-600 mt-0.5 flex-shrink-0" />
                    <span>Make medical decisions for you</span>
                  </li>
                </ul>
              </div>
              <div className="mt-3 p-2 bg-amber-100 rounded-lg border border-amber-300">
                <p className="text-xs text-gray-800 font-medium">
                  <strong>Always consult with qualified healthcare professionals for medical advice, diagnosis, or treatment.</strong> Use this system as a starting point for discussions with your healthcare provider.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Medical Disclaimer */}
      <div className="bg-gradient-to-r from-blue-50 to-indigo-50 rounded-lg p-4 border border-blue-200 shadow-lg">
        <div className="flex items-start space-x-3">
          <div className="p-2 bg-blue-100 rounded-lg mt-0.5">
            <Info className="h-5 w-5 text-blue-600" />
          </div>
          <div className="flex-1">
            <h5 className="text-base font-bold text-gray-900 mb-2">Medical Disclaimer</h5>
            <div className="text-xs text-gray-700 space-y-2">
              <p className="leading-relaxed">
                This health assessment provides general insights based on the information you provided and should not replace professional medical advice, diagnosis, or treatment.
              </p>
              <p className="leading-relaxed">
                Always consult with qualified healthcare providers for any health concerns, before making medical decisions, or if you have questions about your health status.
              </p>
              <div className="mt-3 p-2 bg-white/60 rounded-lg border border-blue-100">
                <p className="text-xs text-gray-600 font-medium">
                  <strong>Important:</strong> This tool is for informational purposes only and is not a substitute for professional medical care.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RiskResults;

import React, { useState, useEffect } from 'react';
import { Heart, Activity, AlertCircle, CheckCircle, Sparkles, Shield, TrendingUp, Users } from 'lucide-react';
import SymptomForm from './components/SymptomForm';
import RiskResults from './components/RiskResults_HUMANIZED';
import HealthChatbot from './components/HealthChatbot';
import HealthPlan from './components/HealthPlan';
import RiskExplanation from './components/RiskExplanation';
import { calculateDiseaseRisk } from './utils/riskCalculator';

function App() {
  const [symptoms, setSymptoms] = useState({});
  const [riskResults, setRiskResults] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    console.log('App mounted');
  }, []);

  const handleFormSubmit = (predictionResult, formData = {}) => {
    setIsAnalyzing(true);
    setSymptoms(formData);
    setRiskResults(predictionResult);
    setIsAnalyzing(false);
  };

  const handleReset = () => {
    setSymptoms({});
    setRiskResults(null);
  };

  // Simple test render first
  if (!mounted) {
    return <div className="min-h-screen bg-gradient-to-br from-red-50 via-rose-50 to-pink-50 flex items-center justify-center">
      <div className="text-red-600 text-xl">Loading...</div>
    </div>;
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-red-50 via-rose-50 to-pink-50 text-gray-900 font-sans relative overflow-hidden">
      {/* Background glowing elements */}
      <div className="absolute top-0 left-0 w-full h-full z-0 opacity-30">
        <div className="absolute -top-40 -left-40 w-80 h-80 bg-red-300 rounded-full mix-blend-multiply filter blur-3xl opacity-40 animate-pulse"></div>
        <div className="absolute -bottom-40 -right-40 w-80 h-80 bg-rose-300 rounded-full mix-blend-multiply filter blur-3xl opacity-40 animate-pulse animation-delay-2000"></div>
        <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-96 h-96 bg-pink-300 rounded-full mix-blend-multiply filter blur-3xl opacity-40 animate-pulse animation-delay-4000"></div>
      </div>

      {/* Header */}
      <header className="relative z-10 bg-white/80 backdrop-blur-md shadow-sm border-b border-red-100">
        <div className="max-w-6xl mx-auto px-4 py-6 flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className="bg-gradient-to-r from-red-500 to-rose-500 p-3 rounded-full shadow-lg">
              <Heart className="h-8 w-8 text-white" />
            </div>
            <div>
              <h1 className="text-3xl font-bold bg-gradient-to-r from-red-600 to-rose-600 bg-clip-text text-transparent">
                Disease Risk Prediction System
              </h1>
              <p className="text-sm text-gray-600 mt-1">AI-powered health risk assessment</p>
            </div>
          </div>
          <div className="hidden md:flex space-x-3">
            <a href="#home" className="px-4 py-2 text-sm font-semibold text-red-600 hover:text-red-700">Home</a>
            <a href="#prediction" className="px-4 py-2 text-sm font-semibold text-red-600 hover:text-red-700">Prediction</a>
            <a href="#assistant" className="px-4 py-2 text-sm font-semibold text-red-600 hover:text-red-700">Assistant</a>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <div id="home" className="relative z-10 max-w-7xl mx-auto px-4 py-8">
        <div className="text-center mb-6">
          <h2 className="text-3xl font-bold text-gray-900 mb-3">
            Your Heart Health,
            <span className="bg-gradient-to-r from-red-600 to-rose-600 bg-clip-text text-transparent"> Our Priority</span>
          </h2>
          <p className="text-base text-gray-600 max-w-2xl mx-auto">
            Advanced AI analysis for personalized cardiovascular health insights.
          </p>
        </div>

        <div id="prediction" className="grid grid-cols-1 lg:grid-cols-4 gap-6">
          {/* Main Content Area */}
          <div className="lg:col-span-3">
            {/* Form Section */}
            <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border border-red-100 p-6">
              <h2 className="text-lg font-bold text-gray-900 mb-4 flex items-center space-x-2">
                <Activity className="h-4 w-4 text-red-600" />
                <span>Health Assessment</span>
              </h2>
              <SymptomForm 
                onSubmit={(result, rawForm) => handleFormSubmit(result, rawForm)}
                onReset={handleReset}
                isAnalyzing={isAnalyzing}
                hasResults={!!riskResults}
              />
            </div>

            {/* Results Section */}
            {riskResults && (
              <div className="mt-6">
                <RiskResults results={riskResults} symptoms={symptoms} />
              </div>
            )}
          </div>

          {/* Right Sidebar with Chatbot and Features */}
          <div id="assistant" className="lg:col-span-1">
            <div className="sticky top-6 space-y-6">
              {/* Chatbot */}
              <HealthChatbot riskData={riskResults} userInputs={symptoms} />
              
              {/* Health Plan and Risk Explanation - Only show after prediction */}
              {riskResults && (
                <>
                  <HealthPlan riskLevel={riskResults.risk_level} />
                  <RiskExplanation riskData={riskResults} />
                </>
              )}
            </div>
          </div>
        </div>

        {/* Data transparency */}
        <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="bg-white/80 border border-gray-200 rounded-xl p-4 shadow-sm">
            <h4 className="font-semibold text-gray-900 mb-2">How this prediction works</h4>
            <p className="text-sm text-gray-600">Dataset: Pima Indians Diabetes (UCI). Model: {riskResults?.modelInfo?.model_type || 'RandomForest'}. Accuracy: ~{riskResults?.modelInfo?.accuracy || '0.75'}.</p>
          </div>
          <div className="bg-white/80 border border-gray-200 rounded-xl p-4 shadow-sm">
            <h4 className="font-semibold text-gray-900 mb-2">Input features</h4>
            <p className="text-sm text-gray-600">Glucose, Blood Pressure, BMI, Insulin estimate, Age, Family history, Lifestyle (smoking/exercise).</p>
          </div>
          <div className="bg-white/80 border border-gray-200 rounded-xl p-4 shadow-sm">
            <h4 className="font-semibold text-gray-900 mb-2">Disclaimer</h4>
            <p className="text-sm text-gray-600">Educational decision-support only. Not a diagnosis. Consult healthcare professionals.</p>
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="relative z-10 bg-white/80 backdrop-blur-md border-t border-red-100 mt-8">
        <div className="max-w-6xl mx-auto px-4 py-4">
          <div className="text-center">
            <p className="text-xs text-gray-600">
              This application is for educational purposes only and not a medical diagnosis.
            </p>
            <p className="text-xs text-gray-500 mt-1">
              © 2024 Heart Diseases Predictor. Advanced AI for your health.
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;

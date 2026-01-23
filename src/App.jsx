import React, { useState, useEffect } from 'react';
import { Heart, Activity, AlertCircle, CheckCircle, Sparkles, Shield, TrendingUp, Users } from 'lucide-react';
import SymptomForm from './components/SymptomForm';
import RiskResults from './components/RiskResults';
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

  const handleFormSubmit = async (formData) => {
    console.log('Form submitted:', formData);
    setIsAnalyzing(true);
    setSymptoms(formData);
    
    // Simulate analysis delay
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    const results = calculateDiseaseRisk(formData);
    console.log('Risk results:', results);
    setRiskResults(results);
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
        <div className="max-w-6xl mx-auto px-4 py-6">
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
        </div>
      </header>

      {/* Main Content */}
      <div className="relative z-10 max-w-6xl mx-auto px-4 py-8">
        <div className="text-center mb-8">
          <h2 className="text-4xl font-bold text-gray-900 mb-4">
            Your Heart Health,
            <span className="bg-gradient-to-r from-red-600 to-rose-600 bg-clip-text text-transparent"> Our Priority</span>
          </h2>
          <p className="text-lg text-gray-600 max-w-2xl mx-auto">
            Advanced AI analysis for personalized cardiovascular health insights.
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Form Section */}
          <div className="lg:col-span-2">
            <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border border-red-100 p-6">
              <h2 className="text-xl font-bold text-gray-900 mb-6 flex items-center space-x-2">
                <Activity className="h-5 w-5 text-red-600" />
                <span>Health Assessment</span>
              </h2>
              <SymptomForm 
                onSubmit={handleFormSubmit}
                onReset={handleReset}
                isAnalyzing={isAnalyzing}
                hasResults={!!riskResults}
              />
            </div>
          </div>

          {/* Results Section */}
          <div className="lg:col-span-1">
            {riskResults ? (
              <RiskResults results={riskResults} symptoms={symptoms} />
            ) : (
              <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border border-red-100 p-6">
                <div className="text-center py-6">
                  <div className="bg-gradient-to-r from-red-100 to-rose-100 p-4 rounded-full w-16 h-16 mx-auto mb-4 flex items-center justify-center border border-red-200">
                    <CheckCircle className="h-8 w-8 text-red-600" />
                  </div>
                  <h3 className="text-lg font-bold text-gray-900 mb-2">Ready to Analyze</h3>
                  <p className="text-gray-600 text-sm">
                    Complete the assessment for personalized heart health insights.
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="relative z-10 bg-white/80 backdrop-blur-md border-t border-red-100 mt-12">
        <div className="max-w-6xl mx-auto px-4 py-6">
          <div className="text-center">
            <p className="text-sm text-gray-600">
              This tool provides health insights and should not replace professional medical advice.
            </p>
            <p className="text-xs text-gray-500 mt-2">
              © 2024 Heart Diseases Predictor. Advanced AI for your health.
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
}

export default App;

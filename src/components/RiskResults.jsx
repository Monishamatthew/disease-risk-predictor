import React from 'react';
import { AlertTriangle, TrendingUp, Heart, Activity, Wind, Info, CheckCircle, ArrowUp, ArrowDown, Minus } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, LineChart, Line } from 'recharts';

const RiskResults = ({ results, symptoms }) => {
  const getRiskColor = (risk) => {
    if (risk <= 30) return 'text-green-600';
    if (risk <= 60) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getRiskBgColor = (risk) => {
    if (risk <= 30) return 'bg-green-100';
    if (risk <= 60) return 'bg-yellow-100';
    return 'bg-red-100';
  };

  const getRiskGradient = (risk) => {
    if (risk <= 30) return 'from-green-400 to-green-600';
    if (risk <= 60) return 'from-yellow-400 to-yellow-600';
    return 'from-red-400 to-red-600';
  };

  const getRiskIcon = (risk) => {
    if (risk <= 30) return <CheckCircle className="h-6 w-6" />;
    if (risk <= 60) return <Minus className="h-6 w-6" />;
    return <AlertTriangle className="h-6 w-6" />;
  };

  const getRiskLabel = (risk) => {
    if (risk <= 30) return 'Low Risk';
    if (risk <= 60) return 'Medium Risk';
    return 'High Risk';
  };

  const getTrendIcon = (risk) => {
    if (risk <= 30) return <ArrowUp className="h-4 w-4 text-green-600" />;
    if (risk <= 60) return <Minus className="h-4 w-4 text-yellow-600" />;
    return <ArrowDown className="h-4 w-4 text-red-600" />;
  };

  const chartData = [
    { name: 'Cardiovascular', risk: results.cardiovascular, fill: '#3b82f6' },
    { name: 'Diabetes', risk: results.diabetes, fill: '#10b981' },
    { name: 'Respiratory', risk: results.respiratory, fill: '#8b5cf6' }
  ];

  const pieData = [
    { name: 'Low Risk', value: results.overallRisk <= 30 ? 100 - results.overallRisk : 0, fill: '#10b981' },
    { name: 'Medium Risk', value: results.overallRisk > 30 && results.overallRisk <= 60 ? results.overallRisk : 0, fill: '#f59e0b' },
    { name: 'High Risk', value: results.overallRisk > 60 ? results.overallRisk : 0, fill: '#ef4444' }
  ].filter(item => item.value > 0);

  return (
    <div className="space-y-6">
      {/* Overall Risk Score */}
      <div className={`relative overflow-hidden rounded-2xl shadow-xl border-2 ${getRiskBgColor(results.overallRisk)} bg-gradient-to-br ${getRiskGradient(results.overallRisk)} p-8`}>
        <div className="absolute top-0 right-0 w-32 h-32 bg-white/10 rounded-full -mr-16 -mt-16"></div>
        <div className="absolute bottom-0 left-0 w-24 h-24 bg-white/10 rounded-full -ml-12 -mb-12"></div>
        
        <div className="relative z-10 text-center">
          <div className="flex items-center justify-center mb-4">
            <div className="bg-white/20 p-3 rounded-full backdrop-blur-sm">
              {getRiskIcon(results.overallRisk)}
            </div>
          </div>
          <h3 className="text-2xl font-bold text-white mb-2">Overall Risk Score</h3>
          <div className="text-6xl font-black text-white mb-3">
            {results.overallRisk}%
          </div>
          <div className="flex items-center justify-center space-x-2">
            <span className="text-xl font-semibold text-white">{getRiskLabel(results.overallRisk)}</span>
            {getTrendIcon(results.overallRisk)}
          </div>
        </div>
      </div>

      {/* Risk Breakdown Chart */}
      <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-xl border border-gray-100 p-6">
        <div className="flex items-center space-x-3 mb-6">
          <div className="bg-gradient-to-r from-blue-500 to-purple-600 p-2 rounded-lg">
            <TrendingUp className="h-5 w-5 text-white" />
          </div>
          <h3 className="text-xl font-bold text-gray-900">Risk Breakdown</h3>
        </div>
        <ResponsiveContainer width="100%" height={250}>
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
            <XAxis dataKey="name" tick={{ fontSize: 12, fill: '#666' }} />
            <YAxis tick={{ fontSize: 12, fill: '#666' }} />
            <Tooltip 
              contentStyle={{ 
                backgroundColor: 'rgba(255, 255, 255, 0.95)', 
                border: '1px solid #e5e7eb',
                borderRadius: '8px',
                boxShadow: '0 4px 6px rgba(0, 0, 0, 0.1)'
              }} 
            />
            <Bar dataKey="risk" fill="#3b82f6" radius={[8, 8, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Individual Disease Risks */}
      <div className="space-y-6">
        <div className="flex items-center space-x-3 pb-2 border-b border-gray-200">
          <div className="bg-gradient-to-r from-purple-500 to-pink-600 p-2 rounded-lg">
            <Heart className="h-5 w-5 text-white" />
          </div>
          <h3 className="text-xl font-bold text-gray-900">Disease-Specific Risks</h3>
        </div>
        
        {/* Cardiovascular Risk */}
        <div className="bg-white/90 backdrop-blur-sm rounded-2xl shadow-lg border-l-4 border-blue-500 p-6 hover:shadow-xl transition-all duration-300">
          <div className="flex items-start space-x-4">
            <div className="bg-gradient-to-r from-blue-500 to-blue-600 p-3 rounded-xl shadow-lg">
              <Heart className="h-6 w-6 text-white" />
            </div>
            <div className="flex-1">
              <div className="flex justify-between items-center mb-3">
                <h4 className="font-bold text-gray-900 text-lg">Cardiovascular Disease</h4>
                <div className="flex items-center space-x-2">
                  <span className={`font-bold text-2xl ${getRiskColor(results.cardiovascular)}`}>
                    {results.cardiovascular}%
                  </span>
                  {getTrendIcon(results.cardiovascular)}
                </div>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-3 overflow-hidden">
                <div 
                  className="bg-gradient-to-r from-blue-400 to-blue-600 h-3 rounded-full transition-all duration-1000 ease-out"
                  style={{ width: `${results.cardiovascular}%` }}
                />
              </div>
            </div>
          </div>
        </div>

        {/* Diabetes Risk */}
        <div className="card border-l-4 border-green-500">
          <div className="flex items-start space-x-3">
            <Activity className="h-5 w-5 text-green-600 mt-1" />
            <div className="flex-1">
              <div className="flex justify-between items-center mb-2">
                <h4 className="font-medium text-gray-900">Type 2 Diabetes</h4>
                <span className={`font-semibold ${getRiskColor(results.diabetes)}`}>
                  {results.diabetes}%
                </span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-green-600 h-2 rounded-full transition-all duration-500"
                  style={{ width: `${results.diabetes}%` }}
                />
              </div>
            </div>
          </div>
        </div>

        {/* Respiratory Risk */}
        <div className="card border-l-4 border-purple-500">
          <div className="flex items-start space-x-3">
            <Wind className="h-5 w-5 text-purple-600 mt-1" />
            <div className="flex-1">
              <div className="flex justify-between items-center mb-2">
                <h4 className="font-medium text-gray-900">Respiratory Disease</h4>
                <span className={`font-semibold ${getRiskColor(results.respiratory)}`}>
                  {results.respiratory}%
                </span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-purple-600 h-2 rounded-full transition-all duration-500"
                  style={{ width: `${results.respiratory}%` }}
                />
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Key Risk Factors */}
      <div className="card">
        <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
          <AlertTriangle className="h-5 w-5 text-yellow-600 mr-2" />
          Key Risk Factors Identified
        </h3>
        <div className="space-y-2">
          {results.riskFactors.map((factor, index) => (
            <div key={index} className="flex items-center space-x-2">
              <div className="w-2 h-2 bg-yellow-500 rounded-full"></div>
              <span className="text-sm text-gray-700">{factor}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Recommendations */}
      <div className="card">
        <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
          <Info className="h-5 w-5 text-blue-600 mr-2" />
          Recommendations
        </h3>
        <div className="space-y-3">
          {results.recommendations.map((rec, index) => (
            <div key={index} className="flex items-start space-x-2">
              <div className="w-2 h-2 bg-blue-500 rounded-full mt-2"></div>
              <span className="text-sm text-gray-700">{rec}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Symptoms Summary */}
      {symptoms.symptoms && symptoms.symptoms.length > 0 && (
        <div className="card">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Reported Symptoms</h3>
          <div className="flex flex-wrap gap-2">
            {symptoms.symptoms.map((symptom, index) => (
              <span 
                key={index}
                className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm"
              >
                {symptom}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Disclaimer */}
      <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
        <div className="flex items-start space-x-2">
          <AlertTriangle className="h-5 w-5 text-yellow-600 mt-0.5" />
          <div className="text-sm text-yellow-800">
            <p className="font-semibold mb-1">Medical Disclaimer</p>
            <p>This assessment is for educational purposes only and should not replace professional medical advice. Please consult with a healthcare provider for proper diagnosis and treatment.</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default RiskResults;

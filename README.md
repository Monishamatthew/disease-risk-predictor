# Disease Risk Prediction Website

A modern, responsive web application that helps users assess their risk for various chronic diseases based on their health data, lifestyle factors, and symptoms.

## 🚀 Features

- **Comprehensive Health Assessment**: Collects personal information, physical measurements, health metrics, and lifestyle factors
- **Multi-Disease Risk Analysis**: Calculates risk scores for cardiovascular disease, diabetes, and respiratory conditions
- **Interactive Visualizations**: Charts and graphs to display risk breakdowns and trends
- **Personalized Recommendations**: Provides health recommendations based on identified risk factors
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Modern UI**: Built with React, TailwindCSS, and Lucide icons for a clean, professional interface

## 🛠️ Technology Stack

- **Frontend**: React 18 with Vite
- **Styling**: TailwindCSS with custom health-themed color palette
- **Icons**: Lucide React
- **Charts**: Recharts for data visualization
- **Build Tool**: Vite for fast development and optimized builds

## 📋 Prerequisites

- Node.js (version 16 or higher)
- npm or yarn package manager

## 🚀 Getting Started

1. **Clone the repository** (if using version control)
2. **Navigate to the project directory**:
   ```bash
   cd "disease predicter"
   ```

3. **Install dependencies**:
   ```bash
   npm install
   ```

4. **Start the development server**:
   ```bash
   npm run dev
   ```

5. **Open your browser** and navigate to `http://localhost:5173` (or the URL shown in your terminal)

## 📁 Project Structure

```
disease-predicter/
├── src/
│   ├── components/
│   │   ├── SymptomForm.jsx      # Main health assessment form
│   │   └── RiskResults.jsx      # Results display component
│   ├── utils/
│   │   └── riskCalculator.js    # Risk calculation algorithm
│   ├── App.jsx                  # Main application component
│   ├── main.jsx                 # React entry point
│   └── index.css                # Global styles with Tailwind
├── public/                      # Static assets
├── index.html                   # HTML template
├── package.json                 # Dependencies and scripts
├── tailwind.config.js           # TailwindCSS configuration
├── vite.config.js              # Vite configuration
└── README.md                    # This file
```

## 🎯 How It Works

1. **User Input**: Users fill out a comprehensive health form including:
   - Personal information (age, gender)
   - Physical measurements (height, weight, BMI)
   - Health metrics (blood pressure, blood sugar, cholesterol)
   - Lifestyle factors (smoking, alcohol, exercise)
   - Family history
   - Current symptoms

2. **Risk Calculation**: The application uses a sophisticated algorithm that considers:
   - Age and gender-based risk factors
   - BMI and physical measurements
   - Health metric thresholds
   - Lifestyle choices
   - Family medical history
   - Symptom patterns

3. **Results Display**: Users receive:
   - Overall risk score (0-95%)
   - Disease-specific risk breakdowns
   - Visual charts and progress bars
   - Identified risk factors
   - Personalized health recommendations

## 🧮 Risk Assessment Algorithm

The risk calculation uses evidence-based factors:

### Cardiovascular Disease Risk
- Age (especially >65 years)
- Gender (male higher risk)
- BMI (obesity increases risk)
- Blood pressure levels
- Cholesterol levels
- Smoking status
- Family history
- Exercise frequency
- Symptoms like chest pain, shortness of breath

### Type 2 Diabetes Risk
- Age (especially >45 years)
- BMI (obesity major factor)
- Blood sugar levels
- Family history
- Physical activity level
- Age-related factors

### Respiratory Disease Risk
- Smoking status (major factor)
- Age
- Environmental factors
- Exercise capacity
- Respiratory symptoms

## 🎨 UI Components

### SymptomForm Component
- Multi-section form with validation
- Real-time BMI calculation
- Checkbox symptom selection
- Responsive grid layout
- Loading states during analysis

### RiskResults Component
- Risk score visualization
- Interactive charts (Bar and Pie charts)
- Progress bars for each disease category
- Color-coded risk levels (green/yellow/red)
- Detailed recommendations section

## 🔧 Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint for code quality

## 📱 Responsive Design

The application is fully responsive with:
- Mobile-first approach
- Adaptive layouts for tablets and desktops
- Touch-friendly interface elements
- Optimized charts for all screen sizes

## ⚠️ Medical Disclaimer

**IMPORTANT**: This application is for educational and informational purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns and before making any health-related decisions.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- React team for the excellent framework
- TailwindCSS for the utility-first CSS framework
- Lucide for beautiful icons
- Recharts for data visualization
- Vite for the fast build tool

## 📞 Support

For questions, suggestions, or issues, please open an issue in the repository or contact the development team.

---

**Remember**: Your health is important. This tool is designed to raise awareness and encourage proactive health management, but it's not a replacement for professional medical care.

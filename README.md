# 🌾 AgriAdvisor: Smart Crop Management and Advisory System

AgriAdvisor is an intelligent agricultural advisory system powered by CrewAI that provides comprehensive crop management recommendations. The system uses multiple specialized AI agents to analyze various aspects of agriculture including weather, soil conditions, pest management, and resource optimization.

## ✨ Features

- **Multi-Agent Analysis**: 8 specialized AI agents working together
- **Comprehensive Reports**: Detailed markdown reports for each analysis aspect
- **Real-time Data**: Weather data integration and web-based research
- **User-Friendly**: Simple terminal interface with guided inputs
- **Actionable Insights**: Practical recommendations in simple language
- **Export Ready**: All reports saved as markdown files

## 🏗️ Architecture

### AI Agents

1. **Agronomic Researcher**: General crop information and regional practices
2. **Weather Analyst**: Current conditions and forecasts
3. **Soil Scientist**: Soil analysis and requirements
4. **Pest & Disease Diagnostician**: Issue identification and diagnosis
5. **Remediation Strategist**: Treatment and prevention strategies
6. **Nutrient Management Planner**: Fertilization schedules
7. **Resource Optimizer**: Water and resource management
8. **Final Report Generator**: Comprehensive farmer-friendly report

### Tools Used

- **Serper API**: Web search for agricultural research
- **OpenWeatherMap API**: Real-time weather data
- **Google Gemini AI**: Language model for agent intelligence

## 📋 Prerequisites

Before setting up AgriAdvisor, you'll need:

1. **Python 3.8 or higher**
2. **API Keys** (see API Keys section below)
3. **Internet connection** for real-time data

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd agri-advisor
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv agri_env

# Activate virtual environment
# On Windows:
agri_env\Scripts\activate
# On macOS/Linux:
source agri_env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file with your API keys (see API Keys section)
```

## 🔐 API Keys Setup

You need three API keys to run AgriAdvisor. All have generous free tiers:

### 1. Google AI API Key (Required)
- **Purpose**: Powers the AI agents
- **Get it from**: https://aistudio.google.com/app/apikey
- **Free tier**: Generous free usage limits
- **Cost**: Free for most users

**Steps to get Google AI API Key:**
1. Go to https://aistudio.google.com/app/apikey
2. Sign up/Sign in with your Google account
3. Create a new API key
4. Copy the key and add to your `.env` file

### 2. Serper API Key (Required)
- **Purpose**: Web search for agricultural research
- **Get it from**: https://serper.dev/
- **Free tier**: 2,500 searches per month
- **Cost**: Free for most users

**Steps to get Serper API Key:**
1. Go to https://serper.dev/
2. Sign up with your email
3. Verify your email
4. Copy your API key from the dashboard
5. Add to your `.env` file

### 3. OpenWeatherMap API Key (Required)
- **Purpose**: Weather data and forecasts
- **Get it from**: https://openweathermap.org/api
- **Free tier**: 1,000 calls per day
- **Cost**: Free for most users

**Steps to get OpenWeatherMap API Key:**
1. Go to https://openweathermap.org/api
2. Sign up for a free account
3. Go to "My API Keys" in your account
4. Copy the default API key (or create new one)
5. Add to your `.env` file

### 4. Edit Your .env File

Open the `.env` file and replace the placeholder values:

```bash
# Your actual API keys
GOOGLE_API_KEY=your-actual-google-api-key-here
SERPER_API_KEY=your-actual-serper-key-here
OPENWEATHER_API_KEY=your-actual-openweather-key-here
```

## 🎯 Usage

### Running AgriAdvisor

```bash
# Make sure you're in the project directory and virtual environment is activated
python src/main.py
```

### Input Process

The system will guide you through providing:

1. **Crop Name**: What you're growing (e.g., "wheat", "corn", "rice")
2. **Location**: Your farming location (e.g., "Punjab, India", "Iowa, USA")
3. **Growth Stage**: Select from 7 options:
   - Planning to grow
   - Planting
   - Early growth
   - Mid growth
   - Flowering
   - Maturity
   - Harvesting
4. **Observed Issues**: Any problems you've noticed (optional)

### Example Session

```
🌾 Welcome to AgriAdvisor - Smart Crop Management System 🌾
================================================================

🌱 What crop are you growing or planning to grow? wheat
📍 What's your location? Punjab, India

🌿 Growth Stage Options:
   1. Planning to grow
   2. Planting
   3. Early growth
   4. Mid growth
   5. Flowering
   6. Maturity
   7. Harvesting

Select growth stage (1-7): 4

🔍 Do you have any observed issues with your crop?
Describe any issues (or press Enter if none): yellowing leaves

📋 INPUT SUMMARY
================================================================
🌱 Crop: wheat
📍 Location: Punjab, India
🌿 Growth Stage: mid growth
🔍 Observed Issues: yellowing leaves
================================================================

✅ Proceed with analysis? (y/n): y

🚀 Starting AgriAdvisor Analysis...
This may take a few minutes. Please wait...
```

## 📁 Output Files

All reports are saved to the `outputs/` directory:

- **step1_agronomic_research.md**: Crop cultivation research
- **step2_weather_analysis.md**: Weather conditions and forecast
- **step3_soil_analysis.md**: Soil requirements and analysis
- **step4_diagnosis.md**: Problem identification and diagnosis
- **step5_remediation_plan.md**: Treatment recommendations
- **step6_nutrient_plan.md**: Fertilization schedule
- **step7_resource_optimization.md**: Resource management strategies
- **final_agri_report.md**: 📌 **Main comprehensive report**

## 🛠️ Project Structure

```
agri-advisor/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .env.example             # Environment template
├── .env                     # Your API keys (create this)
├── .gitignore              # Git ignore rules
├── config/                 # Configuration files
│   ├── agents.yaml         # Agent definitions
│   └── tasks.yaml          # Task definitions
├── src/                    # Source code
│   ├── main.py            # Main application entry point
│   ├── tools/             # Custom tools
│   │   ├── serper_tool.py # Web search tool
│   │   └── weather_tool.py # Weather data tool
│   ├── utils/             # Utilities
│   │   └── file_manager.py # File management
│   └── crew/              # CrewAI implementation
│       └── agri_crew.py   # Main crew logic
├── outputs/               # Generated reports (created on first run)
└── tests/                 # Unit tests
    └── test_tools.py      # Tool testing
```

## 🧪 Testing

Run the included tests:

```bash
# Run unit tests
python -m pytest tests/ -v

# Or run directly
python tests/test_tools.py
```

## 🔧 Troubleshooting

### Common Issues

1. **"API Key not found" Error**
   - Check your `.env` file exists and has correct API keys
   - Ensure no spaces around the `=` sign
   - Restart the application after editing `.env`

2. **"Import Error" or "Module not found"**
   - Ensure virtual environment is activated
   - Run `pip install -r requirements.txt` again

3. **Weather data not working**
   - Verify OpenWeatherMap API key is correct
   - Try a more specific location (e.g., "New Delhi, India" instead of just "Delhi")

4. **Slow performance**
   - This is normal - the system makes multiple API calls
   - Each agent analysis takes 1-3 minutes
   - Total runtime: 10-20 minutes for complete analysis

5. **"Rate limit exceeded"**
   - You've hit API limits for the day
   - Wait 24 hours or upgrade API plan
   - Free tiers are generous but have daily limits

### Debug Mode

Enable verbose logging by editing `src/crew/agri_crew.py`:

```python
crew = Crew(
    agents=list(agents.values()),
    tasks=tasks,
    process=Process.sequential,
    verbose=2,  # Set to 2 for maximum verbosity
    memory=True
)
```

## 📊 Cost Estimation

Typical costs per analysis (using Google Gemini 1.5 Flash):

- **Google AI**: **FREE** (within generous daily limits)
- **Serper**: Free (within 2,500 monthly searches)
- **OpenWeatherMap**: Free (within 1,000 daily calls)

**Monthly cost for 50 analyses**: **$0** (completely free for most users!)

**Note**: Google Gemini 1.5 Flash has very generous free limits:
- 15 requests per minute
- 1,500 requests per day
- 1 million tokens per minute

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is open-source. Please check the license file for details.

## 🆘 Support

If you encounter issues:

1. Check this README thoroughly
2. Verify all API keys are correctly set
3. Check the troubleshooting section
4. Look at the test files for usage examples
5. Create an issue on the repository

## 🔮 Future Enhancements

- [ ] Image-based disease identification
- [ ] Market price integration
- [ ] Mobile app interface
- [ ] Multi-language support
- [ ] Historical data tracking
- [ ] Integration with farm management systems

---

**Happy Farming! 🌾🚜**

For questions or support, please refer to the troubleshooting section or create an issue in the repository.
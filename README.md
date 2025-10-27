# Smart Weather Now

A smart weather application designed for outdoor enthusiasts, providing fast, accurate, and actionable weather information.

## 🎯 Project Overview

Smart Weather Now is a complete weather application featuring:
- **Fast API Backend**: RESTful API built with FastAPI
- **Modern React Frontend**: Beautiful UI built with React and Vite
- **Personalized Insights**: Activity-specific weather recommendations
- **Zero Configuration**: Uses free Open-Meteo API (no API keys required)

## 🌟 Features

### Core Features
- ✅ Real-time current weather data
- ✅ Geocoding (city name to coordinates)
- ✅ Wind speed and direction
- ✅ UV Index with risk assessment
- ✅ Precipitation forecasts
- ✅ Weather condition emojis
- ✅ Personalized outdoor activity recommendations

### Smart Features
- 🎯 Activity-aware insights (hiking, cycling, camping, etc.)
- 💡 Pro tips for outdoor safety
- 🌡️ Fahrenheit temperature units (configurable)
- 🔄 Automatic wind direction conversion (degrees to cardinal)
- 🎨 Beautiful gradient UI design

## 📁 Project Structure

```
wheater_now/
├── smart-weather-now/              # Backend (FastAPI)
│   ├── app.py                      # Main API application
│   ├── services/
│   │   ├── geocode_service.py     # Geocoding service
│   │   ├── weather_service.py      # Weather service
│   │   └── insights.py             # Insights engine
│   ├── utils/
│   │   └── formatter.py            # Formatter utilities
│   ├── requirements.txt            # Python dependencies
│   └── README.md                   # Backend documentation
│
└── smart-weather-now-frontend/     # Frontend (React + Vite)
    ├── src/
    │   ├── components/             # React components
    │   ├── services/               # API services
    │   └── styles/                 # CSS styles
    ├── public/
    ├── package.json                # Node dependencies
    ├── vite.config.js              # Vite configuration
    └── README.md                   # Frontend documentation
```

## 🚀 Quick Start

### Backend Setup

```bash
cd smart-weather-now
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Backend runs at: `http://localhost:8000`
API Docs: `http://localhost:8000/docs`

### Frontend Setup

```bash
cd smart-weather-now-frontend
npm install
npm run dev
```

Frontend runs at: `http://localhost:3000`

## 💻 Usage Examples

### Backend API

```bash
# Get weather for Denver
curl -X POST "http://localhost:8000/weather" \
  -H "Content-Type: application/json" \
  -d '{"city": "Denver, CO", "activity_context": "hiking"}'
```

### Frontend

1. Open `http://localhost:3000`
2. Enter a city (e.g., "Denver, CO")
3. Optionally enter an activity (e.g., "hiking")
4. Click "Get Weather"
5. View formatted weather with personalized insights

## 📊 API Endpoints

### POST `/weather`
Get current weather for a location.

**Request:**
```json
{
  "city": "Denver, CO",
  "activity_context": "hiking"
}
```

**Response:**
```json
{
  "emoji": "☀️",
  "location": "Denver, Colorado",
  "time": "03:00 PM Dec 15",
  "current_temp": 68.5,
  "temp_unit": "°F",
  "weather_condition": "Clear sky",
  "wind_speed": 12.3,
  "wind_direction": "NW",
  "wind_unit": "mph",
  "uv_index": 4.2,
  "uv_risk": "Moderate",
  "precipitation": 0.0,
  "pro_tip": "Great weather for outdoor activities!"
}
```

## 🛠️ Technologies

### Backend
- **FastAPI**: Modern Python web framework
- **httpx**: Async HTTP client
- **Pydantic**: Data validation
- **Python 3.9+**

### Frontend
- **React 18**: UI library
- **Vite**: Build tool and dev server
- **CSS3**: Modern styling with animations

## 📝 Key Design Principles

1. **Clean Code**: Well-organized, readable, maintainable
2. **Separation of Concerns**: Services, components, utilities clearly separated
3. **Error Handling**: Comprehensive error handling with user-friendly messages
4. **Type Safety**: Pydantic models for API request/response validation
5. **Responsive Design**: Mobile-first approach with beautiful UI
6. **Performance**: Minimal API calls, efficient data processing

## 🔧 Configuration

No API keys required! The application uses Open-Meteo's free API:
- Geocoding API: `https://geocoding-api.open-meteo.com`
- Weather API: `https://api.open-meteo.com`

Default units (configurable):
- Temperature: Fahrenheit
- Wind Speed: mph

## 📖 Documentation

- [Backend README](smart-weather-now/README.md) - Detailed backend documentation
- [Frontend README](smart-weather-now-frontend/README.md) - Detailed frontend documentation

## 🤝 Contributing

Feel free to fork, modify, and use this project for learning and development.

## 📄 License

MIT License - Open source and free to use.

## 🙏 Acknowledgments

- Built with [Open-Meteo API](https://open-meteo.com) - Free weather API
- Styled with modern CSS gradients and animations
- Clean architecture principles for maintainability


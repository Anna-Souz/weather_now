# Smart Weather Now - Backend

Fast API backend for providing current weather information to outdoor enthusiasts.

## Features

- 🌍 **Geocoding Service**: Converts city names to coordinates using Open-Meteo Geocoding API
- 🌤️ **Weather Service**: Fetches current weather data with essential outdoor metrics
- 💡 **Insights Engine**: Generates personalized recommendations based on weather and activity
- 🎨 **Smart Formatting**: Beautiful emoji-based output with weather conditions
- 🚀 **Fast & Efficient**: Minimal API calls with comprehensive error handling

## Installation

### Prerequisites

- Python 3.9 or higher
- pip

### Setup

1. Navigate to the backend directory:
```bash
cd smart-weather-now
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

### Development Mode

```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`

### API Documentation

Once running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### GET `/`
Root endpoint with API information.

### GET `/health`
Health check endpoint.

### POST `/weather`
Get current weather for a location.

**Request Body:**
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
  "location": "Denver, CO",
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

## Project Structure

```
smart-weather-now/
├── app.py                      # Main FastAPI application
├── services/
│   ├── geocode_service.py     # Geocoding API integration
│   ├── weather_service.py      # Weather API integration
│   └── insights.py             # Personalized recommendations
├── utils/
│   └── formatter.py            # Emoji mapping and formatting
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Configuration

The application uses Open-Meteo API which is free and doesn't require an API key. All configurations are in the service files.

### Units
- Temperature: Fahrenheit (°F)
- Wind Speed: mph
- Adjustable in `weather_service.py`

## Key Components

### GeocodeService
Converts human-readable city names to coordinates.

### WeatherService
Fetches current weather data including:
- Temperature
- Weather condition
- Wind speed and direction
- UV Index
- Precipitation

### InsightsEngine
Generates context-aware recommendations based on:
- Weather conditions
- Activity type (hiking, cycling, camping, etc.)
- Safety considerations (UV, wind, precipitation)

### WeatherFormatter
Formats weather data with:
- Emoji representations
- Cardinal wind directions
- UV risk levels
- Readable time formats

## Testing

Test the API using curl or Postman:

```bash
curl -X POST "http://localhost:8000/weather" \
  -H "Content-Type: application/json" \
  -d '{"city": "Denver, CO", "activity_context": "hiking"}'
```

## License

MIT License - Feel free to use this project for learning and development.


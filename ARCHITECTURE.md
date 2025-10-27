# Architecture Overview

Smart Weather Now is built with clean architecture principles, separating concerns across services, components, and utilities.

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Frontend (React)                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ InputForm    │→ │ WeatherCard  │  │  Loader     │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│           │                │                │          │
│           └────────────────┴────────────────┘          │
│                         │                              │
│                  ┌──────▼──────┐                       │
│                  │  Services   │                       │
│  ┌───────────────┼─────────────┼───────────────┐       │
│  │ geocodeService│ weatherService│ insights  │       │
│  └───────────────┴─────────────┴───────────────┘       │
└────────────────────────┬────────────────────────────────┘
                         │
                         ↓
         ┌─────────────────────────────────┐
         │    Open-Meteo API (External)    │
         │  ┌───────────┐ ┌──────────────┐ │
         │  │ Geocoding │ │   Weather    │ │
         │  └───────────┘ └──────────────┘ │
         └─────────────────────────────────┘
```

## Component Flow

### Request Flow

```
User Input (City + Activity)
    ↓
Geocoding Service → Get Lat/Lon
    ↓
Weather Service → Get Weather Data
    ↓
Insights Engine → Generate Pro Tip
    ↓
Formatter → Format Response
    ↓
Display WeatherCard with Data
```

## Backend Structure (FastAPI)

```
smart-weather-now/
├── app.py                      # Main FastAPI application
│   ├── POST /weather           # Main weather endpoint
│   ├── GET /health             # Health check
│   └── GET /docs               # API documentation
│
├── services/
│   ├── geocode_service.py      # Geocoding logic
│   │   └── get_coordinates()   # City → lat/lon
│   │
│   ├── weather_service.py       # Weather data fetching
│   │   └── get_current_weather() # Fetch from API
│   │
│   └── insights.py             # Recommendation engine
│       └── generate_insight()  # Activity-based tips
│
└── utils/
    └── formatter.py            # Data formatting
        ├── get_weather_emoji() # Emoji mapping
        ├── get_wind_direction() # Degree → Cardinal
        ├── get_uv_risk()       # UV risk level
        └── format_weather_response() # Final formatting
```

## Frontend Structure (React)

```
smart-weather-now-frontend/
└── src/
    ├── App.jsx                  # Main app component
    │   ├── State management
    │   ├── API calls
    │   └── Error handling
    │
    ├── components/
    │   ├── InputForm.jsx        # User input form
    │   ├── WeatherCard.jsx      # Weather display
    │   └── Loader.jsx           # Loading indicator
    │
    └── services/
        ├── geocodeService.js    # Geocoding API
        ├── weatherService.js    # Weather API
        └── insights.js          # Pro tip generator
```

## Data Flow

### 1. User Submits Form
```javascript
InputForm → App.handleSearch(city, activity)
```

### 2. Geocoding
```javascript
geocodeService.getCoordinates(city)
  → Returns {name, latitude, longitude, country, admin1}
```

### 3. Weather Fetch
```javascript
weatherService.getCurrentWeather(lat, lon)
  → Returns {temperature, windSpeed, windDirection, 
             uvIndex, precipitation, weatherCode, ...}
```

### 4. Generate Insights
```javascript
insightsEngine.generateInsight(weatherData, activity)
  → Returns personalized tip string
```

### 5. Format Response
```javascript
formatWeatherResponse(location, weather, tip)
  → Returns formatted object with emoji, directions, etc.
```

### 6. Display
```javascript
WeatherCard renders formatted data
```

## Key Design Patterns

### Service Pattern
Each service handles a specific domain:
- **GeocodeService**: Location resolution
- **WeatherService**: Weather data fetching
- **InsightsEngine**: Recommendation generation

### Single Responsibility Principle
Each function/component has one clear purpose:
- `get_coordinates()` - Only geocoding
- `get_current_weather()` - Only weather data
- `generate_insight()` - Only recommendations
- `format_weather_response()` - Only formatting

### Error Handling
- Try-catch blocks at service level
- HTTP status codes for API errors
- User-friendly error messages
- Graceful degradation

### Separation of Concerns
- **Services**: Business logic
- **Utils**: Pure utility functions
- **Components**: Presentation logic
- **Styles**: Visual presentation

## Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **httpx**: Async HTTP client
- **Pydantic**: Data validation
- **Uvicorn**: ASGI server

### Frontend
- **React 18**: UI library
- **Vite**: Build tool & dev server
- **CSS3**: Styling with animations

### External APIs
- **Open-Meteo Geocoding**: Free geocoding
- **Open-Meteo Weather**: Free weather data

## Benefits of This Architecture

✅ **Maintainable**: Clear separation of concerns
✅ **Testable**: Isolated services and components
✅ **Scalable**: Easy to add new features
✅ **Readable**: Self-documenting code
✅ **Type-Safe**: Pydantic models for validation
✅ **Performance**: Async operations throughout
✅ **Flexible**: Easy to swap implementations

## Future Enhancements

- Add caching layer (Redis)
- Add database for favorite locations
- Add user authentication
- Add forecast data (hourly/daily)
- Add weather alerts
- Add interactive maps
- Add share functionality


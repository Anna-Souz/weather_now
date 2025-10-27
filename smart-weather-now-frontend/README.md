# Smart Weather Now - Frontend

Modern React frontend for Smart Weather Now, providing beautiful UI for outdoor enthusiasts.

## Features

- ⚛️ **React with Vite**: Lightning-fast development and build
- 🎨 **Beautiful UI**: Gradient design with smooth animations
- 📱 **Responsive**: Works perfectly on desktop and mobile
- 🎯 **Simple Interface**: Clean, user-friendly input forms
- 🌈 **Smart Display**: Weather card with emoji indicators
- 💡 **Pro Tips**: Personalized recommendations based on activity

## Installation

### Prerequisites

- Node.js 16 or higher
- npm or yarn

### Setup

1. Navigate to the frontend directory:
```bash
cd smart-weather-now-frontend
```

2. Install dependencies:
```bash
npm install
# or
yarn install
```

## Running the Application

### Development Mode

```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

### Build for Production

```bash
npm run build
# or
yarn build
```

The built files will be in the `dist/` directory.

### Preview Production Build

```bash
npm run preview
# or
yarn preview
```

## Project Structure

```
smart-weather-now-frontend/
├── public/
│   └── index.html              # HTML template
├── src/
│   ├── components/
│   │   ├── InputForm.jsx      # User input component
│   │   ├── WeatherCard.jsx    # Weather display component
│   │   ├── Loader.jsx         # Loading indicator
│   │   └── *.css              # Component styles
│   ├── services/
│   │   ├── geocodeService.js  # Geocoding service
│   │   ├── weatherService.js  # Weather API service
│   │   └── insights.js        # Insights generator
│   ├── styles/
│   │   └── weather.css         # Global styles
│   ├── App.jsx                 # Main app component
│   └── index.js                # React entry point
├── package.json                # Dependencies and scripts
├── vite.config.js              # Vite configuration
└── README.md                   # This file
```

## Key Components

### InputForm
- City/location input (required)
- Activity context input (optional)
- Submit button with loading state

### WeatherCard
Displays comprehensive weather information:
- Emoji weather indicator
- Location and time
- Temperature and condition
- Wind speed and direction
- UV Index with color-coded risk levels
- Personalized pro tips

### Loader
Animated loading spinner for better UX during API calls.

## Services

### geocodeService
Converts city names to coordinates using Open-Meteo Geocoding API.

### weatherService
Fetches current weather data including temperature, wind, UV, precipitation.

### insights
Generates personalized recommendations based on weather and activity context.

## Usage

1. Enter a city name (e.g., "Denver, CO" or "Mount Rainier")
2. Optionally specify an activity (e.g., "hiking", "cycling", "camping")
3. Click "Get Weather"
4. View the formatted weather data with personalized recommendations

## Styling

The application uses:
- Modern CSS with flexbox and grid
- Beautiful gradient backgrounds
- Smooth animations and transitions
- Responsive design with mobile-first approach
- Color-coded UV risk indicators

## Configuration

### Change API Endpoint
The services currently use Open-Meteo API directly. To use a backend API instead:

Edit `src/services/geocodeService.js` and `src/services/weatherService.js` to point to your backend URL.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

MIT License - Feel free to use this project for learning and development.


/**
 * Main App Component - Smart Weather Now
 */

import React, { useState } from 'react';
import InputForm from './components/InputForm';
import WeatherCard from './components/WeatherCard';
import Loader from './components/Loader';
import { geocodeService } from './services/geocodeService';
import { weatherService } from './services/weatherService';
import { insightsEngine } from './services/insights';
import './styles/weather.css';

const App = () => {
    const [weatherData, setWeatherData] = useState(null);
    const [isLoading, setIsLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleSearch = async (city, activityContext) => {
        setIsLoading(true);
        setError(null);
        setWeatherData(null);

        try {
            // Step 1: Geocode
            const locationData = await geocodeService.getCoordinates(city);

            if (!locationData) {
                throw new Error(`Could not find coordinates for: ${city}`);
            }

            // Step 2: Get weather
            const rawWeatherData = await weatherService.getCurrentWeather(
                locationData.latitude,
                locationData.longitude
            );

            if (!rawWeatherData) {
                throw new Error('Could not fetch weather data');
            }

            // Step 3: Generate insights
            const proTip = insightsEngine.generateInsight(rawWeatherData, activityContext);

            // Step 4: Format response
            const formattedData = formatWeatherResponse(
                locationData,
                rawWeatherData,
                proTip
            );

            setWeatherData(formattedData);
        } catch (err) {
            setError(err.message || 'An unexpected error occurred');
            console.error('Weather fetch error:', err);
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="app">
            <header className="app-header">
                <h1>☀️ Smart Weather Now</h1>
                <p className="subtitle">Fast & accurate weather for outdoor enthusiasts</p>
            </header>

            <main className="app-main">
                <InputForm onSearch={handleSearch} isLoading={isLoading} />

                {isLoading && <Loader />}

                {error && (
                    <div className="error-message">
                        <p>❌ {error}</p>
                    </div>
                )}

                {weatherData && <WeatherCard weatherData={weatherData} />}
            </main>
        </div>
    );
};

// Helper function to format weather response
function formatWeatherResponse(locationData, weatherData, proTip) {
    // Weather code to emoji mapping
    const weatherEmojis = {
        0: '☀️',
        1: '🌤️',
        2: '🌤️',
        3: '☁️',
        45: '🌫️',
        48: '🌫️',
        51: '🌦️',
        53: '🌦️',
        55: '🌦️',
        56: '🌦️',
        57: '🌦️',
        61: '🌧️',
        63: '🌧️',
        65: '🌧️',
        66: '🌧️',
        67: '🌧️',
        71: '🌨️',
        73: '🌨️',
        75: '🌨️',
        77: '❄️',
        80: '🌦️',
        81: '🌧️',
        82: '⛈️',
        85: '🌨️',
        86: '🌨️',
        95: '⛈️',
        96: '⛈️',
        99: '⛈️'
    };

    // Get emoji
    let emoji = weatherEmojis[weatherData.weatherCode] || '☀️';
    if (weatherData.weatherCode === 0 && weatherData.isDay === 0) {
        emoji = '🌙';
    }

    // Get wind direction
    const windDirection = getWindDirection(weatherData.windDirection);

    // Get UV risk
    const uvRisk = insightsEngine.getUVRiskLevel(weatherData.uvIndex);

    // Format location
    let location = locationData.name;
    if (locationData.admin1) {
        location = `${locationData.name}, ${locationData.admin1}`;
    }

    // Format time - use current time for real-time updates
    const time = new Date().toLocaleTimeString('en-US', {
        hour: 'numeric',
        minute: '2-digit',
        month: 'short',
        day: 'numeric'
    });

    // Get weather condition text
    const weatherCondition = getWeatherCondition(weatherData.weatherCode);

    return {
        emoji,
        location,
        time,
        currentTemp: Math.round(weatherData.temperature * 10) / 10,
        tempUnit: '°F',
        weatherCondition,
        windSpeed: Math.round(weatherData.windSpeed * 10) / 10,
        windDirection,
        windUnit: 'mph',
        uvIndex: weatherData.uvIndex !== null ? Math.round(weatherData.uvIndex * 10) / 10 : null,
        uvRisk,
        precipitation: Math.round(weatherData.precipitation * 100) / 100,
        proTip
    };
}

function getWindDirection(degrees) {
    const directions = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'];
    const index = Math.round(degrees / 45) % 8;
    return directions[index];
}

function getWeatherCondition(weatherCode) {
    const conditions = {
        0: 'Clear sky',
        1: 'Mainly clear',
        2: 'Partly cloudy',
        3: 'Overcast',
        45: 'Fog',
        48: 'Depositing rime fog',
        51: 'Light drizzle',
        53: 'Moderate drizzle',
        55: 'Dense drizzle',
        61: 'Slight rain',
        63: 'Moderate rain',
        65: 'Heavy rain',
        71: 'Slight snow',
        73: 'Moderate snow',
        75: 'Heavy snow',
        80: 'Slight rain showers',
        81: 'Moderate rain showers',
        82: 'Violent rain showers',
        95: 'Thunderstorm'
    };
    return conditions[weatherCode] || 'Unknown';
}

function formatTime(timeStr) {
    if (!timeStr) return '';

    try {
        const date = new Date(timeStr);
        return date.toLocaleTimeString('en-US', {
            hour: 'numeric',
            minute: '2-digit',
            month: 'short',
            day: 'numeric'
        });
    } catch {
        return '';
    }
}

export default App;


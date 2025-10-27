/**
 * WeatherCard Component - Displays formatted weather information
 */

import React, { useState, useEffect } from 'react';
import './WeatherCard.css';

const WeatherCard = ({ weatherData }) => {
    const [currentTime, setCurrentTime] = useState(new Date());

    useEffect(() => {
        // Update time every minute
        const timer = setInterval(() => {
            setCurrentTime(new Date());
        }, 60000); // Update every minute

        return () => clearInterval(timer);
    }, []);

    if (!weatherData) return null;

    const {
        emoji,
        location,
        currentTemp,
        tempUnit,
        weatherCondition,
        windSpeed,
        windDirection,
        windUnit,
        uvIndex,
        uvRisk,
        proTip
    } = weatherData;

    // Format current time
    const time = currentTime.toLocaleTimeString('en-US', {
        hour: 'numeric',
        minute: '2-digit',
        month: 'short',
        day: 'numeric'
    });

    return (
        <div className="weather-card">
            <div className="weather-header">
                <span className="weather-emoji">{emoji}</span>
                <div className="location-info">
                    <h2 className="location">{location}</h2>
                    <p className="time">{time}</p>
                </div>
            </div>

            <div className="weather-main">
                <div className="temperature">
                    {currentTemp}{tempUnit}
                </div>
                <div className="weather-condition">{weatherCondition}</div>
            </div>

            <div className="weather-details">
                <div className="detail-item">
                    <span className="detail-label">Wind:</span>
                    <span className="detail-value">
                        {windSpeed} {windUnit} {windDirection}
                    </span>
                </div>

                {uvIndex !== null && (
                    <div className="detail-item">
                        <span className="detail-label">UV Index:</span>
                        <span className={`detail-value uv-risk-${uvRisk?.toLowerCase().replace(' ', '-')}`}>
                            {uvIndex} ({uvRisk})
                        </span>
                    </div>
                )}
            </div>

            {proTip && (
                <div className="pro-tip">
                    <strong>💡 Pro Tip:</strong> {proTip}
                </div>
            )}
        </div>
    );
};

export default WeatherCard;


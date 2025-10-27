/**
 * Weather Service - Fetches weather data from Open-Meteo API
 */

const BASE_URL = 'https://api.open-meteo.com/v1/forecast';

export const weatherService = {
    /**
     * Get current weather for coordinates
     * @param {number} latitude - Latitude
     * @param {number} longitude - Longitude
     * @param {string} temperatureUnit - Temperature unit (fahrenheit/celsius)
     * @param {string} windspeedUnit - Wind speed unit (mph/kmh/knots)
     * @returns {Promise<Object|null>} Weather data
     */
    async getCurrentWeather(
        latitude,
        longitude,
        temperatureUnit = 'fahrenheit',
        windspeedUnit = 'mph'
    ) {
        try {
            const params = new URLSearchParams({
                latitude: latitude,
                longitude: longitude,
                current: 'temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,wind_direction_10m,uv_index,is_day,precipitation',
                temperature_unit: temperatureUnit,
                windspeed_unit: windspeedUnit,
                timezone: 'auto'
            });

            const url = `${BASE_URL}?${params}`;
            const response = await fetch(url);

            if (!response.ok) {
                throw new Error(`Weather API failed: ${response.statusText}`);
            }

            const data = await response.json();

            if (!data.current) {
                return null;
            }

            const current = data.current;

            return {
                temperature: current.temperature_2m,
                relativeHumidity: current.relative_humidity_2m,
                weatherCode: current.weather_code,
                windSpeed: current.wind_speed_10m,
                windDirection: current.wind_direction_10m,
                uvIndex: current.uv_index,
                isDay: current.is_day,
                precipitation: current.precipitation || 0,
                time: current.time,
                timezone: data.timezone,
                timezoneAbbreviation: data.timezone_abbreviation
            };
        } catch (error) {
            console.error('Weather service error:', error);
            return null;
        }
    }
};


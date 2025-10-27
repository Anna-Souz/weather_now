/**
 * Geocoding Service - Converts city names to coordinates
 */

const BASE_URL = 'https://geocoding-api.open-meteo.com/v1/search';

export const geocodeService = {
    /**
     * Get coordinates for a city name
     * @param {string} city - City name
     * @returns {Promise<Object|null>} Location data with lat/lon
     */
    async getCoordinates(city) {
        try {
            const encodedCity = encodeURIComponent(city);
            const url = `${BASE_URL}?name=${encodedCity}&count=1&language=en&format=json`;

            const response = await fetch(url);

            if (!response.ok) {
                throw new Error(`Geocoding failed: ${response.statusText}`);
            }

            const data = await response.json();

            if (data.results && data.results.length > 0) {
                const result = data.results[0];
                return {
                    name: result.name || city,
                    latitude: result.latitude,
                    longitude: result.longitude,
                    country: result.country || '',
                    admin1: result.admin1 || ''
                };
            }

            return null;
        } catch (error) {
            console.error('Geocoding error:', error);
            return null;
        }
    }
};


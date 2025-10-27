/**
 * Insights Engine - Generates personalized recommendations
 */

export const insightsEngine = {
    /**
     * Generate personalized insight based on weather and activity
     * @param {Object} weatherData - Current weather data
     * @param {string} activityContext - Optional activity context
     * @returns {string} Personalized recommendation
     */
    generateInsight(weatherData, activityContext = null) {
        const windSpeed = weatherData.windSpeed || 0;
        const precipitation = weatherData.precipitation || 0;
        const uvIndex = weatherData.uvIndex;
        const temperature = weatherData.temperature || 0;

        const insights = [];

        // UV Index warnings
        if (uvIndex && uvIndex >= 6) {
            insights.push("Don't forget the sunscreen! UV levels are high.");
        } else if (uvIndex && uvIndex >= 3) {
            insights.push("Consider wearing UV protection today.");
        }

        // Wind warnings
        if (windSpeed > 15) {
            if (activityContext) {
                insights.push("Windy conditions detected. Be prepared for gusts.");
            } else {
                insights.push("Strong winds expected. Dress accordingly.");
            }
        } else if (windSpeed > 10) {
            insights.push("Breezy conditions. Consider extra layers.");
        }

        // Precipitation warnings
        if (precipitation > 0) {
            const activityContextLower = activityContext?.toLowerCase();
            if (activityContextLower === 'hiking' || activityContextLower === 'camping') {
                insights.push("Precipitation forecasted. Prepare for slippery trails.");
            } else if (activityContextLower === 'cycling' || activityContextLower === 'running') {
                insights.push("Rain possible. Consider waterproof gear.");
            } else {
                insights.push("Precipitation expected. Stay dry out there!");
            }
        }

        // Temperature considerations
        if (activityContext?.toLowerCase() === 'hiking' || activityContext?.toLowerCase() === 'camping') {
            if (temperature < 45) {
                insights.push("Cold conditions. Pack extra warm layers.");
            } else if (temperature > 85) {
                insights.push("Hot weather ahead. Stay hydrated!");
            }
        }

        // Activity-specific tips
        if (activityContext) {
            const activityTip = this.getActivitySpecificTip(activityContext, weatherData);
            if (activityTip) {
                insights.push(activityTip);
            }
        }

        // Combine insights or provide generic tip
        if (insights.length > 0) {
            return insights.join(' | ');
        } else {
            return "Great weather for outdoor activities!";
        }
    },

    /**
     * Get activity-specific tip
     * @param {string} activity - Activity name
     * @param {Object} weatherData - Weather data
     * @returns {string|null} Activity-specific tip
     */
    getActivitySpecificTip(activity, weatherData) {
        const activityLower = activity.toLowerCase();
        const windSpeed = weatherData.windSpeed || 0;
        const temperature = weatherData.temperature || 0;

        if (activityLower === 'hiking') {
            if (windSpeed > 15 && temperature < 50) {
                return "Wind chill factor is significant. Dress warmly.";
            }
        } else if (activityLower === 'cycling') {
            if (windSpeed > 10) {
                return "Headwinds may slow your pace. Plan extra time.";
            }
        } else if (activityLower === 'camping') {
            if (weatherData.precipitation > 0) {
                return "Ensure your tent has proper rainfly coverage.";
            }
            if (temperature < 40) {
                return "Cold night ahead. Use appropriate sleeping bag rating.";
            }
        }

        return null;
    },

    /**
     * Get UV risk level from UV index
     * @param {number|null} uvIndex - UV index
     * @returns {string|null} Risk level
     */
    getUVRiskLevel(uvIndex) {
        if (uvIndex === null || uvIndex === undefined) return null;

        if (uvIndex >= 0 && uvIndex <= 2) return 'Low';
        if (uvIndex >= 3 && uvIndex <= 5) return 'Moderate';
        if (uvIndex >= 6 && uvIndex <= 7) return 'High';
        if (uvIndex >= 8 && uvIndex <= 10) return 'Very High';
        return 'Extreme';
    }
};


"""
Insights Engine - Generates personalized recommendations for outdoor activities
"""

from typing import Dict, Optional


class InsightsEngine:
    """Engine for generating personalized outdoor activity recommendations."""
    
    def generate_insight(
        self,
        weather_data: Dict,
        activity_context: Optional[str] = None
    ) -> Optional[str]:
        """
        Generate a personalized insight based on weather conditions and activity.
        
        Args:
            weather_data: Dictionary containing current weather data
            activity_context: Optional activity context (e.g., "hiking", "cycling")
        
        Returns:
            Personalized recommendation string or None
        """
        wind_speed = weather_data.get('wind_speed', 0)
        precipitation = weather_data.get('precipitation', 0)
        uv_index = weather_data.get('uv_index', 0)
        temperature = weather_data.get('temperature', 0)
        
        insights = []
        
        # UV Index warnings
        if uv_index and uv_index >= 6:
            insights.append("Don't forget the sunscreen! UV levels are high.")
        elif uv_index and uv_index >= 3:
            insights.append("Consider wearing UV protection today.")
        
        # Wind warnings
        if wind_speed > 15:
            if activity_context:
                insights.append("Windy conditions detected. Be prepared for gusts.")
            else:
                insights.append("Strong winds expected. Dress accordingly.")
        elif wind_speed > 10:
            insights.append("Breezy conditions. Consider extra layers.")
        
        # Precipitation warnings
        if precipitation and precipitation > 0:
            if activity_context in ['hiking', 'camping']:
                insights.append("Precipitation forecasted. Prepare for slippery trails.")
            elif activity_context in ['cycling', 'running']:
                insights.append("Rain possible. Consider waterproof gear.")
            else:
                insights.append("Precipitation expected. Stay dry out there!")
        
        # Temperature considerations
        if activity_context == 'hiking' or activity_context == 'camping':
            if temperature < 45:
                insights.append("Cold conditions. Pack extra warm layers.")
            elif temperature > 85:
                insights.append("Hot weather ahead. Stay hydrated!")
        
        # Activity-specific tips
        if activity_context:
            activity_tips = self._get_activity_specific_tip(activity_context, weather_data)
            if activity_tips:
                insights.append(activity_tips)
        
        # Combine insights or provide a generic tip
        if insights:
            return " | ".join(insights)
        else:
            return "Great weather for outdoor activities!"
    
    def _get_activity_specific_tip(
        self,
        activity: str,
        weather_data: Dict
    ) -> Optional[str]:
        """Generate activity-specific tips."""
        activity = activity.lower()
        wind_speed = weather_data.get('wind_speed', 0)
        temperature = weather_data.get('temperature', 0)
        
        if activity == 'hiking':
            if wind_speed > 15 and temperature < 50:
                return "Wind chill factor is significant. Dress warmly."
        elif activity == 'cycling':
            if wind_speed > 10:
                return "Headwinds may slow your pace. Plan extra time."
        elif activity == 'camping':
            if weather_data.get('precipitation', 0) > 0:
                return "Ensure your tent has proper rainfly coverage."
            if temperature < 40:
                return "Cold night ahead. Use appropriate sleeping bag rating."
        
        return None


"""
Weather Formatter - Handles emoji mapping and output formatting
"""

from typing import Dict, Optional
from datetime import datetime


class WeatherFormatter:
    """Utility for formatting weather data with emojis and structure."""
    
    # Weather code to emoji mapping (WMO Weather interpretation codes)
    WEATHER_EMOJIS = {
        # Clear sky (0)
        0: "☀️",
        # Cloud formations (1-3)
        1: "🌤️",
        2: "🌤️",
        3: "☁️",
        # Fog (45, 48)
        45: "🌫️",
        48: "🌫️",
        # Drizzle (51-61)
        51: "🌦️",
        53: "🌦️",
        55: "🌦️",
        56: "🌦️",
        57: "🌦️",
        61: "🌧️",
        63: "🌧️",
        65: "🌧️",
        66: "🌧️",
        67: "🌧️",
        # Snow (71-77)
        71: "🌨️",
        73: "🌨️",
        75: "🌨️",
        77: "❄️",
        # Rain showers (80-82)
        80: "🌦️",
        81: "🌧️",
        82: "⛈️",
        # Snow showers (85-86)
        85: "🌨️",
        86: "🌨️",
        # Thunderstorm (95-99)
        95: "⛈️",
        96: "⛈️",
        99: "⛈️"
    }
    
    # UV Index risk levels
    UV_RISK_LEVELS = {
        'Low': (0, 2),
        'Moderate': (3, 5),
        'High': (6, 7),
        'Very High': (8, 10),
        'Extreme': (11, float('inf'))
    }
    
    def get_weather_emoji(self, weather_code: int, is_day: int = 1) -> str:
        """
        Get emoji for weather condition.
        
        Args:
            weather_code: WMO weather code
            is_day: 1 for day, 0 for night
        
        Returns:
            Emoji string
        """
        # Night-time adjustments for clear sky
        if weather_code == 0 and is_day == 0:
            return "🌙"
        
        return self.WEATHER_EMOJIS.get(weather_code, "☀️")
    
    def get_wind_direction_cardinal(self, degrees: float) -> str:
        """
        Convert wind direction from degrees to cardinal direction.
        
        Args:
            degrees: Wind direction in degrees (0-360)
        
        Returns:
            Cardinal direction (N, NE, E, SE, S, SW, W, NW)
        """
        # Normalize degrees to 0-360
        degrees = degrees % 360
        
        # Define cardinal directions
        if degrees >= 0 and degrees < 23:
            return 'N'
        elif degrees >= 23 and degrees < 68:
            return 'NE'
        elif degrees >= 68 and degrees < 113:
            return 'E'
        elif degrees >= 113 and degrees < 158:
            return 'SE'
        elif degrees >= 158 and degrees < 203:
            return 'S'
        elif degrees >= 203 and degrees < 248:
            return 'SW'
        elif degrees >= 248 and degrees < 293:
            return 'W'
        else:  # degrees >= 293 and degrees < 360
            return 'NW'
    
    def get_uv_risk_level(self, uv_index: Optional[float]) -> Optional[str]:
        """
        Get UV risk level from UV index.
        
        Args:
            uv_index: UV index value
        
        Returns:
            Risk level string or None
        """
        if uv_index is None:
            return None
        
        for risk_level, (min_val, max_val) in self.UV_RISK_LEVELS.items():
            if min_val <= uv_index <= max_val:
                return risk_level
        
        return 'Extreme'
    
    def get_weather_condition_text(self, weather_code: int) -> str:
        """
        Convert weather code to human-readable condition.
        
        Args:
            weather_code: WMO weather code
        
        Returns:
            Weather condition string
        """
        weather_conditions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            56: "Light freezing drizzle",
            57: "Dense freezing drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            66: "Light freezing rain",
            67: "Heavy freezing rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            77: "Snow grains",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            85: "Slight snow showers",
            86: "Heavy snow showers",
            95: "Thunderstorm",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail"
        }
        
        return weather_conditions.get(weather_code, "Unknown")
    
    def format_weather_response(
        self,
        location_data: Dict,
        weather_data: Dict,
        pro_tip: Optional[str] = None
    ) -> Dict:
        """
        Format complete weather response.
        
        Args:
            location_data: Location information
            weather_data: Current weather data
            pro_tip: Optional personalized tip
        
        Returns:
            Formatted response dictionary
        """
        # Format location name
        location_name = self._format_location_name(location_data)
        
        # Get emoji and weather condition
        emoji = self.get_weather_emoji(
            weather_data.get('weather_code', 0),
            weather_data.get('is_day', 1)
        )
        weather_condition = self.get_weather_condition_text(
            weather_data.get('weather_code', 0)
        )
        
        # Format time
        time_str = self._format_time(
            weather_data.get('time'),
            weather_data.get('timezone')
        )
        
        # Get wind direction
        wind_direction = self.get_wind_direction_cardinal(
            weather_data.get('wind_direction', 0)
        )
        
        # Get UV risk
        uv_index = weather_data.get('uv_index')
        uv_risk = self.get_uv_risk_level(uv_index) if uv_index else None
        
        return {
            'emoji': emoji,
            'location': location_name,
            'time': time_str,
            'current_temp': round(weather_data.get('temperature', 0), 1),
            'temp_unit': '°F',
            'weather_condition': weather_condition,
            'wind_speed': round(weather_data.get('wind_speed', 0), 1),
            'wind_direction': wind_direction,
            'wind_unit': 'mph',
            'uv_index': round(uv_index, 1) if uv_index else None,
            'uv_risk': uv_risk,
            'precipitation': round(weather_data.get('precipitation', 0), 2),
            'pro_tip': pro_tip
        }
    
    def _format_location_name(self, location_data: Dict) -> str:
        """Format location name with state/province if available."""
        name = location_data.get('name', 'Unknown')
        admin1 = location_data.get('admin1', '')
        
        if admin1:
            return f"{name}, {admin1}"
        return name
    
    def _format_time(self, time_str: Optional[str], timezone: Optional[str]) -> str:
        """Format time string from ISO format."""
        if not time_str:
            return datetime.now().strftime("%I:%M %p %b %d")
        
        try:
            # Parse ISO format time
            dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
            return dt.strftime("%I:%M %p %b %d")
        except Exception:
            return datetime.now().strftime("%I:%M %p %b %d")


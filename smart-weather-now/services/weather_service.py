"""
Weather Service - Fetches current weather data from Open-Meteo API
"""

import httpx
from typing import Dict, Optional
from datetime import datetime


class WeatherService:
    """Service for fetching weather data from Open-Meteo API."""
    
    BASE_URL = "https://api.open-meteo.com/v1/forecast"
    
    async def get_current_weather(
        self,
        latitude: float,
        longitude: float,
        temperature_unit: str = "fahrenheit",
        windspeed_unit: str = "mph"
    ) -> Optional[Dict]:
        """
        Get current weather data for a given location.
        
        Args:
            latitude: Latitude of the location
            longitude: Longitude of the location
            temperature_unit: Unit for temperature (fahrenheit/celsius)
            windspeed_unit: Unit for wind speed (mph/kmh/knots)
        
        Returns:
            Dictionary containing current weather data
        """
        try:
            url = f"{self.BASE_URL}"
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,wind_direction_10m,uv_index,is_day,precipitation",
                "temperature_unit": temperature_unit,
                "windspeed_unit": windspeed_unit,
                "timezone": "auto"
            }
            
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                data = response.json()
                
                if 'current' not in data:
                    return None
                
                current = data['current']
                
                # Extract and structure the weather data
                weather_data = {
                    'temperature': current.get('temperature_2m'),
                    'relative_humidity': current.get('relative_humidity_2m'),
                    'weather_code': current.get('weather_code'),
                    'wind_speed': current.get('wind_speed_10m'),
                    'wind_direction': current.get('wind_direction_10m'),
                    'uv_index': current.get('uv_index'),
                    'is_day': current.get('is_day', 1),
                    'precipitation': current.get('precipitation', 0),
                    'time': current.get('time', datetime.now().isoformat()),
                    'timezone': data.get('timezone', 'UTC'),
                    'timezone_abbreviation': data.get('timezone_abbreviation', 'UTC')
                }
                
                return weather_data
                
        except httpx.HTTPError as e:
            print(f"Weather API error: {e}")
            return None
        except Exception as e:
            print(f"Weather service error: {e}")
            return None


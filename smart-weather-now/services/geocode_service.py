"""
Geocoding Service - Converts city names to coordinates using Open-Meteo API
"""

import httpx
from typing import Dict, Optional
from urllib.parse import quote


class GeocodeService:
    """Service for geocoding city names to coordinates."""
    
    BASE_URL = "https://geocoding-api.open-meteo.com/v1/search"
    
    async def get_coordinates(self, city: str) -> Optional[Dict[str, float]]:
        """
        Get latitude and longitude for a given city.
        
        Args:
            city: Name of the city (e.g., "Denver, CO")
        
        Returns:
            Dictionary with 'latitude', 'longitude', and 'name' or None
        """
        try:
            # URL encode the city name
            encoded_city = quote(city)
            url = f"{self.BASE_URL}?name={encoded_city}&count=1&language=en&format=json"
            
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(url)
                response.raise_for_status()
                data = response.json()
                
                # Check if results exist
                if 'results' in data and len(data['results']) > 0:
                    result = data['results'][0]
                    return {
                        'name': result.get('name', city),
                        'latitude': result.get('latitude'),
                        'longitude': result.get('longitude'),
                        'country': result.get('country', ''),
                        'admin1': result.get('admin1', '')  # State/Province
                    }
                else:
                    return None
                    
        except httpx.HTTPError as e:
            print(f"Geocoding API error: {e}")
            return None
        except Exception as e:
            print(f"Geocoding error: {e}")
            return None


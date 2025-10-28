"""
Smart Weather Now - FastAPI Backend
A weather API for outdoor enthusiasts providing fast, accurate weather information.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from services.geocode_service import GeocodeService
from services.weather_service import WeatherService
from services.insights import InsightsEngine
from utils.formatter import WeatherFormatter

import uvicorn
import os

app = FastAPI(
    title="Smart Weather Now",
    description="Weather API for outdoor enthusiasts",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class WeatherRequest(BaseModel):
    """Request model for weather queries."""
    city: str
    activity_context: Optional[str] = None


class WeatherResponse(BaseModel):
    """Response model for weather data."""
    emoji: str
    location: str
    time: str
    current_temp: float
    temp_unit: str
    weather_condition: str
    wind_speed: float
    wind_direction: str
    wind_unit: str
    uv_index: Optional[float] = None
    uv_risk: Optional[str] = None
    precipitation: Optional[float] = None
    pro_tip: Optional[str] = None


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Smart Weather Now API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/weather", response_model=WeatherResponse)
async def get_weather(request: WeatherRequest):
    """
    Get current weather for a specified location.
    
    Args:
        request: WeatherRequest containing city and optional activity context
    
    Returns:
        WeatherResponse with formatted weather data and personalized insights
    """
    try:
        # Step 1: Geocode the city to get lat/lon
        geocode_service = GeocodeService()
        location_data = await geocode_service.get_coordinates(request.city)
        
        if not location_data:
            raise HTTPException(
                status_code=404,
                detail=f"Could not find coordinates for: {request.city}"
            )
        
        # Step 2: Fetch weather data
        weather_service = WeatherService()
        weather_data = await weather_service.get_current_weather(
            latitude=location_data['latitude'],
            longitude=location_data['longitude']
        )
        
        if not weather_data:
            raise HTTPException(
                status_code=500,
                detail="Could not fetch weather data"
            )
        
        # Step 3: Generate personalized insights
        insights_engine = InsightsEngine()
        pro_tip = insights_engine.generate_insight(
            weather_data=weather_data,
            activity_context=request.activity_context
        )
        
        # Step 4: Format the response
        formatter = WeatherFormatter()
        formatted_response = formatter.format_weather_response(
            location_data=location_data,
            weather_data=weather_data,
            pro_tip=pro_tip
        )
        
        return formatted_response
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )


if __name__ == "__main__":


    port = int(os.environ.get("PORT", 8000))  # Render gives the PORT dynamically
    uvicorn.run(app, host="0.0.0.0", port=port)


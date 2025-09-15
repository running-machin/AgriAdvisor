"""
Weather API Tool for retrieving weather data
"""

import os
import requests
from datetime import datetime, timedelta
from typing import Any, Dict
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

class WeatherInput(BaseModel):
    """Input schema for weather data"""
    location: str = Field(..., description="Location for weather data (city, country)")

class WeatherTool(BaseTool):
    """Tool for getting weather data using OpenWeatherMap API"""
    
    name: str = "weather_api_tool"
    description: str = """
    Get current weather conditions, 7-day forecast, and historical weather data
    for agricultural planning. Provides temperature, humidity, precipitation,
    wind speed, and other weather parameters crucial for crop management.
    """
    args_schema: type[BaseModel] = WeatherInput
    
    def _get_coordinates(self, location: str) -> tuple:
        """Get latitude and longitude from location name"""
        api_key = os.getenv("OPENWEATHER_API_KEY")
        
        # Use geocoding API to get coordinates
        geocoding_url = f"http://api.openweathermap.org/geo/1.0/direct"
        
        params = {
            "q": location,
            "limit": 1,
            "appid": api_key
        }
        
        try:
            response = requests.get(geocoding_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data:
                return data[0]["lat"], data[0]["lon"]
            else:
                return None, None
        except Exception as e:
            print(f"Error getting coordinates: {e}")
            return None, None
    
    def _get_current_weather(self, lat: float, lon: float) -> Dict:
        """Get current weather data"""
        api_key = os.getenv("OPENWEATHER_API_KEY")
        
        current_url = "https://api.openweathermap.org/data/2.5/weather"
        
        params = {
            "lat": lat,
            "lon": lon,
            "appid": api_key,
            "units": "metric"
        }
        
        try:
            response = requests.get(current_url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error getting current weather: {e}")
            return {}
    
    def _get_forecast(self, lat: float, lon: float) -> Dict:
        """Get 7-day weather forecast"""
        api_key = os.getenv("OPENWEATHER_API_KEY")
        
        forecast_url = "https://api.openweathermap.org/data/2.5/forecast"
        
        params = {
            "lat": lat,
            "lon": lon,
            "appid": api_key,
            "units": "metric",
            "cnt": 40  # 5 days * 8 (3-hour intervals)
        }
        
        try:
            response = requests.get(forecast_url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error getting forecast: {e}")
            return {}
    
    def _format_weather_data(self, current_data: Dict, forecast_data: Dict, location: str) -> str:
        """Format weather data into readable format"""
        result = f"Weather Analysis for {location}\n"
        result += "="*50 + "\n\n"
        
        # Current weather
        if current_data:
            main = current_data.get("main", {})
            weather = current_data.get("weather", [{}])[0]
            wind = current_data.get("wind", {})
            
            result += "CURRENT CONDITIONS:\n"
            result += f"Temperature: {main.get('temp', 'N/A')}°C\n"
            result += f"Feels like: {main.get('feels_like', 'N/A')}°C\n"
            result += f"Humidity: {main.get('humidity', 'N/A')}%\n"
            result += f"Pressure: {main.get('pressure', 'N/A')} hPa\n"
            result += f"Weather: {weather.get('description', 'N/A').title()}\n"
            result += f"Wind Speed: {wind.get('speed', 'N/A')} m/s\n"
            result += f"Wind Direction: {wind.get('deg', 'N/A')}°\n\n"
        
        # Forecast
        if forecast_data and 'list' in forecast_data:
            result += "7-DAY FORECAST SUMMARY:\n"
            
            # Group by day
            daily_data = {}
            for item in forecast_data['list']:
                dt = datetime.fromtimestamp(item['dt'])
                day = dt.strftime('%Y-%m-%d')
                
                if day not in daily_data:
                    daily_data[day] = []
                daily_data[day].append(item)
            
            # Display daily summaries
            for day, items in list(daily_data.items())[:7]:  # 7 days
                temps = [item['main']['temp'] for item in items]
                humidity = [item['main']['humidity'] for item in items]
                
                # Check for precipitation
                precipitation = 0
                for item in items:
                    if 'rain' in item:
                        precipitation += item['rain'].get('3h', 0)
                    if 'snow' in item:
                        precipitation += item['snow'].get('3h', 0)
                
                result += f"{day}: "
                result += f"Temp {min(temps):.1f}-{max(temps):.1f}°C, "
                result += f"Humidity {sum(humidity)/len(humidity):.0f}%, "
                result += f"Precipitation {precipitation:.1f}mm\n"
            
            result += "\n"
        
        # Agricultural recommendations
        result += "AGRICULTURAL IMPLICATIONS:\n"
        if current_data:
            temp = current_data.get("main", {}).get("temp", 0)
            humidity = current_data.get("main", {}).get("humidity", 0)
            
            if temp < 10:
                result += "- Cold temperatures may slow crop growth\n"
            elif temp > 35:
                result += "- High temperatures may stress crops\n"
            else:
                result += "- Temperature conditions are generally favorable\n"
                
            if humidity < 40:
                result += "- Low humidity - consider irrigation\n"
            elif humidity > 80:
                result += "- High humidity - monitor for fungal diseases\n"
            else:
                result += "- Humidity levels are acceptable\n"
        
        return result
    
    def _run(self, location: str) -> str:
        """Execute weather data retrieval"""
        
        api_key = os.getenv("OPENWEATHER_API_KEY")
        if not api_key:
            return "Error: OPENWEATHER_API_KEY not found in environment variables"
        
        try:
            # Get coordinates
            lat, lon = self._get_coordinates(location)
            if lat is None or lon is None:
                return f"Error: Could not find coordinates for location: {location}"
            
            # Get weather data
            current_data = self._get_current_weather(lat, lon)
            forecast_data = self._get_forecast(lat, lon)
            
            # Format and return results
            return self._format_weather_data(current_data, forecast_data, location)
            
        except Exception as e:
            return f"Error retrieving weather data: {str(e)}"
    
    async def _arun(self, location: str) -> str:
        """Async version of weather data retrieval"""
        return self._run(location)
"""
Unit tests for AgriAdvisor tools
"""

import unittest
from unittest.mock import patch, MagicMock
import os
import sys

# Add src directory to Python path for testing
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.tools.serper_tool import SerperSearchTool
from src.tools.weather_tool import WeatherTool

class TestSerperSearchTool(unittest.TestCase):
    """Test cases for Serper Search Tool"""
    
    def setUp(self):
        self.tool = SerperSearchTool()
    
    @patch.dict(os.environ, {'SERPER_API_KEY': 'test_key'})
    @patch('src.tools.serper_tool.requests.post')
    def test_serper_search_success(self, mock_post):
        """Test successful search"""
        # Mock response
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'organic': [
                {
                    'title': 'Test Title',
                    'link': 'https://example.com',
                    'snippet': 'Test description'
                }
            ]
        }
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response
        
        result = self.tool._run("wheat cultivation")
        
        self.assertIn("Test Title", result)
        self.assertIn("https://example.com", result)
    
    def test_serper_search_no_api_key(self):
        """Test search without API key"""
        with patch.dict(os.environ, {}, clear=True):
            result = self.tool._run("test query")
            self.assertIn("SERPER_API_KEY not found", result)

class TestWeatherTool(unittest.TestCase):
    """Test cases for Weather Tool"""
    
    def setUp(self):
        self.tool = WeatherTool()
    
    @patch.dict(os.environ, {'OPENWEATHER_API_KEY': 'test_key'})
    @patch('src.tools.weather_tool.requests.get')
    def test_weather_success(self, mock_get):
        """Test successful weather data retrieval"""
        # Mock geocoding response
        geocoding_response = MagicMock()
        geocoding_response.json.return_value = [{"lat": 30.0, "lon": 75.0}]
        geocoding_response.raise_for_status.return_value = None
        
        # Mock weather response
        weather_response = MagicMock()
        weather_response.json.return_value = {
            "main": {"temp": 25, "humidity": 60, "pressure": 1013},
            "weather": [{"description": "clear sky"}],
            "wind": {"speed": 5, "deg": 180}
        }
        weather_response.raise_for_status.return_value = None
        
        # Set up mock to return different responses for different calls
        mock_get.side_effect = [geocoding_response, weather_response, weather_response]
        
        result = self.tool._run("Punjab, India")
        
        self.assertIn("Weather Analysis", result)
        self.assertIn("25", result)  # Temperature
    
    def test_weather_no_api_key(self):
        """Test weather request without API key"""
        with patch.dict(os.environ, {}, clear=True):
            result = self.tool._run("test location")
            self.assertIn("OPENWEATHER_API_KEY not found", result)

if __name__ == '__main__':
    unittest.main()
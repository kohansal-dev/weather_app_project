import unittest
from unittest.mock import patch
from server import get_city_weather

class TestGetCityWeather(unittest.TestCase):
    @patch('requests.get')                               # از patch  برای شبیه سازی میشه استفاده کرد
    def test_get_city_weather_valid_city(self, mock_get):
        # جواب ماک به این صورت
        mock_response = {
            "main": {
                "temp": 18.5,
                "feels_like": 16.3
            },
            "dt": 1687443600  
        }
        mock_get.return_value.status_code = 200
        mock_get.return_value.json.return_value = mock_response

        # صدا میزنه
        result = get_city_weather("rasht")   #rasht
        #نتیجه ای پی ای ماک
        expected_result = {
            "temperature": 18.5,
            "feels_like": 16.3,
            "last_updated": "2023-06-22 15:40:00"
        }
        self.assertEqual(result, expected_result)   # با این متد بررسی میکنه برابری دو تا مقدار رو

    @patch('requests.get')
    def test_get_city_weather_invalid_city(self, mock_get):
        
        #نتیجه ای پی ای ماک برای زمانی که شهر درست نیست مثلا
        mock_get.return_value.status_code = 404
        mock_get.return_value.json.return_value = {
            "message": "city not found"
        }

        
        result = get_city_weather("Invalid City")

        # بررسی اینکه یک مقدار برابر none
        self.assertIsNone(result)

    @patch('weather_server.requests.get')
    def test_get_city_weather_empty_city(self, mock_get):
        
        #صدا بزن
        result = get_city_weather("")

        
        self.assertIsNone(result)

    @patch('weather_server.requests.get')
    def test_get_city_weather_api_error(self, mock_get):
        
        # ای پی ای ماک برای ارور سرور
        mock_get.return_value.status_code = 500

        # صدا میزنه
        result = get_city_weather("rasht")

        # Assert the response
        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()


import unittest
import os
from databasesql import WeatherDatabase
from datetime import datetime, timedelta


class TestWeatherDatabase(unittest.TestCase):
    def setUp(self):
        # یک دیتابیس موقت
        self.test_db_name = "test_weather_data.db"
        self.db = WeatherDatabase(db_name=self.test_db_name)

    def tearDown(self):
        # با بستن دیتابیس میاد تمیز میکنه درواقع تست های دیتابیس رو حذف میکنه
       
        self.db.close()
        if os.path.exists(self.test_db_name):
            os.remove(self.test_db_name)

    def test_save_request_data(self):
       
        city_name = "Test City"
        request_time = datetime.now().isoformat()
        self.db.save_request_data(city_name, request_time)
        self.db.cursor.execute("SELECT city_name, request_time FROM requests")
        result = self.db.cursor.fetchall()
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], (city_name, request_time))

    def test_save_response_data(self):
        # تست سیو request
        city_name = "sydney"
        response_data = {
            "temperature": 25.5,
            "feels_like": 23.0,
            "last_updated": datetime.now().isoformat()
        }
        self.db.save_response_data(city_name, response_data)
        self.db.cursor.execute("SELECT city_name, temperature, feels_like, last_updated FROM responses")
        result = self.db.cursor.fetchall()
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0], (city_name, response_data["temperature"], response_data["feels_like"], response_data["last_updated"]))

    def test_get_request_count(self):
        
        # ازمایش بازیابی تعداد کل requests
        
        self.db.save_request_data("City1", datetime.now().isoformat())
        self.db.save_request_data("City2", datetime.now().isoformat())
        request_count = self.db.get_request_count()
        self.assertEqual(request_count, 2)

    def test_get_successful_request_count(self):
        # اونایی که موفق بودن
        response_data = {
            "temperature": 22.0,
            "feels_like": 20.0,
            "last_updated": datetime.now().isoformat()
        }
        self.db.save_response_data("City1", response_data)
        self.db.save_response_data("City2", response_data)
        success_count = self.db.get_successful_request_count()
        self.assertEqual(success_count, 2)

    def test_get_last_hour_requests(self):
        # یک ساعت اخر بودن 
        now = datetime.now()
        past_time = (now - timedelta(hours=2)).isoformat()
        current_time = now.isoformat()

        self.db.save_request_data("City1", past_time)
        self.db.save_request_data("City2", current_time)

        last_hour_requests = self.db.get_last_hour_requests()
        self.assertEqual(len(last_hour_requests), 1)
        self.assertEqual(last_hour_requests[0][0], "City2")

    def test_get_city_request_count(self):
        #تست بازیابی تعدادد درخواست هایی که هر روز میاد 
        self.db.save_request_data("City1", datetime.now().isoformat())
        self.db.save_request_data("City1", datetime.now().isoformat())
        self.db.save_request_data("City2", datetime.now().isoformat())

        city_counts = self.db.get_city_request_count()
        self.assertEqual(len(city_counts), 2)
        self.assertIn(("City1", 2), city_counts)
        self.assertIn(("City2", 1), city_counts)


if __name__ == "__main__":
    unittest.main()



import sqlite3
from typing import List, Tuple, Dict


class WeatherDatabase:
    def __init__(self, db_name: str = "weather_data.db"):
        """
        Initialize the WeatherDatabase instance and set up tables if they don't exist.
        Args:
        - db_name (str): Name of the SQLite database file.
        """
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self._create_tables()

    def _create_tables(self):
        """
        Create the necessary tables in the database if they don't already exist.
        """
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS requests (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city_name TEXT NOT NULL,
                request_time TEXT NOT NULL
            )
        """)
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city_name TEXT NOT NULL,
                temperature REAL NOT NULL,
                feels_like REAL NOT NULL,
                last_updated TEXT NOT NULL
            )
        """)
        self.connection.commit()

    def save_request_data(self, city_name: str, request_time: str) -> None:
        """
        Save request data for a city to the database.
        Args:
        - city_name (str): The name of the city.
        - request_time (str): The time the request was made, in ISO format.
        """
        self.cursor.execute("""
            INSERT INTO requests (city_name, request_time)
            VALUES (?, ?)
        """, (city_name, request_time))
        self.connection.commit()

    def save_response_data(self, city_name: str, response_data: Dict[str, any]) -> None:
        """
        Save response data for a city to the database.
        Args:
        - city_name (str): The name of the city.
        - response_data (dict): Dictionary containing weather data (temperature, feels_like, last_updated).
        """
        self.cursor.execute("""
            INSERT INTO responses (city_name, temperature, feels_like, last_updated)
            VALUES (?, ?, ?, ?)
        """, (
            city_name,
            response_data['temperature'],
            response_data['feels_like'],
            response_data['last_updated']
        ))
        self.connection.commit()

    def get_request_count(self) -> int:
        """
        Get the total number of requests made to the server.
        Returns:
        - int: Total number of requests.
        """
        self.cursor.execute("SELECT COUNT(*) FROM requests")
        return self.cursor.fetchone()[0]

    def get_successful_request_count(self) -> int:
        """
        Get the total number of successful requests made to the server.
        Returns:
        - int: Total number of successful requests.
        """
        self.cursor.execute("SELECT COUNT(*) FROM responses")
        return self.cursor.fetchone()[0]

    def get_last_hour_requests(self) -> List[Tuple[str, str]]:
        """
        Get the requests made in the last hour.
        Returns:
        - List[Tuple[str, str]]: List of tuples containing city name and request time.
        """
        self.cursor.execute("""
            SELECT city_name, request_time
            FROM requests
            WHERE request_time >= datetime('now', '-1 hour')
        """)
        return self.cursor.fetchall()

    def get_city_request_count(self) -> List[Tuple[str, int]]:
        """
        Get the number of requests made for each city.
        Returns:
        - List[Tuple[str, int]]: List of tuples containing city name and request count.
        """
        self.cursor.execute("""
            SELECT city_name, COUNT(*)
            FROM requests
            GROUP BY city_name
        """)
        return self.cursor.fetchall()

    def close(self):
        """
        Close the database connection.
        """
        self.connection.close()

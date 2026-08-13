
# import socket
# import json
# from databasesql import WeatherDatabase
# import requests

# def get_city_weather(city_name: str) -> dict:
#     api_key = "7f427a3b789f0fcaa0f6e67c9be995a7"
#     # base_url = f"http://api.openweathermap.org/data/2.5/weather"
#     base_url = "http://api.weatherstack.com/current"

#     parameters = {"q": city_name, "appid": api_key, "units": "metric"}
#     response = requests.get(base_url, params=parameters)
#     if response.status_code == 200:
#         data = response.json()
#         return {
#             "temperature": data["main"]["temp"],
#             "feels_like": data["main"]["feels_like"],
#             "last_updated": data["dt"],
#         }
#     else:
#         raise ValueError("No matching location found.")


# def start_server():
#     db = WeatherDatabase()
#     server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

#     server_socket.bind(('127.0.0.1', 5050))
#     server_socket.listen(5)
#     print("Server started. Waiting for connections.")
    
#     while True:
#         client_socket, addr = server_socket.accept()
#         print(f"Connection with {addr}")
        
#         try:
#             city_name = client_socket.recv(1024).decode()
#             db.save_request_data(city_name, "request_time_placeholder")
#             weather_data = get_city_weather(city_name)
#             db.save_response_data(city_name, weather_data)
#             client_socket.send(json.dumps(weather_data).encode())
#         except ValueError as e:
#             client_socket.send(str(e).encode())
#         client_socket.close()



# if __name__ == "__main__":
#     start_server()

import socket
import json
from databasesql import WeatherDatabase
import requests

def get_city_weather(city_name: str) -> dict:
    api_key = "7f427a3b789f0fcaa0f6e67c9be995a7"
    base_url = "http://api.weatherstack.com/current"
    parameters = {"q": city_name, "appid": api_key, "units": "metric"}
    response = requests.get(base_url, params=parameters)
    if response.status_code == 200:
        data = response.json()
        return {
            "temperature": data["main"]["temp"],
            "feels_like": data["main"]["feels_like"],
            "last_updated": data["dt"],
        }
    else:
        raise ValueError("No matching location found.")

def start_server():
    db = WeatherDatabase()
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('127.0.0.1', 5050))
    server_socket.listen(5)
    print("Server started. Waiting for connections.")

    try:
        while True:
            client_socket, addr = server_socket.accept()
            print(f"Server connected to client: {addr}")
            
            try:
                city_name = client_socket.recv(1024).decode()
                print(f"Received request for city: {city_name}")
                
                db.save_request_data(city_name, "request_time_placeholder")
                weather_data = get_city_weather(city_name)
                db.save_response_data(city_name, weather_data)
                
                client_socket.send(json.dumps(weather_data).encode())
            except ValueError as e:
                client_socket.send(str(e).encode())
            except Exception as e:
                print(f"Error: {str(e)}")
            finally:
                print(f"Closing connection with client: {addr}")
                client_socket.close()
    except KeyboardInterrupt:
        print("\nShutting down server.")
    finally:
        server_socket.close()
        print("Server has been stopped.")

if __name__ == "__main__":
    start_server()



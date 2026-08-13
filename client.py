

# import socket
# import json

# apikey = '7f427a3b789f0fcaa0f6e67c9be995a7'

# def start_client():
#     with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
#         client_socket.connect(('127.0.0.1', 5050))  
#         print("Connected to the server. Type 'quit' to exit.")
        
#         while True:
#             city_name = input("Enter a city name: or type quit to exit ")
            
#             if city_name.lower() == 'quit':
#                 client_socket.send("quit".encode())  
#                 print("Server shutting down.")
#                 break 
                
#             client_socket.send(city_name.encode())  
            
#             response = client_socket.recv(1024).decode()  
#             try:
#                 weather_data = json.loads(response)
#                 print(f"Temperature: {weather_data['temperature']}°C")
#                 print(f"Feels like: {weather_data['feels_like']}°C")
#                 print(f"Last updated: {weather_data['last_updated']}")
#             except json.JSONDecodeError:
#                 print(f"Error: {response}")  

# if __name__ == "__main__":
#     start_client()



import requests
import socket
import json

def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        try:
            client_socket.connect(('127.0.0.1', 5050))  
            print("Connected to the server. Type 'quit' to exit.")
            
            while True:
                city_name = input("Enter a city name or type 'quit' to exit: ")
                
                if city_name.lower() == 'quit':
                    client_socket.send("quit".encode())  
                    print("Disconnecting from the server...")
                    break 
                    
                client_socket.send(city_name.encode())  
                
                response = client_socket.recv(1024).decode()  
                try:
                    weather_data = json.loads(response)
                    print(f"Temperature: {weather_data['temperature']}°C")
                    print(f"Feels like: {weather_data['feels_like']}°C")
                    print(f"Last updated: {weather_data['last_updated']}")
                except json.JSONDecodeError:
                    print(f"Error: {response}")  
        except ConnectionRefusedError:
            print("Unable to connect to the server. Please make sure the server is running.")
        finally:
            print("Client has disconnected.")

if __name__ == "__main__":
    start_client()

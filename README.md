
# Weather App

A Python-based client-server weather application built as a practice project to explore **socket programming, APIs, databases, and unit testing**.

## Overview

The application uses a client-server architecture:

* The **client** sends weather requests to the server.
* The **server** communicates with an external weather API.
* Weather information is stored in a **SQLite database**.
* The client receives and displays the requested weather information.

This project was created primarily to practice Python networking, API integration, database management, and testing.

## Features

* Client-server communication using Python sockets
* Weather data retrieved from an external API
* SQLite database for storing weather information
* Object-oriented database management
* Error handling for invalid requests and locations
* Unit tests using Python's `unittest`
* Mocking external API requests during testing

## Project Structure

```text
weather_app/
│
├── client.py
├── server.py
├── database.py
├── test_server.py
├── test_database.py
├── requirements.txt
├── howtorun.py
└── README.md
```

## Technologies

* Python
* Socket Programming
* REST API
* SQLite
* `requests`
* `unittest`
* `unittest.mock`

## How It Works

```text
Client
   │
   │  Weather Request
   ▼
Server
   │
   ├──► Weather API
   │
   └──► SQLite Database
   │
   ▼
Weather Response
   │
   ▼
Client
```

## Installation

Clone the repository:

```bash
git clone https://github.com/kohansal-dev/weather-app.git
cd weather-app
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the server first:

```bash
python server.py
```

Then, in another terminal, start the client:

```bash
python client.py
```

Follow the prompts in the client to request weather information.

## Testing

Run the test suite with:

```bash
python -m unittest
```

## What I Practiced

This project helped me practice:

* TCP socket communication
* Client-server architecture
* Working with external APIs
* JSON data handling
* SQLite databases
* Object-oriented programming
* Error handling
* Unit testing and mocking
* Managing a Python project with Git and GitHub

## Status

This is a **practice project** and is not intended to be a production-ready weather service.

## Author

**Kohansal**

GitHub: [kohansal-dev](https://github.com/kohansal-dev)

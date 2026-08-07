# 🌱 IoT-Based Smart Agriculture System

> **An IoT and Machine Learning based smart agriculture platform that monitors environmental conditions in real time and recommends suitable crops using predictive analytics, cloud connectivity, and sensor data.**

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Arduino](https://img.shields.io/badge/Arduino-00979D?style=for-the-badge&logo=arduino)
![ESP8266](https://img.shields.io/badge/ESP8266-IoT-green?style=for-the-badge)
![Firebase](https://img.shields.io/badge/Firebase-Realtime-orange?style=for-the-badge&logo=firebase)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikitlearn)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</p>

---

# 📖 Overview

Modern agriculture depends on timely environmental information to maximize crop yield and minimize resource wastage. Selecting the appropriate crop based on soil nutrients and climatic conditions remains a significant challenge for farmers.

The **IoT-Based Smart Agriculture System** combines Internet of Things (IoT), Machine Learning, and cloud technologies to continuously monitor agricultural conditions and assist in crop selection.

The system collects real-time environmental data from sensors connected to an ESP8266 microcontroller, uploads the information to Firebase Realtime Database, and applies machine learning techniques to recommend suitable crops based on parameters such as nitrogen, phosphorus, potassium, temperature, humidity, pH, and rainfall.

In addition to crop recommendation, the system also suggests suitable fertilizers and provides estimated crop pricing to support agricultural decision-making.

---

# 🎯 Project Objectives

- Monitor environmental conditions using IoT sensors.
- Collect real-time agricultural data.
- Upload sensor data to Firebase.
- Recommend suitable crops using Machine Learning.
- Suggest fertilizers based on predicted crops.
- Provide estimated crop prices.
- Improve agricultural productivity through data-driven recommendations.

---

# 📑 Table of Contents

- Overview
- Project Objectives
- Key Features
- Technology Stack
- Hardware Components
- Machine Learning Pipeline
- IoT Workflow
- Application Screenshots
- Repository Structure
- Installation
- Project Setup
- Future Enhancements
- License

  # ✨ Key Features

## 🌐 Real-Time IoT Monitoring

- Collects environmental data using an ESP8266-based IoT device.
- Reads temperature and humidity using a DHT sensor.
- Detects rainfall status using a rain sensor.
- Continuously transmits sensor readings to Firebase Realtime Database.

---

## ☁️ Cloud-Based Data Management

- Stores sensor data in Firebase Realtime Database.
- Enables centralized monitoring of agricultural conditions.
- Provides real-time synchronization between IoT hardware and the application.

---

## 🤖 Machine Learning Crop Recommendation

- Predicts the most suitable crop using environmental and soil parameters.
- Trained using supervised machine learning techniques.
- Utilizes Random Forest Classification for crop prediction.
- Performs feature preprocessing using MinMaxScaler and StandardScaler.

---

## 🌾 Intelligent Farming Assistance

The application recommends crops based on:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

---

## 🌱 Fertilizer Recommendation

After predicting the crop, the application also recommends suitable fertilizers to improve crop growth and productivity.

---

## 💰 Estimated Crop Pricing

Provides estimated crop pricing information to support agricultural planning and decision-making.

---

## 🖥️ Interactive User Interface

The project includes:

- Streamlit-based crop recommendation interface.
- Tkinter desktop application for dataset loading and prediction.
- Simple input forms for environmental parameters.
- Prediction results displayed in an easy-to-understand format.

---

## 📊 Data Preprocessing Pipeline

The machine learning workflow includes:

- Dataset loading
- Data preprocessing
- Feature scaling
- Model training
- Prediction generation
- Result visualization

---

## 📈 Modular Project Organization

The repository is organized into dedicated modules for:

- IoT firmware
- Backend application
- Machine Learning
- Dataset
- Documentation
- Screenshots

  # 🛠️ Technology Stack

| Category | Technologies |
|----------|--------------|
| **Programming Language** | Python, C++ (Arduino) |
| **Machine Learning** | Scikit-learn, Random Forest, Decision Tree |
| **Data Processing** | Pandas, NumPy |
| **Data Preprocessing** | LabelEncoder, MinMaxScaler, StandardScaler |
| **Visualization** | Matplotlib |
| **IoT Hardware** | ESP8266 NodeMCU, DHT Sensor, Rain Sensor |
| **Cloud Platform** | Firebase Realtime Database |
| **Frontend** | Streamlit, Tkinter |
| **Development Tools** | Arduino IDE, Jupyter Notebook |
| **Version Control** | Git, GitHub |

---

## 💻 Software Components

| Component | Description |
|-----------|-------------|
| **ESP8266 Firmware** | Collects sensor readings and uploads data to Firebase |
| **Machine Learning Module** | Predicts suitable crops using environmental data |
| **Crop Recommendation System** | Suggests crops, fertilizers, and estimated pricing |
| **Firebase Integration** | Stores real-time sensor values |
| **Desktop Application** | User interface for crop recommendation |
| **Streamlit Dashboard** | Interactive prediction interface |

# 🌾 Hardware Components

The IoT system is built using low-cost hardware components suitable for smart agriculture applications.

| Component | Purpose |
|-----------|---------|
| ESP8266 NodeMCU | Wi-Fi enabled microcontroller |
| DHT11/DHT22 Sensor | Measures temperature and humidity |
| Rain Sensor | Detects rainfall |
| Wi-Fi Network | Connects the device to Firebase |
| Firebase Realtime Database | Cloud storage for sensor data |

---

## Sensor Parameters

The system continuously monitors:

- 🌡️ Temperature
- 💧 Humidity
- 🌧️ Rainfall
- 🌱 Soil Nutrient Values (N, P, K)
- ⚗️ Soil pH

These parameters are used by the machine learning model to recommend the most suitable crop.

# 🧠 Machine Learning Workflow

The system uses supervised machine learning to recommend the most suitable crop based on environmental and soil conditions.

## Workflow

```text
Crop Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Feature Selection
      │
      ▼
Feature Scaling
(MinMaxScaler + StandardScaler)
      │
      ▼
Train-Test Split
      │
      ▼
Model Training
(Random Forest Classifier)
      │
      ▼
Crop Prediction
      │
      ▼
Fertilizer Recommendation
      │
      ▼
Estimated Crop Price
```

---

## Input Features

The machine learning model uses the following parameters:

| Feature | Description |
|----------|-------------|
| Nitrogen (N) | Nitrogen content in soil |
| Phosphorus (P) | Phosphorus content in soil |
| Potassium (K) | Potassium content in soil |
| Temperature | Environmental temperature |
| Humidity | Relative humidity |
| pH | Soil pH level |
| Rainfall | Rainfall measurement |

---

## Model Pipeline

1. Load crop recommendation dataset.
2. Perform data preprocessing.
3. Apply feature scaling.
4. Split dataset into training and testing sets.
5. Train the Random Forest classifier.
6. Predict the most suitable crop.
7. Recommend fertilizers.
8. Display estimated crop pricing.

---

## Output

The application provides:

- Recommended crop
- Suggested fertilizers
- Estimated crop price

  # 📡 IoT System Workflow

The IoT subsystem continuously monitors environmental conditions and uploads sensor readings to the cloud.

## System Workflow

```text
DHT Sensor
      │
      │
Rain Sensor
      │
      ▼
ESP8266 NodeMCU
      │
      ▼
Wi-Fi Network
      │
      ▼
Firebase Realtime Database
      │
      ▼
Python Application
      │
      ▼
Machine Learning Model
      │
      ▼
Crop Recommendation
      │
      ▼
User Interface
```

---

## Data Flow

### Step 1

The ESP8266 reads:

- Temperature
- Humidity
- Rainfall

---

### Step 2

Sensor values are transmitted to Firebase Realtime Database through Wi-Fi.

---

### Step 3

The Python application retrieves the required agricultural parameters.

---

### Step 4

The trained machine learning model predicts the most suitable crop.

---

### Step 5

The application recommends:

- Suitable crop
- Fertilizers
- Estimated crop price

---

## Firebase Integration

Firebase acts as the communication layer between the IoT hardware and the software application by storing real-time environmental data collected from the ESP8266.

# 📸 Application Screenshots

## Hardware Setup

![Hardware Setup](screenshots/hardware-setup.jpg)

---

## Circuit Diagram

![Circuit Diagram](screenshots/circuit-diagram.png)

---

## Firebase Dashboard

![Firebase Dashboard](screenshots/firebase-dashboard.png)

---

## Soil Monitoring Dashboard

![Soil Monitoring Dashboard](screenshots/soil-monitoring-dashboard.jpg)

---

## Crop Prediction Interface

![Crop Prediction Interface](screenshots/crop-prediction-interface.jpg)

---

## Sensor Output

![Sensor Output](screenshots/sensor-output.png)

# 📸 Application Screenshots

## Hardware Setup

![Hardware Setup](screenshots/hardware-setup.jpg)

---

## Circuit Diagram

![Circuit Diagram](screenshots/circuit-diagram.png)

---

## Firebase Dashboard

![Firebase Dashboard](screenshots/firebase-dashboard.png)

---

## Soil Monitoring Dashboard

![Soil Monitoring Dashboard](screenshots/soil-monitoring-dashboard.jpg)

---

## Crop Prediction Interface

![Crop Prediction Interface](screenshots/crop-prediction-interface.jpg)

---

## Sensor Output

![Sensor Output](screenshots/sensor-output.png)

# ⚙️ Installation

## Prerequisites

Install the following software before running the project:

- Python 3.11+
- Arduino IDE
- Git
- Firebase Account
- ESP8266 Board Package

---

## Clone Repository

```bash
git clone https://github.com/kandakatlavaruntej/iot-based-smart-agriculture-system.git

cd iot-based-smart-agriculture-system
```

---

## Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Streamlit Application

```bash
cd backend

streamlit run smart_agriculture_app.py
```

---

## Arduino Setup

1. Open:

```text
arduino/smart_agriculture_controller.ino
```

2. Install required libraries:

- ESP8266WiFi
- FirebaseArduino
- DHT Sensor Library

3. Configure:

- Wi-Fi SSID
- Wi-Fi Password
- Firebase credentials

4. Upload the sketch to ESP8266.

# 🚀 Project Workflow

```text
Sensors
     │
     ▼
ESP8266
     │
     ▼
Firebase
     │
     ▼
Python Application
     │
     ▼
Machine Learning Model
     │
     ▼
Crop Recommendation
     │
     ▼
Fertilizer Recommendation
     │
     ▼
Price Estimation
```

---

## End-to-End Process

1. Environmental data is collected by sensors.
2. ESP8266 transmits data to Firebase.
3. Sensor data is retrieved by the Python application.
4. Machine learning predicts the most suitable crop.
5. Fertilizer recommendations are generated.
6. Estimated crop pricing is displayed to the user.

# 🔮 Future Enhancements

Planned improvements include:

- Soil moisture sensor integration
- Automatic irrigation control
- Mobile application
- Weather API integration
- Real-time crop disease detection
- Deep learning-based recommendation system
- GPS-enabled field monitoring
- Historical analytics dashboard
- SMS and email notifications
- Cloud deployment for remote access

  

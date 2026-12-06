# Smart Indoor Plant Health Monitoring using FreeRTOS on ESP32

An ESP32-based plant monitoring system simulated in Wokwi. FreeRTOS tasks read sensors, control a pump, upload data to ThingSpeak and send Telegram alerts. A decision tree trained in Python and exported as C code classifies the plant condition on the ESP32.

**Note:** This is a simulation project and the dataset is synthetic. It is not tested on real hardware or real plants.

## Features
- 4 FreeRTOS tasks (sensor, pump, upload, alert) with queues and a mutex
- DHT22 (temperature, humidity), soil moisture and LDR sensors
- Automatic pump control (ON below 30% soil moisture, OFF above 50%)
- Decision tree classifies: Healthy, Needs Water, Fungal Risk, Heat Stress
- Data upload to ThingSpeak and pump alerts to Telegram

## Tools
ESP32, FreeRTOS, Arduino C++, Wokwi, ThingSpeak, Telegram Bot, Python (scikit-learn), Google Colab

## Pin connections
| Component | GPIO |
|---|---|
| DHT22 | 15 |
| Soil moisture (potentiometer) | 34 |
| LDR | 35 |
| Pump (LED) | 26 |

## Model
- Decision tree on a synthetic dataset (640 samples, 4 classes)
- Test accuracy: 96.88%
- Training code: `train_plant_model.py`, dataset: `plant_health_dataset_v2.csv`

## Results
![Fungal Risk](screenshots/serial_fungal_risk.jpg)
![ThingSpeak](screenshots/thingspeak_graph.jpg)
![Telegram](screenshots/telegram_alerts.jpg)
![Confusion matrix](screenshots/confusion_matrix.jpg)

## Run it
1. Open the Wokwi project: https://wokwi.com/projects/479407394115903489
2. Add your own ThingSpeak Write API key, Telegram bot token and chat ID in `sketch.ino`.
3. Press Play.

## Reference
S. Datta and S. Paneerselvam, "IoT Based Smart Indoor Plant Health Monitoring System Using FreeRTOS on ESP32 Using Wi-Fi Communication," ICISC 2025.

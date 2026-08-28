# ChemSafe-Sense: Laboratory-Scale Liquid Leak Detection & Real-Time Alert System

An industrial/laboratory-grade IoT safety prototype engineered to detect abnormal chemical spills, track container integrity, monitor environmental indicators, trigger local multi-frequency acoustic sirens, and dispatch instant wireless alerts with precise location tagging and SDS neutralization intelligence.

---

## 🌟 Key Chemistry & Engineering Highlights

### 1. Key Chemistry Parameters Monitored
- **Abnormal Liquid Presence**: Redundant detection using high-sensitivity conductive grid sensors (for polar/ionic aqueous acids and bases like $\text{H}_2\text{SO}_4$, $\text{HCl}$, $\text{NaOH}$) coupled with optical refraction prism sensors (immune to conductivity variations, detecting non-polar volatile organic solvents like Acetone, Toluene, Hexane).
- **Precise Location Tagging**: Hardware Zone ID + Lab Room Number + Spatial Bench Coordinates + Fume Hood Index embedded into every telemetry packet.
- **Container Integrity & Depletion**: Ultrasonic non-contact surface echo distance measurement detecting sudden vessel rupture or rapid drainage, combined with an omnidirectional tilt switch to detect knocked-over reagent bottles.
- **Environmental Indicators**: Ambient temperature (°C), Relative Humidity (% RH), and Volatile Organic Compound (VOC) vapor accumulation for exothermic runaway detection.
- **Chemical SDS & Neutralization Intelligence**: Automated hazard cross-referencing (NFPA 704 ratings, required PPE, neutralizing agents, and incompatible chemicals).

### 2. Engineering & Technology Stack
- **Microcontroller Firmware**: ESP32 C++/Arduino with FreeRTOS dual-core multitasking:
  - **Core 0 (200 Hz)**: Sub-millisecond sensor acquisition, debouncing, and multi-frequency PWM piezo buzzer siren generation.
  - **Core 1 (0.5 Hz)**: Resilient WiFi/MQTT telemetry, JSON serialization, and SSD1306 OLED UI rendering.
- **Backend & Dispatch Engine**: Python FastAPI, SQLite (async SQLAlchemy), WebSockets telemetry hub, and multi-channel notification dispatcher (Email/SMTP, Webhooks, Telegram Bot, SMS stub).
- **Interactive Control Center (Frontend)**: Real-time 2D spatial lab workbench matrix, Chart.js telemetry trends, built-in procedural Web Audio API alarm synthesizer (no external audio files needed), and virtual hardware simulator controls.

---

## 📁 Repository Structure

```
├── backend/
│   ├── app.py                     # FastAPI REST API, WebSockets Hub & Static Server
│   ├── config.py                  # Safety thresholds, MQTT topics & notification settings
│   ├── database.py                # SQLAlchemy async models for nodes, containers, incidents
│   ├── alert_dispatcher.py        # Multi-channel notification engine (WS, Email, Webhooks, Telegram)
│   ├── chemical_matrix.py         # Chemical hazard database & neutralization protocols
│   ├── mqtt_handler.py            # MQTT subscriber/publisher bridge with graceful fallback
│   ├── simulator.py               # Virtual hardware & chemical spill physics simulator
│   └── requirements.txt           # Python backend dependencies
├── firmware/
│   ├── esp32_firmware/
│   │   ├── esp32_firmware.ino     # FreeRTOS ESP32 dual-core Arduino/C++ firmware
│   │   ├── config.h               # Hardware pinout, WiFi/MQTT settings, calibration thresholds
│   │   ├── sensors.h              # Sensor drivers & actuator headers
│   │   └── sensors.cpp            # Ultrasonic timing, ADC calibration, siren PWM state machine
│   └── wokwi/
│       ├── diagram.json           # Wokwi online circuit simulator configuration
│       └── README.md              # Simulation instructions
├── frontend/
│   ├── index.html                 # Laboratory Safety Control Center UI
│   ├── app.js                     # Real-time WebSocket manager, Chart.js trends & triage logic
│   ├── styles.css                 # Dark glassmorphism theme, emergency strobes, NFPA diamonds
│   └── audio_alarm.js             # Web Audio API procedural emergency siren synthesizer
├── docs/
│   ├── HARDWARE_SCHEMATIC.md      # Circuit schematics, pinout mapping & voltage dividers
│   ├── BILL_OF_MATERIALS.md      # Detailed BOM with component ratings and costs
│   ├── CHEMICAL_SAFETY_MANUAL.md  # Sensor chemical compatibility & spill neutralization SOPs
│   └── API_DOCUMENTATION.md      # REST API & MQTT payload specifications
├── tests/
│   ├── test_backend.py            # Pytest test suite for APIs and incident workflows
│   └── test_chemical_matrix.py    # Pytest unit tests for chemical lookup & sensor physics
├── README.md                      # Master documentation
└── run_system.py                  # One-click system launcher
```

---

## 🚀 Quickstart Guide

### 1. Launch the Complete System (One Command)
Run the master launcher script. It verifies/installs dependencies, boots the backend server and virtual hardware simulator, and opens the Web Control Center:

```bash
python run_system.py
```

Open your browser to: **`http://127.0.0.1:8000/`**

### 2. Run Automated Test Suite
Verify backend APIs, telemetry ingestion, incident generation, and chemical matrices:

```bash
pytest tests/ -v
```

---

## 🔬 Interactive Testing with the Built-In Simulator
The system includes a virtual hardware simulator that generates realistic sensor telemetry for three laboratory stations:
1. **Bench 01 (Zone A)**: Corrosive Acids ($98\%\ \text{H}_2\text{SO}_4$).
2. **Bench 02 (Zone B)**: Flammable Organics (Acetone).
3. **Bench 03 (Zone C)**: Caustic Bases ($10\text{M}\ \text{NaOH}$).

### How to Test:
1. Open the web dashboard.
2. In the **Hardware & Spill Simulator** panel on the right, click **"Simulate Spill"** on **Bench 01**.
3. **Observe the Instant Alert Chain**:
   - The secondary tray resistance drops to $\sim 2\,\text{k}\Omega$ and ADC saturates.
   - The 2D Floor Plan node flashes in glowing red.
   - The browser triggers the **Web Audio procedural emergency siren**.
   - An active emergency banner displays the incident ID, location (`Lab-104, Zone A, Bench 01`), and specific neutralizing instructions: *"Sodium Bicarbonate slurry. DANGER: Water reaction is exothermic."*
   - Multi-channel alerts (Email, Webhook, Telegram) are dispatched asynchronously.
4. Click **"Acknowledge & Triage"** to silence the audible siren and log the responder.
5. Click **"Mark Neutralized & Resolved"** to restore the station to clean, dry operational status.

---

## ⚡ Hardware Pinout Reference (ESP32 DevKit V1)

| Peripheral Component | ESP32 GPIO | Signal Type | Function |
|:---|:---|:---|:---|
| **Conductive Tray Probe** | `GPIO 34` | Analog (ADC1_CH6) | Continuous resistance measurement ($0-3.3\text{V}$) |
| **Optical Refraction Sensor** | `GPIO 32` | Digital Input | Refractive index liquid level trip (Active LOW) |
| **Ultrasonic HC-SR04 Trigger** | `GPIO 5` | Digital Output | $10\,\mu\text{s}$ Trigger pulse |
| **Ultrasonic HC-SR04 Echo** | `GPIO 18` | Digital Input | Container level acoustic echo ($1\text{k}\Omega/2\text{k}\Omega$ divider) |
| **Container Tilt Switch** | `GPIO 19` | Digital Input (Pullup) | Knocked-over bottle detection (Active LOW) |
| **DHT22 Sensor** | `GPIO 23` | Digital | Ambient temperature & relative humidity |
| **SSD1306 OLED (I2C SDA)** | `GPIO 21` | I2C Data | Local visual display |
| **SSD1306 OLED (I2C SCL)** | `GPIO 22` | I2C Clock | Local visual display |
| **Alarm Buzzer Driver** | `GPIO 25` | PWM (LEDC) | Multi-frequency dual-sweep acoustic siren |
| **RGB Status LED (R, G, B)** | `GPIO 26, 27, 14`| PWM Outputs | Visual state beacon (Green=Safe, Amber=Warn, Red=Critical) |
| **Mute / Test Button** | `GPIO 0` | Digital Input (Pullup) | Local hardware silence button |

---

## 🛡️ Sensor Chemical Compatibility Highlights
- **Conductive Probes (Gold ENIG PCB / 316L SS)**: Highly effective for ionic aqueous solutions ($98\%\ \text{H}_2\text{SO}_4$, $37\%\ \text{HCl}$, $10\text{M}\ \text{NaOH}$). Avoid bare copper.
- **Optical Quartz Prism**: Highly effective for dielectric non-polar solvents (Acetone, Toluene, Hexane) that do not conduct electricity.
- **Ultrasonic Echo**: Non-contact acoustic measurement immune to internal reagent corrosiveness.

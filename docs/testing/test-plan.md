# MeshWatch – Test Plan

## 1. Objective

The objective of this test plan is to identify potential failures in the MeshWatch components and their communication boundaries

## 2. Architecture

The MeshWatch architecture consists of five main
components:

1. Simulated IoT Devices / Sensors
2. Node Communication
3. Data Storage
4. FastAPI
5. Web Dashboard

### 2.1 Architecture Overview

Simulated IoT Devices / Sensors
    |
    | Boundary 1
    v
Node Communication
    |
    | Boundary 2
    v
Data Storage
    |
    | Boundary 3
    v
FastAPI
    |
    | Boundary 4
    v
Web Dashboard

### 2.2 Component Description

- **Simulated IoT Devices / Sensors:** Generate environmental
  measurements such as temperature, humidity and light.

- **Node Communication:** Enables communication and data
  exchange between nodes.

- **Data Storage:** Stores sensor measurements and makes
  historical data available.

- **FastAPI:** Provides access to sensor measurements and
  node information through API endpoints.

- **Web Dashboard:** Displays current and historical sensor
  measurements to the user.

### 2.3 Testing Boundaries

- **Boundary 1:** Sensor data transmission to node communication.
- **Boundary 2:** Saving received sensor data to storage.
- **Boundary 3:** Retrieving stored sensor data through FastAPI.
- **Boundary 4:** Data exchange between FastAPI and the web dashboard.

## 3. Test Planning

| Component / Boundary | What could break? | Test level |
|---|---|---|
| Simulated IoT Devices / Sensors | Incorrect sensor values | Unit |
| Node Communication | Incorrect processing of sensor data | Unit |
| Simulated Sensors to Node Communication | Incorrect data format | Contract |
| Node Communication to Data Storage | Data cannot be stored correctly | Integration |
| Data Storage to FastAPI | Stored data cannot be retrieved | Integration |
| FastAPI to Web Dashboard | Incorrect API response format | Contract |
| Complete System | Sensor data is not displayed correctly | End-to-end |
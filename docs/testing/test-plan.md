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

| Component / Boundary | What could break? | Test level | Issue |
|---|---|---|---|
| Simulated IoT Devices / Sensors | Incorrect sensor values | Unit | #69 |
| Sensor simulator humidity | Generated humidity does not respect the 30–80% limits | Unit | #76 |
| Node Communication | Incorrect processing of sensor data | Unit | #69 |
| Simulated Sensors to Node Communication | Incorrect data format | Contract | #71 |
| Sensor reading timestamp | A reading with an invalid timestamp is accepted | Contract | #80 |
| Node Communication to Data Storage | Data cannot be stored correctly | Integration | #70 |
| Device status storage | An updated device status is lost or stored alongside the previous status | Integration | #78 |
| Data Storage to FastAPI | Stored data cannot be retrieved | Integration | #70 |
| FastAPI to Web Dashboard | Incorrect API response format | Contract | #71 |
| Complete System | Sensor data is not displayed correctly | End-to-end | #72 |

## 4. Target Test Pyramid

| Test level | Target number of tests |
|---|---:|
| Unit | 10 |
| Integration | 5 |
| Contract | 5 |
| End-to-end | 1 |

## 5. Test Execution

All tests in the root test directory can be executed using one command:

`python -m pytest tests/`

Individual test levels can be executed using:

- Unit: `python -m pytest tests/unit/`
- Integration: `python -m pytest tests/integration/`
- Contract: `python -m pytest tests/contract/`
- End-to-end: `python -m pytest tests/e2e/`

## 6. Contract Management

The shared telemetry contract is defined in `contracts/telemetry-v1.json`.

Changes to the contract must be agreed upon by the provider and consumer team members and communicated through a GitHub pull request.
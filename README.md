# Nearest Neighbour — Ride-Sharing Simulation

**Course:** Computer Science Programming Assignment  
**Institution:** University of Toronto  
**Language:** Python  
**Key Concepts:** Object-Oriented Programming, Discrete-Event Simulation, Priority Queues, Nearest-Neighbour Selection

## Project Overview

This project implements a discrete-event simulation of a ride-sharing service. It models interactions between drivers and riders, including ride requests, driver assignments, cancellations, pickups, and drop-offs.

The simulation uses a nearest-neighbour strategy to assign available drivers to riders based on estimated travel time.

## Key Features

- **Nearest-Driver Matching:** Selects an available driver based on travel time to a rider's pickup location.
- **Ride Request Management:** Maintains a waiting list when no drivers are available.
- **Event-Driven Simulation:** Processes events chronologically using a priority queue.
- **Ride Cancellation:** Handles cancellations for riders awaiting pickup.
- **Driver and Rider Tracking:** Maintains locations, availability, and ride status throughout the simulation.
- **Performance Monitoring:** Records simulation activities and calculates summary statistics.

## Technical Implementation

### Nearest-Neighbour Algorithm

The `Dispatcher` class evaluates available drivers and compares their estimated travel times to a rider's origin.

This provides a proximity-based assignment strategy rather than selecting drivers arbitrarily.

### Discrete-Event Simulation

The `Simulation` class manages a priority queue of timestamped events.

The event hierarchy includes:

- `RiderRequest`
- `DriverRequest`
- `Cancellation`
- `Pickup`
- `Dropoff`

Each event updates the simulation state and may generate subsequent events.

### Object-Oriented Architecture

The project separates responsibilities across modules:

- `dispatcher.py` — Rider-driver matching and request management.
- `driver.py` and `rider.py` — Participant state and behaviour.
- `location.py` — Spatial representation and distance calculations.
- `event.py` — Simulation events and their execution.
- `simulation.py` — Event scheduling and simulation execution.
- `container.py` — Priority queue implementation.
- `monitor.py` — Activity tracking and performance reporting.

## Performance Metrics

The simulation computes three summary metrics:

- **Average rider wait time:** Time between requesting a ride and pickup.
- **Average driver ride distance:** Distance travelled while transporting riders.
- **Average driver total distance:** Total distance travelled, including travel to pickups.

## Testing

The repository includes test cases using `pytest`, along with examples and doctests in the source files.

## Skills Demonstrated

- Python programming and modular software design
- Object-oriented programming
- Nearest-neighbour algorithms
- Priority queues and event scheduling
- Discrete-event simulation
- Data structures and state management
- Performance metric computation
- Automated testing

## Repository Structure

```text
nearest-neighbour/
├── container.py
├── dispatcher.py
├── driver.py
├── rider.py
├── location.py
├── event.py
├── simulation.py
├── monitor.py
├── a1_tests.py
├── events.txt
└── extra_events
```

The repository also contains alternate development versions of several Python modules.

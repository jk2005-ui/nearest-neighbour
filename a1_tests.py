import pytest
from _simulation_2 import Simulation
from event import RiderRequest, DriverRequest, Rider, Driver, Location

def test_simulation_run_case_1():
    event_list_1 = [
        RiderRequest(1, Rider('Z', 15, Location(1,1), Location(6,6))),
        DriverRequest(10, Driver('Y', Location(3,3), 2))
    ]
    simulation_1 = Simulation()
    result = simulation_1.run(event_list_1)
    expected = {
        'rider_wait_time': 11.0,
        'driver_ride_distance': 10.0,
        'driver_total_distance': 14.0
    }
    assert result == expected, f"Expected {expected}, but got {result}"

def test_simulation_run_case_2():
    event_list_2 = [
        DriverRequest(0, Driver('A', Location(1,1), 1)),
        DriverRequest(0, Driver('B', Location(1,2), 1)),
        RiderRequest(0, Rider('A2', 10, Location(1,1), Location(5,5))),
        RiderRequest(10, Rider('B2', 15, Location(4,2), Location(1,5)))
    ]
    simulation_2 = Simulation()
    result = simulation_2.run(event_list_2)
    expected = {
        'driver_ride_distance': 7.0,
        'driver_total_distance': 8.5,
        'rider_wait_time': 1.5
    }
    assert result == expected, f"Expected {expected}, but got {result}"

if __name__ == "__main__":
    pytest.main()

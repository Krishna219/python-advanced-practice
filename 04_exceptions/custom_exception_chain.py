class InvalidBatteryCapacityError(Exception):
    pass


def calculate_range(capacity, efficiency):
    try:
        capacity = float(capacity)
        efficiency = float(efficiency)

    except ValueError as error:
        raise InvalidBatteryCapacityError("Battery inputs must be numeric") from error

    if capacity <= 0:
        raise InvalidBatteryCapacityError("Battery capacity must be positive")

    if efficiency <= 0:
        raise ValueError("Efficiency must be positive")

    return capacity * efficiency


try:
    estimated_range = calculate_range("sixty", 6)
    print(f"Estimated range: {estimated_range} km")

except InvalidBatteryCapacityError as error:
    print(f"Input validation failed: {error}")

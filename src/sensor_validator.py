def validate_temperature(reading):
    """
    Validate temperature sensor reading.

    Operating range: -40C to 85C
    """

    if -40 <= reading <= 85:
        return "PASS"

    return "FAIL"


if __name__ == "__main__":

    test_readings = [25, 45, 95, -50]

    for reading in test_readings:
        result = validate_temperature(reading)

        print(f"Temperature: {reading}C | Result: {result}")
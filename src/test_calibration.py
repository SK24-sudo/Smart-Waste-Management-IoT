# Smart Waste Management
# Step 10: Ultrasonic Sensor Calibration Testing

BIN_DEPTH_CM = 30.0

def calculate_fill_level(distance_cm):
    fill_level = ((BIN_DEPTH_CM - distance_cm) / BIN_DEPTH_CM) * 100
    return max(0, min(100, fill_level))


# Reference calibration test cases
test_cases = [
    (30.0, 0.0),
    (22.5, 25.0),
    (15.0, 50.0),
    (7.5, 75.0),
    (0.0, 100.0)
]

print("\nSMART WASTE MANAGEMENT")
print("ULTRASONIC CALIBRATION TEST")
print("-" * 45)

passed = 0
failed = 0

for distance, expected in test_cases:

    actual = calculate_fill_level(distance)

    if abs(actual - expected) < 0.01:
        print(
            f"PASS | Distance: {distance} cm | "
            f"Expected: {expected}% | Actual: {actual:.1f}%"
        )
        passed += 1

    else:
        print(
            f"FAIL | Distance: {distance} cm | "
            f"Expected: {expected}% | Actual: {actual:.1f}%"
        )
        failed += 1

print("-" * 45)
print(f"Total Tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if failed == 0:
    print("\nCALIBRATION LOGIC: ALL TESTS PASSED!")
else:
    print("\nCALIBRATION LOGIC: TESTING FAILED!")
# Smart Waste Management
# Step 10: Alert System Validation

def get_bin_status(level):

    if level >= 80:
        return "CRITICAL"
    elif level >= 60:
        return "WARNING"
    elif level >= 40:
        return "MODERATE"
    else:
        return "NORMAL"


test_cases = [
    (10, "NORMAL"),
    (40, "MODERATE"),
    (60, "WARNING"),
    (80, "CRITICAL"),
    (100, "CRITICAL")
]

print("\nSMART WASTE MANAGEMENT")
print("ALERT THRESHOLD TESTING")
print("-" * 45)

passed = 0
failed = 0

for level, expected in test_cases:

    actual = get_bin_status(level)

    if actual == expected:
        print(f"PASS | Fill: {level}% | Status: {actual}")
        passed += 1
    else:
        print(f"FAIL | Fill: {level}% | Expected: {expected}")
        failed += 1

print("-" * 45)
print(f"Total Tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if failed == 0:
    print("\nALERT THRESHOLD TESTING: ALL TESTS PASSED!")
import json
import unittest
import datetime

# Data is written here directly
# so I don't need separate json files (json is basically just a way of storing stuff)

# First data format
jsonData1 = {
    "deviceID": "dh28dslkja",
    "deviceType": "LaserCutter",
    "timestamp": 1624445837783,
    "location": "japan/tokyo/keiyō-industrial-zone/daikibo-factory-meiyo/section-1",
    "operationStatus": "healthy",
    "temp": 22
}

# Second data format
jsonData2 = {
    "device": {
        "id": "dh28dslkja",
        "type": "LaserCutter"
    },
    "timestamp": "2021-06-23T10:57:17.783Z",
    "country": "japan",
    "city": "tokyo",
    "area": "keiyō-industrial-zone",
    "factory": "daikibo-factory-meiyo",
    "section": "section-1",
    "data": {
        "status": "healthy",
        "temperature": 22
    }
}

# Final format that both inputs should become
jsonExpectedResult = {
    "device": {
        "id": "dh28dslkja",
        "type": "LaserCutter"
    },
    "timestamp": "2021-06-23T10:57:17.783Z",
    "country": "japan",
    "city": "tokyo",
    "area": "keiyō-industrial-zone",
    "factory": "daikibo-factory-meiyo",
    "section": "section-1",
    "data": {
        "status": "healthy",
        "temperature": 22
    }
}


# Convert format 1 into the required format
def convertFromFormat1(jsonObject):

    # Split location into separate parts
    locationParts = jsonObject["location"].split("/")

    # Convert timestamp number into date format

    # Convert milliseconds to seconds
    ts_seconds = jsonObject["timestamp"] / 1000.0

    # Create datetime object
    dt = datetime.datetime.utcfromtimestamp(ts_seconds)

    # Change datetime into required string format
    iso_timestamp = dt.strftime('%Y-%m-%dT%H:%M:%S.') + f"{dt.microsecond // 1000:03d}Z"

    # Create the final output format
    result = {
        "device": {
            "id": jsonObject["deviceID"],           # copy id
            "type": jsonObject["deviceType"]        # copy type
        },
        "timestamp": iso_timestamp,                 # converted timestamp
        "country": locationParts[0],                # country
        "city": locationParts[1],                   # city
        "area": locationParts[2],                   # area
        "factory": locationParts[3],                # factory
        "section": locationParts[4],                # section
        "data": {
            "status": jsonObject["operationStatus"], # copy status
            "temperature": jsonObject["temp"]        # copy temperature
        }
    }

    # Return converted data
    return result


# Format 2 already matches the result format
def convertFromFormat2(jsonObject):

    # No changes needed
    return jsonObject


# Decide which converter to use
def main(jsonObject):

    # If device key is missing it means format 1

    if jsonObject.get("device") is None:
        # Convert format 1
        return convertFromFormat1(jsonObject)
    else:
        # Convert format 2
        return convertFromFormat2(jsonObject)


# Manual tests

# Count passed and failed tests
passed = 0
failed = 0

# Function to check test results
def run_test(test_name, result, expected):
    global passed, failed
    if result == expected:
        print(f"PASSED: {test_name}")
        passed += 1
    else:
        print(f"FAILED: {test_name}")
        print(f"  Expected: {expected}")
        print(f"  Got:      {result}")
        failed += 1

# Test expected result
run_test(
    "test_sanity",
    json.loads(json.dumps(jsonExpectedResult)),
    jsonExpectedResult
)

# Test format 1
run_test(
    "test_dataType1",
    main(jsonData1),
    jsonExpectedResult
)

# Test format 2
run_test(
    "test_dataType2",
    main(jsonData2),
    jsonExpectedResult
)

# Show test summary
print(f"\n----------------------------------------------------------------------")
print(f"Ran 3 tests: {passed} passed, {failed} failed")


# Unit tests
class TestSolution(unittest.TestCase):

    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult, 'Converting from Type 1 failed')

    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult, 'Converting from Type 2 failed')


if __name__ == '__main__':
    unittest.main(argv=[''], exit=False, verbosity=2)


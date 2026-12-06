# Joshua Xiong
# Module 9.2 Assignment
# 12/5/26

import json
import requests

# Correct OpenNotify endpoint for astronauts currently in space
URL = "http://api.open-notify.org/astros.json"


def jprint(obj):
    """Print a Python object as nicely formatted JSON."""
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


def main():
    # Test the connection
    response = requests.get(URL, timeout=10)
    print("Status code:", response.status_code)

    if response.status_code == 200:
        data = response.json()

        print("\nRaw response:")
        print(data)

        print("\nFormatted response:")
        jprint(data)

        print(f"\nPeople in space right now: {data['number']}")
        for person in data["people"]:
            print(f"  {person['name']} - {person['craft']}")
    else:
        print("Request failed.")


if __name__ == "__main__":
    main()

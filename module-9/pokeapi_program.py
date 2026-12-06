# Joshua Xiong
# Module 9.2 Assignment
# 12/5/26

import json
import requests

# ---------------------------------------------------------------
# Step 1: Make a request to an endpoint that doesn't exist
# (same idea as the tutorial's "this-api-doesnt-exist" example)
# ---------------------------------------------------------------
response = requests.get("https://pokeapi.co/api/v2/this-api-doesnt-exist")
print(response.status_code)

# ---------------------------------------------------------------
# Step 2: Make a GET request to the real PokeAPI endpoint
# (from https://blog.stoplight.io/just-a-simple-api)
# 200 means the request was successful
# ---------------------------------------------------------------
response = requests.get("https://pokeapi.co/api/v2/generation/?limit=2")
print(response.status_code)

# ---------------------------------------------------------------
# Step 3: Print the response with no formatting
# ---------------------------------------------------------------
print(response.json())


# ---------------------------------------------------------------
# Step 4: Print the response with the tutorial's jprint() formatting
# ---------------------------------------------------------------
# create a formatted string of the Python JSON object
def jprint(obj):
    text = json.dumps(obj, sort_keys=True, indent=4)
    print(text)


jprint(response.json())

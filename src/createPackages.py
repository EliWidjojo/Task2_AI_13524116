import json
import random

def createPackages():
    with open('data/stores.json', 'r') as file:
        stores = json.load(file)

    packages = []
    storeNames = {}

    for store in stores:
        storeNames[store["id"]] = store["location"]


    for i in range(100):
        packages.append({
            "id": i,
            "destinationID": random.choice(list(storeNames.keys())[1:]),
            "weight": random.randint(5, 100),
        })

    with open("data/packages.json", "w") as f:
        json.dump(packages, f, indent=4)

    print("Created Packages!")

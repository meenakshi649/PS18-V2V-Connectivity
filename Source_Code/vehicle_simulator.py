
import pandas as pd
import numpy as np


def simulate_vehicles():

    np.random.seed(42)

    vehicles = []

    vehicle_ids = ["V1", "V2", "V3", "V4", "V5"]

    for vehicle_id in vehicle_ids:

        vehicles.append({
            "Vehicle_ID": vehicle_id,
            "X_Position": np.random.uniform(0, 500),
            "Y_Position": np.random.uniform(0, 500),
            "Speed_kmph": np.random.uniform(10, 40),
            "Direction": np.random.choice(
                ["North", "South", "East", "West"]
            )
        })

    df = pd.DataFrame(vehicles)

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/vehicle_data.csv"
    )

    df.to_csv(output_path, index=False)

    print("V2V VEHICLE SIMULATION")
    print("------------------------------")
    print(df.to_string(index=False))
    print("\nVehicle data saved successfully:", output_path)


if __name__ == "__main__":
    simulate_vehicles()

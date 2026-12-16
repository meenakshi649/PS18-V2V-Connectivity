
import pandas as pd
import numpy as np


def simulate_vehicle_movement():

    input_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/vehicle_data.csv"
    )

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/vehicle_movement.csv"
    )

    df = pd.read_csv(input_path)

    np.random.seed(42)

    movement_records = []

    time_steps = 10
    time_interval = 5

    for _, vehicle in df.iterrows():

        x_position = vehicle["X_Position"]
        y_position = vehicle["Y_Position"]
        speed = vehicle["Speed_kmph"]

        direction = vehicle["Direction"]

        speed_mps = speed / 3.6

        for step in range(time_steps):

            if direction == "North":
                y_position += speed_mps * time_interval

            elif direction == "South":
                y_position -= speed_mps * time_interval

            elif direction == "East":
                x_position += speed_mps * time_interval

            elif direction == "West":
                x_position -= speed_mps * time_interval

            movement_records.append({
                "Vehicle_ID": vehicle["Vehicle_ID"],
                "Time_Seconds": (step + 1) * time_interval,
                "X_Position": round(x_position, 2),
                "Y_Position": round(y_position, 2),
                "Speed_kmph": round(speed, 2),
                "Direction": direction
            })

    result = pd.DataFrame(movement_records)

    result.to_csv(output_path, index=False)

    print("VEHICLE MOVEMENT SIMULATION")
    print("------------------------------")
    print(result.to_string(index=False))

    print("\nTotal Vehicles:", df.shape[0])
    print("Time Steps:", time_steps)
    print("Total Movement Records:", len(result))

    print("\nMovement data saved:", output_path)


if __name__ == "__main__":
    simulate_vehicle_movement()


import pandas as pd
import numpy as np


def simulate_dynamic_communication():

    input_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/vehicle_movement.csv"
    )

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/dynamic_v2v_communication.csv"
    )

    df = pd.read_csv(input_path)

    communication_range = 300
    communication_records = []

    for time_step in sorted(df["Time_Seconds"].unique()):

        current_data = df[df["Time_Seconds"] == time_step]

        vehicles = current_data.to_dict("records")

        for i in range(len(vehicles)):

            for j in range(i + 1, len(vehicles)):

                vehicle_1 = vehicles[i]
                vehicle_2 = vehicles[j]

                distance = np.sqrt(
                    (vehicle_1["X_Position"] -
                     vehicle_2["X_Position"]) ** 2
                    +
                    (vehicle_1["Y_Position"] -
                     vehicle_2["Y_Position"]) ** 2
                )

                status = (
                    "Connected"
                    if distance <= communication_range
                    else "Not Connected"
                )

                communication_records.append({
                    "Time_Seconds": time_step,
                    "Vehicle_1": vehicle_1["Vehicle_ID"],
                    "Vehicle_2": vehicle_2["Vehicle_ID"],
                    "Distance_m": round(distance, 2),
                    "Communication_Status": status
                })

    result = pd.DataFrame(communication_records)

    result.to_csv(output_path, index=False)

    print("DYNAMIC V2V COMMUNICATION")
    print("------------------------------")
    print(result.to_string(index=False))

    print("\nTotal Communication Checks:", len(result))
    print(
        "Successful Connections:",
        (result["Communication_Status"] == "Connected").sum()
    )
    print(
        "Failed Connections:",
        (result["Communication_Status"] == "Not Connected").sum()
    )

    print("\nDynamic communication data saved:", output_path)


if __name__ == "__main__":
    simulate_dynamic_communication()


import pandas as pd
import numpy as np


def detect_dynamic_collision_risk():

    input_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/vehicle_movement.csv"
    )

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/dynamic_collision_risk.csv"
    )

    df = pd.read_csv(input_path)

    risk_records = []

    for time_step in sorted(df["Time_Seconds"].unique()):

        current_data = df[df["Time_Seconds"] == time_step]
        vehicles = current_data.to_dict("records")

        for i in range(len(vehicles)):

            for j in range(i + 1, len(vehicles)):

                v1 = vehicles[i]
                v2 = vehicles[j]

                distance = np.sqrt(
                    (v1["X_Position"] - v2["X_Position"]) ** 2
                    +
                    (v1["Y_Position"] - v2["Y_Position"]) ** 2
                )

                if distance <= 50:
                    risk = "High"
                    warning = "DANGER"

                elif distance <= 150:
                    risk = "Medium"
                    warning = "CAUTION"

                else:
                    risk = "Low"
                    warning = "SAFE"

                risk_records.append({
                    "Time_Seconds": time_step,
                    "Vehicle_1": v1["Vehicle_ID"],
                    "Vehicle_2": v2["Vehicle_ID"],
                    "Distance_m": round(distance, 2),
                    "Risk_Level": risk,
                    "Warning": warning
                })

    result = pd.DataFrame(risk_records)

    result.to_csv(output_path, index=False)

    print("DYNAMIC COLLISION RISK DETECTION")
    print("--------------------------------")

    print(result.to_string(index=False))

    print("\nTotal Risk Evaluations:", len(result))

    print("\nRisk Level Summary:")
    print(result["Risk_Level"].value_counts())

    print("\nCollision risk data saved:", output_path)


if __name__ == "__main__":
    detect_dynamic_collision_risk()


import pandas as pd
import numpy as np


def detect_collision_risks():

    input_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/vehicle_data.csv"
    )

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/collision_risk_results.csv"
    )

    df = pd.read_csv(input_path)

    results = []

    for i in range(len(df)):

        for j in range(i + 1, len(df)):

            vehicle_a = df.iloc[i]
            vehicle_b = df.iloc[j]

            distance = np.sqrt(
                (vehicle_a["X_Position"] - vehicle_b["X_Position"]) ** 2
                +
                (vehicle_a["Y_Position"] - vehicle_b["Y_Position"]) ** 2
            )

            relative_speed = abs(
                vehicle_a["Speed_kmph"] - vehicle_b["Speed_kmph"]
            )

            if distance <= 100:
                risk = "High"
            elif distance <= 200:
                risk = "Medium"
            else:
                risk = "Low"

            results.append({
                "Vehicle_A": vehicle_a["Vehicle_ID"],
                "Vehicle_B": vehicle_b["Vehicle_ID"],
                "Distance_m": round(distance, 2),
                "Relative_Speed_kmph": round(relative_speed, 2),
                "Collision_Risk": risk
            })

    result_df = pd.DataFrame(results)

    result_df.to_csv(output_path, index=False)

    print("COLLISION RISK DETECTION")
    print("------------------------------")
    print(result_df.to_string(index=False))

    print("\nRisk Summary:")
    print(result_df["Collision_Risk"].value_counts())

    print("\nCollision risk results saved:", output_path)


if __name__ == "__main__":
    detect_collision_risks()

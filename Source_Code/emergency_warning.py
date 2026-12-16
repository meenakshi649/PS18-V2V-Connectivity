
import pandas as pd


def generate_emergency_warnings():

    input_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/collision_risk_results.csv"
    )

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/emergency_warnings.csv"
    )

    df = pd.read_csv(input_path)

    warnings = []

    for _, row in df.iterrows():

        if row["Collision_Risk"] == "High":
            message = "DANGER! Immediate vehicle separation required."
            priority = "Critical"

        elif row["Collision_Risk"] == "Medium":
            message = "CAUTION! Maintain safe distance."
            priority = "Warning"

        else:
            message = "SAFE! No immediate proximity warning."
            priority = "Normal"

        warnings.append({
            "Vehicle_A": row["Vehicle_A"],
            "Vehicle_B": row["Vehicle_B"],
            "Distance_m": row["Distance_m"],
            "Risk_Level": row["Collision_Risk"],
            "Warning_Message": message,
            "Warning_Priority": priority
        })

    result_df = pd.DataFrame(warnings)

    result_df.to_csv(output_path, index=False)

    print("V2V EMERGENCY WARNING SYSTEM")
    print("------------------------------")
    print(result_df.to_string(index=False))

    print("\nWarning Summary:")
    print(result_df["Warning_Priority"].value_counts())

    print("\nEmergency warning data saved:", output_path)


if __name__ == "__main__":
    generate_emergency_warnings()

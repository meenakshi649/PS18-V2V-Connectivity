
import pandas as pd


def generate_dynamic_emergency_warnings():

    input_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/dynamic_collision_risk.csv"
    )

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/dynamic_emergency_warnings.csv"
    )

    df = pd.read_csv(input_path)

    def generate_warning(risk):

        if risk == "High":
            return "CRITICAL ALERT - Immediate Attention Required"

        elif risk == "Medium":
            return "WARNING - Maintain Safe Distance"

        else:
            return "NORMAL - No Immediate Warning"

    df["Emergency_Message"] = df["Risk_Level"].apply(
        generate_warning
    )

    df["Alert_Status"] = df["Risk_Level"].map({
        "High": "DANGER",
        "Medium": "CAUTION",
        "Low": "SAFE"
    })

    df.to_csv(output_path, index=False)

    print("DYNAMIC EMERGENCY WARNING SYSTEM")
    print("--------------------------------")

    print(df.to_string(index=False))

    print("\nTotal Warnings Generated:", len(df))

    print("\nAlert Summary:")
    print(df["Alert_Status"].value_counts())

    print("\nEmergency warning data saved:", output_path)


if __name__ == "__main__":
    generate_dynamic_emergency_warnings()

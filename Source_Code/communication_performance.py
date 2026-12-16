
import pandas as pd


def evaluate_communication():

    vehicle_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/vehicle_data.csv"
    )

    communication_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/v2v_communication.csv"
    )

    output_path = (
        "PS 18 - V2V Off Highway Connectivity/"
        "Dataset/communication_performance.csv"
    )

    vehicles = pd.read_csv(vehicle_path)
    communications = pd.read_csv(communication_path)

    total_vehicles = len(vehicles)

    total_possible_links = (
        total_vehicles * (total_vehicles - 1) // 2
    )

    successful_links = len(communications)

    connectivity_percentage = (
        successful_links / total_possible_links * 100
        if total_possible_links > 0 else 0
    )

    if successful_links > 0:

        average_distance = communications["Distance_m"].mean()

        connected_vehicles = set(
            communications["Sender"]
        ) | set(
            communications["Receiver"]
        )

        vehicles_connected = len(connected_vehicles)

    else:
        average_distance = 0
        vehicles_connected = 0

    coverage_percentage = (
        vehicles_connected / total_vehicles * 100
        if total_vehicles > 0 else 0
    )

    metrics = {
        "Total_Vehicles": total_vehicles,
        "Possible_Communication_Links": total_possible_links,
        "Successful_Communication_Links": successful_links,
        "Connectivity_Percentage": round(connectivity_percentage, 2),
        "Average_Communication_Distance_m": round(average_distance, 2),
        "Connected_Vehicles": vehicles_connected,
        "Vehicle_Coverage_Percentage": round(coverage_percentage, 2)
    }

    result = pd.DataFrame([metrics])

    result.to_csv(output_path, index=False)

    print("V2V COMMUNICATION PERFORMANCE")
    print("------------------------------")

    for key, value in metrics.items():
        print(f"{key}: {value}")

    print("\nPerformance report saved:", output_path)


if __name__ == "__main__":
    evaluate_communication()

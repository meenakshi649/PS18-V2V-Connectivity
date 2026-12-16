
import numpy as np
import pandas as pd
import os

np.random.seed(42)

# Simulation settings
total_vehicles = 100
communication_range = 300

data = []

for i in range(total_vehicles):
    distance = np.random.uniform(20, 400)
    speed = np.random.uniform(10, 60)

    latency = np.random.uniform(5, 30) + (distance / 50)
    packet_loss = max(0, (distance / communication_range) * 10
                      + np.random.uniform(0, 3))

    packet_delivery = max(0, 100 - packet_loss)
    signal_strength = max(-100, -30 - (distance / 10))
    throughput = max(0, 50 - (distance / 10) - latency / 5)

    if distance <= communication_range and packet_delivery >= 90:
        status = "EXCELLENT"
    elif distance <= communication_range:
        status = "MODERATE"
    else:
        status = "POOR"

    data.append([
        i + 1, round(distance, 2), round(speed, 2),
        round(latency, 2), round(packet_loss, 2),
        round(packet_delivery, 2), round(signal_strength, 2),
        round(throughput, 2), status
    ])

columns = [
    "Vehicle_ID", "Distance_m", "Speed_kmph",
    "Latency_ms", "Packet_Loss_Percent",
    "Packet_Delivery_Percent", "Signal_Strength_dBm",
    "Throughput_Mbps", "Communication_Status"
]

df = pd.DataFrame(data, columns=columns)

output_folder = os.path.join("PS 18 - V2V Off Highway Connectivity", "Dataset")
os.makedirs(output_folder, exist_ok=True)

output_file = os.path.join(
    output_folder, "dynamic_communication_performance.csv"
)

df.to_csv(output_file, index=False)

print("Dynamic Communication Performance Summary")
print(df["Communication_Status"].value_counts())
print("\nAverage Latency:", round(df["Latency_ms"].mean(), 2), "ms")
print("Average Packet Delivery:",
      round(df["Packet_Delivery_Percent"].mean(), 2), "%")
print("Average Throughput:",
      round(df["Throughput_Mbps"].mean(), 2), "Mbps")
print("\nData saved successfully:", output_file)

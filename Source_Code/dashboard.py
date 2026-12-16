
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="PS18 - V2V Off-Highway Connectivity",
    page_icon="🚜",
    layout="wide"
)

st.title("🚜 V2V Off-Highway Connectivity")
st.subheader("Vehicle-to-Vehicle Communication and Safety Dashboard")

DATASET = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Dataset")


def load_data(filename):
    path = os.path.join(DATASET, filename)
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()


# Load datasets
movement = load_data("vehicle_movement.csv")
collision = load_data("dynamic_collision_risk.csv")
emergency = load_data("dynamic_emergency_warnings.csv")
communication = load_data("dynamic_communication_performance.csv")
v2v = load_data("dynamic_v2v_communication.csv")

# Sidebar
st.sidebar.title("Dashboard Navigation")
section = st.sidebar.radio(
    "Select Section",
    [
        "Overview",
        "Vehicle Movement",
        "Collision Detection",
        "Emergency Warnings",
        "Communication Performance",
        "V2V Connectivity"
    ]
)

# Overview
if section == "Overview":
    st.header("System Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Vehicles", len(movement["Vehicle_ID"].unique())
              if not movement.empty else 0)

    c2.metric("Collision Records", len(collision))

    c3.metric("Emergency Alerts", len(emergency))

    st.markdown("### Project Modules")
    st.write("""
    - Vehicle movement monitoring
    - Dynamic collision risk detection
    - Emergency warning generation
    - V2V communication performance
    - Off-highway vehicle connectivity
    """)

    if not movement.empty:
        st.markdown("### Vehicle Movement Data")
        st.dataframe(movement, use_container_width=True)

# Vehicle Movement
elif section == "Vehicle Movement":
    st.header("Vehicle Movement Monitoring")

    if not movement.empty:
        st.dataframe(movement, use_container_width=True)

        st.markdown("### Vehicle Positions")
        st.scatter_chart(
            movement,
            x="X_Position",
            y="Y_Position",
            color="Vehicle_ID"
        )

        st.markdown("### Vehicle Speeds")
        st.bar_chart(
            movement.groupby("Vehicle_ID")["Speed_kmph"].mean()
        )
    else:
        st.warning("Vehicle movement dataset not found.")

# Collision Detection
elif section == "Collision Detection":
    st.header("Dynamic Collision Detection")

    if not collision.empty:
        st.metric("Total Collision Records", len(collision))

        st.dataframe(collision, use_container_width=True)

        st.markdown("### Collision Risk Distribution")
        st.bar_chart(collision["Risk_Level"].value_counts())

        if "Distance_m" in collision.columns:
            st.markdown("### Vehicle Distance")
            st.line_chart(collision["Distance_m"])
    else:
        st.warning("Collision risk dataset not found.")

# Emergency Warnings
elif section == "Emergency Warnings":
    st.header("Dynamic Emergency Warning System")

    if not emergency.empty:
        st.metric("Total Emergency Warning Records", len(emergency))

        st.dataframe(emergency, use_container_width=True)

        st.markdown("### Risk Level Distribution")
        st.bar_chart(emergency["Risk_Level"].value_counts())

        st.markdown("### Alert Status")
        st.bar_chart(emergency["Alert_Status"].value_counts())

    else:
        st.warning("Emergency warning dataset not found.")

# Communication Performance
elif section == "Communication Performance":
    st.header("V2V Communication Performance")

    if not communication.empty:
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Latency",
            f"{communication['Latency_ms'].mean():.2f} ms"
        )

        col2.metric(
            "Packet Delivery",
            f"{communication['Packet_Delivery_Percent'].mean():.2f}%"
        )

        col3.metric(
            "Average Throughput",
            f"{communication['Throughput_Mbps'].mean():.2f} Mbps"
        )

        st.markdown("### Communication Records")
        st.dataframe(communication, use_container_width=True)

        st.markdown("### Communication Status")
        st.bar_chart(
            communication["Communication_Status"].value_counts()
        )

        st.markdown("### Latency by Vehicle")
        st.bar_chart(
            communication.set_index("Vehicle_ID")["Latency_ms"]
        )

    else:
        st.warning("Communication performance dataset not found.")

# V2V Connectivity
elif section == "V2V Connectivity":
    st.header("Vehicle-to-Vehicle Connectivity")

    if not v2v.empty:
        st.metric("Total Communication Records", len(v2v))

        st.dataframe(v2v, use_container_width=True)

        st.markdown("### Communication Status Distribution")
        st.bar_chart(v2v["Communication_Status"].value_counts())

        st.markdown("### Communication Distance")
        st.line_chart(v2v["Distance_m"])

    else:
        st.warning("V2V communication dataset not found.")

st.divider()
st.caption("PS18 - V2V Off-Highway Connectivity | WHY YZ Internship 2026")

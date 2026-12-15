
import streamlit as st

st.set_page_config(
    page_title="SWIMPACE",
    page_icon="🏊",
    layout="centered"
)

st.title("🏊 SWIMPACE")
st.caption("Swimming Performance Calculator")

st.divider()

st.subheader("Race Information")

swim = st.selectbox(
    "What stroke?",
    ["Freestyle", "Backstroke", "Breaststroke", "Butterfly", "Individual Medley"]
)

length = st.selectbox(
    "Race distance (meters)",
    [50, 100, 200, 400, 800, 1500]
)

pool = st.selectbox(
    "Pool size",
    [25, 50]
)

st.divider()

st.subheader("Your Target")

target_minutes = st.number_input(
    "Target time - minutes",
    min_value=0,
    max_value=99,
    value=1
)

target_seconds = st.number_input(
    "Target time - seconds",
    min_value=0.0,
    max_value=59.99,
    value=10.0,
    step=0.01
)

st.subheader("Your Current Time")

current_minutes = st.number_input(
    "Current time - minutes",
    min_value=0,
    max_value=99,
    value=1,
    key="current_min"
)

current_seconds = st.number_input(
    "Current time - seconds",
    min_value=0.0,
    max_value=59.99,
    value=15.0,
    step=0.01,
    key="current_sec"
)

if st.button("CALCULATE MY PACE", use_container_width=True):

    target_time = target_minutes * 60 + target_seconds
    current_time = current_minutes * 60 + current_seconds

    laps = length / pool

    target_pace = target_time / laps
    current_pace = current_time / laps

    difference = current_pace - target_pace

    st.divider()
    st.subheader("Your Results")

    st.metric("Target pace per pool length",
              f"{target_pace:.2f} seconds")

    st.metric("Current average pace",
              f"{current_pace:.2f} seconds")

    if difference > 0:
        st.success(
            f"You need to improve by {difference:.2f} "
            "seconds per pool length on average!"
        )
    elif difference < 0:
        st.info(
            f"You're already {abs(difference):.2f} "
            "seconds ahead of your target per length!"
        )
    else:
        st.success("You're exactly on your target pace!")

    st.caption(f"Race: {length}m | Pool: {pool}m | Stroke: {swim}")

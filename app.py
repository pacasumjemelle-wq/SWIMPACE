
import streamlit as st

st.set_page_config(
    page_title="SWIMPACE",
    page_icon="🏊",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(160deg, #061629, #0B223D);
    color: #F1F7FF;
}

.block-container {
    max-width: 650px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    color: #F1F7FF !important;
}

h1 {
    text-align: center;
    font-size: 3rem !important;
    font-weight: 900 !important;
    letter-spacing: 3px;
}

.subtitle {
    text-align: center;
    color: #55DDF5 !important;
    margin-bottom: 30px;
}

div[data-testid="stMetric"] {
    background: #102E4C;
    border: 1px solid #1D5274;
    padding: 18px;
    border-radius: 16px;
}

div[data-testid="stMetricValue"] {
    color: #55DDF5 !important;
}

.stButton button {
    background: #16BFD6;
    color: #061629;
    border: none;
    border-radius: 12px;
    font-weight: 900;
    min-height: 3rem;
}

.stButton button:hover {
    background: #65E8F5;
    color: #061629;
    border: none;
}

hr {
    border-color: #1D5274;
}
</style>
""", unsafe_allow_html=True)

st.title("SWIMPACE")
st.markdown(
    '<p class="subtitle">SWIMMING PERFORMANCE CALCULATOR</p>',
    unsafe_allow_html=True
)

st.divider()

st.subheader("🏊 RACE INFORMATION")

swim = st.selectbox(
    "Swimming stroke",
    ["Freestyle", "Backstroke", "Breaststroke",
     "Butterfly", "Individual Medley"]
)

length = st.selectbox(
    "Race distance",
    [50, 100, 200, 400, 800, 1500]
)

pool = st.selectbox(
    "Pool size",
    [25, 50]
)

st.divider()

st.subheader("🎯 TARGET TIME")

target_minutes = st.number_input(
    "Target minutes",
    min_value=0,
    max_value=99,
    value=1
)

target_seconds = st.number_input(
    "Target seconds",
    min_value=0.0,
    max_value=59.99,
    value=10.0,
    step=0.01
)

st.subheader("⏱️ CURRENT TIME")

current_minutes = st.number_input(
    "Current minutes",
    min_value=0,
    max_value=99,
    value=1,
    key="current_min"
)

current_seconds = st.number_input(
    "Current seconds",
    min_value=0.0,
    max_value=59.99,
    value=15.0,
    step=0.01,
    key="current_sec"
)

st.divider()

if st.button("CALCULATE MY PACE", use_container_width=True):

    target_time = target_minutes * 60 + target_seconds
    current_time = current_minutes * 60 + current_seconds

    if target_time <= 0 or current_time <= 0:
        st.error("Please enter a time greater than zero.")

    else:
        lengths = length / pool

        target_pace = target_time / lengths
        current_pace = current_time / lengths
        difference = current_pace - target_pace

        st.divider()
        st.subheader("YOUR RESULTS")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Target pace",
                f"{target_pace:.2f}s"
            )

        with col2:
            st.metric(
                "Current pace",
                f"{current_pace:.2f}s"
            )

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

        st.caption(
            f"{length}m race | {pool}m pool | {swim}"
        )

st.divider()

st.markdown(
    '<p class="subtitle">SWIMPACE • TRAIN SMARTER. SWIM FASTER.</p>',
    unsafe_allow_html=True
)

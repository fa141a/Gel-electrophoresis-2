import streamlit as st
import numpy as np
from simulation import simulate_migration
from utils import plot_gel

st.set_page_config(page_title="Virtual Gel Electrophoresis Lab")

st.title("🧬 Virtual Gel Electrophoresis Lab")

st.markdown("Simulate DNA separation based on fragment size!")

# User input
st.sidebar.header("Experiment Controls")

num_fragments = st.sidebar.slider("Number of DNA fragments", 2, 10, 5)

fragments = []
for i in range(num_fragments):
    size = st.sidebar.number_input(f"Fragment {i+1} size (bp)", 100, 10000, 500*(i+1))
    fragments.append(size)

voltage = st.sidebar.slider("Voltage (V)", 50, 200, 100)
time = st.sidebar.slider("Run Time (min)", 10, 120, 60)

# Run simulation
if st.button("Run Experiment"):
    fragments = np.array(fragments)

    distances = simulate_migration(fragments, voltage, time)

    st.subheader("📊 Results")
    fig = plot_gel(fragments, distances)
    st.pyplot(fig)

    st.success("Experiment completed successfully!")
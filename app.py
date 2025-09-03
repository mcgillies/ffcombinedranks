import pandas as pd
import streamlit as st

# Load your DataFrame (replace with your actual loading code)
ranks_sorted = pd.read_csv('consolidated_player_rankings.csv')

st.title("Player Rankings Explorer")
st.dataframe(ranks_sorted)
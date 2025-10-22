import streamlit as st
import time

st.title("Musical App 🎵")
st.write("Click the buttons to play sounds!")

if st.button("Play Note 1"):
    st.write("♪ Do ♪")
    time.sleep(1)
    st.write("♪ Done ♪")

if st.button("Play Note 2"):
    st.write("♪ Re ♪")
    time.sleep(1)
    st.write("♪ Done ♪")

if st.button("Play Note 3"):
    st.write("♪ Mi ♪")
    time.sleep(1)
    st.write("♪ Done ♪")

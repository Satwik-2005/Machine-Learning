import streamlit as st


@st.dialog("Flower Info")
def show_popup():
    st.write("Iris Setosa has the smallest petals!")
    
    if st.button("Close"):
        st.rerun()


if st.button("Click for Tip"):
    show_popup()

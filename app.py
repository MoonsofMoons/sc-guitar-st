import streamlit as st

st.title("My App")

# Example: simple text input/output
user_input = st.text_input("Enter something:")
if st.button("Process"):
    result = user_input.upper()  # Replace with your logic
    st.write(f"Result: {result}")

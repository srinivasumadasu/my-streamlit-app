import streamlit as st


st.set_page_config(page_title='🧮 Agentic Calculator', layout='wide')
 
st.title("🧮 Calculator")
st.markdown("Enter two numbers, select an operation, and hit **Calculate**.")
 
col1, col2 = st.columns(2)
 
with col1:
    num1 = st.number_input("First number", format="%g", key="num1")
 
with col2:
    num2 = st.number_input("Second number", format="%g", key="num2")
 
operation = st.selectbox(
    "Select operation",
    options=["Addition (+)", "Subtraction (−)", "Multiplication (×)", "Division (÷)"]
)
 
if st.button("Calculate", type="primary", use_container_width=True):
    if operation == "Addition (+)":
        result = num1 + num2
        symbol = "+"
    elif operation == "Subtraction (−)":
        result = num1 - num2
        symbol = "−"
    elif operation == "Multiplication (×)":
        result = num1 * num2
        symbol = "×"
    elif operation == "Division (÷)":
        if num2 == 0:
            st.error("⚠️ Cannot divide by zero. Please enter a non-zero second number.")
            st.stop()
        result = num1 / num2
        symbol = "÷"
 
    st.success(f"**Result:** {num1:g} {symbol} {num2:g} = **{result:g}**")

import streamlit as st

st.title("Simple Calculator")

num1 = st.number_input("Enter First Number", value=0.0)
operator = st.selectbox("Select Operator", ["+", "-", "*", "/"])
num2 = st.number_input("Enter Second Number", value=0.0)

if st.button("Calculate"):
    if operator == "+":
        result = num1 + num2
        st.success(f"Result: {result}")

    elif operator == "-":
        result = num1 - num2
        st.success(f"Result: {result}")

    elif operator == "*":
        result = num1 * num2
        st.success(f"Result: {result}")

    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
            st.success(f"Result: {result}")
        else:
            st.error("Cannot divide by zero ❌")

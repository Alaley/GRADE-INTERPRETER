import streamlit as st

# App title
st.title("📚 Examination Results Interpreter")

# Ask for score input
score = st.number_input("Enter score:", min_value=0, max_value=100, value=75)

# Grade calculation logic
def calculate_grade(score):
    if score <= 100:
        if score < 60:
            return "F"
        elif score < 70:
            return "D"
        elif score < 80:
            return "C"
        elif score < 90:
            return "B"
        else:
            return "A"
    else:
        return None

# Button to calculate grade
if st.button("Get Grade"):
    grade = calculate_grade(score)
    if grade:
        st.success(f"Grade: {grade}")
    else:
        st.error("Invalid Score. Please enter a value between 0 and 100.")

import streamlit as st

# --- APP CONFIGURATION ---
st.set_page_config(page_title="Mechanical Calculator", layout="centered")

# --- STUDENT DETAILS (MANDATORY) ---
st.sidebar.markdown("### Student Profile")
st.sidebar.markdown("**Name:** [Your Full Name]")
st.sidebar.markdown("**Roll No:** [Your Roll Number]")
st.sidebar.markdown("---")

st.title("⚙️ Mechanical Unit & Density App")

# --- UNIT CONVERTER ---
st.header("1. Mechanical Unit Converter")
col1, col2, col3 = st.columns(3)

with col1:
    value = st.number_input("Enter Value", value=1.0)
with col2:
    unit_type = st.selectbox("Category", ["Length", "Pressure", "Force"])
with col3:
    if unit_type == "Length":
        from_u = st.selectbox("From", ["mm", "m", "inch", "ft"])
        to_u = st.selectbox("To", ["mm", "m", "inch", "ft"])
        # Simple conversion logic
        factors = {"mm": 0.001, "m": 1.0, "inch": 0.0254, "ft": 0.3048}
        result = value * factors[from_u] / factors[to_u]
    elif unit_type == "Pressure":
        from_u = st.selectbox("From", ["Pa", "kPa", "MPa", "psi"])
        to_u = st.selectbox("To", ["Pa", "kPa", "MPa", "psi"])
        # Example conversions
        result = "Pressure calc" # Placeholder
    else:
        result = 0.0

st.success(f"Converted Value: {result} {to_u}")

# --- DENSITY CHECKER ---
st.header("2. Material Density Checker")
materials = {
    "Aluminum": 2700,
    "Steel": 7850,
    "Copper": 8960,
    "Titanium": 4500
}
selected_mat = st.selectbox("Select Material", list(materials.keys()))
density = materials[selected_mat]
st.write(f"The density of **{selected_mat}** is **{density} $kg/m^3$**.")

# --- FOOTER ---
st.markdown("---")
st.caption("Developed by [Your Name] - Mechanical Converter App")

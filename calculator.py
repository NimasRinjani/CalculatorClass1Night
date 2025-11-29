import streamlit as st

st.title("Kalkulator Sederhana")

# Input angka
num1 = st.number_input("Angka pertama", value=0.0, format="%.10g")
num2 = st.number_input("Angka kedua", value=0.0, format="%.10g")

# Pilih operasi
operation = st.selectbox(
    "Pilih operasi",
    ("Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)")
)

# Tombol hitung
if st.button("Hitung"):
    if operation == "Tambah (+)":
        result = num1 + num2
    elif operation == "Kurang (-)":
        result = num1 - num2
    elif operation == "Kali (×)":
        result = num1 * num2
    elif operation == "Bagi (÷)":
        if num2 == 0:
            st.error("Error: Pembagian dengan nol tidak diperbolehkan.")
            result = None
        else:
            result = num1 / num2

    if result is not None:
        st.success(f"Hasil: {result}")
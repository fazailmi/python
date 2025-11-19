import streamlit as st

def hitung_kecepatan(jarak_km, waktu_jam):
    """Menghitung kecepatan rata-rata (km/jam)."""
    return jarak_km / waktu_jam

st.title("Kalkulator Kecepatan Rata-rata")

st.write("Masukkan jarak dan waktu untuk menghitung kecepatan.")

# Input dari pengguna
jarak = st.number_input("Jarak (km)", min_value=0.0, step=0.1)
waktu = st.number_input("Waktu (jam)", min_value=0.0, step=0.1)

# Tombol hitung
if st.button("Hitung Kecepatan"):
    if waktu == 0:
        st.error("Waktu tidak boleh 0!")
    else:
        kecepatan = hitung_kecepatan(jarak, waktu)
        st.success(f"Kecepatan rata-rata: {kecepatan:.2f} km/jam")

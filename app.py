import streamlit as st
st.title("Aplikasi Machine Learning Pertamaku")
st.write("Halo! Ini adalah aplikasi Streamlit")

nama = st.text_input("Masukkan nama:")
umur = st.number_input("Masukkan umur:", 0, 100)
teks = st.text_area("Masukkan teks ulasan", height=150)
pilihan = st.selectbox("Pilih model:", ["KNN", "SVM", "Random forest"])
pilihan_multi = st.multiselect("Pilih model:", ["KNN", "SVM", "Random forest"])

if st.button("Prediksi"):
     st.success("Prediksi berhasil dijalankan!")

if teks.strip() == "":
     st.warning("Teks tidak boleh kosong")
if len(teks) > 1000:
     st.error("Teks terlalu panjang")
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
import html

# KONFIGURASI APLIKASI
st.set_page_config(
    page_title="Cyberbullying Tweet Classifier",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= INFORMASI INTERAKTIF =================

# CSS khusus tombol detail agar tetap beige
st.markdown("""
<style>
div[data-testid="stPopover"] button {
    background: #F0E7D9 !important;
    color: #66533E !important;
    border: 1px solid #E3D5C2 !important;
    border-radius: 9px !important;
    font-weight: 650 !important;
    min-height: 36px;
}

div[data-testid="stPopover"] button:hover {
    background: #E5D7C3 !important;
    color: #514333 !important;
    border-color: #A88B68 !important;
}
</style>
""", unsafe_allow_html=True)


col1, col2, col3 = st.columns(3)


# ================= KARTU 1: INPUT TEKS =================

with col1:

    st.markdown("""
    <div class="info-card">
        <div class="card-title">📝 Input Teks</div>
        <div class="card-text">
            Masukkan satu teks tweet dalam bahasa Inggris untuk dianalisis.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat penjelasan", use_container_width=True):

        st.markdown("### 📝 Input Teks")

        st.write(
            "Fitur ini digunakan untuk memasukkan teks tweet "
            "berbahasa Inggris yang ingin diklasifikasikan."
        )

        st.markdown("**Cara menggunakan:**")

        st.write("1. Masukkan teks tweet pada kolom input.")
        st.write("2. Pastikan teks yang dimasukkan berbahasa Inggris.")
        st.write("3. Klik tombol Prediksi Kategori Tweet.")

        st.info(
            "Sistem akan menganalisis teks yang dimasukkan "
            "untuk menentukan kategori cyberbullying."
        )


# ================= KARTU 2: METODE =================

with col2:

    st.markdown("""
    <div class="info-card">
        <div class="card-title">⚙️ Metode</div>
        <div class="card-text">
            Teks diproses menggunakan TF-IDF dan model klasifikasi yang telah dilatih.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat penjelasan", use_container_width=True):

        st.markdown("### ⚙️ Metode Klasifikasi")

        st.write(
            "Aplikasi menggunakan dua tahapan utama "
            "dalam proses klasifikasi teks."
        )

        st.markdown("**1. TF-IDF**")

        st.write(
            "Mengubah teks tweet menjadi representasi numerik "
            "berdasarkan bobot kata agar dapat diproses oleh model."
        )

        st.markdown("**2. Logistic Regression**")

        st.write(
            "Digunakan untuk mengklasifikasikan teks ke dalam "
            "salah satu dari enam kategori berdasarkan pola "
            "yang telah dipelajari selama pelatihan."
        )

        st.info(
            "Model menggunakan hasil pelatihan dataset "
            "Cyberbullying Kelompok 5."
        )


# ================= KARTU 3: HASIL PREDIKSI =================

with col3:

    st.markdown("""
    <div class="info-card">
        <div class="card-title">📊 Hasil Prediksi</div>
        <div class="card-text">
            Aplikasi menampilkan kategori prediksi dan skor setiap kategori.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat penjelasan", use_container_width=True):

        st.markdown("### 📊 Hasil Prediksi")

        st.write(
            "Setelah pengguna memasukkan tweet dan menekan "
            "tombol prediksi, sistem akan menampilkan hasil klasifikasi."
        )

        st.markdown("**Enam kategori prediksi:**")

        st.write("1. Age")
        st.write("2. Ethnicity")
        st.write("3. Gender")
        st.write("4. Not Cyberbullying")
        st.write("5. Other Cyberbullying")
        st.write("6. Religion")

        st.markdown("**Probabilitas Prediksi**")

        st.write(
            "Aplikasi juga menampilkan persentase probabilitas "
            "setiap kategori jika model mendukung predict_proba."
        )

        st.info(
            "Kategori dengan hasil prediksi tertinggi "
            "merupakan kategori yang dipilih oleh model."
        )

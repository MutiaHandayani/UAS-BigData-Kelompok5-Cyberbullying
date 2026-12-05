# ================= INFORMASI INTERAKTIF =================

# Styling tombol buka penjelasan
st.markdown("""
<style>
div[data-testid="stPopover"] > button {
    width: 100%;
    background: #F0E7D9;
    color: #66533E;
    border: 1px solid #E3D5C2;
    border-radius: 10px;
    font-weight: 650;
    min-height: 38px;
}

div[data-testid="stPopover"] > button:hover {
    background: #E5D7C3;
    color: #514333;
    border-color: #A88B68;
}
</style>
""", unsafe_allow_html=True)


col1, col2, col3 = st.columns(3)


# ================= INPUT TEKS =================

with col1:

    st.markdown("""
    <div class="info-card">
        <div class="card-title">📝 Input Teks</div>
        <div class="card-text">
            Masukkan satu teks tweet dalam bahasa Inggris untuk dianalisis.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat Penjelasan", use_container_width=True):

        st.markdown("### 📝 Input Teks")

        st.write(
            "Bagian ini digunakan untuk memasukkan teks tweet "
            "berbahasa Inggris yang ingin dianalisis."
        )

        st.markdown("**Cara menggunakan:**")

        st.write("1. Masukkan teks tweet pada kotak input.")
        st.write("2. Gunakan teks berbahasa Inggris.")
        st.write("3. Klik tombol Prediksi Kategori Tweet.")

        st.info(
            "Teks yang dimasukkan akan diproses oleh sistem "
            "untuk menentukan kategori cyberbullying."
        )


# ================= METODE =================

with col2:

    st.markdown("""
    <div class="info-card">
        <div class="card-title">⚙️ Metode</div>
        <div class="card-text">
            Teks diproses menggunakan TF-IDF dan model klasifikasi yang telah dilatih.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat Penjelasan", use_container_width=True):

        st.markdown("### ⚙️ Metode Klasifikasi")

        st.write(
            "Sistem menggunakan tahapan pengolahan teks "
            "dan algoritma Machine Learning."
        )

        st.markdown("**1. TF-IDF**")

        st.write(
            "Mengubah teks tweet menjadi representasi angka "
            "berdasarkan bobot kata agar dapat diproses oleh model."
        )

        st.markdown("**2. Logistic Regression**")

        st.write(
            "Digunakan untuk mengklasifikasikan teks berdasarkan "
            "pola yang telah dipelajari dari dataset pelatihan."
        )

        st.info(
            "Model terbaik yang digunakan adalah Logistic Regression "
            "berdasarkan hasil eksperimen Google Colab."
        )


# ================= HASIL PREDIKSI =================

with col3:

    st.markdown("""
    <div class="info-card">
        <div class="card-title">📊 Hasil Prediksi</div>
        <div class="card-text">
            Aplikasi menampilkan kategori prediksi dan skor setiap kategori.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat Penjelasan", use_container_width=True):

        st.markdown("### 📊 Hasil Prediksi")

        st.write(
            "Setelah tombol prediksi ditekan, sistem akan "
            "menampilkan kategori cyberbullying berdasarkan "
            "teks tweet yang dimasukkan."
        )

        st.markdown("**Enam kategori klasifikasi:**")

        st.write("1. Age")
        st.write("2. Ethnicity")
        st.write("3. Gender")
        st.write("4. Not Cyberbullying")
        st.write("5. Other Cyberbullying")
        st.write("6. Religion")

        st.markdown("**Skor Prediksi**")

        st.write(
            "Aplikasi menampilkan persentase probabilitas "
            "setiap kategori apabila model mendukung predict_proba."
        )

        st.info(
            "Kategori dengan nilai prediksi tertinggi "
            "menjadi hasil klasifikasi model."
        )

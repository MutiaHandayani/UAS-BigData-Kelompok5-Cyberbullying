import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==========================================
# APLIKASI KLASIFIKASI CYBERBULLYING
# UAS BIG DATA DAN MACHINE LEARNING - KELOMPOK 5
# ==========================================

st.set_page_config(
    page_title="Cyberbullying Tweet Classifier",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Cyberbullying Tweet Classifier")
st.write(
    "Aplikasi ini memprediksi kategori cyberbullying berdasarkan teks tweet "
    "menggunakan model Machine Learning yang telah dilatih."
)

st.info(
    "Masukkan teks tweet untuk mengetahui kategori yang diprediksi oleh model. "
    "Model mengikuti enam label yang tersedia pada dataset Kelompok 5."
)

MODEL_PATH = Path(__file__).resolve().parent / "best_cyberbullying_pipeline.joblib"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

try:
    model = load_model()
except FileNotFoundError:
    st.error(
        "File model tidak ditemukan. Pastikan "
        "'best_cyberbullying_pipeline.joblib' berada dalam folder repository "
        "yang sama dengan app.py."
    )
    st.stop()
except Exception as e:
    st.error(f"Model gagal dimuat: {e}")
    st.stop()

tweet = st.text_area(
    "Masukkan teks tweet:",
    placeholder="Contoh: People should respect each other regardless of their background.",
    height=150
)

if st.button("Prediksi Kategori", type="primary", use_container_width=True):
    if not tweet.strip():
        st.warning("Masukkan teks tweet terlebih dahulu.")
    else:
        # Pipeline pada notebook Kelompok 5 menerima DataFrame
        # dengan nama kolom 'tweet_text'.
        input_data = pd.DataFrame({"tweet_text": [tweet.strip()]})

        try:
            prediction = model.predict(input_data)[0]

            st.success("Prediksi berhasil dilakukan.")
            st.subheader("Hasil Klasifikasi")
            st.markdown(f"## {prediction}")

            # Kelima algoritma yang digunakan di notebook mendukung
            # predict_proba, sehingga probabilitas dapat ditampilkan.
            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(input_data)[0]
                classifier = model.named_steps["classifier"]
                classes = classifier.classes_

                result = pd.DataFrame({
                    "Kategori": classes,
                    "Probabilitas (%)": probabilities * 100
                }).sort_values(
                    "Probabilitas (%)",
                    ascending=False
                )

                st.subheader("Probabilitas Setiap Kategori")
                st.dataframe(
                    result.style.format({"Probabilitas (%)": "{:.2f}%"}),
                    use_container_width=True,
                    hide_index=True
                )

                chart_data = result.set_index("Kategori")[
                    ["Probabilitas (%)"]
                ]
                st.bar_chart(chart_data)

        except Exception as e:
            st.error(f"Terjadi kesalahan saat melakukan prediksi: {e}")

st.divider()
st.caption("Project UAS Big Data dan Machine Learning | Kelompok 5")
st.caption("Metode: TF-IDF dan Multiclass Classification")
st.caption(
    "Catatan: hasil prediksi mengikuti pola dan label pada dataset, "
    "bukan penilaian mutlak terhadap konteks sosial suatu tweet."
)

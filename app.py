import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# =====================================================
# CYBERBULLYING TWEET CLASSIFIER - KELOMPOK 5
# =====================================================

st.set_page_config(
    page_title="Cyberbullying Tweet Classifier",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= CSS DESIGN =================

st.markdown("""
<style>
.stApp {
    background: #F5F0E6;
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #514333, #806B52, #B49A79);
    padding: 30px 34px;
    border-radius: 22px;
    color: white;
    margin-bottom: 22px;
    box-shadow: 0 12px 28px rgba(81,67,51,.14);
}

.hero-kicker {
    color: #E8DCC8;
    font-size: .82rem;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.hero h1 {
    color: white;
    font-size: 2.25rem;
    margin: 0 0 10px 0;
    font-weight: 800;
}

.hero p {
    color: #F5EDE0;
    font-size: 1.02rem;
    line-height: 1.6;
}

/* KARTU INFORMASI YANG BISA DIKLIK */

div[data-testid="stExpander"] {
    background: #FFFCF7;
    border: 1px solid #E7DCCB;
    border-radius: 16px;
    box-shadow: 0 4px 14px rgba(81,67,51,.06);
    overflow: hidden;
    margin-bottom: 12px;
}

div[data-testid="stExpander"] details summary {
    background: #FFFCF7;
    color: #514333;
    font-weight: 750;
    font-size: 1rem;
    padding: 18px 20px;
}

div[data-testid="stExpander"] details[open] summary {
    background: #F0E7D9;
    border-bottom: 1px solid #E7DCCB;
}

div[data-testid="stExpander"] div[data-testid="stExpanderDetails"] {
    background: #FFFCF7;
    color: #897A66;
    padding: 12px 20px 18px;
    line-height: 1.6;
}

div[data-testid="stExpander"] p {
    color: #897A66;
}

/* JUDUL SECTION */

.section-title {
    color: #514333;
    font-size: 1.35rem;
    font-weight: 800;
    margin: 8px 0 4px 0;
}

.section-subtitle {
    color: #8A7B68;
    font-size: .94rem;
    margin-bottom: 14px;
}

/* HASIL PREDIKSI */

.result-card {
    background: #FFFCF7;
    border: 1px solid #E7DCCB;
    border-left: 6px solid #A88B68;
    border-radius: 16px;
    padding: 20px 22px;
    box-shadow: 0 8px 22px rgba(81,67,51,.06);
    margin: 12px 0 18px 0;
}

.result-label {
    color: #9B8364;
    font-size: .82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.result-name {
    color: #514333;
    font-size: 1.65rem;
    font-weight: 850;
    margin: 5px 0;
}

.result-description {
    color: #83745F;
    font-size: .95rem;
}

.small-note {
    color: #92816C;
    font-size: .82rem;
    line-height: 1.5;
}

/* TOMBOL PREDIKSI */

div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    border-radius: 11px;
    min-height: 46px;
    font-weight: 750;
    border: 0;
    background: linear-gradient(90deg, #A88B68, #806B52);
    color: white;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover {
    color: white;
    border: 0;
    background: linear-gradient(90deg, #806B52, #66533E);
}

/* INPUT TEXT */

div[data-testid="stTextArea"] textarea {
    border-radius: 12px;
    border: 1px solid #D9CCBA;
    background: #FFFCF7;
}

</style>
""", unsafe_allow_html=True)


# ================= KATEGORI =================

CATEGORY_INFO = {
    "age": {
        "name": "Cyberbullying terkait usia",
        "description": "Tweet yang menyerang atau merendahkan seseorang berdasarkan usia."
    },
    "ethnicity": {
        "name": "Cyberbullying terkait etnis",
        "description": "Tweet yang menyerang seseorang atau kelompok berdasarkan etnis."
    },
    "gender": {
        "name": "Cyberbullying terkait gender",
        "description": "Tweet yang menyerang atau merendahkan berdasarkan gender."
    },
    "not_cyberbullying": {
        "name": "Tidak terindikasi cyberbullying",
        "description": "Tweet yang diprediksi tidak termasuk kategori cyberbullying."
    },
    "other_cyberbullying": {
        "name": "Cyberbullying kategori lainnya",
        "description": "Tweet cyberbullying yang tidak termasuk kategori khusus lainnya."
    },
    "religion": {
        "name": "Cyberbullying terkait agama",
        "description": "Tweet yang menyerang atau merendahkan seseorang berdasarkan agama."
    }
}


def get_category_info(label):
    key = str(label).strip().lower()

    return CATEGORY_INFO.get(
        key,
        {
            "name": str(label).replace("_", " ").title(),
            "description": "Kategori sesuai label yang dipelajari model."
        }
    )


# ================= HEADER =================

st.markdown("""
<div class="hero">
    <div class="hero-kicker">
        PROJECT UAS • BIG DATA & MACHINE LEARNING • KELOMPOK 5
    </div>

    <h1>🛡️ Cyberbullying Tweet Classifier</h1>

    <p>
        Analisis teks tweet menggunakan model Machine Learning
        untuk memprediksi salah satu dari enam kategori cyberbullying.
        Masukkan tweet berbahasa Inggris, lalu tekan tombol prediksi.
    </p>
</div>
""", unsafe_allow_html=True)


# ================= INFORMASI INTERAKTIF =================

col1, col2, col3 = st.columns(3)


# ----------- INPUT TEKS -----------

with col1:

    with st.expander("📝 Input Teks"):

        st.markdown("**Masukkan teks tweet berbahasa Inggris.**")

        st.write(
            "Bagian ini digunakan untuk memasukkan teks tweet "
            "yang ingin dianalisis oleh aplikasi."
        )

        st.markdown("**Cara menggunakan:**")

        st.write("1. Masukkan teks tweet pada kotak input.")
        st.write("2. Gunakan teks berbahasa Inggris.")
        st.write("3. Klik tombol Prediksi Kategori Tweet.")

        st.info(
            "Sistem akan membaca teks yang dimasukkan "
            "untuk memprediksi kategori cyberbullying."
        )


# ----------- METODE -----------

with col2:

    with st.expander("⚙️ Metode"):

        st.markdown("**Metode klasifikasi Machine Learning**")

        st.write(
            "Aplikasi menggunakan pengolahan teks dan "
            "algoritma Machine Learning untuk melakukan klasifikasi."
        )

        st.markdown("**1. TF-IDF**")

        st.write(
            "Mengubah teks tweet menjadi representasi angka "
            "berdasarkan bobot kata agar dapat diproses oleh model."
        )

        st.markdown("**2. Logistic Regression**")

        st.write(
            "Digunakan untuk mengklasifikasikan teks ke dalam "
            "enam kategori berdasarkan pola yang dipelajari "
            "dari dataset pelatihan."
        )

        st.info(
            "Model terbaik berdasarkan hasil eksperimen "
            "Google Colab adalah Logistic Regression."
        )


# ----------- HASIL PREDIKSI -----------

with col3:

    with st.expander("📊 Hasil Prediksi"):

        st.markdown("**Hasil klasifikasi tweet**")

        st.write(
            "Setelah tombol prediksi ditekan, aplikasi akan "
            "menampilkan kategori yang diprediksi oleh model."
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
            "Aplikasi juga menampilkan persentase probabilitas "
            "setiap kategori apabila model mendukung predict_proba."
        )

        st.info(
            "Kategori dengan probabilitas tertinggi menjadi "
            "hasil prediksi model."
        )


# ================= LOAD MODEL =================

MODEL_PATH = (
    Path(__file__).resolve().parent
    / "best_cyberbullying_pipeline.joblib"
)


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()

except FileNotFoundError:
    st.error(
        "File model tidak ditemukan. Pastikan file "
        "best_cyberbullying_pipeline.joblib berada "
        "dalam folder yang sama dengan app.py."
    )
    st.stop()

except Exception as error:
    st.error(f"Model gagal dimuat: {error}")
    st.stop()


# ================= INPUT TWEET =================

st.write("")

st.markdown(
    '<div class="section-title">Coba Analisis Sebuah Tweet</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Tuliskan teks tweet berbahasa Inggris pada kotak berikut.'
    '</div>',
    unsafe_allow_html=True
)


# ================= CONTOH TWEET =================

with st.expander("💡 Lihat contoh teks untuk pengujian"):

    st.markdown("**Contoh tweet netral:**")

    st.code(
        "Everyone deserves respect and kindness. "
        "We should treat each other equally.",
        language=None
    )

    st.markdown("**Contoh tweet yang mengandung hinaan:**")

    st.code(
        "You are useless and nobody wants to listen to you.",
        language=None
    )

    st.caption(
        "Contoh hanya untuk pengujian. "
        "Hasil kategori ditentukan oleh model."
    )


# ================= FORM PREDIKSI =================

with st.form("tweet_prediction_form"):

    tweet = st.text_area(
        "Teks Tweet (English)",
        placeholder=(
            "Example: People should respect each other "
            "regardless of their background..."
        ),
        height=155,
        max_chars=5000,
        help="Masukkan tweet berbahasa Inggris. Maksimal 5.000 karakter."
    )

    submitted = st.form_submit_button(
        "🔍 Prediksi Kategori Tweet",
        use_container_width=True
    )


# ================= PROSES PREDIKSI =================

if submitted:

    if not tweet or not tweet.strip():

        st.warning(
            "Masukkan teks tweet terlebih dahulu sebelum melakukan prediksi."
        )

    else:

        input_data = pd.DataFrame({
            "tweet_text": [tweet.strip()]
        })

        try:

            prediction = model.predict(input_data)[0]

            category = get_category_info(prediction)

            st.markdown("---")

            st.markdown(
                '<div class="section-title">Hasil Analisis</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class="result-card">
                    <div class="result-label">
                        Kategori yang Diprediksi
                    </div>
                    <div class="result-name">
                        {category["name"]}
                    </div>
                    <div class="result-description">
                        {category["description"]}
                    </div>
                    <div class="small-note" style="margin-top:10px;">
                        Label dataset: <b>{str(prediction)}</b>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )


            # ================= PROBABILITAS =================

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(input_data)[0]

                if (
                    hasattr(model, "named_steps")
                    and "classifier" in model.named_steps
                ):

                    classes = model.named_steps["classifier"].classes_

                elif hasattr(model, "classes_"):

                    classes = model.classes_

                else:

                    classes = [
                        str(i) for i in range(len(probabilities))
                    ]


                result = pd.DataFrame({
                    "label": classes,
                    "score": probabilities
                }).sort_values(
                    "score",
                    ascending=False
                )


                st.markdown(
                    "#### Skor Prediksi Setiap Kategori"
                )

                st.caption(
                    "Skor menunjukkan probabilitas keluaran model, "
                    "bukan kepastian mutlak."
                )


                for _, row in result.iterrows():

                    info = get_category_info(row["label"])

                    score = float(row["score"])

                    col_name, col_score = st.columns([5, 1])

                    with col_name:

                        st.markdown(
                            f"**{info['name']}**"
                        )

                        st.progress(
                            max(0.0, min(score, 1.0))
                        )

                    with col_score:

                        st.markdown(
                            f"**{score * 100:.1f}%**"
                        )


            st.info(
                "Catatan: hasil merupakan prediksi otomatis berdasarkan "
                "pola pada dataset pelatihan. Gunakan hasil sebagai "
                "bantuan analisis, bukan penilaian mutlak."
            )


        except Exception as error:

            st.error(
                f"Prediksi gagal dilakukan: {error}"
            )


# ================= FOOTER =================

st.markdown("---")

footer_left, footer_right = st.columns([3, 1])

with footer_left:

    st.markdown(
        "**Kelompok 5 — Big Data dan Machine Learning**  \n"
        "<span class='small-note'>"
        "Multiclass Classification • TF-IDF • "
        "Cyberbullying Tweets Dataset"
        "</span>",
        unsafe_allow_html=True
    )

with footer_right:

    st.markdown(
        "<div style='text-align:right;color:#92816C;"
        "font-size:0.82rem;'>UAS Project 2026</div>",
        unsafe_allow_html=True
    )


import streamlit as st
import pandas as pd
import joblib
import html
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

# =====================================================
# CSS DESIGN - BEIGE
# =====================================================

st.markdown("""
<style>

.stApp {
    background: #F5F0E6;
}

[data-testid="stHeader"] {
    background: rgba(245, 240, 230, 0.92);
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* HEADER */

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

/* INFORMATION CARDS */

.info-card {
    background: #FFFCF7;
    border: 1px solid #E7DCCB;
    border-radius: 16px;
    padding: 18px 20px;
    min-height: 118px;
    box-shadow: 0 4px 14px rgba(81,67,51,.05);
}

.card-title {
    color: #514333;
    font-weight: 750;
    font-size: 1rem;
    margin-bottom: 7px;
}

.card-text {
    color: #897A66;
    font-size: .92rem;
    line-height: 1.5;
}

/* POPover BUTTON */

div[data-testid="stPopover"] {
    margin-top: 8px;
}

div[data-testid="stPopover"] > button {
    width: 100%;
    background: #F0E7D9;
    color: #66533E;
    border: 1px solid #E3D5C2;
    border-radius: 10px;
    min-height: 37px;
    font-weight: 650;
    font-size: .85rem;
}

div[data-testid="stPopover"] > button:hover {
    background: #E5D7C3;
    color: #514333;
    border-color: #A88B68;
}

/* SECTION */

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

/* RESULT CARD */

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

/* BUTTON */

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

/* TEXT AREA */

div[data-testid="stTextArea"] textarea {
    border-radius: 12px;
    border: 1px solid #D9CCBA;
    background: #FFFCF7;
    color: #514333;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #A88B68;
    box-shadow: 0 0 0 1px #A88B68;
}

/* EXPANDER */

div[data-testid="stExpander"] {
    background: #FFFCF7;
    border: 1px solid #E7DCCB;
    border-radius: 12px;
}

/* FOOTER */

hr {
    border-color: #E7DCCB;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# KATEGORI DATASET
# =====================================================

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


# =====================================================
# HEADER APLIKASI
# =====================================================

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


# =====================================================
# TIGA KARTU INFORMASI INTERAKTIF
# =====================================================

col1, col2, col3 = st.columns(3, gap="medium")


# ---------- KARTU 1: INPUT TEKS ----------

with col1:

    st.markdown("""
    <div class="info-card">

        <div class="card-title">
            📝 Input Teks
        </div>

        <div class="card-text">
            Masukkan satu teks tweet dalam bahasa Inggris untuk dianalisis.
        </div>

    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat Penjelasan", use_container_width=True):

        st.markdown("### 📝 Input Teks")

        st.write(
            "Bagian ini digunakan untuk memasukkan teks tweet "
            "berbahasa Inggris yang ingin dianalisis oleh sistem."
        )

        st.markdown("**Cara menggunakan:**")

        st.write("1. Masukkan teks tweet pada kolom input.")
        st.write("2. Pastikan teks menggunakan bahasa Inggris.")
        st.write("3. Tekan tombol Prediksi Kategori Tweet.")

        st.info(
            "Sistem akan memproses teks yang dimasukkan "
            "untuk menentukan kategori cyberbullying."
        )


# ---------- KARTU 2: METODE ----------

with col2:

    st.markdown("""
    <div class="info-card">

        <div class="card-title">
            ⚙️ Metode
        </div>

        <div class="card-text">
            Teks diproses menggunakan TF-IDF dan model klasifikasi yang telah dilatih.
        </div>

    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat Penjelasan", use_container_width=True):

        st.markdown("### ⚙️ Metode Klasifikasi")

        st.write(
            "Aplikasi menggunakan dua tahapan utama "
            "dalam proses klasifikasi teks."
        )

        st.markdown("**1. TF-IDF**")

        st.write(
            "TF-IDF mengubah teks tweet menjadi representasi numerik "
            "berdasarkan bobot kata sehingga dapat diproses oleh model."
        )

        st.markdown("**2. Logistic Regression**")

        st.write(
            "Logistic Regression digunakan untuk mengklasifikasikan "
            "teks ke dalam salah satu dari enam kategori berdasarkan "
            "pola yang telah dipelajari selama pelatihan."
        )

        st.info(
            "Model menggunakan hasil pelatihan dataset "
            "Cyberbullying Kelompok 5."
        )


# ---------- KARTU 3: HASIL PREDIKSI ----------

with col3:

    st.markdown("""
    <div class="info-card">

        <div class="card-title">
            📊 Hasil Prediksi
        </div>

        <div class="card-text">
            Aplikasi menampilkan kategori prediksi dan skor setiap kategori.
        </div>

    </div>
    """, unsafe_allow_html=True)

    with st.popover("Lihat Penjelasan", use_container_width=True):

        st.markdown("### 📊 Hasil Prediksi")

        st.write(
            "Setelah pengguna memasukkan tweet dan menekan "
            "tombol prediksi, sistem akan menampilkan hasil klasifikasi."
        )

        st.markdown("**Enam kategori yang tersedia:**")

        st.write("1. Age")
        st.write("2. Ethnicity")
        st.write("3. Gender")
        st.write("4. Not Cyberbullying")
        st.write("5. Other Cyberbullying")
        st.write("6. Religion")

        st.markdown("**Probabilitas Prediksi**")

        st.write(
            "Aplikasi juga menampilkan persentase probabilitas "
            "untuk setiap kategori apabila model mendukung "
            "prediksi probabilitas."
        )

        st.info(
            "Kategori dengan hasil prediksi tertinggi "
            "merupakan kategori yang dipilih oleh model."
        )


# =====================================================
# LOAD MODEL
# =====================================================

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


# =====================================================
# BAGIAN INPUT TWEET
# =====================================================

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


# =====================================================
# CONTOH TWEET
# =====================================================

with st.expander("Lihat contoh teks untuk pengujian"):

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


# =====================================================
# FORM PREDIKSI
# =====================================================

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


# =====================================================
# PROSES PREDIKSI
# =====================================================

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

            safe_name = html.escape(category["name"])
            safe_description = html.escape(category["description"])
            safe_prediction = html.escape(str(prediction))

            st.markdown(
                f"""
                <div class="result-card">

                    <div class="result-label">
                        Kategori yang Diprediksi
                    </div>

                    <div class="result-name">
                        {safe_name}
                    </div>

                    <div class="result-description">
                        {safe_description}
                    </div>

                    <div class="small-note" style="margin-top:10px;">
                        Label dataset: <b>{safe_prediction}</b>
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


            # =========================================
            # PROBABILITAS PREDIKSI
            # =========================================

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(input_data)[0]

                classes = None

                if hasattr(model, "classes_"):

                    classes = model.classes_

                elif hasattr(model, "named_steps"):

                    for step in reversed(
                        list(model.named_steps.values())
                    ):

                        if hasattr(step, "classes_"):

                            classes = step.classes_
                            break

                if (
                    classes is not None
                    and len(classes) == len(probabilities)
                ):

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
                        "Skor menunjukkan probabilitas keluaran model "
                        "untuk setiap kategori, bukan kepastian mutlak."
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


# =====================================================
# FOOTER
# =====================================================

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

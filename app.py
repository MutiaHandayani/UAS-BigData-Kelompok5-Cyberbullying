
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

# =====================================================
# CSS DESIGN - MINIMALIST BEIGE AESTHETIC
# =====================================================

st.markdown("""
<style>

/* BACKGROUND */

.stApp {
    background: #F5F1E9;
    color: #514638;
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 2.5rem;
}

/* HEADER */

.hero {
    background: linear-gradient(
        120deg,
        #554637 0%,
        #806D56 55%,
        #B49B7B 100%
    );
    padding: 34px 36px;
    border-radius: 22px;
    color: white;
    margin-bottom: 26px;
    box-shadow: 0 12px 30px rgba(81,67,51,.12);
}

.hero-kicker {
    color: #E9DDCB;
    font-size: .78rem;
    font-weight: 750;
    letter-spacing: 1.7px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.hero h1 {
    color: #FFFCF7;
    font-size: 2.3rem;
    margin: 0 0 12px 0;
    font-weight: 800;
    letter-spacing: -.6px;
}

.hero p {
    color: #F5EDE2;
    font-size: 1rem;
    line-height: 1.8;
    margin-bottom: 0;
    max-width: 900px;
}

/* INFORMATION CARDS */

div[data-testid="stExpander"] {
    background: #FFFCF7;
    border: 1px solid #E8DECF;
    border-radius: 18px;
    overflow: hidden;
    box-shadow: 0 5px 18px rgba(81,67,51,.055);
    margin-bottom: 12px;
    transition: all .2s ease;
}

div[data-testid="stExpander"]:hover {
    border-color: #C7B397;
    box-shadow: 0 9px 23px rgba(81,67,51,.09);
}

/* CARD HEADER */

div[data-testid="stExpander"] details summary {
    background: #FFFCF7;
    padding: 19px 20px;
    min-height: 125px;
    display: flex;
    align-items: center;
    color: #514638;
    transition: background .2s ease;
}

div[data-testid="stExpander"] details summary:hover {
    background: #F7F1E7;
}

/* CARD TITLE */

div[data-testid="stExpander"] details summary p:first-child {
    color: #514638;
    font-size: 1.04rem;
    font-weight: 800;
    margin-bottom: 9px;
}

/* CARD DESCRIPTION */

div[data-testid="stExpander"] details summary p:last-child {
    color: #8B7C68;
    font-size: .91rem;
    font-weight: 400;
    line-height: 1.6;
    margin-bottom: 0;
}

/* OPEN CARD */

div[data-testid="stExpander"] details[open] summary {
    background: #F2EBDD;
    border-bottom: 1px solid #E8DECF;
}

div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: #FFFCF7;
    color: #766957;
    padding: 18px 21px 20px;
    line-height: 1.7;
}

div[data-testid="stExpander"] [data-testid="stExpanderDetails"] h3 {
    color: #514638;
    font-size: 1.1rem;
}

div[data-testid="stExpander"] [data-testid="stExpanderDetails"] p {
    color: #766957;
    line-height: 1.7;
}

/* SECTION TITLE */

.section-title {
    color: #514638;
    font-size: 1.4rem;
    font-weight: 800;
    margin: 30px 0 5px 0;
    letter-spacing: -.3px;
}

.section-subtitle {
    color: #8B7C68;
    font-size: .94rem;
    margin-bottom: 17px;
}

/* INPUT TEXT */

div[data-testid="stTextArea"] textarea {
    background: #FFFCF7;
    border: 1px solid #DED2C0;
    border-radius: 13px;
    color: #514638;
    padding: 15px;
    line-height: 1.6;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #A88B68;
    box-shadow: 0 0 0 1px #A88B68;
}

/* PREDICTION BUTTON */

div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(90deg, #A88B68, #806B52);
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-size: .98rem;
    font-weight: 750;
    transition: all .2s ease;
}

div[data-testid="stFormSubmitButton"] > button:hover {
    background: linear-gradient(90deg, #806B52, #66533E);
    color: white;
    border: none;
    box-shadow: 0 5px 14px rgba(81,67,51,.15);
}

/* RESULT CARD */

.result-card {
    background: #FFFCF7;
    border: 1px solid #E8DECF;
    border-left: 6px solid #A88B68;
    border-radius: 17px;
    padding: 23px 25px;
    box-shadow: 0 7px 20px rgba(81,67,51,.06);
    margin: 15px 0 20px 0;
}

.result-label {
    color: #A08767;
    font-size: .8rem;
    font-weight: 750;
    text-transform: uppercase;
    letter-spacing: 1.3px;
}

.result-name {
    color: #514638;
    font-size: 1.7rem;
    font-weight: 850;
    margin: 8px 0;
}

.result-description {
    color: #837560;
    font-size: .96rem;
    line-height: 1.6;
}

.small-note {
    color: #92816C;
    font-size: .82rem;
    line-height: 1.6;
}

/* PROGRESS BAR */

div[data-testid="stProgress"] > div {
    background: #EDE4D7;
    border-radius: 20px;
}

div[data-testid="stProgress"] > div > div {
    background: #A88B68;
    border-radius: 20px;
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* FOOTER */

hr {
    border-color: #E7DCCB;
    margin-top: 30px;
    margin-bottom: 20px;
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
# HEADER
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

col1, col2, col3 = st.columns(3, gap="large")


# ---------------- INPUT TEKS ----------------

with col1:

    with st.expander(
        "📝 **Input Teks**\n\n"
        "Masukkan satu teks tweet dalam bahasa Inggris untuk dianalisis."
    ):

        st.markdown("### 📝 Input Teks")

        st.write(
            "Fitur ini digunakan untuk memasukkan teks tweet "
            "berbahasa Inggris yang ingin dianalisis oleh sistem."
        )

        st.markdown("**Cara menggunakan:**")

        st.write("1. Masukkan teks tweet pada kotak input.")
        st.write("2. Pastikan teks menggunakan bahasa Inggris.")
        st.write("3. Tekan tombol Prediksi Kategori Tweet.")

        st.info(
            "Sistem akan memproses teks yang dimasukkan "
            "untuk menentukan kategori cyberbullying."
        )


# ---------------- METODE ----------------

with col2:

    with st.expander(
        "⚙️ **Metode**\n\n"
        "Teks diproses menggunakan TF-IDF dan model klasifikasi yang telah dilatih."
    ):

        st.markdown("### ⚙️ Metode Klasifikasi")

        st.write(
            "Aplikasi menggunakan pengolahan teks dan algoritma "
            "Machine Learning untuk melakukan klasifikasi."
        )

        st.markdown("**1. TF-IDF**")

        st.write(
            "TF-IDF mengubah teks tweet menjadi representasi numerik "
            "berdasarkan bobot kata agar dapat diproses oleh model."
        )

        st.markdown("**2. Logistic Regression**")

        st.write(
            "Logistic Regression digunakan untuk mengklasifikasikan "
            "teks ke dalam enam kategori berdasarkan pola yang "
            "telah dipelajari selama pelatihan."
        )

        st.info(
            "Model terbaik berdasarkan hasil eksperimen "
            "Google Colab adalah Logistic Regression."
        )


# ---------------- HASIL PREDIKSI ----------------

with col3:

    with st.expander(
        "📊 **Hasil Prediksi**\n\n"
        "Aplikasi menampilkan kategori prediksi dan skor setiap kategori."
    ):

        st.markdown("### 📊 Hasil Prediksi")

        st.write(
            "Setelah pengguna memasukkan tweet dan menekan "
            "tombol prediksi, aplikasi akan menampilkan hasil klasifikasi."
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
            "Kategori dengan probabilitas tertinggi menjadi "
            "hasil prediksi model."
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
# INPUT TWEET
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

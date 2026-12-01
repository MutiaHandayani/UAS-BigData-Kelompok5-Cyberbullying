
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# ==================================================
# CYBERBULLYING TWEET CLASSIFIER - KELOMPOK 5
# BEIGE AESTHETIC DESIGN
# ==================================================

st.set_page_config(
    page_title="Cyberbullying Tweet Classifier",
    page_icon="🤎",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= CUSTOM CSS =================

st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background-color: #F5F0E6;
    color: #514333;
}

[data-testid="stHeader"] {
    background-color: rgba(245, 240, 230, 0.95);
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HERO HEADER */
.hero {
    background: linear-gradient(
        120deg,
        #514333 0%,
        #806B52 55%,
        #B49A79 100%
    );
    padding: 42px;
    border-radius: 22px;
    color: #FFFDF8;
    margin-bottom: 28px;
    box-shadow: 0 10px 28px rgba(81, 67, 51, 0.15);
}

.hero-label {
    color: #E8DCC8;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 14px;
}

.hero h1 {
    color: #FFFDF8;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 14px;
}

.hero p {
    color: #F5EDE0;
    font-size: 16px;
    line-height: 1.8;
    max-width: 850px;
}

/* INFORMATION CARDS */
.info-card {
    background: #FFFCF6;
    border: 1px solid #E8DCC8;
    border-radius: 17px;
    padding: 23px;
    min-height: 145px;
    box-shadow: 0 5px 15px rgba(81, 67, 51, 0.05);
}

.card-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

.card-title {
    color: #514333;
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 9px;
}

.card-text {
    color: #887861;
    font-size: 14px;
    line-height: 1.7;
}

/* SECTION TITLE */
.section-title {
    color: #514333;
    font-size: 25px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #887861;
    font-size: 14px;
    margin-bottom: 18px;
}

/* INPUT */
div[data-testid="stTextArea"] textarea {
    background-color: #FFFCF6;
    border: 1px solid #D8C8B2;
    border-radius: 13px;
    color: #514333;
    font-size: 15px;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #A88B68;
    box-shadow: 0 0 0 1px #A88B68;
}

/* BUTTON */
div[data-testid="stFormSubmitButton"] button {
    background: #806B52;
    color: white;
    border: none;
    border-radius: 12px;
    height: 48px;
    font-size: 16px;
    font-weight: 700;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #514333;
    color: white;
    border: none;
}

/* RESULT CARD */
.result-card {
    background: #FFFCF6;
    border: 1px solid #E8DCC8;
    border-left: 6px solid #A88B68;
    border-radius: 16px;
    padding: 25px;
    margin: 15px 0;
    box-shadow: 0 6px 18px rgba(81, 67, 51, 0.06);
}

.result-label {
    color: #A88B68;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

.result-name {
    color: #514333;
    font-size: 25px;
    font-weight: 800;
    margin-top: 9px;
    margin-bottom: 8px;
}

.result-description {
    color: #887861;
    font-size: 15px;
    line-height: 1.7;
}

/* EXPANDER */
details {
    background-color: #FFFCF6;
    border: 1px solid #E8DCC8 !important;
    border-radius: 12px !important;
}

/* PROGRESS BAR */
div[data-testid="stProgress"] > div > div {
    background-color: #A88B68;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #887861;
    font-size: 13px;
    padding: 20px;
    border-top: 1px solid #E8DCC8;
    margin-top: 35px;
}

/* DIVIDER */
hr {
    border-color: #E8DCC8;
}

</style>
""", unsafe_allow_html=True)


# ================= CATEGORY INFORMATION =================

CATEGORY_INFO = {
    "age": {
        "name": "Age",
        "description": "Cyberbullying related to a person's age."
    },
    "ethnicity": {
        "name": "Ethnicity",
        "description": "Cyberbullying targeting a person or group based on ethnicity."
    },
    "gender": {
        "name": "Gender",
        "description": "Cyberbullying targeting someone based on gender."
    },
    "not_cyberbullying": {
        "name": "Not Cyberbullying",
        "description": "The tweet is predicted not to belong to a cyberbullying category."
    },
    "other_cyberbullying": {
        "name": "Other Cyberbullying",
        "description": "Cyberbullying that does not fall into the other specific categories."
    },
    "religion": {
        "name": "Religion",
        "description": "Cyberbullying targeting someone based on religion."
    }
}


def get_category_info(label):
    key = str(label).strip().lower()

    return CATEGORY_INFO.get(
        key,
        {
            "name": str(label).replace("_", " ").title(),
            "description": "Category identified by the trained model."
        }
    )


# ================= HEADER =================

st.markdown("""
<div class="hero">

    <div class="hero-label">
        PROJECT UAS | BIG DATA & MACHINE LEARNING | KELOMPOK 5
    </div>

    <h1>🤎 Cyberbullying Tweet Classifier</h1>

    <p>
        Aplikasi klasifikasi teks tweet menggunakan Machine Learning
        untuk mengidentifikasi enam kategori cyberbullying.
        Masukkan tweet berbahasa Inggris dan lihat hasil prediksi
        secara langsung.
    </p>

</div>
""", unsafe_allow_html=True)


# ================= INFORMATION CARDS =================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">📝</div>
        <div class="card-title">Input Tweet</div>
        <div class="card-text">
            Masukkan teks tweet berbahasa Inggris
            yang ingin dianalisis.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">⚙️</div>
        <div class="card-title">Machine Learning</div>
        <div class="card-text">
            Teks diproses menggunakan TF-IDF
            dan model klasifikasi yang telah dilatih.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-card">
        <div class="card-icon">📊</div>
        <div class="card-title">Hasil Analisis</div>
        <div class="card-text">
            Menampilkan kategori prediksi
            dan probabilitas masing-masing kategori.
        </div>
    </div>
    """, unsafe_allow_html=True)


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
        "File model tidak ditemukan. Pastikan "
        "best_cyberbullying_pipeline.joblib berada "
        "dalam folder yang sama dengan app.py."
    )
    st.stop()

except Exception as error:
    st.error(f"Model gagal dimuat: {error}")
    st.stop()


# ================= INPUT SECTION =================

st.markdown("""
<div class="section-title">
    Let's Analyze a Tweet!
</div>

<div class="section-subtitle">
    Masukkan teks tweet dalam bahasa Inggris pada kolom berikut.
    Kemudian klik tombol untuk mendapatkan hasil klasifikasi.
</div>
""", unsafe_allow_html=True)


# ================= EXAMPLE TWEETS =================

with st.expander("💡 Lihat contoh teks untuk pengujian"):

    st.markdown("**Example 1 — Neutral Tweet**")

    st.code(
        "Everyone deserves respect and kindness. "
        "We should treat each other equally.",
        language=None
    )

    st.markdown("**Example 2 — Offensive Tweet**")

    st.code(
        "You are useless and nobody wants to listen to you.",
        language=None
    )

    st.caption(
        "Contoh digunakan untuk mencoba aplikasi. "
        "Hasil prediksi ditentukan oleh model."
    )


# ================= PREDICTION FORM =================

with st.form("prediction_form"):

    tweet = st.text_area(
        "Your Tweet (English)",
        placeholder=(
            "Example: People should respect each other "
            "regardless of their background..."
        ),
        height=150,
        max_chars=5000
    )

    submitted = st.form_submit_button(
        "🔍  Analyze Tweet",
        use_container_width=True
    )


# ================= PREDICTION PROCESS =================

if submitted:

    if not tweet.strip():

        st.warning(
            "Silakan masukkan teks tweet terlebih dahulu."
        )

    else:

        input_data = pd.DataFrame({
            "tweet_text": [tweet.strip()]
        })

        try:

            prediction = model.predict(input_data)[0]

            category = get_category_info(prediction)

            st.markdown("---")

            st.markdown("""
            <div class="section-title">
                Prediction Result
            </div>
            """, unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="result-card">

                    <div class="result-label">
                        PREDICTED CATEGORY
                    </div>

                    <div class="result-name">
                        {category["name"]}
                    </div>

                    <div class="result-description">
                        {category["description"]}
                    </div>

                    <div style="margin-top:12px;color:#A88B68;font-size:13px;">
                        Dataset label: <b>{prediction}</b>
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


            # ================= PROBABILITY =================

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(input_data)[0]

                if (
                    hasattr(model, "named_steps")
                    and "classifier" in model.named_steps
                ):
                    classes = model.named_steps[
                        "classifier"
                    ].classes_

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


                st.markdown("### Category Probability")

                st.caption(
                    "Persentase menunjukkan probabilitas keluaran "
                    "model untuk masing-masing kategori."
                )


                for _, row in result.iterrows():

                    info = get_category_info(row["label"])

                    score = float(row["score"])

                    name_col, value_col = st.columns([5, 1])

                    with name_col:

                        st.markdown(
                            f"**{info['name']}**"
                        )

                        st.progress(
                            max(0.0, min(score, 1.0))
                        )

                    with value_col:

                        st.markdown(
                            f"**{score * 100:.2f}%**"
                        )


            st.info(
                "Catatan: Hasil merupakan prediksi otomatis berdasarkan "
                "pola pada data pelatihan. Hasil model bukan penilaian "
                "mutlak terhadap seseorang atau suatu percakapan."
            )


        except Exception as error:

            st.error(
                f"Prediksi gagal dilakukan: {error}"
            )


# ================= FOOTER =================

st.markdown("""
<div class="footer">

    <b>CYBERBULLYING TWEET CLASSIFIER</b>

    <br>

    Big Data & Machine Learning | Kelompok 5

    <br>

    Multiclass Classification • TF-IDF • UAS Project 2026

</div>
""", unsafe_allow_html=True)

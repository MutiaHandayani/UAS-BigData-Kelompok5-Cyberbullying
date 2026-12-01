
import streamlit as st
import pandas as pd
import joblib
import html
from pathlib import Path

# =====================================================
# CYBERBULLYING TWEET CLASSIFIER
# GROUP 5 - BIG DATA & MACHINE LEARNING
# =====================================================

st.set_page_config(
    page_title="Cyberbullying Tweet Classifier",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# BEIGE LUXURY DESIGN
# =====================================================

st.markdown("""
<style>

/* GLOBAL */
.stApp {
    background-color: #F5F0E7;
    color: #514333;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* HERO */
.hero {
    background: linear-gradient(120deg, #403326, #776148, #B49A7B);
    padding: 42px;
    border-radius: 23px;
    margin-bottom: 28px;
    box-shadow: 0 12px 30px rgba(64,51,38,0.13);
}

.hero-tag {
    color: #E9DCC8;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 16px;
}

.hero h1 {
    color: #FFFFFF;
    font-size: 36px;
    font-weight: 850;
    margin-bottom: 12px;
}

.hero p {
    color: #F4EBDD;
    font-size: 15px;
    line-height: 1.8;
    max-width: 850px;
}

.hero-note {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    color: #FFF9F0;
    padding: 8px 14px;
    border-radius: 30px;
    font-size: 12px;
    margin-top: 10px;
}

/* SECTION TITLE */
.section-title {
    font-size: 23px;
    font-weight: 800;
    color: #514333;
    margin-bottom: 5px;
}

.section-subtitle {
    font-size: 14px;
    color: #8A7965;
    line-height: 1.7;
    margin-bottom: 18px;
}

/* GUIDE CARDS */
.guide-card {
    background: #FFFCF7;
    border: 1px solid #E8DCCB;
    border-radius: 16px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 4px 15px rgba(64,51,38,0.04);
}

.guide-number {
    color: #A88B68;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}

.guide-icon {
    font-size: 26px;
    margin: 10px 0;
}

.guide-title {
    color: #514333;
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 7px;
}

.guide-text {
    color: #897A68;
    font-size: 13px;
    line-height: 1.6;
}

/* CATEGORY CARDS */
.category-card {
    background: #FFFCF7;
    border: 1px solid #E8DCCB;
    border-radius: 13px;
    padding: 15px 17px;
    min-height: 105px;
    margin-bottom: 10px;
}

.category-name {
    color: #65513A;
    font-size: 14px;
    font-weight: 800;
    margin-bottom: 6px;
}

.category-description {
    color: #897A68;
    font-size: 12px;
    line-height: 1.6;
}

/* INPUT */
div[data-testid="stTextArea"] textarea {
    background: #FFFCF7;
    color: #514333;
    border: 1px solid #D9CBB7;
    border-radius: 13px;
    font-size: 15px;
    padding: 14px;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #A88B68;
    box-shadow: 0 0 0 1px #A88B68;
}

/* SUBMIT BUTTON */
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #806B52, #A88B68);
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 49px;
    font-size: 15px;
    font-weight: 800;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #514333;
    color: white;
    border: none;
}

/* RESULT */
.result-card {
    background: #FFFCF7;
    border: 1px solid #E8DCCB;
    border-left: 6px solid #A88B68;
    border-radius: 17px;
    padding: 25px;
    margin: 12px 0 20px 0;
    box-shadow: 0 7px 20px rgba(64,51,38,0.06);
}

.result-label {
    color: #A88B68;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.result-name {
    color: #514333;
    font-size: 27px;
    font-weight: 850;
    margin: 9px 0;
}

.result-description {
    color: #897A68;
    font-size: 14px;
    line-height: 1.7;
}

.result-badge {
    display: inline-block;
    background: #EFE5D5;
    color: #705A40;
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 800;
    margin-top: 12px;
}

/* PROBABILITY */
div[data-testid="stProgress"] > div > div {
    background-color: #A88B68;
}

/* EXPANDER */
div[data-testid="stExpander"] {
    background: #FFFCF7;
    border: 1px solid #E8DCCB;
    border-radius: 13px;
}

/* FOOTER */
.footer {
    border-top: 1px solid #E5D9C7;
    text-align: center;
    padding: 25px 10px;
    margin-top: 35px;
    color: #897A68;
    font-size: 13px;
    line-height: 1.9;
}

.footer strong {
    color: #514333;
}

/* ALERT */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# CATEGORY INFORMATION
# =====================================================

CATEGORY_INFO = {
    "age": {
        "name": "Age",
        "description": "Cyberbullying yang menargetkan seseorang berdasarkan usia."
    },
    "ethnicity": {
        "name": "Ethnicity",
        "description": "Cyberbullying yang berkaitan dengan etnis atau latar belakang seseorang."
    },
    "gender": {
        "name": "Gender",
        "description": "Cyberbullying yang menargetkan seseorang berdasarkan gender."
    },
    "not_cyberbullying": {
        "name": "Not Cyberbullying",
        "description": "Tweet yang tidak terindikasi sebagai tindakan cyberbullying."
    },
    "other_cyberbullying": {
        "name": "Other Cyberbullying",
        "description": "Cyberbullying yang tidak termasuk kategori khusus lainnya."
    },
    "religion": {
        "name": "Religion",
        "description": "Cyberbullying yang menargetkan seseorang berdasarkan agama."
    }
}


def get_category_info(label):
    key = str(label).strip().lower()

    return CATEGORY_INFO.get(
        key,
        {
            "name": str(label).replace("_", " ").title(),
            "description": "Kategori berdasarkan hasil klasifikasi model."
        }
    )


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">

    <div class="hero-tag">
        PROJECT UAS | BIG DATA & MACHINE LEARNING | GROUP 5
    </div>

    <h1>🛡️ Cyberbullying Tweet Classifier</h1>

    <p>
        Kenali kategori cyberbullying melalui analisis teks tweet
        menggunakan Machine Learning. Aplikasi ini mengklasifikasikan
        teks ke dalam enam kategori berdasarkan model yang telah dilatih.
        Masukkan tweet berbahasa Inggris untuk memulai analisis.
    </p>

    <div class="hero-note">
        ✦ Multiclass Text Classification
    </div>

</div>
""", unsafe_allow_html=True)


# =====================================================
# HOW TO USE
# =====================================================

st.markdown("""
<div class="section-title">
    How Does It Work?
</div>

<div class="section-subtitle">
    Gunakan aplikasi melalui tiga langkah sederhana berikut.
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3, gap="medium")

with c1:
    st.markdown("""
    <div class="guide-card">
        <div class="guide-number">STEP 01</div>
        <div class="guide-icon">📝</div>
        <div class="guide-title">Enter a Tweet</div>
        <div class="guide-text">
            Masukkan teks tweet berbahasa Inggris
            yang ingin dianalisis.
        </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="guide-card">
        <div class="guide-number">STEP 02</div>
        <div class="guide-icon">⚙️</div>
        <div class="guide-title">Analyze Text</div>
        <div class="guide-text">
            Model TF-IDF dan Machine Learning
            memproses teks secara otomatis.
        </div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="guide-card">
        <div class="guide-number">STEP 03</div>
        <div class="guide-icon">📊</div>
        <div class="guide-title">View Prediction</div>
        <div class="guide-text">
            Lihat kategori hasil prediksi
            beserta probabilitasnya.
        </div>
    </div>
    """, unsafe_allow_html=True)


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
        "Model tidak ditemukan. Pastikan file "
        "best_cyberbullying_pipeline.joblib berada "
        "dalam folder yang sama dengan app.py."
    )
    st.stop()

except Exception as error:
    st.error(f"Model gagal dimuat: {error}")
    st.stop()


# =====================================================
# CATEGORY GUIDE
# =====================================================

st.write("")

st.markdown("""
<div class="section-title">
    Understanding the Categories
</div>

<div class="section-subtitle">
    Model menggunakan enam kategori target dari dataset Kelompok 5.
</div>
""", unsafe_allow_html=True)

categories = [
    ("AGE", "Age", "Serangan atau hinaan berdasarkan usia."),
    ("ETHNICITY", "Ethnicity", "Serangan berdasarkan etnis."),
    ("GENDER", "Gender", "Serangan berdasarkan gender."),
    ("NOT CYBERBULLYING", "Not Cyberbullying", "Tweet yang tidak termasuk cyberbullying."),
    ("OTHER", "Other Cyberbullying", "Cyberbullying kategori lainnya."),
    ("RELIGION", "Religion", "Serangan berdasarkan agama.")
]

category_cols = st.columns(3, gap="medium")

for i, (label, name, description) in enumerate(categories):

    with category_cols[i % 3]:

        st.markdown(
            f"""
            <div class="category-card">
                <div class="category-name">{label}</div>
                <div class="category-description">
                    {description}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =====================================================
# TWEET INPUT
# =====================================================

st.write("")

st.markdown("""
<div class="section-title">
    🔍 Try the Classifier
</div>

<div class="section-subtitle">
    Masukkan satu teks tweet dalam bahasa Inggris.
    Klik tombol prediksi untuk melihat hasil klasifikasi.
</div>
""", unsafe_allow_html=True)


# =====================================================
# EXAMPLE TWEETS
# =====================================================

with st.expander("💡 Show Example Tweets"):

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
        "Contoh hanya digunakan untuk mencoba aplikasi. "
        "Hasil prediksi ditentukan oleh model."
    )


# =====================================================
# INPUT FORM
# =====================================================

with st.form("tweet_prediction_form"):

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
        "🔍 ANALYZE TWEET",
        use_container_width=True
    )


# =====================================================
# PREDICTION
# =====================================================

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
                📊 Prediction Results
            </div>

            <div class="section-subtitle">
                Berikut merupakan hasil klasifikasi dari teks yang dimasukkan.
            </div>
            """, unsafe_allow_html=True)

            safe_name = html.escape(category["name"])
            safe_description = html.escape(category["description"])
            safe_label = html.escape(str(prediction))

            st.markdown(
                f"""
                <div class="result-card">

                    <div class="result-label">
                        PREDICTED CATEGORY
                    </div>

                    <div class="result-name">
                        {safe_name}
                    </div>

                    <div class="result-description">
                        {safe_description}
                    </div>

                    <div class="result-badge">
                        Dataset Label: {safe_label}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )


            # =========================================
            # PROBABILITY
            # =========================================

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(input_data)[0]

                classes = getattr(model, "classes_", None)

                if classes is None and hasattr(model, "named_steps"):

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

                    st.markdown("### Category Probability")

                    st.caption(
                        "Persentase berikut menunjukkan probabilitas "
                        "prediksi model untuk setiap kategori."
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
                                f"**{score * 100:.2f}%**"
                            )


            st.info(
                "Catatan: Hasil merupakan prediksi otomatis berdasarkan "
                "pola pada dataset pelatihan. Probabilitas bukan "
                "kepastian mutlak mengenai suatu tweet."
            )

        except Exception as error:

            st.error(
                f"Prediksi gagal dilakukan: {error}"
            )


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">

    <strong>🛡️ CYBERBULLYING TWEET CLASSIFIER</strong>

    <br>

    Big Data & Machine Learning | Group 5

    <br>

    Multiclass Classification • TF-IDF • Logistic Regression

    <br>

    <span style="font-size:11px;">
        UAS PROJECT 2026
    </span>

</div>
""", unsafe_allow_html=True)

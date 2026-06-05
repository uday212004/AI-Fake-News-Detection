from newspaper import Article
import streamlit as st
import pickle
import re
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer


# ─────────────────────────────────────────────
# Page Configuration
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="VeritasAI · Fake News Detector",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ─────────────────────────────────────────────
# Custom CSS — Full Design System
# ─────────────────────────────────────────────
st.markdown("""
<style>

/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600;700&family=Syne:wght@700;800&display=swap');

/* ── CSS Variables ── */
:root {
    --bg-base:        #0a0a0f;
    --bg-surface:     #111118;
    --bg-card:        #16161f;
    --bg-card-hover:  #1c1c28;
    --border:         rgba(255,255,255,0.07);
    --border-glow:    rgba(99,179,237,0.35);

    --accent-cyan:    #63b3ed;
    --accent-green:   #48bb78;
    --accent-red:     #fc8181;
    --accent-purple:  #b794f4;
    --accent-amber:   #f6ad55;

    --glow-cyan:      0 0 24px rgba(99,179,237,0.35);
    --glow-green:     0 0 24px rgba(72,187,120,0.40);
    --glow-red:       0 0 24px rgba(252,129,129,0.40);

    --text-primary:   #f0f0f8;
    --text-secondary: #8888aa;
    --text-muted:     #55556a;

    --radius-sm: 8px;
    --radius-md: 14px;
    --radius-lg: 20px;
    --radius-xl: 28px;

    --font-display: 'Syne', sans-serif;
    --font-body:    'DM Sans', sans-serif;
    --font-mono:    'Space Mono', monospace;
}

/* ── Base Reset ── */
html, body, [class*="css"] {
    font-family: var(--font-body) !important;
    color: var(--text-primary) !important;
}

.main .block-container {
    padding: 2rem 2.5rem 4rem !important;
    max-width: 1100px !important;
    background: transparent !important;
}

/* Full-page dark background */
.stApp {
    background: var(--bg-base) !important;
    background-image:
        radial-gradient(ellipse 70% 50% at 10% 10%, rgba(99,179,237,0.055) 0%, transparent 60%),
        radial-gradient(ellipse 60% 45% at 90% 80%, rgba(183,148,244,0.045) 0%, transparent 60%);
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.viewerBadge_container__1QSob { display: none; }
div[data-testid="stToolbar"] { display: none; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: var(--bg-base); }
::-webkit-scrollbar-thumb { background: rgba(99,179,237,0.3); border-radius: 99px; }

/* ─────────────────────────────
   HERO SECTION
───────────────────────────── */
.hero-wrapper {
    text-align: center;
    padding: 3.5rem 1rem 2.5rem;
    position: relative;
}

.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: var(--font-mono);
    font-size: 11px;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--accent-cyan);
    background: rgba(99,179,237,0.08);
    border: 1px solid rgba(99,179,237,0.2);
    border-radius: 99px;
    padding: 5px 14px;
    margin-bottom: 1.4rem;
}

.hero-eyebrow::before {
    content: '';
    width: 6px; height: 6px;
    background: var(--accent-cyan);
    border-radius: 50%;
    box-shadow: 0 0 8px var(--accent-cyan);
    animation: pulse-dot 2s infinite;
}

@keyframes pulse-dot {
    0%, 100% { opacity: 1; transform: scale(1); }
    50%       { opacity: 0.4; transform: scale(0.7); }
}

.hero-title {
    font-family: var(--font-display) !important;
    font-size: clamp(2.4rem, 5vw, 3.8rem) !important;
    font-weight: 800 !important;
    line-height: 1.1 !important;
    color: var(--text-primary) !important;
    margin: 0 0 0.5rem !important;
    letter-spacing: -0.02em;
    background: linear-gradient(135deg, #f0f0f8 30%, var(--accent-cyan) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    font-size: 1.05rem;
    color: var(--text-secondary);
    max-width: 560px;
    margin: 0.8rem auto 0;
    line-height: 1.7;
    font-weight: 400;
}

/* ─────────────────────────────
   STAT CARDS
───────────────────────────── */
.stat-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    margin: 2.5rem 0;
}

.stat-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-lg);
    padding: 1.5rem 1.4rem;
    position: relative;
    overflow: hidden;
    transition: border-color .25s, transform .25s;
}

.stat-card::before {
    content: '';
    position: absolute;
    inset: 0;
    border-radius: inherit;
    background: linear-gradient(135deg, rgba(99,179,237,0.06) 0%, transparent 60%);
    pointer-events: none;
}

.stat-card:hover {
    border-color: rgba(99,179,237,0.3);
    transform: translateY(-2px);
}

.stat-icon {
    font-size: 1.5rem;
    margin-bottom: 0.6rem;
    display: block;
}

.stat-label {
    font-family: var(--font-mono);
    font-size: 10px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 0.3rem;
}

.stat-value {
    font-family: var(--font-display);
    font-size: 1.75rem;
    font-weight: 800;
    color: var(--text-primary);
    line-height: 1;
}

.stat-value.cyan { color: var(--accent-cyan); }
.stat-value.green { color: var(--accent-green); }
.stat-value.purple { color: var(--accent-purple); }

/* ─────────────────────────────
   SECTION LABELS
───────────────────────────── */
.section-label {
    font-family: var(--font-mono);
    font-size: 10px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin-bottom: 0.6rem;
    display: flex;
    align-items: center;
    gap: 8px;
}

.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
}

/* ─────────────────────────────
   INPUT PANEL
───────────────────────────── */
.input-panel {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-xl);
    padding: 2rem;
    margin-bottom: 1.5rem;
}

/* Radio buttons */
.stRadio > div {
    display: flex;
    gap: 12px;
    flex-direction: row !important;
}

.stRadio > div > label {
    flex: 1;
    background: var(--bg-surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    padding: 0.65rem 1rem !important;
    cursor: pointer !important;
    text-align: center;
    font-size: 0.9rem !important;
    font-weight: 500 !important;
    color: var(--text-secondary) !important;
    transition: all .2s;
}

.stRadio > div > label:has(input:checked) {
    border-color: var(--accent-cyan) !important;
    color: var(--accent-cyan) !important;
    background: rgba(99,179,237,0.08) !important;
    box-shadow: var(--glow-cyan);
}

/* Hide radio circle */
.stRadio input[type="radio"] { display: none !important; }

/* Text Area */
.stTextArea textarea {
    background: var(--bg-surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    color: var(--text-primary) !important;
    font-family: var(--font-body) !important;
    font-size: 0.95rem !important;
    padding: 14px !important;
    resize: vertical !important;
    transition: border-color .2s, box-shadow .2s;
}

.stTextArea textarea:focus {
    border-color: var(--accent-cyan) !important;
    box-shadow: var(--glow-cyan) !important;
    outline: none !important;
}

/* Text Input */
.stTextInput input {
    background: var(--bg-surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    color: var(--text-primary) !important;
    font-family: var(--font-body) !important;
    font-size: 0.95rem !important;
    padding: 12px 14px !important;
    transition: border-color .2s, box-shadow .2s;
}

.stTextInput input:focus {
    border-color: var(--accent-cyan) !important;
    box-shadow: var(--glow-cyan) !important;
    outline: none !important;
}

/* Labels */
.stTextArea label, .stTextInput label, .stRadio label > span {
    color: var(--text-secondary) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.01em;
}

/* Word/char counters */
.meta-row {
    display: flex;
    gap: 20px;
    margin-top: 0.75rem;
}

.meta-badge {
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--text-muted);
    background: var(--bg-surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 3px 10px;
}

/* ─────────────────────────────
   PREDICT BUTTON
───────────────────────────── */
.stButton > button {
    width: 100% !important;
    height: 3.2rem !important;
    border-radius: var(--radius-md) !important;
    font-family: var(--font-body) !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.01em;
    background: linear-gradient(135deg, #3b82f6 0%, #63b3ed 100%) !important;
    color: #fff !important;
    border: none !important;
    box-shadow: 0 0 28px rgba(99,179,237,0.35), 0 4px 15px rgba(0,0,0,0.4) !important;
    transition: transform .18s, box-shadow .18s !important;
    cursor: pointer !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 0 40px rgba(99,179,237,0.5), 0 8px 25px rgba(0,0,0,0.5) !important;
}

.stButton > button:active {
    transform: translateY(0) !important;
}

/* ─────────────────────────────
   RESULT PANEL
───────────────────────────── */
.result-panel {
    border-radius: var(--radius-xl);
    padding: 2rem;
    margin: 1.5rem 0;
    border: 1px solid;
    position: relative;
    overflow: hidden;
    animation: slide-up .4s cubic-bezier(.16,1,.3,1) both;
}

@keyframes slide-up {
    from { opacity: 0; transform: translateY(18px); }
    to   { opacity: 1; transform: translateY(0); }
}

.result-panel.real {
    background: linear-gradient(135deg, rgba(72,187,120,0.07) 0%, rgba(72,187,120,0.03) 100%);
    border-color: rgba(72,187,120,0.35);
    box-shadow: var(--glow-green), inset 0 1px 0 rgba(72,187,120,0.15);
}

.result-panel.fake {
    background: linear-gradient(135deg, rgba(252,129,129,0.07) 0%, rgba(252,129,129,0.03) 100%);
    border-color: rgba(252,129,129,0.35);
    box-shadow: var(--glow-red), inset 0 1px 0 rgba(252,129,129,0.15);
}

.result-verdict {
    font-family: var(--font-display);
    font-size: 2rem;
    font-weight: 800;
    margin: 0.3rem 0 0.1rem;
    line-height: 1;
}

.result-verdict.real { color: var(--accent-green); }
.result-verdict.fake { color: var(--accent-red); }

.result-label {
    font-family: var(--font-mono);
    font-size: 10px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-muted);
}

.result-confidence {
    font-family: var(--font-mono);
    font-size: 0.9rem;
    margin-top: 0.4rem;
}

.result-confidence.real { color: var(--accent-green); }
.result-confidence.fake { color: var(--accent-red); }

/* ─────────────────────────────
   PROBABILITY BARS
───────────────────────────── */
.prob-section {
    margin-top: 1.8rem;
}

.prob-row {
    margin-bottom: 1.1rem;
}

.prob-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
}

.prob-name {
    font-size: 0.85rem;
    font-weight: 500;
    color: var(--text-secondary);
    display: flex;
    align-items: center;
    gap: 6px;
}

.prob-pct {
    font-family: var(--font-mono);
    font-size: 0.85rem;
    font-weight: 700;
}

.prob-pct.real { color: var(--accent-green); }
.prob-pct.fake { color: var(--accent-red); }

.prob-track {
    height: 7px;
    background: rgba(255,255,255,0.06);
    border-radius: 99px;
    overflow: hidden;
}

.prob-fill {
    height: 100%;
    border-radius: 99px;
    transition: width 0.8s cubic-bezier(.16,1,.3,1);
}

.prob-fill.real {
    background: linear-gradient(90deg, #38a169, var(--accent-green));
    box-shadow: 0 0 10px rgba(72,187,120,0.5);
}

.prob-fill.fake {
    background: linear-gradient(90deg, #e53e3e, var(--accent-red));
    box-shadow: 0 0 10px rgba(252,129,129,0.5);
}

/* ─────────────────────────────
   KEYWORD CHIPS
───────────────────────────── */
.keyword-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 0.5rem;
}

.keyword-chip {
    font-family: var(--font-mono);
    font-size: 12px;
    color: var(--accent-cyan);
    background: rgba(99,179,237,0.08);
    border: 1px solid rgba(99,179,237,0.22);
    border-radius: 6px;
    padding: 4px 12px;
    transition: all .2s;
}

.keyword-chip:hover {
    background: rgba(99,179,237,0.15);
    box-shadow: var(--glow-cyan);
}

/* ─────────────────────────────
   EXPANDER
───────────────────────────── */
details, .streamlit-expander {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
}

.streamlit-expander > div:first-child {
    color: var(--text-secondary) !important;
    font-size: 0.88rem !important;
}

/* ─────────────────────────────
   ALERTS / INFO
───────────────────────────── */
.stAlert {
    background: rgba(246,173,85,0.07) !important;
    border: 1px solid rgba(246,173,85,0.2) !important;
    border-radius: var(--radius-md) !important;
    color: var(--accent-amber) !important;
}

.stSuccess {
    background: rgba(72,187,120,0.07) !important;
    border: 1px solid rgba(72,187,120,0.22) !important;
    border-radius: var(--radius-md) !important;
    color: var(--accent-green) !important;
}

.stError {
    background: rgba(252,129,129,0.07) !important;
    border: 1px solid rgba(252,129,129,0.22) !important;
    border-radius: var(--radius-md) !important;
    color: var(--accent-red) !important;
}

.stWarning {
    background: rgba(246,173,85,0.07) !important;
    border: 1px solid rgba(246,173,85,0.22) !important;
    border-radius: var(--radius-md) !important;
}

/* ─────────────────────────────
   DIVIDER
───────────────────────────── */
hr {
    border: none !important;
    border-top: 1px solid var(--border) !important;
    margin: 2rem 0 !important;
}

/* ─────────────────────────────
   SIDEBAR
───────────────────────────── */
[data-testid="stSidebar"] {
    background: var(--bg-surface) !important;
    border-right: 1px solid var(--border) !important;
    padding-top: 1.5rem !important;
}

[data-testid="stSidebar"] * {
    font-family: var(--font-body) !important;
}

.sidebar-logo {
    font-family: var(--font-display);
    font-size: 1.3rem;
    font-weight: 800;
    color: var(--text-primary);
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 0 1rem 1.5rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 1.2rem;
}

.sidebar-logo span {
    color: var(--accent-cyan);
}

.sidebar-section-head {
    font-family: var(--font-mono);
    font-size: 9px;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--text-muted);
    padding: 0 1rem;
    margin: 1.2rem 0 0.6rem;
}

.history-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 0.6rem 0.9rem;
    margin: 0 0.6rem 0.5rem;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.82rem;
}

.history-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    flex-shrink: 0;
}

.history-dot.real { background: var(--accent-green); box-shadow: 0 0 6px var(--accent-green); }
.history-dot.fake { background: var(--accent-red);  box-shadow: 0 0 6px var(--accent-red);  }

.history-verdict { font-weight: 600; color: var(--text-primary); }
.history-conf    { font-family: var(--font-mono); font-size: 10px; color: var(--text-muted); margin-left: auto; }

.example-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 0.65rem 0.9rem;
    margin: 0 0.6rem 0.4rem;
    font-size: 0.8rem;
    color: var(--text-secondary);
    line-height: 1.4;
    cursor: pointer;
    transition: border-color .2s, background .2s;
}

.example-card:hover {
    border-color: rgba(99,179,237,0.3);
    background: var(--bg-card-hover);
    color: var(--text-primary);
}

/* Sidebar native elements */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    font-family: var(--font-display) !important;
    color: var(--text-primary) !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] li {
    color: var(--text-secondary) !important;
    font-size: 0.85rem !important;
}

/* ─────────────────────────────
   ABOUT SECTION
───────────────────────────── */
.about-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-top: 1rem;
}

.about-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1.2rem 1.3rem;
}

.about-card h4 {
    font-family: var(--font-mono);
    font-size: 10px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin: 0 0 0.8rem;
}

.about-item {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.85rem;
    color: var(--text-secondary);
    margin-bottom: 0.45rem;
}

.about-item::before {
    content: '▸';
    color: var(--accent-cyan);
    font-size: 0.7rem;
}

.perf-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.5rem;
    font-size: 0.85rem;
    color: var(--text-secondary);
}

.perf-badge {
    font-family: var(--font-mono);
    font-size: 12px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 4px;
}

.perf-badge.top {
    color: var(--accent-green);
    background: rgba(72,187,120,0.1);
    border: 1px solid rgba(72,187,120,0.2);
}

.perf-badge.sec {
    color: var(--text-muted);
    background: rgba(255,255,255,0.04);
    border: 1px solid var(--border);
}

/* ─────────────────────────────
   FOOTER
───────────────────────────── */
.footer {
    margin-top: 3rem;
    padding: 2rem 0 1rem;
    border-top: 1px solid var(--border);
    text-align: center;
}

.footer-brand {
    font-family: var(--font-display);
    font-size: 1.1rem;
    font-weight: 800;
    color: var(--text-primary);
    margin-bottom: 0.5rem;
}

.footer-brand span { color: var(--accent-cyan); }

.footer-meta {
    font-family: var(--font-mono);
    font-size: 11px;
    color: var(--text-muted);
    letter-spacing: 0.06em;
    margin-bottom: 0.3rem;
}

.footer-stack {
    display: flex;
    justify-content: center;
    gap: 10px;
    flex-wrap: wrap;
    margin-top: 0.8rem;
}

.stack-chip {
    font-family: var(--font-mono);
    font-size: 10px;
    color: var(--text-muted);
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 2px 9px;
}

/* ─────────────────────────────
   DISCLAIMER
───────────────────────────── */
.disclaimer-box {
    background: rgba(246,173,85,0.05);
    border: 1px solid rgba(246,173,85,0.15);
    border-radius: var(--radius-md);
    padding: 1rem 1.3rem;
    display: flex;
    gap: 12px;
    align-items: flex-start;
    margin: 1.5rem 0;
}

.disclaimer-box .icon { font-size: 1.1rem; flex-shrink: 0; margin-top: 1px; }

.disclaimer-box p {
    font-size: 0.83rem;
    color: rgba(246,173,85,0.85);
    margin: 0;
    line-height: 1.6;
}

/* ── Stray Streamlit element cleanup ── */
div[data-testid="column"] > div { padding-left: 0 !important; padding-right: 0 !important; }
div.row-widget.stRadio > div { gap: 10px; }

</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Load Model & Vectorizer
# ─────────────────────────────────────────────
model      = pickle.load(open("fake_news_model.pkl", "rb"))
vectorizer = pickle.load(open("LR_tfidf_vectorizer.pkl", "rb"))
feature_names = vectorizer.get_feature_names_out()

if "history" not in st.session_state:
    st.session_state.history = []

# ─────────────────────────────────────────────
# NLP Setup
# ─────────────────────────────────────────────
ps         = PorterStemmer()
stop_words = set(stopwords.words("english"))

def preprocess_text(text):
    text  = text.lower()
    text  = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [ps.stem(w) for w in words if w not in stop_words]
    return " ".join(words)

def predict_news(news):
    cleaned      = preprocess_text(news)
    vector       = vectorizer.transform([cleaned])
    prediction   = model.predict(vector)[0]
    probabilities = model.predict_proba(vector)[0]
    fake_prob    = probabilities[0] * 100
    real_prob    = probabilities[1] * 100
    confidence   = max(fake_prob, real_prob)
    return prediction, confidence, fake_prob, real_prob

def get_top_words(news_text):
    cleaned      = preprocess_text(news_text)
    vector       = vectorizer.transform([cleaned])
    indices      = vector.nonzero()[1]
    scores       = vector.data
    word_scores  = sorted(zip(indices, scores), key=lambda x: x[1], reverse=True)
    return [feature_names[idx] for idx, _ in word_scores[:10]]

def extract_article(url):
    try:
        article = Article(url)
        article.download()
        article.parse()
        return article.title, article.text
    except:
        return None, None


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        🔬 <span>Veritas</span>AI
    </div>
    """, unsafe_allow_html=True)

    # Recent Predictions
    st.markdown('<div class="sidebar-section-head">⏱ Recent Predictions</div>', unsafe_allow_html=True)

    if st.session_state.history:
        for item in reversed(st.session_state.history[-5:]):
            cls     = "real" if item["prediction"] == "Real News" else "fake"
            verdict = item["prediction"]
            conf    = item["confidence"]
            st.markdown(f"""
            <div class="history-card">
                <div class="history-dot {cls}"></div>
                <span class="history-verdict">{verdict}</span>
                <span class="history-conf">{conf}%</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown('<p style="color:var(--text-muted);font-size:0.8rem;padding:0 1rem;">No predictions yet.</p>', unsafe_allow_html=True)

    # Examples
    st.markdown('<div class="sidebar-section-head">💡 Try These</div>', unsafe_allow_html=True)

    examples = [
        "NASA confirms aliens landed in India yesterday.",
        "Government announces new tax reforms for 2026.",
        "WHO releases latest health guidelines for summer.",
        "Secret cure for cancer hidden by scientists for decades.",
    ]
    for ex in examples:
        st.markdown(f'<div class="example-card">"{ex}"</div>', unsafe_allow_html=True)

    # Model info
    st.markdown('<div class="sidebar-section-head">📊 Model Info</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="padding: 0 0.6rem;">
        <div class="history-card" style="flex-direction:column; align-items:flex-start; gap:4px;">
            <span style="font-size:10px;color:var(--text-muted);font-family:var(--font-mono);">ALGORITHM</span>
            <span style="font-size:0.85rem;color:var(--text-primary);font-weight:600;">Logistic Regression</span>
        </div>
        <div class="history-card" style="flex-direction:column; align-items:flex-start; gap:4px;">
            <span style="font-size:10px;color:var(--text-muted);font-family:var(--font-mono);">VECTORIZER</span>
            <span style="font-size:0.85rem;color:var(--text-primary);font-weight:600;">TF-IDF</span>
        </div>
        <div class="history-card" style="flex-direction:column; align-items:flex-start; gap:4px;">
            <span style="font-size:10px;color:var(--text-muted);font-family:var(--font-mono);">ACCURACY</span>
            <span style="font-size:0.85rem;color:var(--accent-green);font-weight:700;">98.72%</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
# MAIN CONTENT
# ─────────────────────────────────────────────



# ── Hero ──
st.markdown("""
<div class="hero-wrapper">
    <div class="hero-eyebrow">Live AI Analysis · NLP + Logistic Regression</div>
    <h1 class="hero-title">Detect Fake News<br>Instantly</h1>
    <p class="hero-subtitle">
        Paste an article, enter a headline, or drop a URL — our ML model classifies
        it in milliseconds with explainable AI insights.
    </p>
</div>
""", unsafe_allow_html=True)

# ── Stat Cards ──
st.markdown("""
<div class="stat-grid">
    <div class="stat-card">
        <span class="stat-icon">🗃️</span>
        <div class="stat-label">Dataset Size</div>
        <div class="stat-value cyan">44K+</div>
    </div>
    <div class="stat-card">
        <span class="stat-icon">🎯</span>
        <div class="stat-label">Model Accuracy</div>
        <div class="stat-value green">98.72%</div>
    </div>
    <div class="stat-card">
        <span class="stat-icon">🧠</span>
        <div class="stat-label">Algorithm</div>
        <div class="stat-value purple" style="font-size:1.15rem;padding-top:4px;">Logistic Reg.</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Input Panel ──
st.markdown('<div class="section-label">📝 Analysis Input</div>', unsafe_allow_html=True)
st.markdown('<div class="input-panel">', unsafe_allow_html=True)

input_method = st.radio(
    "Choose input mode",
    ["✍️  Text / Headline", "🔗  News URL"],
    horizontal=True,
    label_visibility="collapsed"
)

news_text = ""

if "Text" in input_method:
    news_text = st.text_area(
        "Paste your news article or headline",
        height=200,
        placeholder="Paste a news article, headline, or paragraph here...",
        label_visibility="collapsed"
    )
else:
    news_url = st.text_input(
        "Enter the URL of a news article",
        placeholder="https://example.com/news-article",
        label_visibility="collapsed"
    )
    news_text = ""

word_count = len(news_text.split()) if news_text.strip() else 0
char_count = len(news_text)

st.markdown(f"""
<div class="meta-row">
    <span class="meta-badge">📝 {word_count} words</span>
    <span class="meta-badge">🔤 {char_count} chars</span>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # close input-panel

# ── Predict Button ──
predict_clicked = st.button("🔬  Analyse Article", use_container_width=True)


# ─────────────────────────────────────────────
# Prediction Logic
# ─────────────────────────────────────────────
if predict_clicked:

    # ── URL Mode ──
    if "URL" in input_method:
        if not news_url.strip():
            st.warning("⚠️ Please enter a valid URL.")
            st.stop()

        with st.spinner("Fetching article…"):
            title, article_text = extract_article(news_url)

        if article_text is None:
            st.error("❌ Could not extract article. Try a different URL.")
            st.stop()

        st.success("✅ Article extracted successfully")

        st.markdown('<div class="section-label">📰 Extracted Article</div>', unsafe_allow_html=True)
        st.subheader(title or "Untitled")

        with st.expander("📄 View Full Article Text"):
            st.write(article_text[:3000])

        news_text = article_text

    # ── Text Mode ──
    else:
        if not news_text.strip():
            st.warning("⚠️ Please enter some news text.")
            st.stop()

    # ── Run Prediction ──
    prediction, confidence, fake_prob, real_prob = predict_news(news_text)

    is_real   = (prediction == 1)
    cls       = "real" if is_real else "fake"
    verdict   = "Real News" if is_real else "Fake News"
    icon      = "✅" if is_real else "❌"

    # Save to history
    st.session_state.history.append({
        "prediction": verdict,
        "confidence": round(confidence, 2)
    })

    # ── Result Panel ──
    st.markdown('<div class="section-label">🎯 Prediction Result</div>', unsafe_allow_html=True)

    st.markdown(f"""
    <div class="result-panel {cls}">
        <div class="result-label">Verdict</div>
        <div class="result-verdict {cls}">{icon} {verdict}</div>
        <div class="result-confidence {cls}">
            Confidence: {confidence:.2f}%
        </div>

#        <div class="prob-section">
#            <div class="prob-row">
#                <div class="prob-header">
#                    <span class="prob-name">✅ Real News</span>
#                    <span class="prob-pct real">{real_prob:.1f}%</span>
#                </div>
#                <div class="prob-track">
#                    <div class="prob-fill real" style="width:{real_prob:.1f}%"></div>
#                </div>
#            </div>
#            <div class="prob-row">
#                <div class="prob-header">
#                    <span class="prob-name">❌ Fake News</span>
#                    <span class="prob-pct fake">{fake_prob:.1f}%</span>
#                </div>
#                <div class="prob-track">
#                    <div class="prob-fill fake" style="width:{fake_prob:.1f}%"></div>
#                </div>
#            </div>
#        </div>
#    </div>
    """, unsafe_allow_html=True)

    # ── Important Keywords ──
    st.markdown('<div class="section-label">🔍 Key Influencing Words</div>', unsafe_allow_html=True)
    important_words = get_top_words(news_text)

    if important_words:
        chips = "".join([f'<span class="keyword-chip">{w}</span>' for w in important_words])
        st.markdown(f'<div class="keyword-grid">{chips}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<p style="color:var(--text-muted);font-size:0.85rem;">No significant keywords detected.</p>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Processed Text ──
    with st.expander("🧹 View Preprocessed Text"):
        st.code(preprocess_text(news_text), language=None)

    st.markdown("<br>", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Disclaimer
# ─────────────────────────────────────────────
st.markdown("""
<div class="disclaimer-box">
    <div class="icon">⚠️</div>
    <p>
        This model classifies news based on patterns learned from historical data.
        It does <strong>not</strong> verify facts from real-time sources and should
        not replace professional fact-checking.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div style="margin-top:2rem;"></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# About Section
# ─────────────────────────────────────────────
st.markdown('<div class="section-label">📖 About This Project</div>', unsafe_allow_html=True)

st.markdown("""
<div class="about-grid">
    <div class="about-card">
        <h4>🛠 NLP Pipeline</h4>
        <div class="about-item">Lowercasing & Regex Cleaning</div>
        <div class="about-item">Stopword Removal</div>
        <div class="about-item">Porter Stemming</div>
        <div class="about-item">TF-IDF Vectorization</div>
    </div>
    <div class="about-card">
        <h4>📊 Model Performance</h4>
        <div class="perf-row">
            <span>Logistic Regression</span>
            <span class="perf-badge top">98.72%</span>
        </div>
        <div class="perf-row">
            <span>Naïve Bayes</span>
            <span class="perf-badge sec">93.28%</span>
        </div>
        <div style="margin-top:1rem; border-top:1px solid var(--border); padding-top:0.8rem;">
            <div class="perf-row"><span>Total Articles</span><span style="color:var(--text-primary);font-weight:600;">44,689</span></div>
            <div class="perf-row"><span>Fake News</span><span style="color:var(--accent-red);font-weight:600;">23,478</span></div>
            <div class="perf-row"><span>Real News</span><span style="color:var(--accent-green);font-weight:600;">21,211</span></div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────
st.markdown("""
<div class="footer">
    <div class="footer-brand">🔬 <span>Veritas</span>AI</div>
    <div class="footer-meta">Built by Uday Deshmukh · 2026</div>
    <div class="footer-stack">
        <span class="stack-chip">Streamlit</span>
        <span class="stack-chip">scikit-learn</span>
        <span class="stack-chip">NLTK</span>
        <span class="stack-chip">TF-IDF</span>
        <span class="stack-chip">Logistic Regression</span>
        <span class="stack-chip">newspaper3k</span>
    </div>
</div>
""", unsafe_allow_html=True)

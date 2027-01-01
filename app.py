import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="Beyza'yı Ne Kadar Tanıyorsun?",
    page_icon="🎀",
    layout="centered",
)

# 1) Koyu/Açık mod fark etmeksizin renk ve kutu stilleri
st.markdown(
    """
    <style>
    @keyframes fallSparkle {
        0% { transform: translateY(-10vh) rotate(0deg); opacity: 0; }
        15% { opacity: 0.95; }
        85% { opacity: 0.9; }
        100% { transform: translateY(105vh) rotate(360deg); opacity: 0; }
    }
    @keyframes floatBadge {
        0%, 100% { transform: translateY(0px) rotate(-3deg); }
        50% { transform: translateY(-5px) rotate(3deg); }
    }
    .stApp, [data-testid="stAppViewContainer"] {
        background: linear-gradient(155deg, #ffe5ea 0%, #ffc9d6 55%, #ffb3c6 100%) !important;
        color: #3b0716 !important;
        overflow-x: hidden !important;
    }
    [data-testid="stHeader"] { background: transparent !important; }
    .sparkle-rain {
        position: fixed; inset: 0; pointer-events: none; z-index: 0; overflow: hidden;
    }
    .sparkle-item {
        position: absolute; top: -10vh; font-size: 22px;
        animation: fallSparkle linear infinite;
    }
    .hero-box {
        position: relative; z-index: 2;
        background: linear-gradient(135deg, #ff85a1, #e11d48);
        border: 3px solid #fff0f3; border-radius: 26px;
        padding: 22px; text-align: center; margin-bottom: 16px;
        box-shadow: 0 12px 28px rgba(159, 18, 57, 0.22);
    }
    .hero-box h1 { color: #ffffff !important; margin: 0; font-size: 1.9rem; font-weight: 800; }
    .hero-box p { color: #fff5f7 !important; margin: 8px 0 0; font-weight: 600; }
    .question-card {
        position: relative; z-index: 2;
        background: #ffd6de !important; border: 3px solid #e11d48 !important;
        border-radius: 22px !important; padding: 22px !important; margin: 16px 0 !important;
        box-shadow: 0 10px 24px rgba(190, 18, 60, 0.16);
    }
    .question-card::before {
        content: "🎀 ✨ 💗"; position: absolute; top: -14px; left: 16px;
        background: #fff1f2; border: 2px solid #fb7185; border-radius: 999px;
        padding: 2px 10px; font-size: 13px; animation: floatBadge 3s ease-in-out infinite;
    }
    .question-card::after {
        content: "🌸 ✦ 🎀"; position: absolute; bottom: -14px; right: 16px;
        background: #fff1f2; border: 2px solid #fb7185; border-radius: 999px;
        padding: 2px 10px; font-size: 13px; animation: floatBadge 3.4s ease-in-out infinite;
    }
    .q-badge {
        display: inline-block; background: #9f1239 !important; color: #ffffff !important;
        font-size: 0.82rem; font-weight: 700; padding: 4px 12px; border-radius: 999px; margin-bottom: 8px;
    }
    .q-text { color: #3b0716 !important; font-size: 1.25rem; font-weight: 800; }
    label, .stMarkdown, p, span, h1, h2, h3 { color: #3b0716 !important; }
    input[type="text"] {
        background-color: #ffe4e9 !important; color: #3b0716 !important;
        border: 2.5px solid #e11d48 !important; border-radius: 14px !important; font-weight: 600 !important;
    }
    div[data-testid="stRadio"] > div {
        background-color: #ffe0e6 !important; border: 2.5px solid #f43f5e !important;
        border-radius: 18px !important; padding: 12px 16px !important;
    }
    div[role="radiogroup"] label, div[role="radiogroup"] p, div[role="radiogroup"] span {
        color: #3b0716 !important; font-weight: 700 !important;
    }
    .stButton > button {
        width: 100%; background: linear-gradient(135deg, #fb7185, #e11d48) !important;
        color: #ffffff !important; border: 2px solid #9f1239 !important;
        border-radius: 16px !important; font-weight: 800 !important;
    }
    .stButton > button:disabled {
        background: #fecdd3 !important; color: #9f1239 !important; opacity: 1 !important;
    }
    .stat-card {
        background: #ffe0e6; border: 2.5px solid #e11d48; border-radius: 18px; padding: 14px; text-align: center;
    }
    .stat-num { font-size: 1.7rem; font-weight: 900; color: #9f1239 !important; }
    .stat-lbl { font-size: 0.9rem; font-weight: 700; color: #4c0519 !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# 2) Dökülen pembe kurdele ve ışıltılar
st.markdown(
    """
    <div class="sparkle-rain">
        <span class="sparkle-item" style="left:5%; animation-duration:7.5s; animation-delay:-1s;">🎀</span>
        <span class="sparkle-item" style="left:16%; animation-duration:6.4s; animation-delay:-4s;">✨</span>
        <span class="sparkle-item" style="left:28%; animation-duration:8.5s; animation-delay:-2s;">🌸</span>
        <span class="sparkle-item" style="left:40%; animation-duration:7.0s; animation-delay:-5s;">✦</span>
        <span class="sparkle-item" style="left:53%; animation-duration:8.1s; animation-delay:-3s;">🎀</span>
        <span class="sparkle-item" style="left:66%; animation-duration:6.7s; animation-delay:-6s;">✨</span>
        <span class="sparkle-item" style="left:78%; animation-duration:8.3s; animation-delay:-1.5s;">💗</span>
        <span class="sparkle-item" style="left:90%; animation-duration:7.2s; animation-delay:-4.5s;">🎀</span>
    </div>
    """,
    unsafe_allow_html=True,
)

QUESTIONS = [
    {"q": "Beyza'nın en sevdiği renk ne?", "options": ["siyah-kahverengi", "mor-pembe", "lacivert-beyaz", "sarı-yeşil"], "answer": "siyah-kahverengi"},
    {"q": "Beyza’nın en sevdiği yemek ne?", "options": ["pizza", "mantı", "karnıyarık", "iskender"], "answer": "karnıyarık"},
    {"q": "Beyza sinirlendiğinde ne yapar?", "options": ["dalga geçerek konuşur", "bağırır", "uyur", "ağlar"], "answer": "ağlar"},
    {"q": "Beyza’nın doğum tarihi ne?", "options": ["04/04/2007", "14/14/2006", "24/04/2007", "14/05/2008"], "answer": "14/04/2007"},
    {"q": "Beyza’nın en sevdiği çiçek ne?", "options": ["beyaz gül", "papatya", "lale", "orkide"], "answer": "beyaz gül"},
    {"q": "Beyza’nın en sevdiği tatlı?", "options": ["kazandibi", "tiramisu", "baklava", "sütlaç"], "answer": "sütlaç"},
    {"q": "Beyza’nın en sevdiği içecek?", "options": ["kola", "buzlu kahve", "limonata", "red bull"], "answer": "red bull"},
    {"q": "Beyza’nın en sevdiği arkadaşı kim?", "options": ["kuzenleri", "lise arkadaşları", "komşusu", "çocukluk arkadaşları"], "answer": "kuzenleri"},
    {"q": "Beyza’nın anne ve babasının ismi ne?", "options": ["fatma ve yusuf", "reyhan ve mehmet", "reyhan ve yusuf", "selma ve ahmet"], "answer": "reyhan ve yusuf"},
    {"q": "Beyza’nın burcu ne?", "options": ["koç", "boğa", "başak", "terazi"], "answer": "koç"},
    {"q": "Beyza’nın en sevdiği makyaj malzemesi?", "options": ["ruj", "rimel", "allık", "far paleti"], "answer": "rimel"},
]

if "step" not in st.session_state:
    st.session_state.step = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "player_name" not in st.session_state:
    st.session_state.player_name = ""

st.markdown(
    """
    <div class="hero-box">
        <h1>🎀 Beyza’yı Ne Kadar Tanıyorsun? 🎀</h1>
        <p>11 soru • Açık kırmızı kartlar • Kurdele & ışıltı yağmuru • Grafik analizi</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.session_state.player_name = st.text_input("Oyuncu Adı", value=st.session_state.player_name, placeholder="Adını yaz...")

total = len(QUESTIONS)

if st.session_state.step < total:
    idx = st.session_state.step
    item = QUESTIONS[idx]
    st.progress((idx + 1) / total)

    st.markdown(
        f"""
        <div class="question-card">
            <div class="q-badge">SORU {idx + 1} / {total}</div>
            <div class="q-text">{idx + 1}. {item["q"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    prev_choice = st.session_state.answers.get(idx, item["options"][0])
    choice = st.radio(
        "Şık seç:",
        options=item["options"],
        index=item["options"].index(prev_choice),
        key=f"radio_{idx}",
        label_visibility="collapsed",
    )
    st.session_state.answers[idx] = choice

    c1, c2 = st.columns(2)
    with c1:
        if st.button("⬅️ Önceki Soru", disabled=(idx == 0), key=f"prev_{idx}"):
            st.session_state.step -= 1
            st.rerun()
    with c2:
        label = "Sonucu Gör 🎉" if idx == total - 1 else "Sonraki Soru ➡️"
        if st.button(label, key=f"next_{idx}"):
            st.session_state.step += 1
            st.rerun()
else:
    components.html(
        """
        <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
        <script>confetti({ particleCount: 130, spread: 85, origin: { y: 0.6 } });</script>
        """,
        height=0,
    )

    rows = []
    correct_count = 0
    for i, item in enumerate(QUESTIONS):
        user_ans = st.session_state.answers.get(i, "")
        ok = user_ans == item["answer"]
        if ok:
            correct_count += 1
        rows.append({
            "Soru": f"S{i+1}",
            "Soru Metni": item["q"],
            "Senin Cevabın": user_ans,
            "Doğru Cevap": item["answer"],
            "Durum": "Doğru" if ok else "Yanlış",
            "Puan": 1 if ok else 0,
        })

    df = pd.DataFrame(rows)
    wrong_count = total - correct_count
    pct = round((correct_count / total) * 100)
    who = st.session_state.player_name.strip() or "Misafir Oyuncu"

    st.markdown(
        f"""
        <div class="question-card">
            <div class="q-badge">ANALİZ RAPORU</div>
            <div class="q-text">{who} — {correct_count}/{total} Doğru (%{pct})</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    s1, s2, s3 = st.columns(3)
    s1.markdown(f'<div class="stat-card"><div class="stat-num">{correct_count}</div><div class="stat-lbl">Doğru</div></div>', unsafe_allow_html=True)
    s2.markdown(f'<div class="stat-card"><div class="stat-num">{wrong_count}</div><div class="stat-lbl">Yanlış</div></div>', unsafe_allow_html=True)
    s3.markdown(f'<div class="stat-card"><div class="stat-num">%{pct}</div><div class="stat-lbl">Başarı</div></div>', unsafe_allow_html=True)

    g1, g2 = st.columns(2)
    with g1:
        fig_donut = go.Figure(data=[go.Pie(labels=["Doğru", "Yanlış"], values=[correct_count, wrong_count], hole=0.55, marker=dict(colors=["#e11d48", "#fda4af"]))])
        fig_donut.update_layout(title="Doğru / Yanlış", paper_bgcolor="rgba(255,224,230,0.92)", font=dict(color="#3b0716"), height=300)
        st.plotly_chart(fig_donut, use_container_width=True)
    with g2:
        fig_bar = px.bar(df, x="Soru", y="Puan", color="Durum", color_discrete_map={"Doğru": "#e11d48", "Yanlış": "#fda4af"}, title="Soru Bazlı")
        fig_bar.update_layout(paper_bgcolor="rgba(255,224,230,0.92)", plot_bgcolor="rgba(255,241,242,0.9)", font=dict(color="#3b0716"), yaxis=dict(tickvals=[0, 1], range=[0, 1.25]), height=300)
        st.plotly_chart(fig_bar, use_container_width=True)

    st.dataframe(df[["Soru", "Soru Metni", "Senin Cevabın", "Doğru Cevap", "Durum"]], use_container_width=True, hide_index=True)

    if st.button("🔄 Tekrar Oyna"):
        st.session_state.step = 0
        st.session_state.answers = {}
        st.rerun()

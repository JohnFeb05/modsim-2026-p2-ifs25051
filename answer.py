import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="✨ Dashboard Analisis Kuesioner Premium",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= CUSTOM CSS =================
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@700;800&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Animated Background */
    .main > .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        background: linear-gradient(135deg, #1a2a6c, #2c3e50, #4a6491);
        background-size: 400% 400%;
        animation: gradientBG 20s ease infinite;
    }
    
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Header Styling */
    .header-container {
        background: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(10px);
        border-radius: 24px;
        padding: 2rem;
        box-shadow: 0 15px 50px rgba(0, 0, 0, 0.35);
        margin-bottom: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.4);
        position: relative;
        overflow: hidden;
    }
    
    .header-container::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(102, 126, 234, 0.15) 0%, transparent 70%);
        z-index: 0;
    }
    
    .big-title {
        font-family: 'Montserrat', sans-serif;
        font-size: 3.2rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.75rem;
        position: relative;
        z-index: 1;
        text-shadow: 0 4px 15px rgba(102, 126, 234, 0.25);
    }
    
    .sub-title {
        font-size: 1.3rem;
        color: #5a67d8;
        text-align: center;
        font-weight: 600;
        margin-bottom: 0;
        position: relative;
        z-index: 1;
    }
    
    /* KPI Cards */
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
        gap: 1.5rem;
        margin-bottom: 2.5rem;
    }
    
    .kpi-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 22px;
        padding: 1.8rem;
        box-shadow: 0 12px 30px rgba(0, 0, 0, 0.18);
        border: 1px solid rgba(255, 255, 255, 0.3);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .kpi-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 18px 45px rgba(0, 0, 0, 0.25);
    }
    
    .kpi-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 5px;
        background: linear-gradient(90deg, #667eea, #764ba2);
    }
    
    .kpi-icon {
        font-size: 3.2rem;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .kpi-title {
        font-size: 1.1rem;
        color: #4a5568;
        font-weight: 600;
        margin-bottom: 0.75rem;
    }
    
    .kpi-value {
        font-family: 'Montserrat', sans-serif;
        font-size: 2.4rem;
        font-weight: 800;
        color: #2d3748;
        margin-bottom: 0.5rem;
    }
    
    .kpi-delta {
        font-size: 1.1rem;
        font-weight: 600;
        padding: 0.4rem 0.8rem;
        border-radius: 12px;
        display: inline-block;
    }
    
    .delta-positive {
        background: rgba(40, 167, 69, 0.15);
        color: #28a745;
    }
    
    .delta-neutral {
        background: rgba(255, 193, 7, 0.15);
        color: #ffc107;
    }
    
    .delta-negative {
        background: rgba(220, 53, 69, 0.15);
        color: #dc3545;
    }
    
    /* Section Header */
    .section-header {
        font-family: 'Montserrat', sans-serif;
        font-size: 2.1rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 2.5rem 0 1.8rem;
        padding-bottom: 0.75rem;
        border-bottom: 3px solid rgba(102, 126, 234, 0.3);
    }
    
    /* Chart Container */
    .chart-container {
        background: rgba(255, 255, 255, 0.96);
        border-radius: 24px;
        padding: 2rem;
        box-shadow: 0 15px 50px rgba(0, 0, 0, 0.22);
        margin-bottom: 2.5rem;
        border: 1px solid rgba(255, 255, 255, 0.4);
        transition: transform 0.3s ease;
    }
    
    .chart-container:hover {
        transform: scale(1.005);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a2a6c 0%, #2c3e50 100%);
        color: white;
    }
    
    [data-testid="stSidebar"] .sidebar-title {
        font-family: 'Montserrat', sans-serif;
        color: white;
        font-size: 1.8rem;
        font-weight: 700;
        text-align: center;
        padding: 1.5rem 0 1.2rem;
        border-bottom: 2px solid rgba(255, 255, 255, 0.2);
        margin-bottom: 1.8rem;
    }
    
    [data-testid="stSidebar"] .stRadio > div {
        background: rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 0.8rem;
    }
    
    [data-testid="stSidebar"] .stRadio label {
        color: rgba(255, 255, 255, 0.95) !important;
        font-weight: 500;
        padding: 0.8rem 1.2rem;
        border-radius: 12px;
        transition: all 0.3s ease;
    }
    
    [data-testid="stSidebar"] .stRadio label:hover {
        background: rgba(255, 255, 255, 0.2);
        color: white !important;
    }
    
    /* Divider */
    .divider {
        height: 4px;
        background: linear-gradient(90deg, transparent, #667eea, #764ba2, #4a6491, transparent);
        margin: 2.5rem 0;
        border-radius: 2px;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2.5rem 1.5rem;
        color: rgba(255, 255, 255, 0.85);
        font-size: 1.05rem;
        background: rgba(0, 15, 45, 0.7);
        border-radius: 20px;
        margin-top: 2rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.15);
    }
    
    /* Badge Styling */
    .badge-container {
        display: flex;
        flex-wrap: wrap;
        gap: 0.75rem;
        margin: 1.5rem 0;
    }
    
    .badge {
        padding: 0.55rem 1.3rem;
        border-radius: 50px;
        font-weight: 600;
        font-size: 0.95rem;
        display: inline-flex;
        align-items: center;
        gap: 0.6rem;
    }
    
    .badge-positive {
        background: rgba(40, 167, 69, 0.15);
        color: #28a745;
        border: 1px solid rgba(40, 167, 69, 0.3);
    }
    
    .badge-neutral {
        background: rgba(255, 193, 7, 0.15);
        color: #856404;
        border: 1px solid rgba(255, 193, 7, 0.4);
    }
    
    .badge-negative {
        background: rgba(220, 53, 69, 0.15);
        color: #721c24;
        border: 1px solid rgba(220, 53, 69, 0.3);
    }
    
    /* Insight Box */
    .insight-box {
        background: linear-gradient(135deg, #e0f7fa 0%, #bbdefb 100%);
        border-left: 4px solid #0288d1;
        border-radius: 0 12px 12px 0;
        padding: 1.4rem;
        margin: 1.8rem 0;
    }
    
    .insight-title {
        font-weight: 700;
        color: #01579b;
        margin-bottom: 0.6rem;
        display: flex;
        align-items: center;
        gap: 0.7rem;
    }
    
    /* Loading Animation */
    .loading-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 4rem 2rem;
    }
    
    .loading-spinner {
        width: 80px;
        height: 80px;
        border: 6px solid rgba(255, 255, 255, 0.3);
        border-top: 6px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
        margin-bottom: 1.8rem;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .loading-text {
        font-size: 1.6rem;
        font-weight: 700;
        color: white;
        background: linear-gradient(135deg, #667eea, #764ba2);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
    }
    
    /* Button Styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 14px;
        padding: 0.95rem 2.2rem;
        font-weight: 600;
        font-size: 1.05rem;
        transition: all 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.45);
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 25px rgba(102, 126, 234, 0.6);
    }
    
    /* Dataframe Styling */
    .dataframe-container {
        border-radius: 16px;
        overflow: hidden;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
        margin: 1.8rem 0;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .big-title {
            font-size: 2.4rem;
        }
        .sub-title {
            font-size: 1.1rem;
        }
        .kpi-value {
            font-size: 2rem;
        }
        .section-header {
            font-size: 1.8rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ================= DATA LOADING WITH ANIMATION =================
col_load1, col_load2, col_load3 = st.columns([1, 2, 1])
with col_load2:
    st.markdown("""
    <div class="loading-container">
        <div class="loading-spinner"></div>
        <div class="loading-text">Mengolah Data Kuesioner...</div>
        <div style="color: rgba(255,255,255,0.85); margin-top: 1rem; font-size: 1.1rem;">
            Memproses 17 pertanyaan dari seluruh responden
        </div>
    </div>
    """, unsafe_allow_html=True)

# Simulate smooth loading experience
import time
time.sleep(0.8)

# Load data
try:
    df = pd.read_excel("data_kuesioner.xlsx")
    if "Partisipan" in df.columns:
        data_q = df.drop(columns=["Partisipan"])
    else:
        data_q = df.copy()
        st.warning("⚠️ Kolom 'Partisipan' tidak ditemukan. Seluruh kolom dianggap sebagai pertanyaan.")
except FileNotFoundError:
    st.error("❌ File 'data_kuesioner.xlsx' tidak ditemukan! Pastikan file berada di direktori yang sama.")
    st.stop()
except Exception as e:
    st.error(f"❌ Terjadi kesalahan: {str(e)}")
    st.stop()

# ================= CONSTANTS & MAPPINGS =================
skor_map = {"SS": 6, "S": 5, "CS": 4, "CTS": 3, "TS": 2, "STS": 1}
kategori_map = {
    "SS": "Positif", "S": "Positif",
    "CS": "Netral",
    "CTS": "Negatif", "TS": "Negatif", "STS": "Negatif"
}
order_jawaban = ["SS", "S", "CS", "CTS", "TS", "STS"]
order_kategori = ["Positif", "Netral", "Negatif"]
color_map = {"Positif": "#28a745", "Netral": "#ffc107", "Negatif": "#dc3545"}

# ================= DATA PREPARATION =================
stacked = data_q.stack().reset_index()
stacked.columns = ["Responden", "Pertanyaan", "Jawaban"]
stacked["Kategori"] = stacked["Jawaban"].map(kategori_map)
stacked["Skor"] = stacked["Jawaban"].map(skor_map)
skor_df = data_q.replace(skor_map)
overall_avg_score = skor_df.values.mean()

total_responden = len(df)
total_pertanyaan = data_q.shape[1]
total_jawaban = len(stacked)

# Kategori counts
positif_count = (stacked["Kategori"] == "Positif").sum()
netral_count = (stacked["Kategori"] == "Netral").sum()
negatif_count = (stacked["Kategori"] == "Negatif").sum()

# ================= HEADER =================
st.markdown("""
<div class="header-container">
    <div class="big-title">✨ Dashboard Analisis Kuesioner Premium</div>
    <div class="sub-title">Studi Kasus 3.1 – Pemodelan dan Simulasi • Analisis Mendalam Respons Mahasiswa</div>
</div>
""", unsafe_allow_html=True)

# ================= KPI CARDS =================
st.markdown('<div class="kpi-grid">', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">👥</div>
        <div class="kpi-title">TOTAL RESPONDEN</div>
        <div class="kpi-value">{total_responden}</div>
        <div class="kpi-delta delta-positive">+{total_responden} responden</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">📝</div>
        <div class="kpi-title">TOTAL PERTANYAAN</div>
        <div class="kpi-value">17</div>
        <div class="kpi-delta delta-neutral">Q1 - Q17</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">⭐</div>
        <div class="kpi-title">RATA-RATA SKOR</div>
        <div class="kpi-value">{overall_avg_score:.2f}</div>
        <div class="kpi-delta delta-positive">Skala 1-6</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon">📊</div>
        <div class="kpi-title">TOTAL JAWABAN</div>
        <div class="kpi-value">{total_jawaban}</div>
        <div class="kpi-delta delta-neutral">{total_responden} × 17</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Kategori KPIs
col5, col6, col7 = st.columns(3)

with col5:
    pos_pct = (positif_count / total_jawaban) * 100
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon" style="color: #28a745; font-size: 3.0rem;">✅</div>
        <div class="kpi-title">JAWABAN POSITIF</div>
        <div class="kpi-value" style="color: #28a745;">{positif_count}</div>
        <div class="kpi-delta delta-positive">{pos_pct:.1f}% dari total</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(min(int(pos_pct), 100))

with col6:
    net_pct = (netral_count / total_jawaban) * 100
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon" style="color: #ffc107; font-size: 3.0rem;">➖</div>
        <div class="kpi-title">JAWABAN NETRAL</div>
        <div class="kpi-value" style="color: #856404;">{netral_count}</div>
        <div class="kpi-delta delta-neutral">{net_pct:.1f}% dari total</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(min(int(net_pct), 100))

with col7:
    neg_pct = (negatif_count / total_jawaban) * 100
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-icon" style="color: #dc3545; font-size: 3.0rem;">❌</div>
        <div class="kpi-title">JAWABAN NEGATIF</div>
        <div class="kpi-value" style="color: #dc3545;">{negatif_count}</div>
        <div class="kpi-delta delta-negative">{neg_pct:.1f}% dari total</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(min(int(neg_pct), 100))

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ================= SIDEBAR =================
with st.sidebar:
    st.markdown('<div class="sidebar-title">🧭 Navigasi Analisis</div>', unsafe_allow_html=True)
    
    menu = st.radio("Pilih Visualisasi", [
        "🏠 Dashboard Utama",
        "📊 Distribusi Jawaban",
        "🥧 Proporsi Jawaban",
        "📈 Distribusi per Pertanyaan",
        "⭐ Rata-rata Skor",
        "🏷️ Kategori Jawaban",
        "🎯 Analisis Mendalam (Bonus)"
    ], index=0)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Scale Information
    st.markdown("### 📏 Skala Pengukuran")
    st.markdown("""
    <div class="badge-container">
        <div class="badge badge-positive">⭐⭐⭐⭐⭐⭐ SS = 6</div>
        <div class="badge badge-positive">⭐⭐⭐⭐⭐ S = 5</div>
        <div class="badge badge-neutral">⭐⭐⭐⭐ CS = 4</div>
        <div class="badge badge-negative">⭐⭐⭐ CTS = 3</div>
        <div class="badge badge-negative">⭐⭐ TS = 2</div>
        <div class="badge badge-negative">⭐ STS = 1</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🎯 Kategori Sikap")
    st.markdown("""
    <div class="badge-container">
        <div class="badge badge-positive">✅ Positif: SS + S</div>
        <div class="badge badge-neutral">➖ Netral: CS</div>
        <div class="badge badge-negative">❌ Negatif: CTS + TS + STS</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Quick Stats
    st.markdown("### 📈 Statistik Cepat")
    st.metric("Skor Tertinggi", f"{skor_df.max().max():.0f}")
    st.metric("Skor Terendah", f"{skor_df.min().min():.0f}")
    st.metric("Deviasi Standar", f"{skor_df.std().mean():.2f}")
    st.metric("Konsistensi", f"{(1 - skor_df.std().mean()/overall_avg_score)*100:.1f}%")

# ================= MAIN CONTENT =================
if menu == "🏠 Dashboard Utama":
    st.markdown('<div class="section-header">🌟 Overview Analisis Kuesioner</div>', unsafe_allow_html=True)
    
    col_main1, col_main2 = st.columns([2, 1])
    
    with col_main1:
        st.markdown("""
        ### 📊 Analisis Komprehensif Respons Kuesioner
        
        Dashboard ini menyajikan analisis mendalam terhadap respons kuesioner dari **17 pertanyaan** yang dijawab oleh seluruh responden. 
        
        **Fokus Analisis:**
        - 📈 Distribusi jawaban untuk mengidentifikasi pola respons
        - 🎯 Kategori sikap (positif/netral/negatif) untuk mengukur sentimen keseluruhan
        - ⭐ Rata-rata skor per pertanyaan untuk mengevaluasi tingkat persetujuan
        - 🔍 Korelasi antar pertanyaan untuk mengidentifikasi hubungan pola jawaban
        
        **Insight Utama:**
        """)
        
        # Generate main insights
        dominant_category = "Positif" if positif_count > max(netral_count, negatif_count) else "Netral" if netral_count > negatif_count else "Negatif"
        sentiment = "Sangat Positif" if dominant_category == "Positif" and positif_count > 60 else "Positif" if dominant_category == "Positif" else "Netral" if dominant_category == "Netral" else "Perlu Perhatian"
        
        st.markdown(f"""
        <div class="insight-box">
            <div class="insight-title">💡 Insight Kunci</div>
            <div style="color: #01579b; line-height: 1.6;">
                • Kategori dominan: <b>{dominant_category}</b> ({max(positif_count, netral_count, negatif_count)} jawaban)<br>
                • Sentimen keseluruhan: <b>{sentiment}</b><br>
                • Rata-rata skor: <b>{overall_avg_score:.2f}</b> dari skala 6 (termasuk dalam kategori <b>{'Tinggi' if overall_avg_score > 4.5 else 'Sedang' if overall_avg_score > 3.5 else 'Rendah'}</b>)<br>
                • Konsistensi respons: <b>{(1 - skor_df.std().mean()/overall_avg_score)*100:.1f}%</b> (semakin tinggi semakin konsisten)
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Top 3 questions by average score
        avg_scores = skor_df.mean().sort_values(ascending=False)
        st.markdown("### 🏆 Top 3 Pertanyaan dengan Skor Tertinggi")
        for i, (q, score) in enumerate(avg_scores.head(3).items(), 1):
            badge_color = "positive" if score >= 5 else "neutral" if score >= 4 else "negative"
            st.markdown(f"""
            <div class="badge badge-{badge_color}" style="width: 100%; margin-bottom: 0.8rem; padding: 0.9rem; font-size: 1.05rem;">
                {i}. {q} → Skor: {score:.2f} ⭐
            </div>
            """, unsafe_allow_html=True)
    
    with col_main2:
        # Category distribution pie chart
        st.markdown("### 📊 Distribusi Kategori Sikap")
        cat_data = pd.DataFrame({
            "Kategori": order_kategori,
            "Jumlah": [positif_count, netral_count, negatif_count]
        })
        
        fig_pie = px.pie(
            cat_data,
            values="Jumlah",
            names="Kategori",
            hole=0.6,
            color="Kategori",
            color_discrete_map=color_map,
            title="Komposisi Kategori Respons"
        )
        fig_pie.update_traces(
            textposition="inside",
            textinfo="percent+label",
            textfont_size=16,
            marker=dict(line=dict(color='white', width=2.5))
        )
        fig_pie.update_layout(
            title_x=0.5,
            height=420,
            margin=dict(t=60, b=20),
            showlegend=True
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
        # Quick action buttons
        st.markdown("### ⚡ Aksi Cepat")
        if st.button("Lihat Distribusi Jawaban Lengkap", use_container_width=True):
            st.session_state.menu = "📊 Distribusi Jawaban"
            st.rerun()
        if st.button("Analisis per Pertanyaan", use_container_width=True):
            st.session_state.menu = "📈 Distribusi per Pertanyaan"
            st.rerun()

elif menu == "📊 Distribusi Jawaban":
    st.markdown('<div class="section-header">📊 Distribusi Frekuensi Jawaban Keseluruhan</div>', unsafe_allow_html=True)
    
    dist = stacked["Jawaban"].value_counts().reindex(order_jawaban, fill_value=0).reset_index()
    dist.columns = ["Jawaban", "Jumlah"]
    dist["Persentase"] = (dist["Jumlah"] / dist["Jumlah"].sum() * 100).round(1)
    
    col_chart, col_stats = st.columns([3, 1])
    
    with col_chart:
        fig = px.bar(
            dist,
            x="Jawaban",
            y="Jumlah",
            text="Jumlah",
            color="Jawaban",
            category_orders={"Jawaban": order_jawaban},
            color_discrete_sequence=px.colors.qualitative.Set3,
            title="Sebaran Frekuensi Setiap Opsi Jawaban"
        )
        fig.update_traces(
            textposition="outside",
            textfont_size=16,
            marker=dict(line=dict(color='white', width=2.5)),
            hovertemplate="<b>%{x}</b><br>Jumlah: %{y}<br>Persentase: %{customdata}%<extra></extra>",
            customdata=dist["Persentase"]
        )
        fig.update_layout(
            title_x=0.5,
            yaxis_title="Frekuensi",
            xaxis_title="Opsi Jawaban",
            hovermode="x unified",
            height=520,
            font=dict(size=14),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        fig.add_hline(
            y=dist["Jumlah"].mean(),
            line_dash="dash",
            line_color="#667eea",
            annotation_text=f"Rata-rata: {dist['Jumlah'].mean():.1f}",
            annotation_position="top right"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_stats:
        st.markdown("### 📋 Statistik Jawaban")
        st.markdown(f"""
        <div style="background: rgba(102, 126, 234, 0.08); border-radius: 16px; padding: 1.5rem; margin-bottom: 1.5rem;">
            <div style="font-size: 1.1rem; font-weight: 600; color: #4a5568; margin-bottom: 0.8rem;">Total Jawaban</div>
            <div style="font-family: 'Montserrat', sans-serif; font-size: 2.2rem; font-weight: 800; color: #2d3748;">{dist['Jumlah'].sum()}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🎯 Insight")
        most_common = dist.loc[dist["Jumlah"].idxmax(), "Jawaban"]
        least_common = dist.loc[dist["Jumlah"].idxmin(), "Jawaban"]
        
        st.markdown(f"""
        <div class="insight-box">
            <div class="insight-title">✨ Temuan Utama</div>
            <div style="color: #01579b; line-height: 1.7;">
                • Opsi terbanyak: <b>{most_common}</b> ({dist['Jumlah'].max()} jawaban)<br>
                • Opsi tersedikit: <b>{least_common}</b> ({dist['Jumlah'].min()} jawaban)<br>
                • Dominasi: {most_common} {((dist['Jumlah'].max() - dist['Jumlah'].min()) / dist['Jumlah'].min() * 100):.0f}% lebih banyak dari {least_common}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Show data table
        st.markdown("### 📊 Tabel Lengkap")
        st.dataframe(
            dist[["Jawaban", "Jumlah", "Persentase"]].style
            .format({"Persentase": "{:.1f}%"})
            .background_gradient(subset=["Jumlah"], cmap="Blues", vmin=0, vmax=dist["Jumlah"].max())
            .set_properties(**{'text-align': 'center'}),
            use_container_width=True,
            height=300
        )

elif menu == "🥧 Proporsi Jawaban":
    st.markdown('<div class="section-header">🥧 Proporsi Persentase Jawaban Keseluruhan</div>', unsafe_allow_html=True)
    
    dist = stacked["Jawaban"].value_counts().reindex(order_jawaban, fill_value=0).reset_index()
    dist.columns = ["Jawaban", "Jumlah"]
    dist["Persentase"] = (dist["Jumlah"] / dist["Jumlah"].sum() * 100).round(1)
    
    col_pie, col_details = st.columns([2, 1])
    
    with col_pie:
        fig = px.pie(
            dist,
            names="Jawaban",
            values="Jumlah",
            hole=0.55,
            title="Komposisi Persentase Setiap Opsi Jawaban",
            category_orders={"Jawaban": order_jawaban},
            color_discrete_sequence=px.colors.qualitative.Set3,
            hover_data=["Persentase"]
        )
        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            textfont_size=18,
            hovertemplate="<b>%{label}</b><br>Jumlah: %{value}<br>Persentase: %{percent:.1%}<extra></extra>",
            marker=dict(line=dict(color='white', width=2.5)),
            pull=[0.08 if val == dist["Jumlah"].max() else 0 for val in dist["Jumlah"]]
        )
        fig.update_layout(
            title_x=0.5,
            height=580,
            margin=dict(t=80, b=20, l=20, r=20),
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5,
                font=dict(size=14)
            ),
            font=dict(size=15)
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_details:
        st.markdown("### 📊 Analisis Proporsi")
        
        # Highlight dominant answer
        dominant = dist.loc[dist["Jumlah"].idxmax()]
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, rgba(102,126,234,0.15), rgba(118,75,162,0.15)); 
                    border-radius: 20px; padding: 1.8rem; text-align: center; margin-bottom: 1.8rem;
                    border: 2px solid rgba(102,126,234,0.3);">
            <div style="font-size: 1.2rem; color: #4a5568; margin-bottom: 0.8rem;">Opsi Dominan</div>
            <div style="font-family: 'Montserrat', sans-serif; font-size: 2.8rem; font-weight: 800; 
                        background: linear-gradient(135deg, #667eea, #764ba2);
                        -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                {dominant['Jawaban']}
            </div>
            <div style="font-size: 1.4rem; font-weight: 700; color: #2d3748; margin-top: 0.5rem;">
                {dominant['Persentase']}%
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📈 Peringkat Opsi Jawaban")
        for idx, row in dist.iterrows():
            width = int(row["Persentase"] * 2)
            color = px.colors.qualitative.Set3[idx % len(px.colors.qualitative.Set3)]
            st.markdown(f"""
            <div style="margin-bottom: 1.3rem;">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.4rem;">
                    <span style="font-weight: 600; font-size: 1.1rem;">{row['Jawaban']}</span>
                    <span style="font-weight: 700; color: #2d3748;">{row['Persentase']}%</span>
                </div>
                <div style="background: rgba(0,0,0,0.08); border-radius: 10px; height: 12px; overflow: hidden;">
                    <div style="background: {color}; width: {row['Persentase']}%; height: 100%; border-radius: 10px;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

elif menu == "📈 Distribusi per Pertanyaan":
    st.markdown('<div class="section-header">📈 Komposisi Jawaban per Pertanyaan</div>', unsafe_allow_html=True)
    
    grouped = stacked.groupby(["Pertanyaan", "Jawaban"]).size().reset_index(name="Jumlah")
    grouped["Pertanyaan"] = pd.Categorical(grouped["Pertanyaan"], categories=data_q.columns, ordered=True)
    grouped = grouped.sort_values(["Pertanyaan", "Jawaban"])
    
    fig = px.bar(
        grouped,
        x="Pertanyaan",
        y="Jumlah",
        color="Jawaban",
        barmode="stack",
        category_orders={"Jawaban": order_jawaban},
        color_discrete_sequence=px.colors.qualitative.Set3,
        title="Distribusi Jawaban untuk Setiap Pertanyaan (Stacked Bar)"
    )
    fig.update_layout(
        title_x=0.5,
        xaxis_title="Pertanyaan",
        yaxis_title="Jumlah Responden",
        xaxis_tickangle=-45,
        hovermode="x unified",
        height=650,
        legend_title="Opsi Jawaban",
        font=dict(size=14),
        margin=dict(b=100)
    )
    fig.update_traces(
        marker=dict(line=dict(color='white', width=1.5)),
        hovertemplate="<b>%{x}</b><br>Jawaban %{legendgroup}: %{y}<extra></extra>"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Summary statistics
    st.markdown("### 📋 Ringkasan Statistik per Pertanyaan")
    pivot_summary = grouped.pivot(index="Pertanyaan", columns="Jawaban", values="Jumlah").fillna(0)
    pivot_summary["Total"] = pivot_summary.sum(axis=1)
    pivot_summary["Mode"] = pivot_summary.idxmax(axis=1)
    
    st.dataframe(
        pivot_summary.style
        .background_gradient(subset=order_jawaban, cmap="Blues", vmin=0)
        .background_gradient(subset=["Total"], cmap="Greens", vmin=0)
        .highlight_max(subset=["Total"], color='#e0f7fa')
        .format({col: "{:.0f}" for col in order_jawaban + ["Total"]}),
        use_container_width=True,
        height=450
    )
    
    st.markdown("""
    <div class="insight-box">
        <div class="insight-title">🔍 Insight Analisis</div>
        <div style="color: #01579b; line-height: 1.7;">
            • Pertanyaan dengan variasi jawaban paling beragam menunjukkan topik yang kontroversial atau ambigu<br>
            • Pertanyaan dengan dominasi satu opsi jawaban menunjukkan konsensus kuat responden<br>
            • Pola "SS/S" yang dominan mengindikasikan kepuasan/dukungan tinggi terhadap aspek yang ditanyakan
        </div>
    </div>
    """, unsafe_allow_html=True)

elif menu == "⭐ Rata-rata Skor":
    st.markdown('<div class="section-header">⭐ Analisis Rata-rata Skor per Pertanyaan</div>', unsafe_allow_html=True)
    
    avg = skor_df.mean().reset_index()
    avg.columns = ["Pertanyaan", "Rata-rata Skor"]
    avg["Pertanyaan"] = pd.Categorical(avg["Pertanyaan"], categories=data_q.columns, ordered=True)
    avg = avg.sort_values("Pertanyaan").reset_index(drop=True)
    avg["Rank"] = avg["Rata-rata Skor"].rank(ascending=False).astype(int)
    
    col_chart, col_insight = st.columns([3, 1])
    
    with col_chart:
        fig = px.bar(
            avg,
            x="Pertanyaan",
            y="Rata-rata Skor",
            text="Rata-rata Skor",
            color="Rata-rata Skor",
            color_continuous_scale="RdYlGn",
            title="Tingkat Persetujuan per Pertanyaan (Skala 1-6)"
        )
        fig.add_hline(
            y=overall_avg_score,
            line_dash="dash",
            line_color="#e53e3e",
            line_width=3,
            annotation_text=f"Rata-rata Keseluruhan: {overall_avg_score:.2f}",
            annotation_position="top right",
            annotation_font_size=15,
            annotation_font_color="#e53e3e"
        )
        fig.update_traces(
            texttemplate="%{text:.2f}",
            textposition="outside",
            textfont_size=15,
            marker=dict(line=dict(color='white', width=2.5)),
            hovertemplate="<b>%{x}</b><br>Skor: %{y:.2f}<br>Rank: %{customdata}<extra></extra>",
            customdata=avg["Rank"]
        )
        fig.update_layout(
            title_x=0.5,
            xaxis_title="Pertanyaan",
            yaxis_title="Rata-rata Skor",
            coloraxis_showscale=True,
            xaxis_tickangle=-45,
            height=600,
            font=dict(size=14),
            yaxis_range=[0.5, 6.5]
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_insight:
        st.markdown("### 🏆 Peringkat Pertanyaan")
        
        # Top 3
        st.markdown('<div style="background: rgba(40,167,69,0.08); border-radius: 16px; padding: 1.3rem; margin-bottom: 1.5rem;">', unsafe_allow_html=True)
        st.markdown("#### 🥇 Top 3 Tertinggi")
        top3 = avg.nlargest(3, "Rata-rata Skor")
        for i, (_, row) in enumerate(top3.iterrows(), 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
            st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.9rem 0;">
                <span style="font-size: 1.8rem;">{medal}</span>
                <div>
                    <div style="font-weight: 600; font-size: 1.15rem;">{row['Pertanyaan']}</div>
                    <div style="color: #28a745; font-weight: 700;">{row['Rata-rata Skor']:.2f} ⭐</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Bottom 3
        st.markdown('<div style="background: rgba(220,53,69,0.08); border-radius: 16px; padding: 1.3rem;">', unsafe_allow_html=True)
        st.markdown("#### ⚠️ Top 3 Terendah")
        bottom3 = avg.nsmallest(3, "Rata-rata Skor")
        for i, (_, row) in enumerate(bottom3.iterrows(), 1):
            st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 0.8rem; margin: 0.9rem 0;">
                <span style="font-size: 1.6rem; color: #dc3545;">⚠️</span>
                <div>
                    <div style="font-weight: 600; font-size: 1.15rem;">{row['Pertanyaan']}</div>
                    <div style="color: #dc3545; font-weight: 700;">{row['Rata-rata Skor']:.2f} ⭐</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("""
        ### 💡 Rekomendasi
        - Fokus perbaikan pada pertanyaan dengan skor terendah
        - Pertahankan keunggulan pada aspek dengan skor tertinggi
        - Analisis lebih dalam pada pertanyaan dengan skor mendekati rata-rata
        """)

elif menu == "🏷️ Kategori Jawaban":
    st.markdown('<div class="section-header">🏷️ Analisis Kategori Sikap: Positif, Netral, Negatif</div>', unsafe_allow_html=True)
    
    cat = stacked["Kategori"].value_counts().reindex(order_kategori, fill_value=0).reset_index()
    cat.columns = ["Kategori", "Jumlah"]
    cat["Persentase"] = (cat["Jumlah"] / cat["Jumlah"].sum() * 100).round(1)
    
    col_chart, col_analysis = st.columns([2, 1])
    
    with col_chart:
        fig = px.bar(
            cat,
            x="Kategori",
            y="Jumlah",
            text=cat.apply(lambda row: f'{row["Jumlah"]} ({row["Persentase"]}%)', axis=1),
            color="Kategori",
            category_orders={"Kategori": order_kategori},
            color_discrete_map=color_map,
            title="Distribusi Respons Berdasarkan Kategori Sikap"
        )
        fig.update_traces(
            textposition="outside",
            textfont_size=18,
            textfont_weight=700,
            marker=dict(line=dict(color='white', width=3)),
            hovertemplate="<b>%{x}</b><br>Jumlah: %{y}<br>Persentase: %{customdata}%<extra></extra>",
            customdata=cat["Persentase"]
        )
        fig.update_layout(
            title_x=0.5,
            yaxis_title="Jumlah Jawaban",
            xaxis_title="Kategori Sikap",
            height=550,
            font=dict(size=15),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            yaxis_gridcolor='rgba(0,0,0,0.1)'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_analysis:
        st.markdown("### 📊 Komposisi Kategori")
        
        for _, row in cat.iterrows():
            pct = row["Persentase"]
            color = color_map[row["Kategori"]]
            intensity = 0.15 if row["Kategori"] == "Positif" else 0.12 if row["Kategori"] == "Netral" else 0.1
            st.markdown(f"""
            <div style="background: {color}{hex(int(255*intensity))[2:]}; 
                        border: 2px solid {color}; border-radius: 18px; 
                        padding: 1.4rem; margin-bottom: 1.3rem;
                        box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.8rem;">
                    <span style="font-size: 1.5rem; font-weight: 700; color: {color};">{row['Kategori']}</span>
                    <span style="background: white; color: {color}; font-weight: 800; 
                                font-size: 1.8rem; padding: 0.3rem 1rem; border-radius: 14px;">
                        {pct}%
                    </span>
                </div>
                <div style="height: 16px; background: rgba(0,0,0,0.06); border-radius: 8px; overflow: hidden;">
                    <div style="height: 100%; width: {pct}%; background: {color}; border-radius: 8px;"></div>
                </div>
                <div style="text-align: center; margin-top: 0.8rem; font-weight: 600; color: {color};">
                    {row['Jumlah']} jawaban
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        # Sentiment analysis
        st.markdown("### 🎯 Analisis Sentimen")
        dominant = cat.loc[cat["Jumlah"].idxmax(), "Kategori"]
        sentiment_score = (positif_count - negatif_count) / total_jawaban * 100
        
        if sentiment_score > 30:
            sentiment = " Sangat Positif 😊"
            color = "#28a745"
        elif sentiment_score > 10:
            sentiment = " Positif 🙂"
            color = "#28a745"
        elif sentiment_score > -10:
            sentiment = " Netral 😐"
            color = "#ffc107"
        elif sentiment_score > -30:
            sentiment = " Cenderung Negatif ☹️"
            color = "#dc3545"
        else:
            sentiment = " Sangat Negatif 😞"
            color = "#dc3545"
        
        st.markdown(f"""
        <div style="background: {color}15; border-left: 4px solid {color}; 
                    border-radius: 0 14px 14px 0; padding: 1.5rem; margin-top: 1.5rem;">
            <div style="font-size: 1.2rem; margin-bottom: 0.8rem; color: {color}; font-weight: 600;">
                Sentimen Keseluruhan: {sentiment}
            </div>
            <div style="font-size: 2.8rem; font-family: 'Montserrat', sans-serif; font-weight: 800; 
                        background: linear-gradient(135deg, {color}, #1a2a6c); 
                        -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                {sentiment_score:+.1f}%
            </div>
            <div style="margin-top: 0.8rem; color: #4a5568;">
                Skor sentimen: (Positif - Negatif) / Total × 100
            </div>
        </div>
        """, unsafe_allow_html=True)

elif menu == "🎯 Analisis Mendalam (Bonus)":
    st.markdown('<div class="section-header">🎯 Analisis Mendalam & Korelasi (Bonus)</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["🧩 Heatmap Korelasi", "🎯 Analisis Kinerja", "📈 Tren Respons"])
    
    with tab1:
        st.markdown("### 🧩 Heatmap Korelasi antar Pertanyaan")
        st.caption("Mengukur kekuatan hubungan linear antar pertanyaan berdasarkan pola jawaban responden")
        
        if skor_df.shape[1] > 1:
            corr_matrix = skor_df.corr().round(2)
            
            fig = px.imshow(
                corr_matrix,
                text_auto=True,
                aspect="auto",
                color_continuous_scale="RdBu_r",
                title="Matriks Korelasi Skor Pertanyaan",
                labels=dict(color="Koefisien Korelasi"),
                zmin=-1,
                zmax=1
            )
            fig.update_layout(
                title_x=0.5,
                height=700,
                font=dict(size=12),
                coloraxis_colorbar=dict(title="Korelasi", thickness=20, len=0.9)
            )
            fig.update_traces(
                hovertemplate="Pertanyaan X: %{x}<br>Pertanyaan Y: %{y}<br>Korelasi: %{z:.2f}<extra></extra>"
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # Korelasi kuat
            high_corr = []
            for i in range(len(corr_matrix.columns)):
                for j in range(i+1, len(corr_matrix.columns)):
                    val = corr_matrix.iloc[i, j]
                    if abs(val) >= 0.7:
                        high_corr.append({
                            'P1': corr_matrix.columns[i],
                            'P2': corr_matrix.columns[j],
                            'Korelasi': val
                        })
            
            if high_corr:
                st.markdown("### ⚠️ Temuan: Korelasi Kuat Terdeteksi")
                for item in high_corr:
                    direction = "positif kuat" if item['Korelasi'] > 0 else "negatif kuat"
                    icon = "✅" if item['Korelasi'] > 0 else "⚠️"
                    st.markdown(f"""
                    <div style="background: rgba(255,193,7,0.15); border-left: 4px solid #ffc107; 
                                border-radius: 0 12px 12px 0; padding: 1.3rem; margin: 1.2rem 0;">
                        <div style="display: flex; align-items: center; gap: 0.8rem; margin-bottom: 0.7rem;">
                            <span style="font-size: 1.8rem;">{icon}</span>
                            <span style="font-weight: 700; font-size: 1.3rem;">Korelasi {direction}</span>
                        </div>
                        <div style="font-size: 1.15rem; line-height: 1.6;">
                            <b>{item['P1']}</b> ↔ <b>{item['P2']}</b>: r = {item['Korelasi']:.2f}<br>
                            <span style="color: #856404; font-style: italic;">
                                Responden yang menjawab tinggi pada {item['P1']} cenderung {'juga' if item['Korelasi'] > 0 else 'tidak'} menjawab tinggi pada {item['P2']}
                            </span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div style="background: rgba(40,167,69,0.12); border-left: 4px solid #28a745; 
                            border-radius: 0 12px 12px 0; padding: 1.5rem; margin: 1.5rem 0;">
                    <div style="display: flex; align-items: center; gap: 0.8rem; margin-bottom: 0.8rem;">
                        <span style="font-size: 1.8rem;">✅</span>
                        <span style="font-weight: 700; font-size: 1.3rem; color: #28a745;">Tidak Ada Korelasi Sangat Kuat</span>
                    </div>
                    <div style="color: #28a745; font-size: 1.1rem;">
                        Tidak ditemukan pasangan pertanyaan dengan korelasi |r| ≥ 0.7.<br>
                        Ini menunjukkan bahwa pertanyaan-pertanyaan dalam kuesioner relatif independen dan mengukur aspek yang berbeda.
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("ℹ️ Heatmap korelasi memerlukan minimal 2 pertanyaan.")
    
    with tab2:
        st.markdown("### 🎯 Analisis Kinerja Berbasis Kategori")
        
        # Prepare performance data
        performance = []
        for q in data_q.columns:
            total = len(data_q[q])
            positif = data_q[q].isin(["SS", "S"]).sum()
            netral = (data_q[q] == "CS").sum()
            negatif = data_q[q].isin(["CTS", "TS", "STS"]).sum()
            
            # Calculate performance score (weighted)
            score = (positif * 100 + netral * 50 + negatif * 0) / total
            
            performance.append({
                "Pertanyaan": q,
                "Positif": positif,
                "Netral": netral,
                "Negatif": negatif,
                "Skor Kinerja": score
            })
        
        perf_df = pd.DataFrame(performance).sort_values("Skor Kinerja", ascending=False)
        
        # Create radar chart for top 5 questions
        top5 = perf_df.head(5)
        categories = ["Positif", "Netral", "Negatif"]
        
        fig_radar = go.Figure()
        
        for idx, row in top5.iterrows():
            fig_radar.add_trace(go.Scatterpolar(
                r=[row["Positif"], row["Netral"], row["Negatif"]],
                theta=categories,
                fill='toself',
                name=row["Pertanyaan"],
                line=dict(width=3),
                marker=dict(size=8)
            ))
        
        fig_radar.update_layout(
            title="Perbandingan Komposisi Kategori: Top 5 Pertanyaan Terbaik",
            title_x=0.5,
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, max(perf_df[["Positif", "Netral", "Negatif"]].max())]
                )
            ),
            showlegend=True,
            height=600,
            font=dict(size=14)
        )
        
        st.plotly_chart(fig_radar, use_container_width=True)
        
        st.markdown("### 📊 Tabel Skor Kinerja Lengkap")
        st.dataframe(
            perf_df.style
            .background_gradient(subset=["Skor Kinerja"], cmap="RdYlGn", vmin=0, vmax=100)
            .format({"Skor Kinerja": "{:.1f}%"})
            .highlight_max(subset=["Skor Kinerja"], color='#e0f7fa')
            .highlight_min(subset=["Skor Kinerja"], color='#ffebee'),
            use_container_width=True,
            height=450
        )
    
    with tab3:
        st.markdown("### 📈 Tren Distribusi Jawaban")
        
        # Create distribution trend
        trend_data = []
        for q in data_q.columns:
            counts = data_q[q].value_counts().reindex(order_jawaban, fill_value=0)
            for jawaban, count in counts.items():
                trend_data.append({
                    "Pertanyaan": q,
                    "Jawaban": jawaban,
                    "Jumlah": count
                })
        
        trend_df = pd.DataFrame(trend_data)
        
        fig_trend = px.line(
            trend_df,
            x="Pertanyaan",
            y="Jumlah",
            color="Jawaban",
            markers=True,
            title="Tren Frekuensi Jawaban per Pertanyaan",
            category_orders={"Jawaban": order_jawaban}
        )
        fig_trend.update_layout(
            title_x=0.5,
            xaxis_title="Pertanyaan",
            yaxis_title="Frekuensi",
            hovermode="x unified",
            height=550,
            font=dict(size=14)
        )
        fig_trend.update_traces(line=dict(width=3), marker=dict(size=9, line=dict(width=2, color='white')))
        
        st.plotly_chart(fig_trend, use_container_width=True)
        
        st.markdown("""
        <div class="insight-box">
            <div class="insight-title">🔍 Pola yang Teridentifikasi</div>
            <div style="color: #01579b; line-height: 1.7;">
                • Garis yang berdekatan menunjukkan konsistensi pola jawaban<br>
                • Garis yang menyimpang menunjukkan pertanyaan dengan karakteristik unik<br>
                • Dominasi garis "SS/S" di atas menunjukkan kecenderungan positif secara umum<br>
                • Pola "U" atau "V" terbalik menunjukkan polarisasi pendapat responden
            </div>
        </div>
        """, unsafe_allow_html=True)

# ================= FOOTER =================
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="footer">
    <div style="font-size: 1.3rem; font-weight: 700; margin-bottom: 0.8rem; 
                background: linear-gradient(135deg, #667eea, #764ba2);
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
        Dashboard Analisis Kuesioner Premium
    </div>
    <div style="font-size: 1.1rem; margin: 0.5rem 0; max-width: 800px; margin-left: auto; margin-right: auto;">
        Studi Kasus 3.1 – Mata Kuliah Pemodelan dan Simulasi • Analisis Data Kuesioner Mahasiswa
    </div>
    <div style="display: flex; justify-content: center; gap: 2.5rem; margin-top: 1.2rem; flex-wrap: wrap;">
        <div>📊 Skala: SS=6, S=5, CS=4, CTS=3, TS=2, STS=1</div>
        <div>🏷️ Kategori: Positif (SS,S) | Netral (CS) | Negatif (CTS,TS,STS)</div>
        <div>✨ Dibuat dengan Streamlit & Plotly</div>
    </div>
    <div style="margin-top: 1.5rem; padding-top: 1.2rem; border-top: 1px solid rgba(255,255,255,0.2); 
                color: rgba(255,255,255,0.7); font-size: 0.95rem;">
        © 2026 Dashboard Analitik • Visualisasi Data untuk Pengambilan Keputusan yang Lebih Baik
    </div>
</div>
""", unsafe_allow_html=True)
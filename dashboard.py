import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time
from streamlit_lottie import st_lottie
import json
import requests

# ================= Page Config =================
st.set_page_config(
    page_title="📊 Dashboard Analisis Kuesioner",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= Custom CSS Styling =================
st.markdown("""
<style>
    /* Global Styles */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Background Gradient */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        background-size: 400% 400%;
        animation: gradientBG 15s ease infinite;
    }
    
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Header Styling */
    .header-container {
        background: linear-gradient(120deg, rgba(255,255,255,0.95), rgba(255,255,255,0.85));
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        margin-bottom: 2rem;
        border: 1px solid rgba(255,255,255,0.3);
    }
    
    .big-title {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.5rem;
        animation: fadeInDown 1s ease;
    }
    
    .sub-title {
        font-size: 1.1rem;
        color: #666;
        text-align: center;
        font-weight: 400;
        margin-bottom: 0;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* KPI Cards */
    .kpi-container {
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
        margin-bottom: 2rem;
    }
    
    .kpi-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        border: 1px solid rgba(255,255,255,0.18);
        transition: all 0.3s ease;
        flex: 1;
        min-width: 200px;
        text-align: center;
    }
    
    .kpi-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0,0,0,0.15);
    }
    
    .kpi-icon {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    
    .kpi-title {
        font-size: 0.9rem;
        color: #666;
        font-weight: 500;
        margin-bottom: 0.5rem;
    }
    
    .kpi-value {
        font-size: 2rem;
        font-weight: 700;
        color: #333;
    }
    
    .kpi-delta {
        font-size: 0.9rem;
        margin-top: 0.5rem;
        font-weight: 500;
    }
    
    /* Section Styling */
    .section-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 1.8rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
        padding-left: 1rem;
        border-left: 4px solid #667eea;
    }
    
    /* Chart Container */
    .chart-container {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
        border: 1px solid rgba(255,255,255,0.3);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        color: white;
    }
    
    [data-testid="stSidebar"] .sidebar-title {
        color: white;
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 1.5rem;
    }
    
    [data-testid="stSidebar"] label {
        color: rgba(255,255,255,0.9) !important;
    }
    
    [data-testid="stSidebar"] .stRadio > label {
        color: white !important;
    }
    
    /* Divider */
    .divider {
        height: 3px;
        background: linear-gradient(90deg, transparent, #667eea, #764ba2, transparent);
        margin: 2rem 0;
        border-radius: 3px;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: rgba(255,255,255,0.8);
        font-size: 0.9rem;
        background: rgba(0,0,0,0.2);
        border-radius: 10px;
        margin-top: 2rem;
    }
    
    /* Loading Animation */
    @keyframes pulse {
        0% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.05); opacity: 0.8; }
        100% { transform: scale(1); opacity: 1; }
    }
    
    .loading-text {
        text-align: center;
        font-size: 1.2rem;
        color: white;
        animation: pulse 2s infinite;
        margin: 2rem 0;
    }
    
    /* Badge/Tag Styling */
    .badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.2rem;
    }
    
    .badge-positive {
        background: #d4edda;
        color: #155724;
    }
    
    .badge-neutral {
        background: #fff3cd;
        color: #856404;
    }
    
    .badge-negative {
        background: #f8d7da;
        color: #721c24;
    }
    
    /* Progress Bar Styling */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea, #764ba2);
    }
    
    /* Button Styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.8rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
    }
    
</style>
""", unsafe_allow_html=True)

# ================= Load Data with Loading Animation =================
def load_lottie_url(url: str):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None

# Show loading animation
col_load1, col_load2, col_load3 = st.columns([1, 2, 1])
with col_load2:
    lottie_loading = load_lottie_url("https://assets5.lottiefiles.com/packages/lf20_jcikwtux.json")
    if lottie_loading:
        st_lottie(lottie_loading, height=200, key="loading")
    st.markdown('<div class="loading-text">Memuat data...</div>', unsafe_allow_html=True)

# Simulate loading time
time.sleep(1)

try:
    df = pd.read_excel("data_kuesioner.xlsx")
    if "Partisipan" in df.columns:
        data_q = df.drop(columns=["Partisipan"])
    else:
        data_q = df.copy()
except FileNotFoundError:
    st.error("❌ File 'data_kuesioner.xlsx' tidak ditemukan!")
    st.stop()
except Exception as e:
    st.error(f"❌ Error: {str(e)}")
    st.stop()

# ================= Konstanta & Mapping =================
skor_map = {"SS": 6, "S": 5, "CS": 4, "CTS": 3, "TS": 2, "STS": 1}
kategori_map = {
    "SS": "Positif", "S": "Positif",
    "CS": "Netral",
    "CTS": "Negatif", "TS": "Negatif", "STS": "Negatif"
}
order_jawaban = ["SS", "S", "CS", "CTS", "TS", "STS"]
order_kategori = ["Positif", "Netral", "Negatif"]

# ================= Persiapan Data =================
stacked = data_q.stack().reset_index()
stacked.columns = ["Responden", "Pertanyaan", "Jawaban"]
stacked["Kategori"] = stacked["Jawaban"].map(kategori_map)
stacked["Skor"] = stacked["Jawaban"].map(skor_map)
skor_df = data_q.replace(skor_map)
overall_avg_score = skor_df.values.mean()

# ================= Header dengan Gradient =================
st.markdown("""
<div class="header-container">
    <div class="big-title">📊 Dashboard Analisis Kuesioner</div>
    <div class="sub-title">Studi Kasus 3.1 – Pemodelan dan Simulasi</div>
</div>
""", unsafe_allow_html=True)

# ================= KPI Cards dengan Gradient =================
st.markdown('<div class="kpi-container">', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

total_responden = len(df)
total_pertanyaan = data_q.shape[1]
total_jawaban = len(stacked)
positif_count = (stacked["Kategori"] == "Positif").sum()
netral_count = (stacked["Kategori"] == "Netral").sum()
negatif_count = (stacked["Kategori"] == "Negatif").sum()

with col1:
    st.markdown(f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
        <div class="kpi-icon">👥</div>
        <div class="kpi-title">JUMLAH RESPONDEN</div>
        <div class="kpi-value" style="color: white;">{total_responden}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
        <div class="kpi-icon">📝</div>
        <div class="kpi-title">JUMLAH PERTANYAAN</div>
        <div class="kpi-value" style="color: white;">{total_pertanyaan}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
        <div class="kpi-icon">⭐</div>
        <div class="kpi-title">RATA-RATA SKOR</div>
        <div class="kpi-value" style="color: white;">{overall_avg_score:.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
        <div class="kpi-icon">📊</div>
        <div class="kpi-title">TOTAL JAWABAN</div>
        <div class="kpi-value" style="color: white;">{total_jawaban}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# KPI Kategori dengan Progress
col5, col6, col7 = st.columns(3)

with col5:
    pos_pct = (positif_count / total_jawaban) * 100
    st.markdown(f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);">
        <div class="kpi-icon" style="color: #28a745;">✅</div>
        <div class="kpi-title">JAWABAN POSITIF</div>
        <div class="kpi-value" style="color: #28a745;">{positif_count}</div>
        <div class="kpi-delta" style="color: #28a745;">{pos_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(int(pos_pct))

with col6:
    net_pct = (netral_count / total_jawaban) * 100
    st.markdown(f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);">
        <div class="kpi-icon" style="color: #ffc107;">➖</div>
        <div class="kpi-title">JAWABAN NETRAL</div>
        <div class="kpi-value" style="color: #ffc107;">{netral_count}</div>
        <div class="kpi-delta" style="color: #ffc107;">{net_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(int(net_pct))

with col7:
    neg_pct = (negatif_count / total_jawaban) * 100
    st.markdown(f"""
    <div class="kpi-card" style="background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);">
        <div class="kpi-icon" style="color: #dc3545;">❌</div>
        <div class="kpi-title">JAWABAN NEGATIF</div>
        <div class="kpi-value" style="color: #dc3545;">{negatif_count}</div>
        <div class="kpi-delta" style="color: #dc3545;">{neg_pct:.1f}%</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(int(neg_pct))

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ================= Sidebar dengan Styling =================
with st.sidebar:
    st.markdown('<div class="sidebar-title">📌 Navigasi Dashboard</div>', unsafe_allow_html=True)
    
    menu = st.radio("Pilih Analisis", [
        "🏠 Beranda",
        "📊 Distribusi Jawaban",
        "🥧 Proporsi Jawaban",
        "📈 Distribusi per Pertanyaan",
        "⭐ Rata-rata Skor",
        "🏷️ Kategori Jawaban",
        "🧩 Heatmap Korelasi (Bonus)"
    ], label_visibility="collapsed")
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Info Panel
    st.markdown("""
    ### ℹ️ Informasi Skala
    
    <div class="badge badge-positive">SS = 6 (Sangat Setuju)</div>
    <div class="badge badge-positive">S = 5 (Setuju)</div>
    <div class="badge badge-neutral">CS = 4 (Cukup Setuju)</div>
    <div class="badge badge-negative">CTS = 3 (Cenderung Tidak Setuju)</div>
    <div class="badge badge-negative">TS = 2 (Tidak Setuju)</div>
    <div class="badge badge-negative">STS = 1 (Sangat Tidak Setuju)</div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Quick Stats
    st.markdown("### 📊 Quick Stats")
    st.metric("Skor Tertinggi", f"{skor_df.max().max():.0f}")
    st.metric("Skor Terendah", f"{skor_df.min().min():.0f}")
    st.metric("Deviasi Standar", f"{skor_df.std().mean():.2f}")

# ================= Menu Content =================
if menu == "🏠 Beranda":
    st.markdown('<div class="section-header">Selamat Datang di Dashboard Analisis Kuesioner</div>', unsafe_allow_html=True)
    
    col_home1, col_home2 = st.columns([2, 1])
    
    with col_home1:
        st.markdown("""
        ### 🎯 Tentang Dashboard
        
        Dashboard ini dirancang khusus untuk **Studi Kasus 3.1 – Pemodelan dan Simulasi** dengan tujuan:
        
        - 📊 Menganalisis distribusi jawaban kuesioner secara komprehensif
        - 📈 Memvisualisasikan tren dan pola respons dari responden
        - 💡 Memberikan insight berbasis data untuk pengambilan keputusan
        - 🎨 Menyajikan data dalam format yang interaktif dan mudah dipahami
        
        ### 📋 Fitur Utama
        
        1. **Distribusi Jawaban** - Melihat sebaran frekuensi setiap opsi jawaban
        2. **Proporsi Jawaban** - Memahami komposisi persentase jawaban
        3. **Distribusi per Pertanyaan** - Analisis detail per item pertanyaan
        4. **Rata-rata Skor** - Evaluasi tingkat persetujuan per pertanyaan
        5. **Kategori Jawaban** - Ringkasan respons berdasarkan kategori sikap
        6. **Heatmap Korelasi** - Mengidentifikasi hubungan antar pertanyaan
        
        ### 🎨 Visualisasi Interaktif
        
        Semua grafik dilengkapi dengan:
        - ✨ Animasi halus dan transisi
        - 📱 Responsif di berbagai perangkat
        - 🎯 Tooltip informatif
        - 🖱️ Interaksi zoom dan hover
        """)
    
    with col_home2:
        # Show summary chart
        st.markdown("### 📊 Ringkasan Kategori")
        cat_summary = stacked["Kategori"].value_counts().reindex(order_kategori, fill_value=0)
        
        colors = ['#28a745', '#ffc107', '#dc3545']
        fig_pie = go.Figure(data=[go.Pie(
            labels=cat_summary.index,
            values=cat_summary.values,
            hole=0.6,
            marker=dict(colors=colors),
            textinfo='percent+label',
            textfont=dict(size=14)
        )])
        
        fig_pie.update_layout(
            title="Distribusi Kategori",
            title_x=0.5,
            showlegend=True,
            height=400
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)
        
        # Show top insight
        st.markdown("### 💡 Insight Utama")
        dominant = cat_summary.idxmax()
        st.success(f"**Kategori dominan:** {dominant} ({cat_summary.max()} jawaban)")

elif menu == "📊 Distribusi Jawaban":
    st.markdown('<div class="section-header">📊 Distribusi Jawaban Keseluruhan</div>', unsafe_allow_html=True)
    
    dist = stacked["Jawaban"].value_counts().reindex(order_jawaban, fill_value=0).reset_index()
    dist.columns = ["Jawaban", "Jumlah"]
    
    col_chart1, col_info1 = st.columns([3, 1])
    
    with col_chart1:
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
            marker=dict(line=dict(color='white', width=2))
        )
        fig.update_layout(
            title_x=0.5,
            yaxis_title="Frekuensi",
            xaxis_title="Opsi Jawaban",
            hovermode="x unified",
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_info1:
        st.markdown("### 📋 Informasi")
        st.info(f"**Total Jawaban:** {dist['Jumlah'].sum()}")
        st.info(f"**Opsi Terbanyak:** {dist.loc[dist['Jumlah'].idxmax(), 'Jawaban']}")
        st.info(f"**Opsi Tersedikit:** {dist.loc[dist['Jumlah'].idxmin(), 'Jawaban']}")
        
        st.markdown("### 🎯 Insight")
        most_common = dist.loc[dist["Jumlah"].idxmax(), "Jawaban"]
        st.success(f"Opsi **{most_common}** paling dominan dengan {dist['Jumlah'].max()} jawaban")

elif menu == "🥧 Proporsi Jawaban":
    st.markdown('<div class="section-header">🥧 Proporsi Jawaban Keseluruhan</div>', unsafe_allow_html=True)
    
    dist = stacked["Jawaban"].value_counts().reindex(order_jawaban, fill_value=0).reset_index()
    dist.columns = ["Jawaban", "Jumlah"]
    dist["Persentase"] = (dist["Jumlah"] / dist["Jumlah"].sum() * 100).round(1)
    
    col_pie1, col_pie2 = st.columns([2, 1])
    
    with col_pie1:
        fig = px.pie(
            dist,
            names="Jawaban",
            values="Jumlah",
            hole=0.5,
            title="Komposisi Persentase Setiap Opsi Jawaban",
            category_orders={"Jawaban": order_jawaban},
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hoverinfo="label+value+percent",
            textfont=dict(size=14),
            marker=dict(line=dict(color='white', width=2))
        )
        fig.update_layout(
            title_x=0.5,
            showlegend=True,
            height=550
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_pie2:
        st.markdown("### 📊 Tabel Detail")
        st.dataframe(
            dist[["Jawaban", "Jumlah", "Persentase"]].style
            .format({"Persentase": "{:.1f}%"})
            .background_gradient(subset=["Jumlah"], cmap="Blues")
            .set_properties(**{'text-align': 'center'}),
            use_container_width=True
        )
        
        st.markdown("### 🎯 Insight")
        top3 = dist.nlargest(3, "Jumlah")["Jawaban"].tolist()
        st.info(f"**Top 3:** {', '.join(top3)}")

elif menu == "📈 Distribusi per Pertanyaan":
    st.markdown('<div class="section-header">📈 Distribusi Jawaban per Pertanyaan</div>', unsafe_allow_html=True)
    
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
        title="Komposisi Jawaban untuk Setiap Pertanyaan"
    )
    fig.update_layout(
        title_x=0.5,
        xaxis_title="Pertanyaan",
        yaxis_title="Jumlah Responden",
        xaxis_tickangle=-45,
        hovermode="x unified",
        height=600,
        legend_title="Opsi Jawaban"
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Summary table
    st.markdown("### 📋 Ringkasan per Pertanyaan")
    pivot_summary = grouped.pivot(index="Pertanyaan", columns="Jawaban", values="Jumlah").fillna(0)
    st.dataframe(pivot_summary.style.background_gradient(cmap="YlOrRd"), use_container_width=True)

elif menu == "⭐ Rata-rata Skor":
    st.markdown('<div class="section-header">⭐ Rata-rata Skor per Pertanyaan</div>', unsafe_allow_html=True)
    
    avg = skor_df.mean().reset_index()
    avg.columns = ["Pertanyaan", "Rata-rata Skor"]
    avg["Pertanyaan"] = pd.Categorical(avg["Pertanyaan"], categories=data_q.columns, ordered=True)
    avg = avg.sort_values("Pertanyaan")
    
    col_score1, col_score2 = st.columns([3, 1])
    
    with col_score1:
        fig = px.bar(
            avg,
            x="Pertanyaan",
            y="Rata-rata Skor",
            text="Rata-rata Skor",
            color="Rata-rata Skor",
            color_continuous_scale="Blues",
            title="Tingkat Persetujuan per Pertanyaan (Skala 1-6)"
        )
        fig.add_hline(
            y=overall_avg_score,
            line_dash="dash",
            line_color="red",
            annotation_text=f"Rata-rata: {overall_avg_score:.2f}",
            annotation_position="top right",
            annotation_font_size=12
        )
        fig.update_traces(
            texttemplate="%{text:.2f}",
            textposition="outside",
            marker=dict(line=dict(color='white', width=2))
        )
        fig.update_layout(
            title_x=0.5,
            xaxis_title="Pertanyaan",
            yaxis_title="Rata-rata Skor",
            coloraxis_showscale=False,
            xaxis_tickangle=-45,
            height=550
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_score2:
        st.markdown("### 📊 Statistik Skor")
        st.metric("Skor Rata-rata", f"{overall_avg_score:.2f}")
        st.metric("Skor Tertinggi", f"{avg['Rata-rata Skor'].max():.2f}")
        st.metric("Skor Terendah", f"{avg['Rata-rata Skor'].min():.2f}")
        st.metric("Rentang Skor", f"{avg['Rata-rata Skor'].max() - avg['Rata-rata Skor'].min():.2f}")
        
        st.markdown("### 🎯 Insight")
        best_q = avg.loc[avg["Rata-rata Skor"].idxmax(), "Pertanyaan"]
        worst_q = avg.loc[avg["Rata-rata Skor"].idxmin(), "Pertanyaan"]
        st.success(f"✅ **Tertinggi:** {best_q}")
        st.error(f"⚠️ **Terendah:** {worst_q}")

elif menu == "🏷️ Kategori Jawaban":
    st.markdown('<div class="section-header">🏷️ Distribusi Kategori Jawaban</div>', unsafe_allow_html=True)
    
    cat = stacked["Kategori"].value_counts().reindex(order_kategori, fill_value=0).reset_index()
    cat.columns = ["Kategori", "Jumlah"]
    cat["Persentase"] = (cat["Jumlah"] / cat["Jumlah"].sum() * 100).round(1)
    
    col_cat1, col_cat2 = st.columns([2, 1])
    
    with col_cat1:
        colors_map = {"Positif": "#28a745", "Netral": "#ffc107", "Negatif": "#dc3545"}
        fig = px.bar(
            cat,
            x="Kategori",
            y="Jumlah",
            text=cat.apply(lambda row: f'{row["Jumlah"]} ({row["Persentase"]}%)', axis=1),
            color="Kategori",
            category_orders={"Kategori": order_kategori},
            color_discrete_map=colors_map,
            title="Sebaran Respons Berdasarkan Kategori Sikap"
        )
        fig.update_traces(
            textposition="outside",
            marker=dict(line=dict(color='white', width=2))
        )
        fig.update_layout(
            title_x=0.5,
            yaxis_title="Jumlah Jawaban",
            xaxis_title="Kategori Sikap",
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_cat2:
        st.markdown("### 📊 Detail Kategori")
        
        for _, row in cat.iterrows():
            color_badge = {
                "Positif": "badge-positive",
                "Netral": "badge-neutral", 
                "Negatif": "badge-negative"
            }
            st.markdown(f"""
            <div class="badge {color_badge[row['Kategori']]}">
                {row['Kategori']}: {row['Jumlah']} ({row['Persentase']}%)
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("### 🎯 Insight")
        dominant_category = cat.loc[cat["Jumlah"].idxmax(), "Kategori"]
        st.success(f"**Kategori dominan:** {dominant_category}")
        st.info(f"**Sentimen:** {'Positif' if dominant_category == 'Positif' else 'Perlu Perhatian'}")

elif menu == "🧩 Heatmap Korelasi (Bonus)":
    st.markdown('<div class="section-header">🧩 Heatmap Korelasi antar Pertanyaan</div>', unsafe_allow_html=True)
    
    if skor_df.shape[1] > 1:
        corr_matrix = skor_df.corr().round(2)
        
        fig = px.imshow(
            corr_matrix,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="RdBu_r",
            title="Matriks Korelasi Skor Pertanyaan",
            labels=dict(color="Korelasi"),
            zmin=-1,
            zmax=1
        )
        fig.update_layout(
            title_x=0.5,
            height=600
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Find high correlations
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
            st.markdown("### ⚠️ Korelasi Kuat Terdeteksi")
            for item in high_corr:
                direction = "positif" if item['Korelasi'] > 0 else "negatif"
                st.warning(f"**{item['P1']}** ↔ **{item['P2']}**: r = {item['Korelasi']:.2f} ({direction})")
        else:
            st.markdown("### ✅ Tidak Ada Korelasi Sangat Kuat")
            st.success("Tidak ada pasangan pertanyaan dengan korelasi |r| ≥ 0.7")
    else:
        st.info("ℹ️ Heatmap korelasi memerlukan minimal 2 pertanyaan.")

# ================= Footer =================
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="footer">
    <p>📘 Dashboard ini dibuat untuk Studi Kasus 3.1 – Mata Kuliah Pemodelan dan Simulasi</p>
    <p>📊 Skala: SS=6, S=5, CS=4, CTS=3, TS=2, STS=1 | Kategori: Positif (SS,S), Netral (CS), Negatif (CTS,TS,STS)</p>
    <p>✨ Dibuat dengan ❤️ menggunakan Streamlit & Plotly</p>
</div>
""", unsafe_allow_html=True)
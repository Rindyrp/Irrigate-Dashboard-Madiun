import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import os
from PIL import Image
from datetime import datetime
import base64
from io import BytesIO

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="IRRIGATE Kabupaten Madiun",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Fungsi konversi gambar lokal ke base64 untuk background CSS
def get_base64_image(image_path):
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return ""

bg_base64 = get_base64_image("irigasi.jpg")
bg_url = f"data:image/jpeg;base64,{bg_base64}" if bg_base64 else "https://images.unsplash.com/photo-1500382017468-9049fed747ef?q=80&w=1920"

def img_to_base64(img_path):
    if os.path.exists(img_path):
        with open(img_path, "rb") as file:
            return base64.b64encode(file.read()).decode()
    return ""

logo_madiun_b64 = img_to_base64("Logo_kabupaten_madiun.gif")
logo_statsme_b64 = img_to_base64("Logo_StatsMe.png")

# ============================================================================
# CUSTOM CSS & STYLING (GLASSMORPHISM STYLE)
# ============================================================================
st.markdown(f"""
<style>
.stApp {{
    background: linear-gradient(rgba(255, 255, 255, 0.75), rgba(240, 247, 241, 0.8)), url("{bg_url}");
    background-size: cover;
    background-attachment: fixed;
    background-position: center;
}}
[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #f8fafc 0%, #e2e8f0 100%) !important;
    border-right: 1px solid #cbd5e1;
}}
.custom-hero {{
    background: linear-gradient(135deg, #15803d 0%, #166534 60%, #14532d 100%);
    padding: 30px;
    border-radius: 8px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.15);
    display: flex;
    align-items: center;
    justify-content: space-between;
}}
.hero-left-logo {{ height: 75px; max-width: 140px; object-fit: contain; }}
.hero-center-text {{ text-align: center; flex-grow: 1; padding: 0 20px; }}
.hero-center-text h1 {{ font-size: 26px; font-weight: 700; color: #ffffff !important; margin: 0 0 5px 0 !important; text-transform: uppercase; }}
.hero-center-text p {{ font-size: 14px; color: #f0fdf4 !important; margin: 0 !important; opacity: 0.9; }}
.hero-right-logo {{ height: 75px; max-width: 120px; object-fit: contain; }}
.chart-container {{
    background: rgba(255, 255, 255, 0.92);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    border-radius: 12px;
    padding: 22px;
    border: 1px solid rgba(226, 232, 240, 0.8);
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05);
    margin-bottom: 24px;
}}
.kpi-card {{ background: #ffffff; padding: 20px; border-radius: 8px; border-top: 4px solid #0284c7; box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04); margin-bottom: 15px; }}
.kpi-card.success {{ border-top-color: #16a34a; }}
.kpi-card.warning {{ border-top-color: #eab308; }}
.kpi-card.danger {{ border-top-color: #dc2626; }}
.kpi-label {{ font-size: 12px; color: #64748b; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }}
.kpi-value {{ font-size: 26px; color: #0f172a; font-weight: 700; margin-top: 4px; }}
.kpi-subtitle {{ font-size: 11px; color: #94a3b8; margin-top: 4px; }}
.section-header {{ font-size: 18px; font-weight: 700; color: #1e293b; padding-bottom: 8px; border-bottom: 2px solid #16a34a; margin: 20px 0 15px 0; }}
.insight-box {{ background-color: #f8fafc; border-left: 4px solid #16a34a; padding: 15px; border-radius: 0 8px 8px 0; margin-top: 15px; font-size: 13.5px; color: #334155; line-height: 1.5; }}
</style>
""", unsafe_allow_html=True)

# ============================================================================
# DATA LOADING & PROCESSING (FINAL REVISED FOR MADIUN DATA)
# ============================================================================
@st.cache_data
def load_data():
    try:
        # 1. Baca data tepat dari baris ke-6 (indeks 5) di mana 'No, Nama_Daerah_Irigasi' berada
        # Kita set header=None agar baris tersebut dibaca sebagai data mentah, bukan nama kolom otomatis
        df_raw = pd.read_excel('data_irigasi.xlsx', sheet_name='1A - Aset D.I.', skiprows=5, header=None)
        
        # 2. Definisikan susunan nama kolom secara sekuensial (Tepat 51 Kolom sesuai file Anda)
        fixed_columns = [
            'No', 'Nama_DI', 'Luas_Permen', 'Luas_Baku', 'Luas_Potensial', 'Luas_Fungsional', 
            'Sumber_Air', 'Bendung', 'Pengambilan_Bebas', 'Stasiun_Pompa', 'Embung',
            'Tipe_Saluran', 'Saluran_Primer', 'Saluran_Sekunder', 'Saluran_Tersier', 'Saluran_Pembuang',
            'Bagi', 'Bagi_Sadap', 'Sadap', 'Bangunan_Pengukur', 'Gorong_Gorong', 'Sipon', 'Talang',
            'Terjunan', 'Got_Miring', 'Flum', 'Terowongan', 'Kantong_Lumpur', 'Pelimpah', 'Penguras',
            'Saluran_Gendong', 'Krib', 'Perkuatan_Tebing', 'Tanggul', 'Jalan_Inspeksi', 'Jembatan',
            'Kantor_Pengamat', 'Gudang', 'Rumah_Jaga', 'Rumah_Genset', 'Sanggar_Tani', 'Pintu_Air',
            'Alat_Ukur', 'Peta', 'Skema_Jaringan', 'Gambar_Konstruksi', 'Buku_Data', 'Desa',
            'Kecamatan', 'Keterangan'
        ]
        
        # Potong atau sesuaikan nama kolom jika ada perbedaan ukuran kolom kanan
        df_raw.columns = fixed_columns[:df_raw.shape[1]]
        
        # 3. CLEANING BARIS: Ambil baris data yang valid berdasarkan kolom 'No' yang berisi angka murni
        # Kita ubah ke string, hapus titik (misal '1.' menjadi '1'), lalu periksa apakah berupa digit angka
        df_raw['No_Clean'] = df_raw['No'].astype(str).str.replace('.', '', regex=False).str.strip()
        
        # Menyaring baris sehingga hanya menyisakan baris nomor 1 s.d 410 (menghilangkan baris teks header/footer)
        df_valid = df_raw[df_raw['No_Clean'].str.isdigit() == True].copy()
        df_valid['No_Clean'] = df_valid['No_Clean'].astype(int)
        
        # Urutkan berdasarkan urutan nomor asli dan buang kolom pembantu
        df_valid = df_valid.sort_values('No_Clean').drop(columns=['No_Clean'])
        
        # 4. STANDARISASI TEKS DAN NILAI KOSONG (MISSING VALUES)
        df_valid['Nama_DI'] = df_valid['Nama_DI'].astype(str).str.strip().str.upper()
        
        # Perbaikan ketat untuk Sumber Air (mengubah teks acak/kosong menjadi 'Tidak Ada')
        df_valid['Sumber_Air'] = df_valid['Sumber_Air'].fillna('Tidak Ada').astype(str).str.strip()
        df_valid['Sumber_Air'] = df_valid['Sumber_Air'].replace(['', 'nan', '-', '0', '0.0'], 'Tidak Ada')
        df_valid['Sumber_Air'] = df_valid['Sumber_Air'].str.title()  # Contoh: "sungai" -> "Sungai", "sumber mata air" -> "Sumber Mata Air"
        
# Standarisasi wilayah administratif
        df_valid['Kecamatan'] = df_valid['Kecamatan'].fillna('Tidak Diketahui').astype(str)
        # Hapus spasi di awal/akhir dan ubah ke UPPERCASE agar seragam
        df_valid['Kecamatan'] = df_valid['Kecamatan'].str.strip().str.upper()
        # Bersihkan jika ada string kosong sisa pembersihan
        df_valid['Kecamatan'] = df_valid['Kecamatan'].replace(['', 'NAN', '-', '0', '0.0'], 'TIDAK DIKETAHUI')
        
        df_valid['Desa'] = df_valid['Desa'].fillna('Tidak Diketahui').astype(str).str.strip().str.title()
        df_valid['Tipe_Saluran'] = df_valid['Tipe_Saluran'].fillna('Campuran').astype(str).str.strip().str.title()
        
        # 5. KONVERSI DATA NUMERIK & KALKULASI INDIKATOR (KPI)
        num_cols = [
            'Luas_Permen', 'Luas_Baku', 'Luas_Potensial', 'Luas_Fungsional', 
            'Bendung', 'Pengambilan_Bebas', 'Stasiun_Pompa', 'Embung',
            'Saluran_Primer', 'Saluran_Sekunder', 'Saluran_Tersier', 'Saluran_Pembuang',
            'Bagi', 'Bagi_Sadap', 'Sadap', 'Bangunan_Pengukur', 'Gorong_Gorong', 'Sipon', 'Talang',
            'Pintu_Air', 'Alat_Ukur', 'Terjunan', 'Got_Miring', 'Flum', 'Terowongan'
        ]
        
        for col in num_cols:
            if col in df_valid.columns:
                df_valid[col] = pd.to_numeric(df_valid[col], errors='coerce').fillna(0)
        
        # Hitung luas lahan tidak optimal dan efisiensi serapan air aktual
        df_valid['Lahan_Underutilized'] = (df_valid['Luas_Baku'] - df_valid['Luas_Fungsional']).clip(lower=0)
        df_valid['Efisiensi_Lahan'] = np.where(df_valid['Luas_Baku'] > 0, (df_valid['Luas_Fungsional'] / df_valid['Luas_Baku'] * 100).round(1), 0)
        
        # Akumulasi total komponen prasarana fisik dan total panjang seluruh jaringan saluran
        df_valid['Total_Aset'] = (df_valid['Bendung'] + df_valid['Embung'] + df_valid['Stasiun_Pompa'] + 
                                  df_valid['Pintu_Air'] + df_valid['Bangunan_Pengukur'] + df_valid['Sipon'] + df_valid['Talang']).astype(int)
        df_valid['Total_Saluran'] = (df_valid['Saluran_Primer'] + df_valid['Saluran_Sekunder'] + 
                                     df_valid['Saluran_Tersier'] + df_valid['Saluran_Pembuang']).astype(int)
        
        return df_valid

    except Exception as e:
        st.error(f"🚨 Gagal memproses struktur data Excel: {e}")
        return None

# Panggil fungsi pengolah data ke dalam variabel global 'df'
df = load_data()

# ============================================================================
# SECURITY GUARD: JALAN KELUAR AMAN JIKA FILE BERMASALAH
# ============================================================================
if df is None or df.empty:
    st.error("⚠️ Data Irigasi gagal dimuat ke dalam memori aplikasi.")
    st.info("Pastikan nama file 'data_irigasi.xlsx' diletakkan pada folder yang sama dengan skrip ini.")
    st.stop()

# ============================================================================
# RENDERING BANNER HEADER
# ============================================================================
madiun_img_tag = f'src="data:image/gif;base64,{logo_madiun_b64}"' if logo_madiun_b64 else 'src="https://upload.wikimedia.org/wikipedia/commons/2/23/Logo_Kabupaten_Madiun.png"'
statsme_img_tag = f'src="data:image/png;base64,{logo_statsme_b64}"' if logo_statsme_b64 else 'src="" style="display:none;"'

st.markdown(f"""
<div class="custom-hero">
    <img class="hero-left-logo" {madiun_img_tag} alt="Logo Pemkab Madiun">
    <div class="hero-center-text">
        <h1>IRRIGATE KABUPATEN MADIUN</h1>
        <p>Irrigation Data & Geospatial Analytics Tech System</p>
        <p>Sistem Informasi Manajemen Aset & Optimalisasi Potensi Lahan Irigasi Permukaan Dinas Pekerjaan Umum</p>
    </div>
    <img class="hero-right-logo" {statsme_img_tag} alt="Logo StatsMe">
</div>
""", unsafe_allow_html=True)

# ============================================================================
# SIDEBAR NAVIGATION & FILTERS
# ============================================================================
with st.sidebar:
    st.markdown("### Navigasi Dashboard")
    menu_selection = st.radio(
        "Pilih halaman:",
        ["Halaman Ringkasan", 
         "Analisis Lahan & Potensi", 
         "Inventaris Aset Fisik", 
         "Persebaran Geografis",
         "Eksplorasi Detail D.I.",
         "Analisis Komparatif"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("### Filter Global")
    
    sumber_air_list = ['Semua'] + sorted([str(x) for x in df['Sumber_Air'].unique()])
    selected_sumber = st.selectbox("Sumber Air:", sumber_air_list)
    
    kec_list = ['Semua'] + sorted([str(x) for x in df['Kecamatan'].dropna().unique()])
    selected_kec = st.selectbox("Kecamatan:", kec_list)
    
    size_range = st.slider("Luas Baku (Ha):", float(df['Luas_Baku'].min()), float(df['Luas_Baku'].max()), (float(df['Luas_Baku'].min()), float(df['Luas_Baku'].max())), step=50.0)

df_filtered = df.copy()
if selected_sumber != 'Semua':
    df_filtered = df_filtered[df_filtered['Sumber_Air'] == selected_sumber]
if selected_kec != 'Semua':
    df_filtered = df_filtered[df_filtered['Kecamatan'] == selected_kec]
df_filtered = df_filtered[(df_filtered['Luas_Baku'] >= size_range[0]) & (df_filtered['Luas_Baku'] <= size_range[1])]

# ============================================================================
# HALAMAN 1: RINGKASAN
# ============================================================================
if menu_selection == "Halaman Ringkasan":
    st.markdown('<div class="section-header">Indikator Kinerja Utama Pemantauan Irigasi</div>', unsafe_allow_html=True)
    
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        st.markdown(f'<div class="kpi-card"><div class="kpi-label">Total Daerah Irigasi</div><div class="kpi-value">{len(df_filtered)}</div><div class="kpi-subtitle">Unit Terpantau</div></div>', unsafe_allow_html=True)
    with kpi2:
        st.markdown(f'<div class="kpi-card success"><div class="kpi-label">Total Luas Baku</div><div class="kpi-value">{df_filtered["Luas_Baku"].sum():,.0f}</div><div class="kpi-subtitle">Hektar Terdaftar</div></div>', unsafe_allow_html=True)
    with kpi3:
        total_baku = df_filtered["Luas_Baku"].sum()
        total_fung = df_filtered["Luas_Fungsional"].sum()
        eff_pct = (total_fung / total_baku * 100) if total_baku > 0 else 0
        st.markdown(f'<div class="kpi-card warning"><div class="kpi-label">Kapasitas Fungsional</div><div class="kpi-value">{total_fung:,.0f}</div><div class="kpi-subtitle">Efisiensi Serapan: {eff_pct:.1f}%</div></div>', unsafe_allow_html=True)
    with kpi4:
        st.markdown(f'<div class="kpi-card danger"><div class="kpi-label">Lahan Belum Optimal</div><div class="kpi-value">{df_filtered["Lahan_Underutilized"].sum():,.0f}</div><div class="kpi-subtitle">Hektar Butuh Intervensi</div></div>', unsafe_allow_html=True)

    col_chart1, col_chart2 = st.columns([3, 2])
    with col_chart1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<h4 style="margin:0 0 15px 0; color:#334155;">Distribusi Kapasitas Lahan Berdasarkan Top 10 Daerah Irigasi Utama</h4>', unsafe_allow_html=True)
        top_10 = df_filtered.nlargest(10, 'Luas_Baku')
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='Luas Baku (Ha)', x=top_10['Nama_DI'], y=top_10['Luas_Baku'], marker_color='#1e3a8a'))
        fig.add_trace(go.Bar(name='Luas Fungsional (Ha)', x=top_10['Nama_DI'], y=top_10['Luas_Fungsional'], marker_color='#16a34a'))
        fig.update_layout(barmode='group', height=350, margin=dict(l=10, r=10, t=10, b=10), legend=dict(orientation='h', y=1.1, x=0), template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)
        
        max_di_name = top_10.iloc[0]['Nama_DI'] if len(top_10) > 0 else "N/A"
        max_di_under = top_10.iloc[0]['Lahan_Underutilized'] if len(top_10) > 0 else 0
        st.markdown(f"""
        <div class="insight-box">
            <b>Interpretasi Analitik:</b><br>
            Grafik komparasi menunjukkan kesenjangan fungsional infrastruktur air. Daerah Irigasi <b>D.I. {max_di_name}</b> menempati luasan tertinggi. 
            Terdapat defisit distribusi air sebesar <b>{max_di_under:,.0f} Ha</b> lahan yang belum optimal dimanfaatkan sepenuhnya pada area tersebut. 
            Diperlukan normalisasi saluran primer guna meningkatkan konversi fungsional dari luas baku yang tersedia.
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_chart2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<h4 style="margin:0 0 15px 0; color:#334155;">Dominasi Kategori Sumber Air Irigasi</h4>', unsafe_allow_html=True)
        source_dist = df_filtered['Sumber_Air'].value_counts().head(5).reset_index()
        source_dist.columns = ['Sumber_Air', 'Jumlah']
        
        fig_pie = px.pie(source_dist, values='Jumlah', names='Sumber_Air', hole=0.3, color_discrete_sequence=px.colors.sequential.YlGnBu_r)
        fig_pie.update_layout(height=350, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig_pie, use_container_width=True)
        
        dominant_source = source_dist.iloc[0]['Sumber_Air'] if len(source_dist) > 0 else "N/A"
        st.markdown(f"""
        <div class="insight-box">
            <b>Interpretasi Data:</b> Ketersediaan air permukaan wilayah Kabupaten Madiun sangat didominasi oleh aliran <b>{dominant_source}</b>. 
            Ketergantungan struktural pada satu rumpun sumber air ini memerlukan strategi manajemen risiko DAS (Daerah Aliran Sungai) terpadu di saat musim kemarau tiba.
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# HALAMAN 2: LAHAN & POTENSI
# ============================================================================
elif menu_selection == "Analisis Lahan & Potensi":
    st.markdown('<div class="section-header">Analisis Efisiensi dan Sebaran Tingkat Pemanfaatan Lahan</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    fig_scatter = px.scatter(
        df_filtered, x='Luas_Baku', y='Efisiensi_Lahan', size='Lahan_Underutilized', 
        color='Sumber_Air', hover_name='Nama_DI', height=450, template='plotly_white',
        labels={'Luas_Baku': 'Luas Baku Lahan (Hektar)', 'Efisiensi_Lahan': 'Efisiensi Distribusi Air (%)'}
    )
    st.plotly_chart(fig_scatter, use_container_width=True)
    
    st.markdown("""
    <div class="insight-box">
        <b>Interpretasi Korelasi Kuadrant:</b><br>
        Ukuran gelembung merepresentasikan volume luasan lahan yang belum termanfaatkan secara optimal. 
        Titik-titik yang berada di area bawah kanan mengindikasikan Daerah Irigasi berskala area luas namun memiliki efisiensi penyaluran air yang rendah. Area tersebut direkomendasikan menjadi prioritas utama alokasi anggaran rekonstruksi jaringan tersier dinas terkait.
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# HALAMAN 3: ASET FISIK 
# ============================================================================
elif menu_selection == "Inventaris Aset Fisik":
    st.markdown('<div class="section-header">Infrastruktur Jaringan dan Komponen Pembawa Air</div>', unsafe_allow_html=True)
    
    # Membagi layout menjadi 3 kolom sesuai kelompok di gambar
    col_bangunan, col_sarana, col_saluran = st.columns([1.1, 0.9, 1.3])
    
    with col_bangunan:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<h4 style="margin:0 0 15px 0; color:#334155; text-align:center; font-size:14px; font-weight:700;">BANGUNAN UTAMA</h4>', unsafe_allow_html=True)
        
        bangunan_labels = ['Bendung', 'Pengambilan<br>Bebas', 'Stasiun<br>Pompa', 'Embung']
        bangunan_sums = [
            int(df_filtered['Bendung'].sum()), 
            int(df_filtered['Pengambilan_Bebas'].sum()), 
            int(df_filtered['Stasiun_Pompa'].sum()), 
            int(df_filtered['Embung'].sum())
        ]
        
        fig_bangunan = go.Figure(data=[go.Bar(
            x=bangunan_labels, 
            y=bangunan_sums,
            text=bangunan_sums,
            textposition='auto',
            marker_color=['#1d4ed8', '#16a34a', '#f97316', '#a855f7'] # Penyesuaian warna visual
        )])
        fig_bangunan.update_layout(
            height=340, 
            margin=dict(l=20, r=20, t=10, b=10), 
            template='plotly_white',
            yaxis_title="Jumlah Unit"
        )
        st.plotly_chart(fig_bangunan, use_container_width=True)
        
        st.markdown("""
        <div style="font-size: 11px; color: #475569; background: #f1f5f9; padding: 10px; border-radius: 6px; border-left: 3px solid #16a34a;">
            Bendung dan pengambilan bebas merupakan bangunan utama dalam mendukung pengelolaan air irigasi.
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_sarana:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<h4 style="margin:0 0 15px 0; color:#334155; text-align:center; font-size:14px; font-weight:700;">SARANA</h4>', unsafe_allow_html=True)
        
        sarana_labels = ['Pintu Air', 'Alat Ukur']
        sarana_sums = [
            int(df_filtered['Pintu_Air'].sum()), 
            int(df_filtered['Alat_Ukur'].sum())
        ]
        
        fig_sarana = go.Figure(data=[go.Bar(
            x=sarana_labels, 
            y=sarana_sums,
            text=sarana_sums,
            textposition='auto',
            marker_color=['#7c3aed', '#db2777'],
            width=0.5
        )])
        fig_sarana.update_layout(
            height=340, 
            margin=dict(l=20, r=20, t=10, b=10), 
            template='plotly_white',
            yaxis_title="Jumlah Unit"
        )
        st.plotly_chart(fig_sarana, use_container_width=True)
        
        st.markdown("""
        <div style="font-size: 11px; color: #475569; background: #f1f5f9; padding: 10px; border-radius: 6px; border-left: 3px solid #7c3aed;">
            Pintu air dan alat ukur berperan penting dalam pengaturan dan pengendalian distribusi air.
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_saluran:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<h4 style="margin:0 0 15px 0; color:#334155; text-align:center; font-size:14px; font-weight:700;">PANJANG SALURAN (M)</h4>', unsafe_allow_html=True)
        
        saluran_labels = ['Primer', 'Sekunder', 'Tersier', 'Pembuang']
        saluran_sums = [
            df_filtered['Saluran_Primer'].sum(), 
            df_filtered['Saluran_Sekunder'].sum(), 
            df_filtered['Saluran_Tersier'].sum(), 
            df_filtered['Saluran_Pembuang'].sum()
        ]
        
        fig_saluran = go.Figure(data=[go.Bar(
            x=saluran_labels, 
            y=saluran_sums,
            text=[f"{x:,.0f}" for x in saluran_sums],
            textposition='auto',
            marker_color=['#2563eb', '#0d9488', '#ea580c', '#be185d']
        )])
        fig_saluran.update_layout(
            height=340, 
            margin=dict(l=20, r=20, t=10, b=10), 
            template='plotly_white',
            yaxis_title="Meter (m)"
        )
        st.plotly_chart(fig_saluran, use_container_width=True)
        
        st.markdown("""
        <div style="font-size: 11px; color: #475569; background: #f1f5f9; padding: 10px; border-radius: 6px; border-left: 3px solid #2563eb;">
            Saluran primer memiliki total panjang terbesar untuk menyalurkan air dari sumber ke jaringan utama.
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# HALAMAN 4: PERSEBARAN GEOGRAFIS (DENGAN INTEGRASI MAPS RESMI)
# ============================================================================
elif menu_selection == "Persebaran Geografis":
    st.markdown('<div class="section-header">Peta Distribusi Spasial dan Akumulasi Luas Baku Per Kecamatan</div>', unsafe_allow_html=True)
    
    col_map, col_graph = st.columns([1, 1])
    
    with col_map:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<h5 style="margin:0 0 10px 0; color:#334155;">Peta Lokasi Sektoral Administrasi Kecamatan</h5>', unsafe_allow_html=True)
        
        # Koordinat Pusat Kecamatan di Kabupaten Madiun (Format UPPERCASE sesuai standarisasi data)
        kec_coords = {
            'BALEREJO': [-7.5457, 111.6025], 
            'CARUBAN': [-7.5097, 111.6582], 
            'DAGANGAN': [-7.7289, 111.5794],
            'DOLOPO': [-7.7712, 111.5312], 
            'GEGER': [-7.6894, 111.5414], 
            'JIWAN': [-7.6167, 111.4889],
            'MADIUN': [-7.5612, 111.5542], 
            'MEJAYAN': [-7.5122, 111.6612], 
            'PILANGKENCENG': [-7.4721, 111.6912], 
            'SARADAN': [-7.5344, 111.7414], 
            'SAWAHAN': [-7.5621, 111.5012],
            'WONOASRI': [-7.5312, 111.6241], 
            'WUNGU': [-7.6514, 111.5912], 
            'GEMARANG': [-7.6212, 111.7514],
            'KARE': [-7.7314, 111.6912],
            'TIDAK DIKETAHUI': [-7.5912, 111.6142]
        }
        
        # Mengelompokkan data baku berdasarkan kecamatan terpilih
        kec_area_data = df_filtered.groupby('Kecamatan')['Luas_Baku'].sum().reset_index()
        
        # Memetakan lat & lon berdasarkan dictionary koordinat resmi di atas
        kec_area_data['lat'] = kec_area_data['Kecamatan'].map(lambda x: kec_coords.get(x, [-7.5912, 111.6142])[0])
        kec_area_data['lon'] = kec_area_data['Kecamatan'].map(lambda x: kec_coords.get(x, [-7.5912, 111.6142])[1])
        
        # Hapus baris jika koordinat gagal dimuat (jaga-jaga agar tidak merusak st.map)
        df_map_clean = kec_area_data.dropna(subset=['lat', 'lon'])
        
        # Tampilkan peta interaktif Streamlit
        st.map(df_map_clean[['lat', 'lon']], zoom=10)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with col_graph:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown('<h5 style="margin:0 0 10px 0; color:#334155;">Diagram Kontribusi Luas Wilayah Terbina (Ha)</h5>', unsafe_allow_html=True)
        
        # Mengurutkan visualisasi bar chart dari yang terkecil hingga terbesar
        kec_area = df_filtered.groupby('Kecamatan')['Luas_Baku'].sum().reset_index().sort_values('Luas_Baku', ascending=True)
        
        fig_kec = px.bar(kec_area, y='Kecamatan', x='Luas_Baku', orientation='h', color='Luas_Baku', color_continuous_scale='YlGnBu', template='plotly_white')
        fig_kec.update_layout(height=380, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig_kec, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    # Kalkulasi narasi analisis otomatis
    if not kec_area.empty:
        kec_area_sorted = kec_area.sort_values('Luas_Baku', ascending=True)
        top_kec = kec_area_sorted.iloc[-1]['Kecamatan'].title()
        top_kec_val = kec_area_sorted.iloc[-1]['Luas_Baku']
        
        st.markdown(f"""
        <div class="insight-box">
            <b>Interpretasi Spasial Wilayah:</b> Integrasi spasial kecamatan mengonfirmasi bahwa <b>Kecamatan {top_kec}</b> memegang beban cakupan wilayah irigasi terluas mencapai <b>{top_kec_val:,.0f} Hektar</b>. 
            Sentralisasi produksi pangan sektoral ini menuntut kesiapan alokasi pemeliharaan berkala infrastruktur pengairan dinas secara intensif pada zonasi tersebut.
        </div>
        """, unsafe_allow_html=True)
    else:
        st.info("Pilih area filter global yang valid untuk memunculkan interpretasi analisis spasial.")
# ============================================================================
# HALAMAN 5: EKSPLORASI DETAIL D.I.
# ============================================================================
elif menu_selection == "Eksplorasi Detail D.I.":
    st.markdown('<div class="section-header">Profil Detail Komparasi Kapasitas Lahan dan Inventaris Fisik</div>', unsafe_allow_html=True)
    
    if len(df_filtered) == 0:
        st.warning("Tidak ada data Daerah Irigasi yang sesuai filter.")
    else:
        selected_di = st.selectbox("Pilih Daerah Irigasi:", sorted(df_filtered['Nama_DI'].unique()))
        di_data = df_filtered[df_filtered['Nama_DI'] == selected_di].iloc[0]
        
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            st.markdown(f"""
            <div style="background: rgba(255,255,255,0.9); padding: 20px; border-radius: 8px; border-left: 5px solid #16a34a; box-shadow: 0 2px 8px rgba(0,0,0,0.05);">
                <h4 style="margin-top:0; color:#14532d;">Karakteristik Umum</h4>
                <table style="width:100%; font-size:14px; line-height: 2;">
                    <tr><td><b>Nama D.I.</b></td><td>: {di_data['Nama_DI']}</td></tr>
                    <tr><td><b>Sumber Air</b></td><td>: {di_data['Sumber_Air']}</td></tr>
                    <tr><td><b>Kecamatan</b></td><td>: {di_data['Kecamatan']}</td></tr>
                    <tr><td><b>Desa</b></td><td>: {di_data['Desa']}</td></tr>
                </table>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown('<div class="chart-container" style="margin-top:20px;">', unsafe_allow_html=True)
            fig_di_area = go.Figure(data=[
                go.Bar(name='Baku', x=['Luas (Ha)'], y=[di_data['Luas_Baku']], marker_color='#3b82f6'),
                go.Bar(name='Potensial', x=['Luas (Ha)'], y=[di_data['Luas_Potensial']], marker_color='#22c55e'),
                go.Bar(name='Fungsional', x=['Luas (Ha)'], y=[di_data['Luas_Fungsional']], marker_color='#fbbf24')
            ])
            fig_di_area.update_layout(barmode='group', height=280, margin=dict(l=10, r=10, t=10, b=10), template='plotly_white')
            st.plotly_chart(fig_di_area, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
        with col_p2:
            st.markdown(f"""
            <div style="background: rgba(255,255,255,0.9); padding: 20px; border-radius: 8px; border-left: 5px solid #0284c7; box-shadow: 0 2px 8px rgba(0,0,0,0.05);">
                <h4 style="margin-top:0; color:#0c4a6e;">Inventaris Komponen Infrastruktur</h4>
                <table style="width:100%; font-size:13px; line-height: 1.8;">
                    <tr><td><b>Bendung</b></td><td>: {int(di_data['Bendung'])} Unit</td><td><b>Bagi</b></td><td>: {int(di_data['Bagi'])} Unit</td></tr>
                    <tr><td><b>Embung</b></td><td>: {int(di_data['Embung'])} Unit</td><td><b>Bagi Sadap</b></td><td>: {int(di_data['Bagi_Sadap'])} Unit</td></tr>
                    <tr><td><b>Stasiun Pompa</b></td><td>: {int(di_data['Stasiun_Pompa'])} Unit</td><td><b>Sadap</b></td><td>: {int(di_data['Sadap'])} Unit</td></tr>
                    <tr><td><b>Pintu Air</b></td><td>: {int(di_data['Pintu_Air'])} Unit</td><td><b>Alat Ukur</b></td><td>: {int(di_data['Alat_Ukur'])} Unit</td></tr>
                </table>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown('<div class="chart-container" style="margin-top:20px;">', unsafe_allow_html=True)
            channels = ['Primer', 'Sekunder', 'Tersier', 'Pembuang']
            lengths = [di_data['Saluran_Primer'], di_data['Saluran_Sekunder'], di_data['Saluran_Tersier'], di_data['Saluran_Pembuang']]
            fig_chan = px.bar(x=channels, y=lengths, labels={'x': 'Jaringan Saluran', 'y': 'Panjang (m)'}, color_discrete_sequence=['#14b8a6'], template='plotly_white')
            fig_chan.update_layout(height=280, margin=dict(l=10, r=10, t=10, b=10))
            st.plotly_chart(fig_chan, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown(f"""
        <div class="insight-box">
            <b>Interpretasi Wilayah Terpilih:</b> Jaringan irigasi pada <b>D.I. {selected_di}</b> memiliki efisiensi aktual sebesar <b>{di_data['Efisiensi_Lahan']:.1f}%</b>. 
            Dari total luas baku {di_data['Luas_Baku']:.1f} Ha, terdapat {di_data['Lahan_Underutilized']:.1f} Ha yang pasokan airnya belum berjalan maksimal. 
            Disarankan peninjauan berkala terhadap {int(di_data['Pintu_Air'])} unit Pintu Air yang terpasang untuk mengoptimalkan pembagian debit air ke petak tersier.
        </div>
        """, unsafe_allow_html=True)

# ============================================================================
# HALAMAN 6: ANALISIS KOMPARATIF
# ============================================================================
else:
    st.markdown('<div class="section-header">Analisis Komparatif Performa dan Pemeringkatan Daerah Irigasi</div>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["🏆 Pemeringkatan Wilayah", "🎯 Matriks Distribusi", "📊 Benchmarking Kuartil"])
    
    with tab1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown("##### Tabel Urutan 15 Besar Berdasarkan Luas Baku Kerja")
        df_rank = df_filtered.nlargest(15, 'Luas_Baku')[['Nama_DI', 'Luas_Baku', 'Luas_Fungsional', 'Efisiensi_Lahan', 'Kecamatan']]
        df_rank.columns = ['Nama D.I.', 'Luas Baku (Ha)', 'Luas Fungsional (Ha)', 'Efisiensi (%)', 'Kecamatan']
        st.dataframe(df_rank.style.format({'Luas Baku (Ha)': '{:,.1f}', 'Luas Fungsional (Ha)': '{:,.1f}', 'Efisiensi (%)': '{:.1f}%'}), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with tab2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown("##### Korelasi Multi-Variabel: Panjang Saluran vs Total Aset Pengatur Air")
        fig_comp = px.scatter(df_filtered, x='Total_Saluran', y='Total_Aset', size='Luas_Baku', color='Kecamatan', hover_name='Nama_DI', template='plotly_white', labels={'Total_Saluran': 'Total Panjang Saluran Jaringan (meter)', 'Total_Aset': 'Kuantitas Komponen Fisik (Unit)'})
        st.plotly_chart(fig_comp, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.markdown("##### Distribusi Efisiensi Lahan Berdasarkan Kluster Kuartil Performa")
        
        
        if len(df_filtered) < 4:
            st.warning("⚠️ Data operasional terpilih terlalu sedikit untuk melakukan pembagian batas kuartil. Silakan ubah filter global Anda.")
        else:
            q1_b = df_filtered['Efisiensi_Lahan'].quantile(0.25)
            med_b = df_filtered['Efisiensi_Lahan'].median()
            q3_b = df_filtered['Efisiensi_Lahan'].quantile(0.75)
            
            raw_bins = [-1.0, 0.0, q1_b, med_b, q3_b, 100.0, 101.0]
            clean_bins = sorted(list(set(raw_bins))) 
            
            num_edges = len(clean_bins)
            available_labels = [
                'Efisiensi Sangat Rendah', 
                'Kelompok Efisiensi Rendah', 
                'Kelompok Menengah Bawah', 
                'Kelompok Menengah Atas', 
                'Kelompok Performa Utama', 
                'Performa Maksimal'
            ]
            actual_labels = available_labels[:(num_edges - 1)]
            
            try:
                df_filtered['Quartile'] = pd.cut(
                    df_filtered['Efisiensi_Lahan'],
                    bins=clean_bins,
                    labels=actual_labels,
                    include_lowest=True
                )
                
                fig_box = px.box(
                    df_filtered, 
                    y='Efisiensi_Lahan', 
                    color='Quartile', 
                    points='all', 
                    hover_name='Nama_DI', 
                    template='plotly_white',
                    color_discrete_sequence=px.colors.qualitative.Safe
                )
                fig_box.update_layout(height=400, margin=dict(l=10, r=10, t=10, b=10))
                st.plotly_chart(fig_box, use_container_width=True)
                
            except Exception as cut_error:
                fig_box_fallback = px.box(df_filtered, y='Efisiensi_Lahan', points='all', hover_name='Nama_DI', template='plotly_white')
                fig_box_fallback.update_layout(height=400, margin=dict(l=10, r=10, t=10, b=10))
                st.plotly_chart(fig_box_fallback, use_container_width=True)
                
        st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.markdown(f"""
<div style="text-align: center; padding: 10px; color: #475569; font-size: 12px; font-weight: 500;">
    IRRIGATE Kabupaten Madiun | Irrigation Data & Geospatial Analytics Tech System
            Badan Perencanaan Pembangunan & Dinas Pekerjaan Umum <br>
    Laporan Statistik Validasi Sistem Manajemen Irigasi Permukaan Tahun 2026
</div>
""", unsafe_allow_html=True)
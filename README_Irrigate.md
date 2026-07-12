# 💧 SIMAS-IRMA Kabupaten Madiun
## Sistem Informasi Manajemen Aset & Optimalisasi Potensi Lahan Irigasi Permukaan

**Dashboard Interaktif Pemantauan Prasarana, Sarana, dan Inventaris Daerah Irigasi**

---

## 🚀 Fitur-Fitur Utama

### Dashboard Ringkasan
- **KPI Cards Premium**: Menampilkan metrik utama dengan desain modern dan interaktif
- **Top 12 D.I. Terbesar**: Visualisasi bar chart untuk daerah irigasi dengan luas baku terbesar
- **Distribusi Sumber Air**: Pie chart menampilkan komposisi sumber air (Sungai, Telaga, dll)
- **Perbandingan Luas Lahan**: Grouped bar chart membandingkan Luas Baku, Potensial, dan Fungsional
- **Analisis Efisiensi Lahan**: Histogram distribusi efisiensi lahan

### Analisis Lahan & Potensi
- **Scatter Plot Multi-Dimensi**: Menampilkan hubungan efisiensi vs luas dengan ukuran bubble
- **Filter Dinamis**: Filter berdasarkan lahan belum optimal minimum
- **Sorting Fleksibel**: Urutkan berdasarkan berbagai metrik
- **Tabel Detail Interaktif**: Tampilkan 20 D.I. teratas dengan color gradient efisiensi

### Inventaris Aset Fisik
- **6 KPI Aset**: Bendung, Embung, Stasiun Pompa, Pintu Air, Alat Ukur, Total Aset
- **Jaringan Saluran**: Metrik panjang Saluran Primer, Sekunder, Tersier, Pembuang
- **Bar Chart Bangunan**: Akumulasi Bagi, Bagi Sadap, Sadap, dll
- **Stacked Bar Chart**: Komposisi aset fisik per D.I.

### Persebaran Geografis
- **Peta Kecamatan**: Visualisasi distribusi D.I. per kecamatan
- **Luas Baku per Kecamatan**: Bar chart luas baku terbesar per wilayah
- **Heatmap Efisiensi**: Scatter plot menampilkan efisiensi rata-rata per kecamatan
- **Matriks Sumber Air vs Kecamatan**: Heatmap menunjukkan interaksi sumber air per wilayah
- **Tabel Ringkasan Geografis**: Summary statistik per kecamatan

### Eksplorasi Detail D.I.
- **Profil Lengkap**: Informasi lokasi, sumber air, tipe saluran
- **Inventaris Detail**: Tabel terstruktur semua aset fisik D.I. terpilih
- **Visualisasi Kapasitas**: Bar chart kapasitas luas lahan
- **Panjang Saluran**: Bar chart panjang jaringan saluran
- **KPI Efisiensi**: Metrik efisiensi, potensi pertumbuhan, total aset

### Analisis Komparatif & Ranking
1. **Ranking KPI**: 
   - Ranking berdasarkan Luas Baku, Efisiensi, Luas Fungsional, Total Aset, Lahan Belum Optimal

2. **Multi-Variabel Analysis**:
   - Scatter plot fleksibel dengan pemilihan X, Y axis, dan ukuran bubble
   - Warna berdasarkan sumber air

3. **Benchmarking**:
   - Analisis quartile efisiensi lahan
   - Box plot dengan identifikasi best & worst performers
   - Median, Q1, Q3 analysis

4. **Tren & Growth Potential**:
   - Scatter plot menunjukkan hubungan utilization rate vs growth potential
   - Bubble size menunjukkan luas baku

---

## 📋 Persyaratan & Setup

### 1. **Install Dependencies**
```bash
pip install streamlit pandas plotly numpy pillow openpyxl
```

### 2. **File Structure**
Pastikan folder struktur berikut:
```
shiny_madiun/
├── simas_irma_enhanced.py       (File aplikasi utama)
├── data_irigasi.xlsx             (Data irigasi - Required!)
├── Logo_StatsMe.png              (Logo 1 - Optional)
├── Logo_kabupaten_madiun.gif     (Logo 2 - Optional)
└── irigasi.jpg                   (Gambar referensi - Optional)
```

### 3. **Persiapan Data**
- Kolom `data_irigasi.xlsx` harus berisi sheet dengan nama `'1A - Aset D.I.'`
- Data dimulai dari row 5 (header pada row 1-4)
- Kolom utama: Nama_DI, Luas_Baku, Luas_Potensial, Luas_Fungsional, Sumber_Air, dll

### 4. **Jalankan Aplikasi**
```bash
streamlit run simas_irma_enhanced.py
```

Aplikasi akan membuka di `http://localhost:8501`

---

## 🎨 Desain & Styling

### Color Palette
- **Primary (Blue)**: `#0284c7` - Warna air, trust, informasi
- **Secondary (Green)**: `#16a34a` - Pertanian, kesuksesan
- **Accent (Amber)**: `#f59e0b` - Warning, highlight
- **Dark**: `#0f172a` - Text utama
- **Light**: `#f8fafc` - Background

### Fitur Desain
✨ **Hero Section**: Gradient background dengan overlay effect
✨ **Smooth Transitions**: Hover effects pada KPI cards
✨ **Responsive Layout**: Auto-adjust untuk mobile & desktop
✨ **Custom Scrollbar**: Styling untuk pengalaman visual yang smooth
✨ **Premium Typography**: Font sizing dan weight hierarchy yang jelas
✨ **Shadow & Elevation**: Kedalaman visual dengan box shadows

---

## 🎯 Navigasi & Menu

### Sidebar Navigation
1. **📊 Dashboard Ringkasan** - Overview eksekutif KPI & top performers
2. **🌾 Analisis Lahan & Potensi** - Detailed land utilization analysis
3. **🏗️ Inventaris Aset Fisik** - Infrastructure & asset management
4. **📍 Persebaran Geografis** - Geographic distribution & regional analysis
5. **🔍 Eksplorasi Detail D.I.** - Individual D.I. profile deep-dive
6. **📈 Analisis Komparatif** - Ranking, benchmarking, trend analysis

### Global Filters (Sidebar)
- **Sumber Air**: Filter berdasarkan jenis sumber air
- **Kecamatan**: Filter berdasarkan wilayah administratif
- **Luas Baku Range**: Slider untuk filtering berdasarkan ukuran lahan
- **Filter Summary**: Ringkasan jumlah D.I. & luas yang ditampilkan

---

## 📊 Visualisasi Tersedia

### Chart Types
| Tipe | Deskripsi | Lokasi |
|------|-----------|--------|
| **Bar Chart (Horizontal)** | Perbandingan antar kategori | Dashboard, Geografis, Ranking |
| **Bar Chart (Vertical)** | Time series atau kategori | Ringkasan, Aset |
| **Pie Chart** | Distribusi komposisi | Sumber Air, Kecamatan |
| **Scatter Plot** | Hubungan 2-3 variabel | Analisis Lahan, Komparatif |
| **Box Plot** | Distribusi & outliers | Benchmarking |
| **Histogram** | Distribusi frekuensi | Efisiensi |
| **Heatmap** | Matrix komposisi | Geografis, Sumber Air |
| **Stacked Bar** | Komposisi detail | Aset Fisik, Saluran |

---

## 🔍 Fitur Interaktif

### Hover Information
Semua chart menampilkan informasi detail saat di-hover:
- Nama D.I.
- Nilai numerik dengan format terbaik
- Label kategori

### Zoom & Pan
Gunakan mouse untuk:
- **Zoom**: Scroll wheel atau drag area
- **Pan**: Click & drag untuk menggeser view
- **Reset**: Double-click untuk reset view

### Download Chart
Klik tombol **camera** di top-right chart untuk download sebagai PNG

### Table Filtering
- Click header untuk sort
- Scroll horizontal untuk lihat lebih banyak kolom
- Color gradient pada kolom Efisiensi (Red = Low, Green = High)

---

## 📈 Interpretasi Data

### Efisiensi Lahan
- **Formula**: `(Luas Fungsional / Luas Baku) × 100%`
- **Ideal**: >90%
- **Good**: 70-90%
- **Perlu Improvement**: <70%

### Lahan Belum Optimal
- **Formula**: `Luas Baku - Luas Fungsional` (jika positif)
- Menunjukkan potensi peningkatan lahan

### Total Aset
- Sum dari: Bendung + Embung + Stasiun Pompa + Pintu Air + Alat Ukur + Sipon + Talang
- Indikator kompleksitas infrastruktur

---

## 🛠️ Troubleshooting

### Aplikasi tidak terbuka
```bash
# Pastikan Streamlit terinstall
pip install --upgrade streamlit

# Jalankan ulang
streamlit run simas_irma_enhanced.py
```

### Data tidak loaded
- Pastikan file `data_irigasi.xlsx` di folder yang sama dengan script
- Check nama sheet: harus `'1A - Aset D.I.'`
- Verify structure data dengan membuka file di Excel

### Logo tidak muncul
- Nama file harus persis: `Logo_StatsMe.png` dan `Logo_kabupaten_madiun.gif`
- File harus dalam folder yang sama dengan script
- Format: PNG/GIF dengan ukuran <2MB

### Performance lambat
- Kurangi jumlah D.I. dengan filter
- Cache data sudah dioptimasi dengan `@st.cache_data`
- Jika tetap lambat, periksa ukuran file Excel

---

## 📝 Kustomisasi

### Mengubah Warna
Edit section `<style>` di bagian CSS:
```css
--color-primary: #0284c7;      /* Ganti dengan hex color baru */
--color-secondary: #16a34a;
--color-accent: #f59e0b;
```

### Menambah Sheet Data
Di fungsi `load_data()`, tambahkan:
```python
df_sheet2 = pd.read_excel('data_irigasi.xlsx', sheet_name='Nama Sheet Baru')
```

### Modifikasi Sidebar Filter
Tambahkan filter baru di section `# SIDEBAR NAVIGATION & FILTERS`

### Menambah Dashboard Baru
Duplikasi section `if menu_selection == "..."` dan sesuaikan visualisasi

---

## 📞 Support & Maintenance

### Regular Updates
- Perbarui data Excel sesuai jadwal
- Monitor performa aplikasi
- Add fitur baru sesuai kebutuhan

### Backup Data
Simpan backup file Excel:
```bash
cp data_irigasi.xlsx data_irigasi_backup_2026.xlsx
```

### Version Control (Git)
```bash
git init
git add .
git commit -m "Initial SIMAS-IRMA enhanced dashboard"
git remote add origin [repository]
git push -u origin main
```

---

## 🎓 Tips Penggunaan

### Best Practices
1. ✅ Mulai dari **Dashboard Ringkasan** untuk overview
2. ✅ Gunakan **Filter Sidebar** untuk focus area spesifik
3. ✅ Export data yang perlu untuk analisis lebih lanjut
4. ✅ Monitor **Lahan Belum Optimal** untuk prioritas improvement
5. ✅ Bandingkan efisiensi antar D.I. di tab **Benchmarking**

### Quick Actions
- 🔍 Cari D.I. spesifik di **Eksplorasi Detail**
- 📊 Download chart untuk presentasi (klik camera icon)
- 📈 Track trend menggunakan **Tren & Growth Potential**
- 🎯 Identify best performers di **Ranking KPI**

---

## 📄 Dokumentasi Teknis

### Dependencies
- **streamlit**: Framework aplikasi web
- **pandas**: Data manipulation & analysis
- **plotly**: Interactive visualizations
- **numpy**: Numerical computations
- **pillow**: Image handling
- **openpyxl**: Excel file reading

### Data Types
- Numeric: Ha (Hektar), Unit, Km, Meter, Persen
- String: Nama D.I., Sumber Air, Kecamatan, Desa
- Categorical: Tipe Saluran, Sumber Air

### Performance Metrics
- Page load: ~2-3 detik
- Chart render: <1 detik per chart
- Filter update: <500ms
- Data cache: 24 jam (dapat dikonfigurasi)

---

## 🏆 Features Showcase

### Unique Features
✨ **Professional Hero Section** dengan gradient + wave pattern  
✨ **Dual KPI Display** untuk quick insights  
✨ **6-Tab Comprehensive Dashboard** covering semua aspek  
✨ **Advanced Scatter Plots** dengan bubble size & color encoding  
✨ **Quartile Benchmarking** untuk performance analysis  
✨ **Responsive Design** untuk semua device  
✨ **Color-Coded Tables** dengan conditional formatting  
✨ **Global Filtering** yang affecting semua visualisasi  

---

## 📅 Roadmap & Future Enhancements

### Planned Features
- [ ] Real-time data sync dengan Google Sheets
- [ ] Export report ke PDF
- [ ] Predictive analytics untuk trend forecasting
- [ ] Mobile app version
- [ ] Multi-language support (EN/ID)
- [ ] Dark mode toggle
- [ ] Advanced statistical analysis
- [ ] Anomaly detection

### Requested Features
Silakan komunikasikan fitur tambahan yang dibutuhkan!

---

**Dashboard dibuat dengan ❤️ untuk Kabupaten Madiun**  
*Version: 2.0 Enhanced | Last Updated: Juni 2026*



from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# =========================================================
# KONFIGURASI
# =========================================================

st.set_page_config(
    page_title="MEDCLUSTER | Healthcare Analytics",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

RESULT_FILE = DATA_DIR / "hasil_clustering.csv"

CLUSTER_NAMES = {
    0: "Profil Perokok & Alkohol",
    1: "Tanpa Rokok & Alkohol",
    2: "Tekanan Darah Rata-rata Terendah",
    3: "Kolesterol & Glukosa Tinggi",
    4: "Tekanan Darah Rata-rata Tertinggi",
    5: "Kelompok Perokok"
}

CLUSTER_DESCRIPTIONS = {
    0: "Memiliki proporsi perokok sekitar 50% dan seluruh anggota memiliki kode konsumsi alkohol 1.",
    1: "Tidak ditemukan anggota dengan kode merokok atau konsumsi alkohol 1 pada kelompok ini.",
    2: "Memiliki rata-rata tekanan darah sistolik dan diastolik paling rendah dibanding kelompok lain.",
    3: "Memiliki rata-rata kategori kolesterol dan glukosa paling tinggi.",
    4: "Memiliki rata-rata tekanan darah sistolik dan diastolik paling tinggi.",
    5: "Seluruh anggota kelompok memiliki kode merokok 1."
}

COLORS = [
    "#36CFC9",
    "#5686F5",
    "#9B8AFB",
    "#F4B860",
    "#F07878",
    "#5BC0EB"
]


# =========================================================
# STYLE
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F4F7FB;
}

[data-testid="stSidebar"] {
    background: #101D35;
}

[data-testid="stSidebar"] * {
    color: #F3F7FF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: #E7EFFB;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #14243F;
    letter-spacing: -1.5px;
}

.subtitle {
    color: #718096;
    font-size: 15px;
    margin-bottom: 25px;
}

.hero {
    background: linear-gradient(125deg, #101D35, #1C4160);
    padding: 55px 45px;
    border-radius: 24px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 43px;
    font-weight: 800;
    line-height: 1.15;
}

.hero p {
    color: #D2E2F2;
    font-size: 16px;
    max-width: 650px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 17px;
    border: 1px solid #E8EDF5;
    box-shadow: 0 5px 18px rgba(20, 40, 70, 0.04);
    min-height: 120px;
}

.metric-label {
    color: #718096;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #14243F;
    font-size: 30px;
    font-weight: 800;
    margin-top: 7px;
}

.section-title {
    color: #14243F;
    font-size: 23px;
    font-weight: 800;
    margin-top: 20px;
}

.cluster-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #E8EDF5;
    min-height: 190px;
}

.cluster-number {
    font-size: 13px;
    color: #718096;
    font-weight: 700;
}

.cluster-name {
    color: #14243F;
    font-size: 18px;
    font-weight: 800;
    margin: 9px 0;
}

.cluster-description {
    color: #718096;
    font-size: 13px;
    line-height: 1.6;
}

.note {
    background: #E9F6F7;
    border-left: 4px solid #36CFC9;
    padding: 15px 18px;
    border-radius: 8px;
    color: #294B59;
    font-size: 13px;
}

.stButton > button {
    border-radius: 10px;
    font-weight: 700;
    border: none;
    background: #36CFC9;
    color: #10243A;
    padding: 10px 22px;
}

.stButton > button:hover {
    background: #26B9B4;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# MEMUAT DATA
# =========================================================

@st.cache_data
def load_data():
    if not RESULT_FILE.exists():
        return None

    data = pd.read_csv(RESULT_FILE)

    if "age_years" not in data.columns and "age" in data.columns:
        data["age_years"] = (data["age"] / 365.25).round(1)

    return data


df = load_data()

if df is None:
    st.error(
        "File data/hasil_clustering.csv tidak ditemukan. "
        "Pastikan file hasil clustering tersedia di folder data."
    )
    st.stop()

if "cluster" not in df.columns:
    st.error("Kolom 'cluster' tidak ditemukan dalam file hasil clustering.")
    st.stop()

df["cluster"] = df["cluster"].astype(int)

total_data = len(df)
total_cluster = df["cluster"].nunique()


# =========================================================
# FUNGSI BANTU
# =========================================================

def metric_card(label, value):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def cluster_summary(data):
    numeric_columns = [
        "age_years", "height", "weight", "ap_hi", "ap_lo",
        "cholesterol", "gluc", "smoke", "alco", "active", "cardio"
    ]

    available = [c for c in numeric_columns if c in data.columns]

    return data.groupby("cluster")[available].mean().round(2)


def cluster_name(cluster_id):
    return CLUSTER_NAMES.get(cluster_id, f"Cluster {cluster_id}")


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown("## 💠 MEDCLUSTER")
    st.caption("HEALTHCARE ANALYTICS")
    st.divider()

    if "entered" not in st.session_state:
        st.session_state.entered = False

    if st.session_state.entered:
        page = st.radio(
            "MAIN MENU",
            [
                "Dashboard Overview",
                "Cluster Profiles",
                "Cluster Comparison",
                "Data Visualization",
                "Model Evaluation",
                "Dataset Explorer",
                "Export & About"
            ]
        )

        st.divider()
        st.caption("K-MEANS CLUSTERING PROJECT")
        st.caption("Healthcare Dataset")
    else:
        page = "Welcome"


# =========================================================
# WELCOME PAGE
# =========================================================

if not st.session_state.entered:

    st.markdown("""
    <div class="hero">
        <div style="color:#55D9D1;font-weight:700;letter-spacing:2px;">
            HEALTHCARE DATA ANALYTICS
        </div>
        <h1>Understand Health Patterns.<br>Discover Patient Groups.</h1>
        <p>
            Explore healthcare data through K-Means clustering.
            Discover patterns, compare patient groups, and understand
            the characteristics of each cluster through interactive analytics.
        </p>
    </div>
    """, unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        metric_card("TOTAL DATA", f"{total_data:,}")

    with b:
        metric_card("NUMBER OF CLUSTERS", str(total_cluster))

    with c:
        metric_card("ALGORITHM", "K-Means")

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns([1.5, 1])

    with left:
        st.markdown(
            '<div class="section-title">Explore the project</div>',
            unsafe_allow_html=True
        )

        st.write(
            "Website ini menyajikan hasil pengelompokan data kesehatan "
            "berdasarkan karakteristik usia, tekanan darah, kolesterol, "
            "glukosa, dan beberapa kebiasaan hidup."
        )

        st.markdown("""
        - Interactive dashboard
        - Six cluster profiles
        - Cluster comparison
        - Model evaluation
        - Dataset exploration and export
        """)

    with right:
        st.markdown("""
        <div class="cluster-card">
            <div class="cluster-name">About this analysis</div>
            <p class="cluster-description">
                Analisis menggunakan algoritma K-Means.
                Label cardio tidak digunakan sebagai fitur pembentukan cluster,
                tetapi dapat digunakan untuk interpretasi setelah clustering.
            </p>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Explore Dashboard →", use_container_width=True):
        st.session_state.entered = True
        st.rerun()

    st.stop()


# =========================================================
# DASHBOARD OVERVIEW
# =========================================================

if page == "Dashboard Overview":

    st.markdown(
        '<div class="main-title">Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Ringkasan hasil pengelompokan data kesehatan.</div>',
        unsafe_allow_html=True
    )

    summary = cluster_summary(df)
    counts = df["cluster"].value_counts().sort_index()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("TOTAL DATA", f"{total_data:,}")

    with c2:
        metric_card("TOTAL CLUSTER", str(total_cluster))

    with c3:
        metric_card("DATASET", "Cardiovascular")

    with c4:
        metric_card("ALGORITHM", "K-Means")

    st.markdown(
        '<div class="section-title">Cluster Distribution</div>',
        unsafe_allow_html=True
    )

    dist = counts.rename_axis("Cluster").reset_index(name="Jumlah Data")
    dist["Nama Cluster"] = dist["Cluster"].map(cluster_name)

    col1, col2 = st.columns([1.5, 1])

    with col1:
        fig = px.bar(
            dist,
            x="Nama Cluster",
            y="Jumlah Data",
            color="Nama Cluster",
            color_discrete_sequence=COLORS,
            text="Jumlah Data"
        )

        fig.update_layout(
            showlegend=False,
            plot_bgcolor="white",
            paper_bgcolor="white",
            xaxis_title="",
            yaxis_title="Jumlah data",
            margin=dict(t=25, b=15)
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.pie(
            dist,
            values="Jumlah Data",
            names="Nama Cluster",
            hole=0.58,
            color_discrete_sequence=COLORS
        )

        fig.update_layout(
            paper_bgcolor="white",
            margin=dict(t=25, b=15),
            legend_title=""
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown(
        '<div class="section-title">Cluster Summary</div>',
        unsafe_allow_html=True
    )

    st.dataframe(
        summary.rename(index=cluster_name),
        use_container_width=True
    )

    st.markdown("""
    <div class="note">
    Catatan: Hasil clustering menggambarkan kemiripan karakteristik
    dalam dataset. Cluster bukan diagnosis medis dan tidak menunjukkan
    hubungan sebab-akibat.
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# CLUSTER PROFILES
# =========================================================

elif page == "Cluster Profiles":

    st.markdown(
        '<div class="main-title">Cluster Profiles</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Karakteristik rata-rata dari setiap kelompok.</div>',
        unsafe_allow_html=True
    )

    summary = cluster_summary(df)
    counts = df["cluster"].value_counts().sort_index()

    for cluster_id in sorted(df["cluster"].unique()):

        count = counts.get(cluster_id, 0)
        percentage = count / total_data * 100

        st.markdown(f"""
        <div class="cluster-card">
            <div class="cluster-number">CLUSTER {cluster_id}</div>
            <div class="cluster-name">{cluster_name(cluster_id)}</div>
            <div class="cluster-description">
                {CLUSTER_DESCRIPTIONS.get(cluster_id, "Profil berdasarkan hasil pengelompokan data.")}
            </div>
            <br>
            <b>{count:,} data</b> &nbsp; | &nbsp; {percentage:.2f}% dari dataset
        </div>
        <br>
        """, unsafe_allow_html=True)

        if cluster_id in summary.index:
            st.dataframe(
                summary.loc[[cluster_id]],
                use_container_width=True
            )


# =========================================================
# CLUSTER COMPARISON
# =========================================================

elif page == "Cluster Comparison":

    st.markdown(
        '<div class="main-title">Cluster Comparison</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Bandingkan karakteristik dua cluster.</div>',
        unsafe_allow_html=True
    )

    clusters = sorted(df["cluster"].unique())

    left, right = st.columns(2)

    with left:
        cluster_a = st.selectbox(
            "Pilih Cluster A",
            clusters,
            index=0
        )

    with right:
        default_b = 1 if len(clusters) > 1 else 0

        cluster_b = st.selectbox(
            "Pilih Cluster B",
            clusters,
            index=default_b
        )

    summary = cluster_summary(df)

    comparison = summary.loc[[cluster_a, cluster_b]].copy()

    comparison.index = [
        f"Cluster {cluster_a} - {cluster_name(cluster_a)}",
        f"Cluster {cluster_b} - {cluster_name(cluster_b)}"
    ]

    st.dataframe(comparison, use_container_width=True)

    numeric_fields = [
        c for c in [
            "age_years", "weight", "ap_hi", "ap_lo",
            "cholesterol", "gluc"
        ]
        if c in summary.columns
    ]

    if numeric_fields:

        selected_metric = st.selectbox(
            "Pilih karakteristik untuk dibandingkan",
            numeric_fields
        )

        chart_data = pd.DataFrame({
            "Cluster": [
                f"Cluster {cluster_a}",
                f"Cluster {cluster_b}"
            ],
            "Nilai rata-rata": [
                summary.loc[cluster_a, selected_metric],
                summary.loc[cluster_b, selected_metric]
            ]
        })

        fig = px.bar(
            chart_data,
            x="Cluster",
            y="Nilai rata-rata",
            color="Cluster",
            text="Nilai rata-rata",
            color_discrete_sequence=COLORS
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            showlegend=False
        )

        st.plotly_chart(fig, use_container_width=True)


# ==============================
# DATA VISUALIZATION
# ==============================
elif page == "Data Visualization":

    st.title("Data Visualization")
    st.write(
        "Visualisasi hasil clustering untuk melihat karakteristik "
        "tekanan darah dan distribusi cardiovascular disease."
    )

    # Pastikan kolom cluster tersedia
    if "cluster" not in df.columns:
        st.error("Kolom cluster tidak ditemukan dalam dataset.")
        st.stop()

    # Samakan tipe cluster agar warna konsisten
    df["cluster"] = df["cluster"].astype(str)

    # Warna khusus untuk setiap cluster
    COLORS = {
        "0": "#FF6B6B",
        "1": "#4E79A7",
        "2": "#59A14F",
        "3": "#F28E2B",
        "4": "#B07AA1",
        "5": "#EDC948"
    }

    st.markdown("### Distribusi Tekanan Darah")

    if "ap_hi" in df.columns and "ap_lo" in df.columns:

        # Ambil sampel data agar grafik lebih ringan
        sample_data = df.sample(
            n=min(3000, len(df)),
            random_state=42
        ).copy()

        sample_data["cluster"] = sample_data["cluster"].astype(str)

        fig = px.scatter(
            sample_data,
            x="ap_hi",
            y="ap_lo",
            color="cluster",
            color_discrete_map=COLORS,
            category_orders={"cluster": ["0", "1", "2", "3", "4", "5"]},
            opacity=0.6,
            labels={
                "ap_hi": "Tekanan Darah Sistolik",
                "ap_lo": "Tekanan Darah Diastolik",
                "cluster": "Cluster"
            },
            title="Distribusi Tekanan Darah berdasarkan Cluster"
        )

        fig.update_traces(marker=dict(size=7))

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            legend_title="Kelompok Cluster"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ==============================
    # RATA-RATA TEKANAN DARAH
    # ==============================

    st.markdown("### Rata-rata Tekanan Darah per Cluster")

    if "ap_hi" in df.columns and "ap_lo" in df.columns:

        bp_summary = (
            df.groupby("cluster")[["ap_hi", "ap_lo"]]
            .mean()
            .reset_index()
        )

        bp_long = bp_summary.melt(
            id_vars="cluster",
            var_name="Jenis Tekanan Darah",
            value_name="Rata-rata"
        )

        fig = px.bar(
            bp_long,
            x="cluster",
            y="Rata-rata",
            color="Jenis Tekanan Darah",
            barmode="group",
            color_discrete_map={
                "ap_hi": "#36CFC9",
                "ap_lo": "#5686F5",
                "Tekanan Darah Sistolik": "#36CFC9",
                "Tekanan Darah Diastolik": "#5686F5"
            },
            labels={
                "cluster": "Cluster",
                "Rata-rata": "Rata-rata Tekanan Darah"
            }
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ==============================
    # DISTRIBUSI CARDIO
    # ==============================

    st.markdown("### Distribusi Cardiovascular Disease")

    if "cardio" in df.columns:

        cardio_summary = (
            df.groupby(["cluster", "cardio"])
            .size()
            .reset_index(name="Jumlah Data")
        )

        cardio_summary["Status"] = cardio_summary["cardio"].map({
            0: "Tidak ada indikator cardio",
            1: "Ada indikator cardio"
        })

        fig = px.bar(
            cardio_summary,
            x="cluster",
            y="Jumlah Data",
            color="Status",
            barmode="group",
            color_discrete_map={
                "Tidak ada indikator cardio": "#36CFC9",
                "Ada indikator cardio": "#F07878"
            },
            labels={
                "cluster": "Cluster",
                "Jumlah Data": "Jumlah Data"
            }
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Visualisasi ini bersifat deskriptif. Kolom cardio digunakan "
        "untuk interpretasi setelah clustering, bukan sebagai fitur "
        "pembentukan cluster."
    )


# =========================================================
# MODEL EVALUATION
# =========================================================

elif page == "Model Evaluation":

    st.markdown(
        '<div class="main-title">Model Evaluation</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Evaluasi pemilihan jumlah cluster K-Means.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Elbow Method")

    elbow_path = DATA_DIR / "elbow_method.png"

    if elbow_path.exists():
        st.image(
            str(elbow_path),
            use_container_width=True
        )
    else:
        st.info(
            "Grafik Elbow belum ditemukan. Pastikan file "
            "elbow_method.png tersedia di folder data."
        )

    st.markdown("### Silhouette Score")

    silhouette_path = DATA_DIR / "silhouette_score.png"

    if silhouette_path.exists():
        st.image(
            str(silhouette_path),
            use_container_width=True
        )
    else:
        st.info(
            "Grafik Silhouette belum ditemukan. Pastikan file "
            "silhouette_score.png tersedia di folder data."
        )

    st.markdown("### Hasil Silhouette Score")

    silhouette_values = pd.DataFrame({
        "K": [2, 3, 4, 5, 6, 7, 8],
        "Silhouette Score": [
            0.1800,
            0.1725,
            0.1855,
            0.1803,
            0.1912,
            0.1911,
            0.1628
        ]
    })

    fig = px.line(
        silhouette_values,
        x="K",
        y="Silhouette Score",
        markers=True,
        text="Silhouette Score"
    )

    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        yaxis_title="Silhouette Score"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    **Pemilihan K = 6**

    Berdasarkan pengujian, K = 6 menghasilkan Silhouette Score
    tertinggi sebesar 0,1912. Namun, nilainya relatif rendah,
    sehingga pemisahan antar-cluster belum terlalu kuat.

    Hasil ini perlu dipahami sebagai pengelompokan eksploratif,
    bukan pembagian kelompok medis yang pasti.
    """)


# =========================================================
# DATASET EXPLORER
# =========================================================

elif page == "Dataset Explorer":

    st.markdown(
        '<div class="main-title">Dataset Explorer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Cari, filter, dan jelajahi data hasil clustering.</div>',
        unsafe_allow_html=True
    )

    filtered = df.copy()

    col1, col2 = st.columns(2)

    with col1:
        selected_clusters = st.multiselect(
            "Filter cluster",
            sorted(df["cluster"].unique()),
            default=sorted(df["cluster"].unique())
        )

    with col2:

        if "gender" in df.columns:

            genders = sorted(df["gender"].dropna().unique())

            selected_gender = st.multiselect(
                "Filter gender",
                genders,
                default=genders
            )

        else:
            selected_gender = None

    filtered = filtered[
        filtered["cluster"].isin(selected_clusters)
    ]

    if selected_gender is not None:
        filtered = filtered[
            filtered["gender"].isin(selected_gender)
        ]

    search = st.text_input("Cari berdasarkan ID (opsional)")

    if search and "id" in filtered.columns:

        filtered = filtered[
            filtered["id"].astype(str).str.contains(
                search,
                case=False
            )
        ]

    st.write(
        f"**Jumlah data setelah filter: {len(filtered):,}**"
    )

    st.dataframe(
        filtered.head(500),
        use_container_width=True,
        height=450
    )

    if len(filtered) > 500:
        st.caption(
            "Menampilkan maksimal 500 baris pertama. "
            "Unduh data untuk melihat seluruh hasil."
        )


# =========================================================
# EXPORT & ABOUT
# =========================================================

elif page == "Export & About":

    st.markdown(
        '<div class="main-title">Export & About</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Unduh hasil analisis dan informasi proyek.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Export Data")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download hasil clustering (CSV)",
        data=csv_data,
        file_name="hasil_clustering.csv",
        mime="text/csv",
        use_container_width=True
    )

    summary = cluster_summary(df)
    summary_csv = summary.to_csv().encode("utf-8")

    st.download_button(
        "Download ringkasan cluster (CSV)",
        data=summary_csv,
        file_name="ringkasan_cluster.csv",
        mime="text/csv",
        use_container_width=True
    )

    st.divider()

    st.markdown("### About the Project")

    st.write("""
    **MEDCLUSTER – Healthcare Analytics**

    Proyek ini bertujuan mengelompokkan data kesehatan berdasarkan
    kemiripan karakteristik menggunakan algoritma K-Means.

    Dataset yang digunakan adalah Cardiovascular Disease Dataset.
    Proses clustering menggunakan variabel usia, gender, tinggi badan,
    berat badan, tekanan darah, kolesterol, glukosa, dan kebiasaan hidup.

    Kolom cardio tidak digunakan dalam pembentukan cluster.
    Kolom tersebut hanya digunakan untuk membantu interpretasi hasil.
    """)

    st.markdown("### Methodology")

    st.write("""
    1. Data preparation dan pemeriksaan kualitas data.
    2. Transformasi usia dari hari menjadi tahun.
    3. Standardisasi fitur menggunakan StandardScaler.
    4. Pemilihan jumlah cluster menggunakan Elbow Method dan Silhouette Score.
    5. Pembentukan cluster menggunakan K-Means.
    6. Analisis karakteristik dan visualisasi cluster.
    """)

    st.markdown("### Limitations")

    st.markdown("""
    - Hasil cluster bersifat deskriptif dan eksploratif.
    - Cluster bukan diagnosis atau rekomendasi medis.
    - K-Means sensitif terhadap skala dan representasi fitur.
    - Variabel kategori yang dikodekan angka dapat memengaruhi jarak.
    - Hasil bergantung pada dataset dan proses persiapan data.
    """)

    st.markdown("""
    <div class="note">
    MEDCLUSTER merupakan proyek analisis data untuk tujuan edukasi.
    Hasilnya tidak ditujukan sebagai pengganti pemeriksaan atau keputusan
    tenaga medis.
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")
st.caption("MEDCLUSTER • Healthcare Analytics • K-Means Clustering")

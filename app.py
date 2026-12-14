import streamlit as st
import pandas as pd
import os
import textwrap

from data_processor import clean_data
from data_analysis import analyze_data
from report_generator import generate_report
from database import save_to_mysql


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Smart Data Processing System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# HTML RENDERING HELPER
# =====================================================

def render_html(content):
    content = textwrap.dedent(content).strip()

    if hasattr(st, "html"):
        st.html(content)
    else:
        st.markdown(content, unsafe_allow_html=True)


# =====================================================
# CUSTOM CSS - COFFEE BROWN THEME
# =====================================================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background-color: #F8F5F0;
    color: #34251F;
    font-family: 'Segoe UI', sans-serif;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}


/* =====================================================
   SIDEBAR DESIGN
===================================================== */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #35251F 0%,
        #49352C 100%
    );

    border-right: 1px solid #60483B;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

[data-testid="stSidebar"] h1 {
    color: #FFF8EF !important;
    font-size: 25px;
    font-weight: 750;
}

/* Sidebar Navigation */

[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: #D8C7B9 !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-bottom: 15px;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 10px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: #49352C;
    border: 1px solid #60483B;
    border-radius: 11px;
    padding: 11px 14px;
    transition: all 0.2s ease;
    cursor: pointer;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #654638;
    border-color: #B99578;
    transform: translateX(3px);
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background-color: #A47C5B;
    border: 1px solid #C6A17E;
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #FFF8EF !important;
    font-size: 14px;
    font-weight: 600;
}

[data-testid="stSidebar"] [role="radiogroup"] input {
    accent-color: #E8C6A3;
}


/* =====================================================
   MAIN HEADINGS
===================================================== */

h1 {
    color: #35251F !important;
    font-weight: 750 !important;
    letter-spacing: -0.8px;
}

h2 {
    color: #4A352C !important;
    font-weight: 700 !important;
}

h3 {
    color: #654638 !important;
    font-weight: 650 !important;
}

p {
    color: #76665D;
    font-size: 15px;
}

hr {
    border-color: #E5D9CD !important;
}


/* =====================================================
   TOP HEADER
===================================================== */

.section-label {
    display: block;
    width: 100%;
    color: #98765C;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    line-height: 1.8;
    padding: 8px 0 22px 0;
    margin: 0;
    overflow: visible;
    white-space: normal;
}


/* =====================================================
   BUTTONS
===================================================== */

.stButton > button {
    background-color: #654638;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.5rem;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background-color: #493127;
    color: white !important;
    transform: translateY(-2px);
}

.stDownloadButton > button {
    background-color: #806044;
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.7rem 1.5rem;
}

.stDownloadButton > button:hover {
    background-color: #5A4034;
    color: white !important;
}


/* =====================================================
   METRICS
===================================================== */

[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E9DED2;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(75, 52, 40, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #806B5D !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #493127 !important;
    font-weight: 750;
}


/* =====================================================
   DATAFRAME
===================================================== */

[data-testid="stDataFrame"] {
    border: 1px solid #E7DBCE;
    border-radius: 12px;
    overflow: hidden;
}


/* =====================================================
   FEATURE CARDS
===================================================== */

.feature-card {
    background-color: #FFFFFF;
    border: 1px solid #E8DCCE;
    border-radius: 16px;
    padding: 24px 20px;
    min-height: 165px;
    box-shadow: 0 4px 14px rgba(75, 52, 40, 0.05);
    transition: all 0.2s ease;
}

.feature-card:hover {
    border-color: #B99578;
    transform: translateY(-3px);
}

.feature-card h3 {
    color: #493127;
    font-size: 19px;
    margin-bottom: 10px;
}

.feature-card p {
    color: #806F63;
    font-size: 14px;
    line-height: 1.6;
}

.feature-icon {
    font-size: 28px;
    margin-bottom: 12px;
}


/* =====================================================
   HERO SECTION
===================================================== */

.hero-section {
    background: linear-gradient(
        120deg,
        #493127,
        #806044
    );

    padding: 42px;
    border-radius: 20px;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(75, 52, 40, 0.12);
}

.hero-section h1 {
    color: #FFF8EF !important;
    font-size: 36px;
    line-height: 1.25;
    margin-bottom: 14px;
}

.hero-section p {
    color: #E9DCCE !important;
    font-size: 16px;
    line-height: 1.7;
    max-width: 750px;
}


/* =====================================================
   INFO PANEL
===================================================== */

.info-panel {
    background-color: #F0E7DC;
    border-left: 4px solid #967052;
    padding: 18px;
    border-radius: 8px;
    margin: 12px 0;
}

.info-panel p {
    margin-bottom: 0;
    color: #604A3C;
}


/* =====================================================
   FOOTER
===================================================== */

.footer {
    text-align: center;
    color: #9B887A;
    font-size: 13px;
    padding: 25px 0 10px;
}


/* =====================================================
   FILE UPLOADER
===================================================== */

[data-testid="stFileUploader"] {
    background-color: white;
    border: 1px dashed #B99A7D;
    border-radius: 14px;
    padding: 15px;
}


/* =====================================================
   ALERTS AND INPUTS
===================================================== */

[data-testid="stAlert"] {
    border-radius: 10px;
}

.stTextInput input {
    border-radius: 8px;
}


/* =====================================================
   CHARTS
===================================================== */

[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"] {
    background-color: white;
    border: 1px solid #E9DED2;
    border-radius: 14px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    render_html("""
        <div style="padding: 15px 0 25px 0;">

            <div style="
                font-size: 38px;
                margin-bottom: 8px;
            ">
                📊
            </div>

            <h1 style="
                font-size: 23px;
                color: #FFF8EF;
                margin-bottom: 5px;
            ">
                Smart Data
            </h1>

            <p style="
                color: #D2BBA7;
                font-size: 13px;
                margin: 0;
            ">
                Processing & Automation
            </p>

        </div>
    """)

    st.markdown("---")

    menu_options = [
        "🏠  Home",
        "📂  Upload Data",
        "🧹  Data Cleaning",
        "📊  Data Analysis",
        "📑  Generate Report"
    ]

    selected_menu = st.radio(
        "MAIN MENU",
        menu_options,
        label_visibility="visible"
    )

    menu = selected_menu.split("  ", 1)[1]

    st.markdown("---")

    render_html("""
        <div style="
            background-color: #49352C;
            border: 1px solid #60483B;
            padding: 17px;
            border-radius: 12px;
            margin-top: 20px;
        ">

            <p style="
                color: #D8BFA9;
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 1.5px;
                margin-bottom: 8px;
            ">
                PROJECT STATUS
            </p>

            <p style="
                color: #FFFFFF;
                font-size: 14px;
                font-weight: 600;
                margin: 0;
            ">
                ● System Ready
            </p>

        </div>

        <div style="
            padding-top: 35px;
            color: #BDA795;
            font-size: 12px;
            line-height: 1.8;
        ">
            Smart Data Processing System
            <br>
            Python • SQL • Streamlit
        </div>
    """)


# =====================================================
# TOP HEADER
# =====================================================

render_html("""
    <div class="section-label">
        DATA MANAGEMENT SYSTEM
    </div>
""")


# =====================================================
# HOME PAGE
# =====================================================

if menu == "Home":

    render_html("""
        <div class="hero-section">

            <h1>
                Smart Data Processing
                <br>
                & Automation System
            </h1>

            <p>
                Transform raw datasets into clean, meaningful
                insights with automated data processing,
                analysis and reporting.
            </p>

        </div>
    """)

    st.subheader("Welcome to Your Data Workspace")

    st.write(
        "A centralized platform to upload, clean, "
        "analyze and manage your datasets efficiently."
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Explore Features")

    features = [
        (
            "📂",
            "Data Upload",
            "Upload CSV and Excel files and preview your datasets instantly."
        ),

        (
            "🧹",
            "Data Cleaning",
            "Handle missing values, remove duplicates and prepare clean data."
        ),

        (
            "📈",
            "Data Analysis",
            "Explore sales performance through metrics, charts and insights."
        ),

        (
            "🗄️",
            "MySQL Integration",
            "Store cleaned records securely in your MySQL database."
        ),

        (
            "📊",
            "Visual Dashboard",
            "Understand regional and product performance with visual charts."
        ),

        (
            "📑",
            "Excel Reports",
            "Generate formatted Excel reports ready for download."
        )
    ]

    for row in range(0, 6, 3):

        cols = st.columns(3)

        for col, feature in zip(cols, features[row:row + 3]):

            icon, title, description = feature

            with col:

                render_html(f"""
                    <div class="feature-card">

                        <div class="feature-icon">
                            {icon}
                        </div>

                        <h3>{title}</h3>

                        <p>{description}</p>

                    </div>
                """)

        st.markdown("<br>", unsafe_allow_html=True)

    st.subheader("Quick Overview")

    col1, col2 = st.columns(2)

    with col1:

        uploaded_count = (
            len(st.session_state["uploaded_df"])
            if "uploaded_df" in st.session_state
            else 0
        )

        st.metric("Uploaded Records", uploaded_count)

    with col2:

        cleaned_count = (
            len(st.session_state["cleaned_df"])
            if "cleaned_df" in st.session_state
            else 0
        )

        st.metric("Cleaned Records", cleaned_count)


# =====================================================
# UPLOAD DATA PAGE
# =====================================================

elif menu == "Upload Data":

    st.title("Upload Your Dataset")

    st.write(
        "Import your CSV or Excel file to begin "
        "the data processing workflow."
    )

    uploaded_file = st.file_uploader(
        "Choose your dataset",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        try:

            if uploaded_file.name.lower().endswith(".csv"):
                df = pd.read_csv(uploaded_file)

            else:
                df = pd.read_excel(uploaded_file)

            file_signature = (
                uploaded_file.name,
                uploaded_file.size
            )

            if st.session_state.get("file_signature") != file_signature:

                st.session_state["file_signature"] = file_signature

                for key in [
                    "cleaned_df",
                    "report_data",
                    "mysql_saved"
                ]:
                    st.session_state.pop(key, None)

            st.session_state["uploaded_df"] = df.copy()

            st.success("Dataset uploaded successfully!")

            st.subheader("Dataset Overview")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Total Records", df.shape[0])

            with col2:
                st.metric("Total Columns", df.shape[1])

            with col3:
                st.metric(
                    "Missing Values",
                    int(df.isnull().sum().sum())
                )

            st.subheader("Dataset Preview")

            st.dataframe(
                df,
                use_container_width=True,
                height=350
            )

            st.caption(f"File Name: {uploaded_file.name}")

        except Exception as error:

            st.error(f"Unable to read file: {error}")


# =====================================================
# DATA CLEANING PAGE
# =====================================================

elif menu == "Data Cleaning":

    st.title("Data Cleaning")

    st.write(
        "Clean your dataset by handling missing values "
        "and removing duplicate records."
    )

    if "uploaded_df" not in st.session_state:

        st.warning("Please upload a dataset first.")

    else:

        render_html("""
            <div class="info-panel">
                <p>
                    Your dataset is ready for processing.
                    Click the button below to start automated cleaning.
                </p>
            </div>
        """)

        if st.button("🧹 Clean Dataset"):

            try:

                cleaned_df, stats = clean_data(
                    st.session_state["uploaded_df"]
                )

                st.session_state["cleaned_df"] = cleaned_df

                st.session_state.pop("report_data", None)
                st.session_state.pop("mysql_saved", None)

                os.makedirs("processed_data", exist_ok=True)

                cleaned_df.to_csv(
                    "processed_data/cleaned_sales_data.csv",
                    index=False
                )

                st.success("Data cleaning completed successfully!")

                st.subheader("Cleaning Summary")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Original Records",
                        stats["original_records"]
                    )

                with col2:
                    st.metric(
                        "Cleaned Records",
                        stats["processed_records"]
                    )

                with col3:
                    st.metric(
                        "Duplicates Removed",
                        stats["duplicate_records"]
                    )

                st.subheader("Missing Values Before Cleaning")

                missing_df = pd.DataFrame(
                    list(stats["missing_values"].items()),
                    columns=["Column", "Missing Values"]
                )

                st.dataframe(
                    missing_df,
                    use_container_width=True
                )

                st.subheader("Cleaned Dataset Preview")

                st.dataframe(
                    cleaned_df,
                    use_container_width=True,
                    height=350
                )

            except Exception as error:

                st.error(f"Data Cleaning Failed: {error}")

        # MySQL Integration

        if "cleaned_df" in st.session_state:

            st.divider()

            st.subheader("MySQL Database Integration")

            st.write(
                "Save your cleaned dataset directly "
                "to your MySQL database."
            )

            if st.button("🗄️ Save Data to MySQL"):

                try:

                    inserted_records = save_to_mysql(
                        st.session_state["cleaned_df"]
                    )

                    st.session_state["mysql_saved"] = True

                    st.success(
                        f"{inserted_records} new records "
                        "saved to MySQL successfully!"
                    )

                    st.info(
                        "Existing Order IDs were skipped "
                        "to prevent duplicate records."
                    )

                except Exception as error:

                    st.error(f"MySQL Error: {error}")

            if st.session_state.get("mysql_saved"):

                st.success(
                    "Database operation completed successfully."
                )


# =====================================================
# DATA ANALYSIS PAGE
# =====================================================

elif menu == "Data Analysis":

    st.title("Sales Analysis Dashboard")

    st.write(
        "Explore your cleaned sales data through "
        "interactive metrics and visualizations."
    )

    if "cleaned_df" not in st.session_state:

        st.warning("Please upload and clean a dataset first.")

    else:

        try:

            df, summary, region_sales, product_sales = analyze_data(
                st.session_state["cleaned_df"]
            )

            st.subheader("Sales Overview")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Total Orders",
                    summary["total_orders"]
                )

            with col2:
                st.metric(
                    "Total Revenue",
                    f"₹{summary['total_revenue']:,.2f}"
                )

            with col3:
                st.metric(
                    "Average Order Value",
                    f"₹{summary['average_order_value']:,.2f}"
                )

            st.divider()

            st.subheader("Sales Visualizations")

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("#### Region-wise Sales")

                st.bar_chart(
                    region_sales.set_index("Region")["Total_Sales"]
                )

            with col2:

                st.markdown("#### Product-wise Sales")

                st.bar_chart(
                    product_sales.set_index("Product")["Quantity"]
                )

            st.divider()

            st.subheader("Detailed Analysis")

            with st.expander("View Region-wise Sales Data", expanded=True):

                st.dataframe(
                    region_sales,
                    use_container_width=True
                )

            with st.expander("View Product-wise Sales Data", expanded=True):

                st.dataframe(
                    product_sales,
                    use_container_width=True
                )

        except Exception as error:

            st.error(f"Analysis Failed: {error}")


# =====================================================
# GENERATE REPORT PAGE
# =====================================================

elif menu == "Generate Report":

    st.title("Generate Excel Report")

    st.write(
        "Create a professionally formatted Excel report "
        "containing your cleaned data and analysis."
    )

    if "cleaned_df" not in st.session_state:

        st.warning("Please upload and clean a dataset first.")

    else:

        render_html("""
            <div class="info-panel">
                <p>
                    Your cleaned dataset is ready.
                    Generate your Excel report with one click.
                </p>
            </div>
        """)

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Records in Report",
                len(st.session_state["cleaned_df"])
            )

        with col2:

            st.metric("Report Worksheets", 4)

        if st.button("📑 Generate Excel Report"):

            try:

                report_data = generate_report(
                    st.session_state["cleaned_df"]
                )

                st.session_state["report_data"] = report_data

                st.success("Excel report generated successfully!")

                st.info(
                    "Your report contains 4 worksheets: "
                    "Sales Data, Summary, Region Analysis "
                    "and Product Analysis."
                )

            except Exception as error:

                st.error(f"Report Generation Failed: {error}")

        if "report_data" in st.session_state:

            st.download_button(
                label="⬇️ Download Excel Report",
                data=st.session_state["report_data"],
                file_name="sales_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )


# =====================================================
# FOOTER
# =====================================================

render_html("""
    <div class="footer">
        <hr>
        Smart Data Processing & Automation System
        <br>
        Built with Python, Pandas, MySQL and Streamlit
    </div>
""")
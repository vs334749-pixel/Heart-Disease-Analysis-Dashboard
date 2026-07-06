import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from io import BytesIO
import numpy as np

# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------

st.set_page_config(
    page_title="Heart Disease Analysis Dashboard",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# PREMIUM CSS
# ---------------------------------------------------

st.markdown("""
<style>

/* MAIN APP */

.stApp{
    background:#0E1117;
}

/* GLOBAL TEXT */

html,body,p,span,label,h1,h2,h3,h4,h5,h6{
color:white !important;
}

/* HEADER */

.main-header{

background:linear-gradient(
90deg,
#EF4444,
#DC2626);

padding:22px;

border-radius:20px;

font-size:40px;

font-weight:bold;

text-align:center;

box-shadow:0px 8px 20px rgba(239,68,68,0.35);

}


/* SIDEBAR */

section[data-testid="stSidebar"]{

background:linear-gradient(
180deg,
#111827,
#1F2937,
#374151);

border-right:2px solid rgba(239,68,68,.20);

}


/* FILTER TITLE */

.filter-title{

background:linear-gradient(
90deg,
#EF4444,
#DC2626);

padding:18px;

border-radius:16px;

font-size:22px;

font-weight:bold;

text-align:center;

margin-bottom:25px;

}


/* LABEL */

section[data-testid="stSidebar"] label{

color:white !important;

font-size:16px !important;

font-weight:bold !important;

}


/* SELECT BOX */

div[data-baseweb="select"]{

background:#1F2937 !important;

border:2px solid #EF4444 !important;

border-radius:12px !important;

}


/* KPI */

div[data-testid="metric-container"]{

background:linear-gradient(
135deg,
#DC2626,
#991B1B);

border-radius:18px;

padding:22px;

box-shadow:0px 8px 20px rgba(239,68,68,.30);

}


/* KPI VALUE */

div[data-testid="metric-container"] [data-testid="stMetricValue"]{

color:white;

font-size:32px;

}


/* CHART */

[data-testid="stPlotlyChart"]{

background:transparent;

border:none;

}


/* DATAFRAME */

[data-testid="stDataFrame"]{

border-radius:15px;

overflow:hidden;

}


/* BUTTON */

.stDownloadButton>button{

width:100%;

background:linear-gradient(
90deg,
#EF4444,
#DC2626);

color:white;

font-weight:bold;

border:none;

border-radius:10px;

padding:12px;

}


/* SCROLLBAR */

::-webkit-scrollbar{

width:8px;

}

::-webkit-scrollbar-thumb{

background:#EF4444;

border-radius:10px;

}

</style>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

@st.cache_data

def load_data():

    df = pd.read_csv("heart_disease_cleaned.csv")

    return df


df = load_data()

# ---------------------------------------------------
# CREATE AGE GROUP
# ---------------------------------------------------

df["Age Group"] = pd.cut(

    df["age"],

    bins=[20,30,40,50,60,70,80,100],

    labels=[
        "20-30",
        "31-40",
        "41-50",
        "51-60",
        "61-70",
        "71-80",
        "80+"
    ]

)

# ---------------------------------------------------
# TARGET COLUMN
# ---------------------------------------------------

df["Heart Disease"] = np.where(
    df["num"]>0,
    "Disease",
    "Healthy"
)

df["Gender"] = df["sex"].map({
    1:"Male",
    0:"Female"
})

# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

st.markdown("""

<div class="main-header">

❤️ Heart Disease Analysis Dashboard

</div>

""",unsafe_allow_html=True)

st.markdown("<br>",unsafe_allow_html=True)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.markdown("""

<div class="filter-title">

🎛️ Filter Panel

</div>

""",unsafe_allow_html=True)

gender = st.sidebar.selectbox(

"👨 Gender",

["All"] + sorted(df["Gender"].dropna().unique())

)

age_group = st.sidebar.selectbox(

"🎂 Age Group",

["All"] + sorted(df["Age Group"].dropna().astype(str).unique())

)

cp = st.sidebar.selectbox(

"❤️ Chest Pain Type",

["All"] + sorted(df["cp"].astype(str).unique())

)

exang = st.sidebar.selectbox(

"🏃 Exercise Angina",

["All"] + sorted(df["exang"].astype(str).unique())

)

rest = st.sidebar.selectbox(

"🫀 ECG Result",

["All"] + sorted(df["restecg"].astype(str).unique())

)

# ---------------------------------------------------
# FILTER DATA
# ---------------------------------------------------

filtered_df = df.copy()

if gender!="All":

    filtered_df = filtered_df[
        filtered_df["Gender"]==gender
    ]

if age_group!="All":

    filtered_df = filtered_df[
        filtered_df["Age Group"].astype(str)==age_group
    ]

if cp!="All":

    filtered_df = filtered_df[
        filtered_df["cp"].astype(str)==cp
    ]

if exang!="All":

    filtered_df = filtered_df[
        filtered_df["exang"].astype(str)==exang
    ]

if rest!="All":

    filtered_df = filtered_df[
        filtered_df["restecg"].astype(str)==rest
    ]

# ---------------------------------------------------
# KPI CALCULATIONS
# ---------------------------------------------------

total_patients = len(filtered_df)

disease_cases = len(

filtered_df[
filtered_df["Heart Disease"]=="Disease"
]

)

healthy_cases = len(

filtered_df[
filtered_df["Heart Disease"]=="Healthy"
]

)

avg_age = filtered_df["age"].mean()

avg_chol = filtered_df["chol"].mean()

avg_bp = filtered_df["trestbps"].mean()

disease_rate = (
disease_cases/total_patients*100
if total_patients>0
else 0
)

# ---------------------------------------------------
# KPI TITLE
# ---------------------------------------------------

st.subheader("📊 Heart Disease Overview")

c1,c2,c3,c4,c5 = st.columns(5)

card="""
background:linear-gradient(135deg,#EF4444,#991B1B);
padding:20px;
border-radius:18px;
text-align:center;
height:200px;
box-shadow:0px 8px 20px rgba(239,68,68,.35);
"""

with c1:

    st.markdown(f"""
<div style="{card}">
<h2 style="font-size:20px; margin-bottom:20px;">
Total Patients
</h2>

<h2 style="font-size:24px;">
{total_patients}
</h2>

</div>
""", unsafe_allow_html=True)

with c2:

    st.markdown(f"""

<div style="{card}">

<h2 style="font-size:20px; margin-bottom:20px;">
Disease Cases
</h2>

<h2 style="font-size:24px;">
{disease_cases}
</h2>

</div>

""",unsafe_allow_html=True)

with c3:

    st.markdown(f"""

<div style="{card}">

<h2 style="font-size:20px; margin-bottom:20px;">
Healthy Cases
</h2>

<h2 style="font-size:24px;">
{healthy_cases}
</h2>

</div>

""",unsafe_allow_html=True)

with c4:

    st.markdown(f"""

<div style="{card}">

<h2 style="font-size:20px; margin-bottom:20px;">
Average Age
</h2>

<h2 style="font-size:24px;">
{avg_age:.1f}
</h2>

</div>

""",unsafe_allow_html=True)

with c5:

    st.markdown(f"""

<div style="{card}">

<h2 style="font-size:20px; margin-bottom:20px;">
Disease %
</h2>

<h2 style="font-size:24px;">
{disease_rate:.1f}%
</h2>

</div>

""",unsafe_allow_html=True)

st.markdown("<br>",unsafe_allow_html=True)

# ---------------------------------------------------
# FILTERED DATASET
# ---------------------------------------------------

st.markdown("## 📋 Filtered Heart Disease Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=450
)

st.markdown("---")

# ---------------------------------------------------
# GAUGE + BAR CHART
# ---------------------------------------------------

col1, col2 = st.columns(2, gap="large")

with col1:

    st.subheader("❤️ Heart Disease Risk Score")

    gauge = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=disease_rate,

            title={"text":"Disease Percentage"},

            gauge={

                "axis":{"range":[0,100]},

                "bar":{"color":"red"},

                "steps":[

                    {"range":[0,30],"color":"#22c55e"},

                    {"range":[30,60],"color":"#f59e0b"},

                    {"range":[60,100],"color":"#ef4444"}

                ]

            }

        )

    )

    gauge.update_layout(

        height=450,

        paper_bgcolor="#0E1117",

        plot_bgcolor="#0E1117",

        font=dict(color="white")

    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

with col2:

    st.subheader("🫀 Healthy vs Disease")

    status = (

        filtered_df

        .groupby("Heart Disease")

        .size()

        .reset_index(name="Patients")

    )

    fig = px.bar(

        status,

        x="Heart Disease",

        y="Patients",

        color="Heart Disease",

        text_auto=True,

        color_discrete_sequence=["#10B981","#EF4444"]

    )

    fig.update_layout(

        height=450,

        paper_bgcolor="#0E1117",

        plot_bgcolor="#0E1117",

        font=dict(color="white"),

        showlegend=False

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.markdown("---")

# ---------------------------------------------------
# PIE + HISTOGRAM
# ---------------------------------------------------

col3, col4 = st.columns(2)

with col3:

    st.subheader("🥧 Heart Disease Distribution")

    fig = px.pie(

        filtered_df,

        names="Heart Disease",

        hole=.45,

        color="Heart Disease",

        color_discrete_sequence=[

            "#10B981",

            "#EF4444"

        ]

    )

    fig.update_layout(

        height=500,

        paper_bgcolor="#0E1117",

        font=dict(color="white")

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

with col4:

    st.subheader("🎂 Age Distribution")

    fig = px.histogram(

        filtered_df,

        x="age",

        nbins=20,

        color="Heart Disease",

        color_discrete_sequence=[

            "#10B981",

            "#EF4444"

        ]

    )

    fig.update_layout(

        height=500,

        paper_bgcolor="#0E1117",

        plot_bgcolor="#0E1117",

        font=dict(color="white")

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.markdown("---")

# ---------------------------------------------------
# GENDER + CHEST PAIN
# ---------------------------------------------------

col5,col6 = st.columns(2)

with col5:
    
    st.subheader("🩸 Cholesterol vs Age")

    fig=px.scatter(

        filtered_df,

        x="age",

        y="chol",

        color="Heart Disease",

        size="trestbps",

        hover_data=["Gender"],

        color_discrete_sequence=[

            "#10B981",

            "#EF4444"

        ]

    )

    fig.update_layout(

        height=550,

        paper_bgcolor="#0E1117",

        plot_bgcolor="#0E1117",

        font=dict(color="white")

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


with col6:

    st.subheader("❤️ Chest Pain Type")

    cp_df=(

        filtered_df

        .groupby("cp")

        .size()

        .reset_index(name="Patients")

    )

    fig=px.bar(

        cp_df,

        x="cp",

        y="Patients",

        color="Patients",

        text_auto=True,

        color_continuous_scale="Reds"

    )

    fig.update_layout(

        height=500,

        paper_bgcolor="#0E1117",

        plot_bgcolor="#0E1117",

        font=dict(color="white"),

        coloraxis_showscale=False

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

st.markdown("---")

# ---------------------------------------------------
# TOP RISK PATIENTS TABLE
# ---------------------------------------------------

st.subheader("🏥 Top High Risk Patients")

risk_df = (

    filtered_df

    .sort_values(

        by=["chol","trestbps","oldpeak"],

        ascending=False

    )

    .head(10)

)

st.dataframe(

    risk_df,

    use_container_width=True,

    height=300

)

st.markdown("---")

# ---------------------------------------------------
# DOWNLOAD CENTER
# ---------------------------------------------------

st.subheader("📥 Download Center")

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(

    label="⬇ Download Filtered Heart Disease Dataset",

    data=csv,

    file_name="heart_disease_filtered.csv",

    mime="text/csv",

    use_container_width=True

)

st.markdown("---")

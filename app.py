import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="ChurnGuard Pro", page_icon="📡", layout="wide", initial_sidebar_state="expanded")

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:#0b1020;color:#edf2ff;}
[data-testid="stSidebar"] {background:#10182b;border-right:1px solid #25314c;}
[data-testid="stSidebar"] * {color:#e8edff !important;}
.block-container {padding-top:1.7rem;max-width:1500px;}
h1,h2,h3 {font-family:'Space Grotesk',sans-serif;color:#f3f6ff;}
.eyebrow {color:#8fa3c9;font-size:12px;letter-spacing:2px;text-transform:uppercase;font-weight:700;}
.hero {background:linear-gradient(120deg,#172747,#18213d 60%,#28204c);border:1px solid #344568;padding:25px 28px;border-radius:18px;margin-bottom:22px;}
.hero h1 {font-size:30px;margin:5px 0 4px;}
.hero p {color:#aebcda;margin:0;}
.metric {background:#121d33;border:1px solid #293957;border-radius:15px;padding:17px 18px;min-height:112px;}
.metric-label {color:#9aabca;font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:1px;}
.metric-value {font-family:'Space Grotesk';font-size:28px;font-weight:700;color:#f5f7ff;margin-top:7px;}
.metric-note {font-size:12px;color:#68d9b4;margin-top:3px;}
.panel {background:#121d33;border:1px solid #293957;border-radius:16px;padding:18px;}
.small-muted {color:#93a5c8;font-size:13px;}
.badge {padding:5px 10px;border-radius:20px;font-size:12px;font-weight:700;}
div[data-testid="stButton"] button {border-radius:9px;border:1px solid #405a88;background:#253c66;color:white;font-weight:600;}
div[data-testid="stButton"] button:hover {border-color:#7d9ee8;color:white;background:#304d80;}
.stTabs [data-baseweb="tab"] {color:#aab8d5;}
hr {border-color:#293957;}
</style>
""", unsafe_allow_html=True)

# ---------- Demo data ----------
@st.cache_data
def make_data():
    rng = np.random.default_rng(12)
    n = 520
    tenure = rng.integers(1, 73, n)
    monthly = rng.normal(72, 23, n).clip(18, 160).round(2)
    contract = rng.choice(["Month-to-month", "One year", "Two year"], n, p=[.55,.25,.20])
    internet = rng.choice(["Fiber optic", "DSL", "No"], n, p=[.52,.38,.10])
    risk = (0.58*(contract=="Month-to-month") + 0.25*(tenure<12) +
            0.18*(monthly>95) + 0.12*(internet=="Fiber optic") + rng.normal(0,.15,n))
    prob = (1/(1+np.exp(-((risk-.48)*4)))).clip(.03,.97)
    churn = rng.binomial(1,prob)
    return pd.DataFrame({
        "Customer ID":[f"CUS-{10001+i}" for i in range(n)],
        "Tenure (Months)":tenure,
        "Monthly Charges":monthly,
        "Contract":contract,
        "Internet Service":internet,
        "Payment Method":rng.choice(["Electronic check","Credit card","Bank transfer","Mailed check"],n),
        "Support Tickets":rng.poisson(1.2,n),
        "Churn":np.where(churn==1,"Yes","No"),
        "Churn Probability":(prob*100).round(1)
    })
df = make_data()

if "page" not in st.session_state: st.session_state.page = "Overview"
if "logged_in" not in st.session_state: st.session_state.logged_in = True

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 📡 ChurnGuard **Pro**")
    st.caption("CUSTOMER RETENTION INTELLIGENCE")
    st.markdown("---")
    pages = ["Overview","Churn Prediction","Bulk Prediction","Customer Insights","Analytics","Model Performance","Reports","Settings"]
    for p in pages:
        if st.button(("▣  " if st.session_state.page==p else "　") + p, key="nav_"+p, use_container_width=True):
            st.session_state.page = p
    st.markdown("---")
    st.markdown("**Workspace**")
    st.caption("Demo environment · UI prototype")
    st.markdown("<span style='color:#68d9b4'>●</span> All systems operational",unsafe_allow_html=True)
    st.caption("Signed in as Ravi · Admin")

page = st.session_state.page
st.markdown(f"<div class='eyebrow'>CUSTOMER INTELLIGENCE / {page.upper()}</div>",unsafe_allow_html=True)

def metric(label,value,note):
    st.markdown(f"<div class='metric'><div class='metric-label'>{label}</div><div class='metric-value'>{value}</div><div class='metric-note'>{note}</div></div>",unsafe_allow_html=True)

def header(title,subtitle):
    st.markdown(f"<div class='hero'><div class='eyebrow'>CHURNGUARD PRO</div><h1>{title}</h1><p>{subtitle}</p></div>",unsafe_allow_html=True)

if page == "Overview":
    header("Customer Churn Overview","Monitor customer health, identify churn risk, and explore retention opportunities.")
    a,b,c,d = st.columns(4)
    with a: metric("Total customers",f"{len(df):,}","+8.4% vs last period")
    with b: metric("Churn rate",f"{(df.Churn=='Yes').mean()*100:.1f}%","-2.1% vs last period")
    with c: metric("At-risk customers",f"{(df['Churn Probability']>=65).sum():,}","Needs attention")
    with d: metric("Avg. monthly revenue",f"₹{df['Monthly Charges'].mean():.0f}","+4.6% vs last period")
    st.write("")
    left,right = st.columns([1.45,1])
    with left:
        st.markdown("### Churn trend & customer health")
        trend = pd.DataFrame({"Month":["Jul","Aug","Sep","Oct","Nov","Dec"],"Churn Rate":[24,22,23,20,19,17],"Retention Rate":[76,78,77,80,81,83]})
        fig=px.line(trend,x="Month",y=["Churn Rate","Retention Rate"],markers=True,template="plotly_dark")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",legend_title="",margin=dict(l=5,r=5,t=10,b=5),height=310)
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.markdown("### Customer risk distribution")
        risk_counts=pd.cut(df["Churn Probability"],[0,35,65,100],labels=["Low","Medium","High"]).value_counts().reindex(["Low","Medium","High"]).reset_index()
        risk_counts.columns=["Risk Level","Customers"]
        fig=px.pie(risk_counts,names="Risk Level",values="Customers",hole=.65,template="plotly_dark")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",margin=dict(l=0,r=0,t=5,b=5),height=310,legend_title="")
        st.plotly_chart(fig,use_container_width=True)
    st.markdown("### Priority customers")
    priority=df.sort_values("Churn Probability",ascending=False).head(6)[["Customer ID","Tenure (Months)","Contract","Monthly Charges","Churn Probability"]].copy()
    priority["Risk"]="High"
    st.dataframe(priority,use_container_width=True,hide_index=True)
    st.caption("Illustrative demo dataset. Figures are sample values, not connected to a production model.")

elif page == "Churn Prediction":
    header("Individual churn prediction","Enter customer details to preview a churn-risk assessment and retention action.")
    left,right=st.columns([1.05,.95])
    with left:
        st.markdown("### Customer profile")
        cid=st.text_input("Customer ID","CUS-10888")
        col1,col2=st.columns(2)
        with col1:
            tenure=st.slider("Tenure (months)",0,72,12)
            monthly=st.number_input("Monthly charges (₹)",min_value=0.0,max_value=300.0,value=89.0,step=1.0)
            contract=st.selectbox("Contract",["Month-to-month","One year","Two year"])
        with col2:
            internet=st.selectbox("Internet service",["Fiber optic","DSL","No"])
            payment=st.selectbox("Payment method",["Electronic check","Credit card","Bank transfer","Mailed check"])
            tickets=st.number_input("Support tickets",0,30,2)
        submitted=st.button("✦  Analyse churn risk",use_container_width=True)
    with right:
        st.markdown("### Prediction result")
        if submitted:
            score=28 + (25 if contract=="Month-to-month" else 8 if contract=="One year" else 0) + (18 if tenure<12 else 0) + (12 if monthly>95 else 0) + (8 if tickets>=3 else 0) + (5 if internet=="Fiber optic" else 0)
            score=int(min(score,96))
            level="High" if score>=65 else "Medium" if score>=40 else "Low"
            st.markdown(f"<div class='panel'><div class='metric-label'>CUSTOMER · {cid}</div><div style='font-size:48px;font-weight:700;font-family:Space Grotesk'>{score}%</div><div class='small-muted'>Estimated churn probability</div><hr><h3>{level} risk</h3><p class='small-muted'>Demo scoring logic for UI preview only.</p></div>",unsafe_allow_html=True)
            st.progress(score/100)
            st.markdown("**Suggested retention actions**")
            actions=["Offer a loyalty discount or annual-plan incentive." if contract=="Month-to-month" else "Offer a personalized service review.",
                     "Schedule a proactive customer-success call." if tickets>=2 else "Send a satisfaction check-in.",
                     "Review plan value and available lower-cost bundles."]
            for x in actions: st.write("• "+x)
        else:
            st.info("Complete the customer profile and select **Analyse churn risk** to see the result.")
            st.markdown("<div class='panel'><div class='metric-label'>WAITING FOR CUSTOMER DATA</div><h3>— —</h3><p class='small-muted'>Your churn assessment will appear here.</p></div>",unsafe_allow_html=True)

elif page == "Bulk Prediction":
    header("Bulk customer analysis","Upload a customer CSV to preview risk scores and download the enriched results.")
    st.info("Expected columns: Tenure (Months), Monthly Charges, Contract. Other columns are optional.")
    uploaded=st.file_uploader("Upload customer CSV",type=["csv"])
    if uploaded:
        data=pd.read_csv(uploaded)
        st.markdown("### Uploaded data preview")
        st.dataframe(data.head(10),use_container_width=True)
        if st.button("Run demo bulk analysis"):
            if "Tenure (Months)" in data and "Monthly Charges" in data:
                score=25+(data["Tenure (Months)"]<12)*20+(data["Monthly Charges"]>95)*15
                if "Contract" in data: score=score+(data["Contract"]=="Month-to-month")*25
                data["Churn Probability"]=np.minimum(score,95).astype(int)
                data["Risk Level"]=pd.cut(data["Churn Probability"],[0,39,64,100],labels=["Low","Medium","High"]).astype(str)
                st.session_state.bulk=data
                st.success(f"Analysis complete for {len(data)} customers.")
            else: st.error("CSV must include Tenure (Months) and Monthly Charges.")
    if "bulk" in st.session_state:
        st.dataframe(st.session_state.bulk,use_container_width=True)
        st.download_button("⬇ Download prediction results",st.session_state.bulk.to_csv(index=False).encode(),"churn_predictions.csv","text/csv")

elif page == "Customer Insights":
    header("Customer insights","Explore customer segments and find patterns behind churn.")
    c1,c2=st.columns(2)
    with c1:
        st.markdown("### Churn by contract")
        agg=df.groupby("Contract",as_index=False).apply(lambda x: pd.Series({"Churn Rate":(x.Churn=="Yes").mean()*100}),include_groups=False).reset_index(drop=True)
        fig=px.bar(agg,x="Contract",y="Churn Rate",template="plotly_dark",text_auto=".1f")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",height=300,margin=dict(l=5,r=5,t=10,b=5))
        st.plotly_chart(fig,use_container_width=True)
    with c2:
        st.markdown("### Monthly charges by churn")
        fig=px.box(df,x="Churn",y="Monthly Charges",color="Churn",template="plotly_dark")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",height=300,margin=dict(l=5,r=5,t=10,b=5),showlegend=False)
        st.plotly_chart(fig,use_container_width=True)
    st.markdown("### Customer directory")
    q=st.text_input("Search customer ID")
    view=df[df["Customer ID"].str.contains(q,case=False)] if q else df
    st.dataframe(view,use_container_width=True,hide_index=True)

elif page == "Analytics":
    header("Churn analytics","Interactive exploration of the sample customer dataset.")
    col1,col2=st.columns(2)
    with col1:
        metric("Average tenure",f"{df['Tenure (Months)'].mean():.1f} months","Across demo customers")
        fig=px.histogram(df,x="Tenure (Months)",color="Churn",nbins=18,barmode="overlay",template="plotly_dark")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",height=300)
        st.plotly_chart(fig,use_container_width=True)
    with col2:
        metric("Average monthly charge",f"₹{df['Monthly Charges'].mean():.2f}","Sample customer base")
        fig=px.scatter(df,x="Tenure (Months)",y="Monthly Charges",color="Churn",size="Support Tickets",hover_data=["Customer ID"],template="plotly_dark")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",height=300)
        st.plotly_chart(fig,use_container_width=True)
    st.markdown("### Dataset explorer")
    st.dataframe(df.describe(include="all").T,use_container_width=True)

elif page == "Model Performance":
    header("Model performance","A model-monitoring layout with illustrative evaluation metrics.")
    a,b,c,d=st.columns(4)
    with a: metric("Accuracy","85.2%","Demo metric")
    with b: metric("Precision","82.7%","Demo metric")
    with c: metric("Recall","78.4%","Demo metric")
    with d: metric("F1 score","80.5%","Demo metric")
    left,right=st.columns(2)
    with left:
        st.markdown("### Confusion matrix")
        cm=pd.DataFrame([[178,24],[31,87]],index=["Actual: No","Actual: Yes"],columns=["Predicted: No","Predicted: Yes"])
        st.dataframe(cm,use_container_width=True)
    with right:
        st.markdown("### Feature importance")
        fi=pd.DataFrame({"Feature":["Contract type","Tenure","Monthly charges","Internet service","Support tickets"],"Importance":[.31,.26,.19,.14,.10]})
        fig=px.bar(fi,x="Importance",y="Feature",orientation="h",template="plotly_dark")
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",height=300,margin=dict(l=5,r=5,t=10,b=5))
        st.plotly_chart(fig,use_container_width=True)
    st.warning("These metrics are placeholders for the UI prototype. Replace them with measured results from your trained model.")

elif page == "Reports":
    header("Reports & exports","Download sample customer data and dashboard reporting files.")
    st.markdown("### Available exports")
    st.write("**Customer dataset** — sample customer records used throughout this prototype.")
    st.download_button("⬇ Download customer dataset",df.to_csv(index=False).encode(),"customer_dataset.csv","text/csv")
    summary=pd.DataFrame({"Metric":["Total customers","Churn rate","Average monthly charges","High-risk customers"],"Value":[len(df),f"{(df.Churn=='Yes').mean()*100:.1f}%",f"₹{df['Monthly Charges'].mean():.2f}",int((df["Churn Probability"]>=65).sum())]})
    st.write("**Executive summary**")
    st.dataframe(summary,use_container_width=True,hide_index=True)
    st.download_button("⬇ Download summary CSV",summary.to_csv(index=False).encode(),"churn_summary.csv","text/csv")

elif page == "Settings":
    header("Workspace settings","Configure the appearance and demo workspace preferences.")
    st.markdown("### Profile")
    st.text_input("Workspace name","ChurnGuard Pro")
    st.text_input("User name","Ravi Prajapati")
    st.text_input("Email","ravi@example.com")
    st.markdown("### Preferences")
    st.selectbox("Default dashboard period",["Last 30 days","Last 90 days","Last 12 months"])
    st.selectbox("Risk threshold",["65% (recommended)","60%","70%","75%"])
    st.toggle("Enable dashboard notifications",value=True)
    st.toggle("Show demo data labels",value=True)
    if st.button("Save preferences"): st.success("Preferences saved for this session.")

st.markdown("<hr><div style='display:flex;justify-content:space-between;color:#7184a9;font-size:12px'><span>© 2026 ChurnGuard Pro · UI Prototype</span><span>Demo data · Not connected to a production ML model</span></div>",unsafe_allow_html=True)

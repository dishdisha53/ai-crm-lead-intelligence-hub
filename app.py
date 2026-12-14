
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="AI CRM Intelligence Hub",
    page_icon="🤖",
    layout="wide"
)

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #06111f 0%, #0b1b30 55%, #071321 100%);
    color: #e8f5ff;
}
[data-testid="stSidebar"] {
    background: #091a2d;
    border-right: 1px solid #163b56;
}
h1, h2, h3, p, label {
    color: #e8f5ff !important;
}
h1 {
    letter-spacing: 1px;
    font-weight: 800;
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #102b43, #102038);
    border: 1px solid #1b5272;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0 0 18px rgba(0, 190, 255, .09);
}
[data-testid="stMetricLabel"] {
    color: #a8c9dc !important;
}
[data-testid="stMetricValue"] {
    color: #35d9ff !important;
}
.stButton > button {
    background: linear-gradient(90deg, #087ca8, #16b8d4);
    color: white;
    border: 0;
    border-radius: 9px;
    font-weight: 600;
}
.stButton > button:hover {
    background: #24c8ed;
    color: #06111f;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #1b5272;
    border-radius: 12px;
}
hr {
    border-color: #1b5272;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LEAD LOGIC ----------------

def score_lead(row):
    score = 0
    budget = str(row.get("Budget", "")).lower()
    source = str(row.get("Source", "")).lower()
    interest = str(row.get("Interest", "")).lower()
    message = str(row.get("Message", "")).lower()

    if any(x in budget for x in ["high", "enterprise", "large", "above"]):
        score += 30
    elif any(x in budget for x in ["medium", "mid"]):
        score += 20
    else:
        score += 10

    if any(x in interest for x in [
        "demo", "pricing", "purchase", "implementation", "buy"
    ]):
        score += 30
    elif any(x in interest for x in ["information", "learn", "explore"]):
        score += 15
    else:
        score += 10

    if source in ["website", "referral", "webinar", "product demo"]:
        score += 20
    else:
        score += 10

    if any(x in message for x in [
        "urgent", "this month", "asap", "immediately", "ready"
    ]):
        score += 20
    elif any(x in message for x in [
        "later", "next quarter", "just researching"
    ]):
        score += 5
    else:
        score += 10

    return min(score, 100)


def category(score):
    if score >= 70:
        return "Hot"
    if score >= 45:
        return "Warm"
    return "Cold"


def recommendation(row):
    tier = row["Lead Category"]
    if tier == "Hot":
        return "Contact within 1 business day; offer a demo."
    if tier == "Warm":
        return "Send a case study; follow up in 3–5 days."
    return "Add to a nurture sequence; review in 2–3 weeks."


def email_draft(row):
    return f"""Subject: Following up on your {row.get('Interest', 'enquiry')}

Hi {row.get('Name', 'there')},

Thank you for your interest and for sharing your requirements at
{row.get('Company', 'your organisation')}.

I would be happy to understand your priorities and walk you
through the options that may fit your team.

Would you be available for a short discovery call this week?

Best regards,
[Your Name]"""


# ---------------- SAMPLE DATA ----------------

sample = pd.DataFrame([
    {
        "Name": "Aarav Mehta",
        "Company": "Northstar Retail",
        "Email": "aarav@example.com",
        "Source": "Website",
        "Budget": "High",
        "Interest": "Product demo",
        "Message": "Ready to evaluate this month. Please share pricing."
    },
    {
        "Name": "Maya Rao",
        "Company": "BrightPath Services",
        "Email": "maya@example.com",
        "Source": "LinkedIn",
        "Budget": "Medium",
        "Interest": "Explore options",
        "Message": "Researching solutions for next quarter."
    },
    {
        "Name": "Rohan Shah",
        "Company": "Orbit Labs",
        "Email": "rohan@example.com",
        "Source": "Referral",
        "Budget": "Enterprise",
        "Interest": "Implementation",
        "Message": "Need implementation support urgently."
    },
    {
        "Name": "Sara Khan",
        "Company": "Maple Works",
        "Email": "sara@example.com",
        "Source": "Event",
        "Budget": "Low",
        "Interest": "Information",
        "Message": "Just researching available tools."
    }
])

if "leads" not in st.session_state:
    st.session_state.leads = sample.copy()


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("## 🤖 AI CRM HUB")
st.sidebar.caption("CUSTOMER INTELLIGENCE PLATFORM")

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Executive Dashboard",
        "Lead Intelligence",
        "Add a Lead",
        "Upload CSV",
        "About Project"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("### SYSTEM STATUS")
st.sidebar.success("CRM workspace active")
st.sidebar.info("Scoring engine: Rule-based prototype")


# ---------------- PREPARE DATA ----------------

df = st.session_state.leads.copy()

if not df.empty:
    df["Lead Score"] = df.apply(score_lead, axis=1)
    df["Lead Category"] = df["Lead Score"].apply(category)
    df["Recommended Next Step"] = df.apply(recommendation, axis=1)


# ---------------- HEADER ----------------

st.markdown(
    "<h1>◈ AI CRM INTELLIGENCE HUB</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p style='color:#39cfff !important;'>"
    "LEAD PERFORMANCE  |  CUSTOMER INTELLIGENCE  |  SALES AUTOMATION"
    "</p>",
    unsafe_allow_html=True
)
st.divider()


# ---------------- EXECUTIVE DASHBOARD ----------------

if page == "Executive Dashboard":

    total = len(df)
    hot = int((df["Lead Category"] == "Hot").sum()) if total else 0
    warm = int((df["Lead Category"] == "Warm").sum()) if total else 0
    cold = int((df["Lead Category"] == "Cold").sum()) if total else 0
    avg_score = round(df["Lead Score"].mean(), 1) if total else 0

    st.subheader("◈ Executive Overview")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("TOTAL LEADS", total)
    c2.metric("HOT LEADS", hot)
    c3.metric("WARM LEADS", warm)
    c4.metric("AVERAGE SCORE", f"{avg_score}/100")

    st.markdown("### Sales Intelligence Analytics")

    if total:

        left, right = st.columns([1.6, 1])

        with left:
            category_counts = (
                df["Lead Category"]
                .value_counts()
                .reindex(["Hot", "Warm", "Cold"], fill_value=0)
                .reset_index()
            )
            category_counts.columns = ["Category", "Leads"]

            fig = px.bar(
                category_counts,
                x="Category",
                y="Leads",
                color="Category",
                color_discrete_map={
                    "Hot": "#ff668a",
                    "Warm": "#ffbd59",
                    "Cold": "#35cfff"
                },
                title="Lead Pipeline Distribution"
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#dceeff",
                showlegend=False,
                xaxis_title="Lead Category",
                yaxis_title="Number of Leads"
            )
            st.plotly_chart(fig, use_container_width=True)

        with right:
            source_counts = df["Source"].value_counts().reset_index()
            source_counts.columns = ["Source", "Leads"]

            fig2 = px.pie(
                source_counts,
                names="Source",
                values="Leads",
                hole=0.65,
                title="Lead Acquisition Sources",
                color_discrete_sequence=[
                    "#35d9ff", "#735cff", "#ffbd59",
                    "#39d6ad", "#ff668a"
                ]
            )
            fig2.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                font_color="#dceeff",
                legend_title_text="Source"
            )
            st.plotly_chart(fig2, use_container_width=True)

        st.markdown("### Lead Score Overview")

        fig3 = px.bar(
            df,
            x="Name",
            y="Lead Score",
            color="Lead Category",
            color_discrete_map={
                "Hot": "#ff668a",
                "Warm": "#ffbd59",
                "Cold": "#35cfff"
            },
            hover_data=["Company", "Interest"]
        )
        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#dceeff",
            yaxis_range=[0, 100]
        )
        st.plotly_chart(fig3, use_container_width=True)

        st.markdown("### Priority Leads")
        priority = df.sort_values("Lead Score", ascending=False)
        st.dataframe(
            priority[
                ["Name", "Company", "Lead Score", "Lead Category",
                 "Recommended Next Step"]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇ Download Scored Leads",
            df.to_csv(index=False),
            "crm_scored_leads.csv",
            "text/csv"
        )

    else:
        st.info("No leads available. Add a lead or upload a CSV.")


# ---------------- LEAD INTELLIGENCE ----------------

elif page == "Lead Intelligence":

    st.subheader("◈ Lead Intelligence Centre")

    if not df.empty:

        search = st.text_input("Search by lead name or company")

        filtered = df.copy()
        if search:
            filtered = filtered[
                filtered["Name"].str.contains(search, case=False, na=False)
                | filtered["Company"].str.contains(search, case=False, na=False)
            ]

        tier = st.selectbox(
            "Filter by lead category",
            ["All", "Hot", "Warm", "Cold"]
        )

        if tier != "All":
            filtered = filtered[filtered["Lead Category"] == tier]

        st.dataframe(filtered, use_container_width=True, hide_index=True)

        if not filtered.empty:
            selected = st.selectbox(
                "Select a lead for follow-up",
                filtered["Name"].tolist()
            )
            lead = filtered[filtered["Name"] == selected].iloc[0]

            st.markdown("### Recommended Next Action")
            st.info(lead["Recommended Next Step"])

            st.markdown("### Personalised Follow-up Draft")
            st.text_area(
                "Email draft",
                email_draft(lead),
                height=240
            )
    else:
        st.info("Add leads to begin.")


# ---------------- ADD LEAD ----------------

elif page == "Add a Lead":

    st.subheader("◈ Capture a New Prospect")

    with st.form("lead_form"):
        name = st.text_input("Full Name")
        company = st.text_input("Company")
        email = st.text_input("Email")
        source = st.selectbox(
            "Lead Source",
            ["Website", "Referral", "LinkedIn", "Email", "Webinar", "Event"]
        )
        budget = st.selectbox(
            "Budget",
            ["Low", "Medium", "High", "Enterprise"]
        )
        interest = st.selectbox(
            "Interest",
            ["Product demo", "Pricing", "Implementation",
             "Explore options", "Information"]
        )
        message = st.text_area("Customer Enquiry")

        submitted = st.form_submit_button("QUALIFY LEAD")

    if submitted:
        if not name.strip():
            st.error("Please enter the lead's name.")
        else:
            new = pd.DataFrame([{
                "Name": name,
                "Company": company,
                "Email": email,
                "Source": source,
                "Budget": budget,
                "Interest": interest,
                "Message": message
            }])

            st.session_state.leads = pd.concat(
                [st.session_state.leads, new],
                ignore_index=True
            )

            points = score_lead(new.iloc[0])
            st.success(
                f"Lead added successfully! Score: {points}/100 "
                f"— {category(points)}"
            )


# ---------------- CSV UPLOAD ----------------

elif page == "Upload CSV":

    st.subheader("◈ Import CRM Data")

    st.write(
        "Upload a CSV containing: Name, Company, Email, "
        "Source, Budget, Interest and Message."
    )

    uploaded = st.file_uploader("Choose your CSV file", type=["csv"])

    if uploaded:
        try:
            incoming = pd.read_csv(uploaded)
            required = [
                "Name", "Company", "Email", "Source",
                "Budget", "Interest", "Message"
            ]

            missing = [col for col in required if col not in incoming.columns]

            if missing:
                st.error("Missing columns: " + ", ".join(missing))
            else:
                st.success(f"Found {len(incoming)} leads.")
                st.dataframe(incoming.head(), use_container_width=True)

                if st.button("IMPORT LEADS"):
                    st.session_state.leads = pd.concat(
                        [st.session_state.leads, incoming[required]],
                        ignore_index=True
                    )
                    st.success("CRM data imported successfully!")

        except Exception as e:
            st.error(f"Could not read the CSV: {e}")


# ---------------- ABOUT ----------------

elif page == "About Project":

    st.subheader("◈ About the Platform")

    st.markdown("""
    ### AI-Powered CRM Lead Intelligence & Automation Hub

    **Business objective**

    Help sales and operations teams prioritise enquiries,
    understand customer intent and organise follow-up activities.

    **Current capabilities**

    - Lead capture and CSV imports
    - Rule-based lead scoring
    - Hot, Warm and Cold classification
    - Recommended next actions
    - Personalised email templates
    - Interactive sales analytics
    - CSV export

    **Planned improvements**

    - Gemini AI enquiry analysis
    - AI-generated customer summaries
    - AI-assisted follow-up generation
    - CRM REST API integrations
    - Workflow automation
    - Persistent database and authentication

    **Technology:** Python, Streamlit, Pandas, Plotly.
    """)

st.divider()
st.caption(
    "AI CRM Intelligence Hub | Portfolio prototype | "
    "Sample data only | AI integration planned"
)

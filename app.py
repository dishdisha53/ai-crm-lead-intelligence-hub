import streamlit as st
import pandas as pd
from datetime import date, timedelta
from io import StringIO

st.set_page_config(page_title="AI CRM Lead Intelligence Hub", page_icon="🤖", layout="wide")

st.title("🤖 AI-Powered CRM Lead Intelligence & Automation Hub")
st.caption("Portfolio prototype • Lead qualification • Prioritization • Follow-up recommendations")

st.info(
    "Demo note: This version uses transparent scoring rules and template-based recommendations. "
    "It does not call an external AI model yet. Add an LLM/API integration as a next development step."
)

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

    if any(x in interest for x in ["demo", "pricing", "purchase", "implementation", "buy"]):
        score += 30
    elif any(x in interest for x in ["information", "learn", "explore"]):
        score += 15
    else:
        score += 10

    if source in ["website", "referral", "webinar", "product demo"]:
        score += 20
    else:
        score += 10

    if any(x in message for x in ["urgent", "this month", "asap", "immediately", "ready"]):
        score += 20
    elif any(x in message for x in ["later", "next quarter", "just researching"]):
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
        return "Contact within 1 business day; offer a discovery call or product demo."
    if tier == "Warm":
        return "Send a relevant case study and schedule a follow-up in 3–5 days."
    return "Add to a helpful nurture sequence; review again in 2–3 weeks."

def email_draft(row):
    name = row.get("Name", "there")
    company = row.get("Company", "your team")
    interest = row.get("Interest", "your requirements")
    return f"""Subject: Following up on your {interest} enquiry

Hi {name},

Thank you for reaching out and sharing your requirements at {company}.
Based on your interest in {interest}, I would be happy to understand your priorities
and walk you through the options that may fit your team.

Would you be available for a short discovery call this week?

Best regards,
[Your Name]"""

sample = pd.DataFrame([
    {"Name":"Aarav Mehta","Company":"Northstar Retail","Email":"aarav@example.com","Source":"Website","Budget":"High","Interest":"Product demo","Message":"We are ready to evaluate this month. Please share pricing."},
    {"Name":"Maya Rao","Company":"BrightPath Services","Email":"maya@example.com","Source":"LinkedIn","Budget":"Medium","Interest":"Explore options","Message":"We are researching solutions for next quarter."},
    {"Name":"Rohan Shah","Company":"Orbit Labs","Email":"rohan@example.com","Source":"Referral","Budget":"Enterprise","Interest":"Implementation","Message":"Need implementation support urgently."},
    {"Name":"Sara Khan","Company":"Maple Works","Email":"sara@example.com","Source":"Event","Budget":"Low","Interest":"Information","Message":"Just researching available tools."},
])

st.sidebar.header("Lead workspace")
mode = st.sidebar.radio("Choose view", ["Dashboard", "Add a lead", "Upload CSV", "About this project"])

if "leads" not in st.session_state:
    st.session_state.leads = sample.copy()

if mode == "Dashboard":
    df = st.session_state.leads.copy()
    if not df.empty:
        df["Lead Score"] = df.apply(score_lead, axis=1)
        df["Lead Category"] = df["Lead Score"].apply(category)
        df["Recommended Next Step"] = df.apply(recommendation, axis=1)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total leads", len(df))
    c2.metric("Hot leads", int((df["Lead Category"] == "Hot").sum()) if len(df) else 0)
    c3.metric("Warm leads", int((df["Lead Category"] == "Warm").sum()) if len(df) else 0)
    c4.metric("Cold leads", int((df["Lead Category"] == "Cold").sum()) if len(df) else 0)

    st.subheader("Lead pipeline")
    if len(df):
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.subheader("Lead category distribution")
        st.bar_chart(df["Lead Category"].value_counts())
        st.download_button("Download scored leads as CSV", df.to_csv(index=False), "scored_leads.csv", "text/csv")

        st.subheader("Personalized follow-up draft")
        selected = st.selectbox("Choose a lead", df["Name"].tolist())
        lead = df[df["Name"] == selected].iloc[0]
        st.text_area("Suggested email", email_draft(lead), height=220)
    else:
        st.warning("No leads yet. Add a lead or upload a CSV.")

elif mode == "Add a lead":
    st.subheader("Add a new prospect")
    with st.form("lead_form"):
        name = st.text_input("Full name")
        company = st.text_input("Company")
        email = st.text_input("Email")
        source = st.selectbox("Lead source", ["Website", "Referral", "LinkedIn", "Email", "Webinar", "Event"])
        budget = st.selectbox("Budget", ["Low", "Medium", "High", "Enterprise"])
        interest = st.selectbox("Interest", ["Product demo", "Pricing", "Implementation", "Explore options", "Information"])
        message = st.text_area("Enquiry / customer message")
        submitted = st.form_submit_button("Qualify lead")
    if submitted:
        new = pd.DataFrame([{"Name":name or "New lead","Company":company,"Email":email,"Source":source,"Budget":budget,"Interest":interest,"Message":message}])
        st.session_state.leads = pd.concat([st.session_state.leads, new], ignore_index=True)
        points = score_lead(new.iloc[0])
        st.success(f"Lead added. Initial score: {points}/100 ({category(points)}).")
        st.caption("The score is generated by the prototype's rule-based qualification model.")

elif mode == "Upload CSV":
    st.subheader("Import leads")
    st.write("Upload a CSV containing these columns: Name, Company, Email, Source, Budget, Interest, Message.")
    uploaded = st.file_uploader("Choose CSV file", type=["csv"])
    if uploaded:
        incoming = pd.read_csv(uploaded)
        required = ["Name", "Company", "Email", "Source", "Budget", "Interest", "Message"]
        missing = [col for col in required if col not in incoming.columns]
        if missing:
            st.error("Missing columns: " + ", ".join(missing))
        else:
            st.dataframe(incoming.head(), use_container_width=True)
            if st.button("Import these leads"):
                st.session_state.leads = pd.concat([st.session_state.leads, incoming[required]], ignore_index=True)
                st.success(f"Imported {len(incoming)} leads.")

else:
    st.subheader("Project overview")
    st.markdown("""
**Problem:** Sales teams receive enquiries from multiple channels and need a consistent way to prioritize prospects and follow up.

**Prototype capabilities**
- Lead capture through a form or CSV upload
- Explainable lead scoring based on budget, intent, source and urgency
- Hot / Warm / Cold categorization
- Recommended next actions
- Personalized follow-up email drafts
- Exportable scored-lead report

**Suggested next improvements**
1. Connect Gemini or OpenAI API to summarize enquiries and draft context-aware responses.
2. Connect a CRM sandbox through REST APIs.
3. Add n8n or Zapier to trigger approved follow-up workflows.
4. Add authentication and persistent storage (e.g. Supabase).
5. Add evaluation tests to measure scoring quality.
    """)
    st.markdown("**Technology:** Python • Streamlit • Pandas • CSV • REST API-ready architecture")
    st.markdown("**Portfolio disclaimer:** This is a learning prototype using sample data, not a production CRM.")

st.divider()
st.caption("Built as an AI + CRM portfolio learning project. Use fictional/sample customer data only.")

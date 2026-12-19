import streamlit as st
import pandas as pd
import plotly.express as px
from html import escape
from datetime import datetime
from database import (
    init_db,
    add_lead,
    get_all_leads,
    update_lead_status,
    delete_lead,
    save_followup_message,
    get_followup_history,
)

from ai_generator import generate_followup_message
from lead_scoring import calculate_lead_score
from followup_logic import classify_followup, get_followup_summary


# ============================================================
# APPLICATION CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Lead CRM",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# PROFESSIONAL LIGHT-THEME STYLING
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background-color: #F8FAFC;
        color: #172B4D;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1450px;
    }

    [data-testid="stSidebar"] {
        background-color: #172B4D;
    }

    [data-testid="stSidebar"] * {
        color: #F8FAFC;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #CBD5E1;
    }

    [data-testid="stSidebar"] [role="radiogroup"] {
        gap: 8px;
    }

    [data-testid="stSidebar"] [role="radio"] {
        padding: 7px 10px;
        border-radius: 8px;
    }

    h1, h2, h3 {
        color: #172B4D;
        font-weight: 650;
        letter-spacing: -0.02em;
    }

    p, label, [data-testid="stCaptionContainer"] {
        color: #475569;
    }

    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 18px 20px;
        min-height: 120px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }

    .kpi-label {
        color: #64748B;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 10px;
    }

    .kpi-value {
        color: #172B4D;
        font-size: 30px;
        line-height: 1.15;
        font-weight: 700;
    }

    .kpi-caption {
        color: #64748B;
        font-size: 12px;
        margin-top: 7px;
    }

    .section-caption {
        color: #64748B;
        font-size: 14px;
        margin-top: -8px;
        margin-bottom: 16px;
    }

    .stButton > button {
        background-color: #2563EB;
        color: #FFFFFF;
        border: 1px solid #2563EB;
        border-radius: 8px;
        font-weight: 600;
        min-height: 40px;
    }

    .stButton > button:hover {
        background-color: #1D4ED8;
        border-color: #1D4ED8;
        color: #FFFFFF;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        overflow: hidden;
    }

    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 14px;
    }

    hr {
        border-color: #E2E8F0;
    }

    /* Overview design */
    .block-container {padding-top: 2.6rem; max-width: 1300px;}
    [data-testid="stSidebar"] [data-testid="stButton"] button {
        border: 0; width:100%; justify-content:flex-start;
        text-align:left; min-height:42px; background:#172B4D;
        color:#E2E8F0; box-shadow:none; font-size:14px;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button:hover {
        background:#253E61;
    }
    [data-testid="stSidebar"] [data-testid="stButton"] button[kind="primary"] {
        background:#2563EB;
    }
    .st-key-welcome_banner {
        background:#172B4D; border:1px solid #203858;
        border-radius:16px; padding:24px 26px 20px;
    }
    .welcome-eyebrow {font-size:12px; font-weight:700; color:#93C5FD; letter-spacing:.075em;}
    .welcome-title {font-size:clamp(24px,3vw,34px); line-height:1.25; font-weight:700; color:white; margin:8px 0;}
    .welcome-copy {color:#D7E4F3; font-size:15px;}
    .st-key-welcome_banner .stButton > button {
        background:white; border:1px solid white; color:#172B4D;
        min-height:40px; font-weight:650;
    }
    .st-key-welcome_banner .stButton > button:hover {background:#DBEAFE;color:#172B4D;}
    .st-key-welcome_banner .stButton > button p {color:#172B4D;}
    .dash-kpis {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;}
    .dash-kpi {background:white;border:1px solid #E2E8F0;border-radius:14px;
        padding:16px 19px; min-width:0;box-shadow:0 2px 5px rgba(15,23,42,.025);}
    .dash-icon {display:inline-flex;align-items:center;justify-content:center;
        width:30px;height:30px;border-radius:8px;font-size:18px;font-weight:700;margin-bottom:9px;}
    .dash-num {color:#172B4D;font-weight:750;font-size:29px;line-height:1.1;
        font-variant-numeric:tabular-nums;margin-bottom:5px;}
    .dash-label {color:#475569;font-size:13px;font-weight:550;}
    .dash-panel {background:white;border:1px solid #E2E8F0;border-radius:14px;padding:19px 20px;}
    .dash-heading {color:#172B4D;font-size:17px;font-weight:700;margin-bottom:14px;}
    .pipeline-row {display:grid;grid-template-columns:104px 1fr 32px;gap:12px;
        align-items:center;margin:13px 0;}
    .pipeline-label {font-size:13px;color:#334155;font-weight:550;}
    .pipeline-track {background:#E9EEF5;height:12px;border-radius:999px;overflow:hidden;}
    .pipeline-fill {height:100%;border-radius:999px;}
    .pipeline-count {font-size:13px;color:#172B4D;text-align:right;font-weight:700;}
    .action-row {display:flex;align-items:center;justify-content:space-between;gap:10px;
        padding:16px 0;border-top:1px solid #E9EEF5;font-size:14px;color:#334155;}
    .action-row:first-of-type {border-top:0;}
    .pill {font-size:12px;padding:4px 10px;border-radius:999px;font-weight:650;white-space:nowrap;}
    .dash-table {width:100%;border-collapse:collapse;text-align:left;font-size:13px;white-space:nowrap;}
    .dash-table th {font-size:12px;color:#64748B;font-weight:600;background:#F8FAFC;padding:12px 14px;}
    .dash-table td {padding:14px;color:#334155;border-bottom:1px solid #EEF2F7;}
    .dash-table tbody tr:last-child td {border-bottom:0;}
    .dash-table td:first-child {font-weight:650;color:#172B4D;}
    .table-scroll {overflow-x:auto;}
    .panel-note {font-size:12px;color:#64748B;margin-top:14px;}
    @media(max-width:700px) {
        .dash-kpis {grid-template-columns:repeat(2,minmax(0,1fr));}
        .dash-kpi {padding:12px;}
        .pipeline-row {grid-template-columns:84px 1fr 25px;gap:8px;}
        .dash-panel {padding:15px;}
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def render_kpi(label, value, caption=""):
    """Render a consistent KPI card."""
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-caption">{caption}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def make_lead_options(dataframe):
    """Create readable lead labels mapped to database IDs."""
    return {
        f"{row['ID']} - {row['Name']}": row["ID"]
        for _, row in dataframe.iterrows()
    }



# Dashboard components and consistent chart palette.
STATUS_COLORS = {
    "New": "#64748B", "Contacted": "#3B82F6", "Interested": "#8B5CF6",
    "Negotiation": "#D97706", "Converted": "#16A34A", "Lost": "#DC2626",
}
PRIORITY_COLORS = {"High": "#EA580C", "Medium": "#D97706", "Low": "#16A34A"}
FOLLOWUP_COLORS = {
    "Overdue": "#DC2626", "Due Today": "#D97706",
    "Initial Contact": "#2563EB", "Upcoming": "#16A34A",
}
PAGES = [
    ("Overview Dashboard", "▦"), ("Add New Lead", "+"), ("All Leads", "☷"),
    ("Lead Prioritization", "◎"), ("Follow-up Center", "◷"),
    ("AI Message Studio", "✦"), ("Sales Analytics", "▥"),
]


def navigate(destination):
    st.session_state["crm_page"] = destination


def html_text(value):
    if pd.isna(value):
        return "—"
    return escape(str(value))


def dashboard_cards(cards):
    parts = []
    for name, value, icon, color in cards:
        parts.append(
            f'<div class="dash-kpi"><div class="dash-icon" style="color:{color};background:{color}16">{escape(icon)}</div>'
            f'<div class="dash-num">{escape(str(value))}</div>'
            f'<div class="dash-label">{escape(name)}</div></div>'
        )
    st.markdown('<div class="dash-kpis">' + "".join(parts) + "</div>", unsafe_allow_html=True)


def pipeline_panel(counts):
    maximum = max(1, int(counts.max()))
    rows = []
    for stage, count in counts.items():
        color = STATUS_COLORS[stage]
        width = 100 * int(count) / maximum
        rows.append(
            f'<div class="pipeline-row"><span class="pipeline-label">{escape(stage)}</span>'
            f'<div class="pipeline-track"><div class="pipeline-fill" style="width:{width:.2f}%;background:{color}"></div></div>'
            f'<span class="pipeline-count">{int(count)}</span></div>'
        )
    st.markdown(
        '<div class="dash-panel"><div class="dash-heading">Sales pipeline</div>'
        + "".join(rows)
        + '<div class="panel-note">Current lead count by stage · bars scaled to the largest stage.</div></div>',
        unsafe_allow_html=True,
    )


def action_panel(summary):
    actions = [
        ("Overdue Follow-ups", summary["Overdue"], "Pending", "#DC2626"),
        ("Due Today", summary["Due Today"], "Pending", "#D97706"),
        ("Initial Contact Required", summary["Needs Initial Contact"], "Pending", "#2563EB"),
        ("Upcoming Follow-ups", summary["Upcoming"], "Scheduled", "#16A34A"),
    ]
    rows = [
        f'<div class="action-row"><span>{label}</span><span class="pill" style="color:{color};background:{color}14">{int(count)} {unit}</span></div>'
        for label, count, unit, color in actions
    ]
    st.markdown('<div class="dash-panel"><div class="dash-heading">Today’s action items</div>'
                + "".join(rows) + "</div>", unsafe_allow_html=True)


def pill(value, palette):
    color = palette.get(str(value), "#64748B")
    return f'<span class="pill" style="color:{color};background:{color}14">{html_text(value)}</span>'


def recent_leads_panel(leads_df):
    if leads_df.empty:
        st.info("No leads yet. Add your first lead to get started.")
        return
    recent = leads_df.assign(_created=pd.to_datetime(leads_df["Created At"], errors="coerce"))
    recent = recent.sort_values(["_created", "ID"], ascending=False, na_position="last").head(5)
    rows = []
    for _, row in recent.iterrows():
        followup = pd.to_datetime(row["Next Follow-up"], errors="coerce")
        deadline = "—" if pd.isna(followup) else followup.strftime("%d %b %Y")
        rows.append(
            f'<tr><td>{html_text(row["Name"])}</td><td>{html_text(row["Company"])}</td>'
            f'<td>{pill(row["Priority"], PRIORITY_COLORS)}</td>'
            f'<td>{pill(row["Status"], STATUS_COLORS)}</td><td>{deadline}</td></tr>'
        )
    table = ('<div class="dash-panel"><div class="table-scroll"><table class="dash-table">'
             '<thead><tr><th>Customer</th><th>Company</th><th>Priority</th><th>Status</th><th>Next follow-up</th></tr></thead>'
             '<tbody>' + "".join(rows) + "</tbody></table></div></div>")
    st.markdown(table, unsafe_allow_html=True)


def chart_layout(fig, height=300):
    fig.update_layout(
        template="plotly_white", height=height, paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF", font=dict(color="#334155", size=13),
        margin=dict(l=15, r=30, t=18, b=24),
    )
    return fig


def horizontal_chart(counts, palette=None):
    data = counts.rename_axis("Category").reset_index(name="Leads")
    fig = px.bar(data, x="Leads", y="Category", orientation="h", text="Leads",
                 color="Category", color_discrete_map=palette or {},
                 color_discrete_sequence=["#2563EB", "#8B5CF6", "#0D9488", "#64748B", "#D97706"])
    fig.update_layout(showlegend=False)
    fig.update_traces(textposition="outside", cliponaxis=False, hovertemplate="%{y}: %{x} leads<extra></extra>")
    fig.update_yaxes(title=None, categoryorder="array", categoryarray=list(reversed(counts.index.tolist())))
    fig.update_xaxes(title=None, rangemode="tozero", dtick=1 if counts.max() <= 10 else None,
                     range=[0, max(1, int(counts.max())) * 1.2], gridcolor="#EEF2F7")
    return chart_layout(fig)


def priority_donut(counts):
    data = counts.rename_axis("Priority").reset_index(name="Leads")
    fig = px.pie(data, names="Priority", values="Leads", hole=0.68,
                 color="Priority", color_discrete_map=PRIORITY_COLORS)
    fig.update_traces(sort=False, textinfo="percent", textposition="inside",
                      hovertemplate="%{label}: %{value} leads<extra></extra>")
    fig.update_layout(legend=dict(orientation="h", y=-0.08, x=0.5, xanchor="center"),
                      annotations=[dict(text=f"<b>{int(counts.sum())}</b><br>Leads",
                                        x=0.5, y=0.5, showarrow=False, font=dict(size=15))])
    return chart_layout(fig)


# ============================================================
# INITIALIZE DATABASE AND LOAD LEADS
# ============================================================

init_db()

leads = get_all_leads()

columns = [
    "ID", "Name", "Email", "Phone", "Company",
    "Interest", "Source", "Priority", "Score",
    "Status", "Notes", "Created At",
    "Last Contacted", "Next Follow-up",
    "Urgency", "Budget Confirmed",
    "Interest Level", "Decision Maker",
]

df = pd.DataFrame(leads, columns=columns)


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

# One shared page state lets sidebar and dashboard quick actions navigate consistently.
if "crm_page" not in st.session_state:
    st.session_state["crm_page"] = "Overview Dashboard"

with st.sidebar:
    st.markdown("## AI Lead CRM")
    st.caption("Customer management")
    st.divider()
    for index, (destination, icon) in enumerate(PAGES):
        if index in (0, 3, 5):
            st.caption({0: "WORKSPACE", 3: "SALES MANAGEMENT", 5: "AI & REPORTING"}[index])
        st.button(
            f"{icon}  {destination}", key=f"nav_{index}",
            type="primary" if st.session_state["crm_page"] == destination else "secondary",
            use_container_width=True, on_click=navigate, args=(destination,),
        )
    st.divider()
    st.caption("AI Lead Management System")

page = st.session_state["crm_page"]


# ============================================================
# 01. OVERVIEW DASHBOARD
# ============================================================

if page == "Overview Dashboard":
    total = len(df)
    converted = int((df["Status"] == "Converted").sum())
    active = ~df["Status"].isin(["Converted", "Lost"])
    high_priority = int(((df["Priority"] == "High") & active).sum())
    rate = 100 * converted / total if total else 0
    summary = get_followup_summary(leads)

    hour = datetime.now().hour
    greeting = "Good morning" if hour < 12 else "Good afternoon" if hour < 18 else "Good evening"

    with st.container(key="welcome_banner"):
        st.markdown(
            f'<div class="welcome-eyebrow">SALES WORKSPACE</div>'
            f'<div class="welcome-title">{greeting}, Sales Team 👋</div>'
            '<div class="welcome-copy">Manage leads, track opportunities and stay on top of follow-ups.</div>',
            unsafe_allow_html=True,
        )
        first, second, space = st.columns([1.3, 1.5, 2.4])
        with first:
            st.button("+ Add New Lead", key="welcome_add", on_click=navigate,
                      args=("Add New Lead",), use_container_width=True)
        with second:
            st.button("View Follow-ups", key="welcome_followups", on_click=navigate,
                      args=("Follow-up Center",), use_container_width=True)

    dashboard_cards([
        ("Total Leads", total, "♟", "#2563EB"),
        ("Converted", converted, "↗", "#16A34A"),
        ("Conversion Rate", f"{rate:.1f}%", "%", "#8B5CF6"),
        ("High Priority · Active", high_priority, "◆", "#EA580C"),
        ("Due Today", summary["Due Today"], "◷", "#D97706"),
        ("Overdue", summary["Overdue"], "!", "#DC2626"),
    ])

    counts = df["Status"].value_counts().reindex(list(STATUS_COLORS), fill_value=0)
    pipeline_panel(counts)
    action_panel(summary)

    left, right = st.columns([3, 1])
    with left:
        st.subheader("Recent Leads")
    with right:
        st.button("View all leads", key="overview_all", on_click=navigate,
                  args=("All Leads",), use_container_width=True)
    recent_leads_panel(df)


# ============================================================
# 02. ADD NEW LEAD
# ============================================================

elif page == "Add New Lead":

    st.title("Add New Lead")
    st.caption("Register a potential customer and qualify the opportunity.")

    with st.form("lead_form"):

        name = st.text_input("Full Name *")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        company = st.text_input("Company Name")
        interest = st.text_input("Product / Service Interested In")

        source = st.selectbox(
            "Lead Source",
            [
                "Website", "LinkedIn", "Instagram",
                "Referral", "Email", "Phone", "Other",
            ],
        )

        st.subheader("Lead Qualification")

        urgency = st.selectbox("Purchase Urgency", ["High", "Medium", "Low"])
        budget_confirmed = st.selectbox(
            "Is the customer's budget confirmed?", ["Yes", "No"]
        )
        interest_level = st.selectbox(
            "Customer Interest Level", ["High", "Medium", "Low"]
        )
        decision_maker = st.selectbox(
            "Is this person the decision-maker?", ["Yes", "No"]
        )

        notes = st.text_area("Additional Notes")
        next_followup = st.date_input(
            "Next Follow-up Date (optional)",
            value=None,
        )

        submitted = st.form_submit_button("Save Lead", use_container_width=True)

        if submitted:
            if not name.strip():
                st.error("Please enter the lead's name.")
            else:
                score, priority = calculate_lead_score(
                    urgency,
                    budget_confirmed,
                    interest_level,
                    decision_maker,
                )

                followup_value = (
                    next_followup.isoformat() if next_followup else None
                )

                add_lead(
                    name.strip(),
                    email.strip(),
                    phone.strip(),
                    company.strip(),
                    interest.strip(),
                    source,
                    notes.strip(),
                    followup_value,
                    urgency,
                    budget_confirmed,
                    interest_level,
                    decision_maker,
                    score,
                    priority,
                )

                st.success(
                    f"Lead added! Score: {score}/100 | Priority: {priority}"
                )
                st.rerun()


# ============================================================
# 03. ALL LEADS
# ============================================================

elif page == "All Leads":

    st.title("All Leads")
    st.caption("Search, review, update and manage your customer records.")

    if not df.empty:

        search = st.text_input("Search by name or company")

        filtered = df.copy()

        if search:
            filtered = filtered[
                filtered["Name"].str.contains(search, case=False, na=False, regex=False)
                | filtered["Company"].str.contains(search, case=False, na=False, regex=False)
            ]

        filter_col1, filter_col2 = st.columns(2)

        with filter_col1:
            priority_filter = st.selectbox(
                "Filter by Priority", ["All", "High", "Medium", "Low"]
            )

        with filter_col2:
            status_filter = st.selectbox(
                "Filter by Status",
                ["All", "New", "Contacted", "Interested", "Negotiation", "Converted", "Lost"],
            )

        if priority_filter != "All":
            filtered = filtered[filtered["Priority"] == priority_filter]

        if status_filter != "All":
            filtered = filtered[filtered["Status"] == status_filter]

        st.dataframe(
            filtered[
                [
                    "ID", "Name", "Company", "Email", "Phone",
                    "Priority", "Score", "Status", "Next Follow-up",
                ]
            ],
            use_container_width=True,
            hide_index=True,
        )

        st.caption(f"Showing {len(filtered)} of {len(df)} leads.")

        st.divider()
        st.subheader("Update Lead Status")

        lead_options = make_lead_options(df)

        selected_lead = st.selectbox("Select Lead", list(lead_options.keys()))
        new_status = st.selectbox(
            "New Status",
            ["New", "Contacted", "Interested", "Negotiation", "Converted", "Lost"],
        )

        if st.button("Update Status"):
            update_lead_status(lead_options[selected_lead], new_status)
            st.success("Lead status updated!")
            st.rerun()

        st.divider()
        st.subheader("Delete Lead")

        delete_option = st.selectbox(
            "Select lead to delete",
            list(lead_options.keys()),
            key="delete_lead",
        )

        if st.button("Delete Selected Lead"):
            delete_lead(lead_options[delete_option])
            st.success("Lead deleted successfully!")
            st.rerun()

    else:
        st.info("No leads found. Add your first lead!")


# ============================================================
# 04. LEAD PRIORITIZATION
# ============================================================

elif page == "Lead Prioritization":

    st.title("Lead Prioritization")
    st.caption("Focus on the opportunities with the highest rule-based lead scores.")

    if not df.empty:

        active_leads = df[~df["Status"].isin(["Converted", "Lost"])].copy()
        active_leads = active_leads.sort_values(
            by="Score", ascending=False, na_position="last"
        )

        p1, p2, p3 = st.columns(3)
        with p1:
            render_kpi(
                "High Priority",
                int((active_leads["Priority"] == "High").sum()),
                "Active high-priority leads",
            )
        with p2:
            render_kpi(
                "Medium Priority",
                int((active_leads["Priority"] == "Medium").sum()),
                "Active medium-priority leads",
            )
        with p3:
            render_kpi(
                "Low Priority",
                int((active_leads["Priority"] == "Low").sum()),
                "Active low-priority leads",
            )

        st.write("")
        priority_filter = st.selectbox(
            "Show priority",
            ["All", "High", "Medium", "Low"],
        )

        if priority_filter != "All":
            active_leads = active_leads[
                active_leads["Priority"] == priority_filter
            ]

        st.dataframe(
            active_leads[
                [
                    "Name", "Company", "Interest", "Score",
                    "Priority", "Status", "Next Follow-up",
                ]
            ],
            use_container_width=True,
            hide_index=True,
        )

        st.caption(
            "Scores are calculated using your existing rule-based qualification logic; "
            "they are not machine-learning conversion predictions."
        )

    else:
        st.info("Add leads to see their prioritization.")


# ============================================================
# 05. FOLLOW-UP CENTER
# ============================================================

elif page == "Follow-up Center":

    st.title("Follow-up Center")
    st.caption("Identify customers who need attention and track scheduled follow-ups.")

    if not df.empty:

        followup_df = df.copy()

        followup_df["Follow-up Status"] = followup_df.apply(
            lambda row: classify_followup(
                row["Status"],
                row["Last Contacted"],
                row["Next Follow-up"],
            ),
            axis=1,
        )

        summary = get_followup_summary(leads)

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            render_kpi("Overdue", summary["Overdue"], "Past due date")
        with col2:
            render_kpi("Due Today", summary["Due Today"], "Scheduled for today")
        with col3:
            render_kpi(
                "Initial Contact",
                summary["Needs Initial Contact"],
                "Contact required",
            )
        with col4:
            render_kpi("Upcoming", summary["Upcoming"], "Scheduled for later")

        st.divider()
        st.subheader("Leads Requiring Attention")

        required = followup_df[
            followup_df["Follow-up Status"].isin(
                ["Overdue", "Due Today", "Needs Initial Contact"]
            )
        ]

        if not required.empty:
            st.dataframe(
                required[
                    [
                        "ID", "Name", "Company", "Phone", "Priority",
                        "Score", "Status", "Next Follow-up", "Follow-up Status",
                    ]
                ],
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.success("No pending follow-ups!")

        st.divider()
        st.subheader("Upcoming Follow-ups")

        upcoming_df = followup_df[
            followup_df["Follow-up Status"] == "Upcoming"
        ]

        if not upcoming_df.empty:
            st.dataframe(
                upcoming_df[
                    ["ID", "Name", "Company", "Phone", "Next Follow-up"]
                ],
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.info("No upcoming follow-ups scheduled.")

    else:
        st.info("Add leads to start tracking follow-ups.")


# ============================================================
# 06. AI MESSAGE STUDIO
# ============================================================

elif page == "AI Message Studio":

    st.title("AI Message Studio")
    st.caption("Generate personalized email and WhatsApp drafts using Gemini AI.")

    if not df.empty:

        lead_options = make_lead_options(df)
        selected_lead = st.selectbox(
            "Select Customer",
            list(lead_options.keys()),
        )

        lead_id = lead_options[selected_lead]
        lead = df[df["ID"] == lead_id].iloc[0]

        st.divider()
        st.subheader("Customer Information")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Name:**", lead["Name"])
            st.write("**Company:**", lead["Company"])
            st.write("**Interest:**", lead["Interest"])

        with col2:
            st.write("**Status:**", lead["Status"])
            st.write("**Priority:**", lead["Priority"])
            st.write("**Score:**", lead["Score"])

        st.divider()
        st.subheader("Message Configuration")

        message_type = st.selectbox(
            "Message Type",
            ["Professional Email", "WhatsApp Message"],
        )

        tone = st.selectbox(
            "Communication Tone",
            ["Professional", "Friendly", "Persuasive", "Formal"],
        )

        if st.button("Generate AI Message", use_container_width=True):

            with st.spinner("Gemini is generating your message..."):
                try:
                    message = generate_followup_message(
                        name=lead["Name"],
                        company=lead["Company"],
                        interest=lead["Interest"],
                        status=lead["Status"],
                        priority=lead["Priority"],
                        notes=lead["Notes"],
                        message_type=message_type,
                        tone=tone,
                    )

                    st.session_state["generated_message"] = message
                    st.session_state["editable_ai_message"] = message
                    st.session_state["generated_lead_id"] = lead_id
                    st.session_state["generated_type"] = message_type
                    st.session_state["saved_message"] = False

                except Exception as e:
                    st.error(f"AI generation failed: {str(e)}")

        if (
            "generated_message" in st.session_state
            and st.session_state.get("generated_lead_id") == lead_id
        ):

            st.divider()
            st.subheader("Generated Message")

            if "editable_ai_message" not in st.session_state:
                st.session_state["editable_ai_message"] = st.session_state["generated_message"]

            edited_message = st.text_area(
                "Review and edit your message before saving",
                height=250,
                key="editable_ai_message",
            )

            st.session_state["generated_message"] = edited_message
            st.caption("Review the draft before copying or using it with the customer.")

            if st.button("Save Message to History", use_container_width=True, disabled=st.session_state.get("saved_message", False)):

                if not edited_message.strip():
                    st.error("Message cannot be empty.")
                else:
                    save_followup_message(
                        lead_id,
                        st.session_state["generated_type"],
                        edited_message.strip(),
                    )

                    st.session_state["saved_message"] = True
                    st.success("Message saved successfully!")

            if st.session_state.get("saved_message"):
                st.success("This message has been saved in your CRM history.")

        st.divider()
        st.subheader("Previous Message History")

        history = get_followup_history(lead_id)

        if history:
            for item in history:
                message_id, msg_type, content, created_at = item

                with st.expander(
                    f"{msg_type} | {created_at} | Message #{message_id}"
                ):
                    st.text_area(
                        "Saved message",
                        value=content,
                        height=150,
                        disabled=True,
                        key=f"history_{message_id}",
                    )
        else:
            st.info("No previous messages for this customer.")

    else:
        st.warning("Please add a lead before generating AI messages.")


# ============================================================
# 07. SALES ANALYTICS
# ============================================================

elif page == "Sales Analytics":
    st.title("Sales Analytics")
    st.caption("Monitor pipeline performance, lead quality and follow-up activity.")

    total = len(df)
    if total:
        converted = int((df["Status"] == "Converted").sum())
        active = int((~df["Status"].isin(["Converted", "Lost"])).sum())
        rate = 100 * converted / total
        dashboard_cards([
            ("Total Leads", total, "♟", "#2563EB"),
            ("Converted", converted, "↗", "#16A34A"),
            ("Conversion Rate", f"{rate:.1f}%", "%", "#8B5CF6"),
        ])
        st.caption(f"Active pipeline: {active} open opportunities")

        st.subheader("Sales Pipeline Distribution")
        counts = df["Status"].value_counts().reindex(list(STATUS_COLORS), fill_value=0)
        st.plotly_chart(horizontal_chart(counts, STATUS_COLORS),
                        use_container_width=True, key="analytics_pipeline")

        left, right = st.columns(2)
        with left:
            st.subheader("Lead Priority")
            counts = df["Priority"].value_counts().reindex(["High", "Medium", "Low"], fill_value=0)
            if counts.sum():
                st.plotly_chart(priority_donut(counts), use_container_width=True, key="analytics_priority")
            else:
                st.info("No priority values recorded.")

        with right:
            st.subheader("Lead Sources")
            counts = df["Source"].fillna("Unknown").replace("", "Unknown").value_counts()
            st.plotly_chart(horizontal_chart(counts), use_container_width=True, key="analytics_sources")

        st.subheader("Follow-up Overview")
        summary = get_followup_summary(leads)
        counts = pd.Series({
            "Overdue": summary["Overdue"], "Due Today": summary["Due Today"],
            "Initial Contact": summary["Needs Initial Contact"], "Upcoming": summary["Upcoming"],
        })
        st.plotly_chart(horizontal_chart(counts, FOLLOWUP_COLORS),
                        use_container_width=True, key="analytics_followups")

        st.subheader("Lead Score Distribution")
        scores = pd.to_numeric(df["Score"], errors="coerce").dropna()
        if not scores.empty:
            fig = px.histogram(scores.to_frame("Score"), x="Score", nbins=10,
                               color_discrete_sequence=["#2563EB"])
            fig.update_layout(showlegend=False, bargap=.12)
            fig.update_xaxes(range=[0, 100], title="Qualification score")
            fig.update_yaxes(title="Leads", rangemode="tozero")
            st.plotly_chart(chart_layout(fig), use_container_width=True, key="analytics_scores")

        st.subheader("Lead Score Details")
        st.dataframe(
            df[["Name", "Company", "Score", "Priority", "Status"]]
            .sort_values("Score", ascending=False, na_position="last"),
            use_container_width=True, hide_index=True,
            column_config={"Score": st.column_config.ProgressColumn("Score", min_value=0, max_value=100, format="%d")},
        )
    else:
        st.info("Add leads to unlock sales analytics.")

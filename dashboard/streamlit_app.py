import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Agile Sprint Tracker",
    page_icon="📋",
    layout="wide"
)

# ── Load Data ────────────────────────────────────────────
@st.cache_data
def load_data():
    tickets  = pd.read_csv("data/tickets.csv")
    sprints  = pd.read_csv("data/sprints.csv")
    burndown = pd.read_csv("data/burndown.csv")
    return tickets, sprints, burndown

tickets, sprints, burndown = load_data()

# ── Header ───────────────────────────────────────────────
st.title("📋 Agile Sprint Performance Tracker")
st.markdown("*Real-time visibility into sprint health, velocity, and team performance*")
st.divider()

# ── Sidebar filters ──────────────────────────────────────
st.sidebar.header("🔧 Filters")
sprint_options = tickets["sprint_name"].unique().tolist()
selected_sprint = st.sidebar.selectbox(
    "Select Sprint", sprint_options, index=len(sprint_options)-1)

selected_member = st.sidebar.selectbox(
    "Team Member", ["All"] + tickets["assignee"].unique().tolist())

# Filter tickets
filtered = tickets[tickets["sprint_name"] == selected_sprint].copy()
if selected_member != "All":
    filtered = filtered[filtered["assignee"] == selected_member]

# ── KPI Row ──────────────────────────────────────────────
total_points     = filtered["story_points"].sum()
completed        = filtered[filtered["status"] == "Done"]
completed_points = completed["story_points"].sum()
completion_rate  = round((completed_points / total_points) * 100, 1) if total_points > 0 else 0
blocked_count    = filtered["is_blocked"].sum()
total_tickets    = len(filtered)

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Tickets",     total_tickets)
col2.metric("Story Points",      total_points)
col3.metric("Points Completed",  completed_points)
col4.metric("Completion Rate",   f"{completion_rate}%")
col5.metric("Blocked Items",     int(blocked_count),
            delta=f"-{int(blocked_count)} blockers",
            delta_color="inverse")

st.divider()

# ── Row 1: Burndown + Velocity ───────────────────────────
col_left, col_right = st.columns([3, 2])

with col_left:
    st.subheader(f"🔥 Burndown Chart — {selected_sprint}")
    burn = burndown[burndown["sprint_name"] == selected_sprint]

    fig_burn = go.Figure()
    fig_burn.add_trace(go.Scatter(
        x=burn["day"], y=burn["ideal"],
        name="Ideal", line=dict(color="gray", dash="dash"),
        mode="lines"
    ))
    fig_burn.add_trace(go.Scatter(
        x=burn["day"], y=burn["actual"],
        name="Actual", line=dict(color="#e74c3c", width=2),
        mode="lines+markers"
    ))
    fig_burn.update_layout(
        height=320,
        xaxis_title="Sprint Day",
        yaxis_title="Story Points Remaining",
        legend=dict(orientation="h", y=1.1),
        margin=dict(t=10, b=10)
    )
    st.plotly_chart(fig_burn, use_container_width=True)

with col_right:
    st.subheader("⚡ Sprint Velocity")
    velocity = tickets[tickets["status"] == "Done"].groupby(
        "sprint_name")["story_points"].sum().reset_index()
    velocity.columns = ["Sprint", "Completed Points"]

    fig_vel = px.bar(
        velocity, x="Sprint", y="Completed Points",
        color="Completed Points",
        color_continuous_scale=["#3498db", "#2ecc71"],
        text="Completed Points"
    )
    fig_vel.update_traces(textposition="outside")
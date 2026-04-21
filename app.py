import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from allocation_engine import calculate_allocation, months_to_goal
from explainer import explain_allocation, explain_whatif

st.set_page_config(page_title="FirstPay", page_icon="💸", layout="wide")

st.markdown("""
<style>
/* Dark sidebar */
[data-testid="stSidebar"] {
    background-color: #0f1117;
    border-right: 1px solid #1e2130;
}
[data-testid="stSidebar"] * {
    color: #e0e0e0 !important;
}
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stRadio label,
[data-testid="stSidebar"] .stMultiSelect label,
[data-testid="stSidebar"] .stNumberInput label {
    color: #a0a0b0 !important;
    font-size: 13px !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* Main background */
.main { background-color: #f7f8fc; }

/* Top header bar */
.header-bar {
    background: linear-gradient(135deg, #0f1117 0%, #1a1f2e 100%);
    padding: 2rem 2.5rem 1.5rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    border: 1px solid #1e2130;
}
.header-bar h1 {
    color: #ffffff !important;
    font-size: 2rem !important;
    font-weight: 700 !important;
    margin: 0 !important;
    letter-spacing: -0.02em;
}
.header-bar p {
    color: #7b8cae !important;
    margin: 0.3rem 0 0 !important;
    font-size: 1rem !important;
}
.header-badge {
    display: inline-block;
    background: #1d9e75;
    color: white !important;
    font-size: 11px;
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.05em;
}

/* Metric cards */
.metric-card {
    background: #ffffff;
    border: 1px solid #e8eaf0;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    border-left: 4px solid #1d9e75;
}
.metric-label {
    font-size: 12px;
    color: #7b8cae;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 6px;
}
.metric-value {
    font-size: 24px;
    font-weight: 700;
    color: #0f1117;
}
.metric-card.accent-purple { border-left-color: #7f77dd; }
.metric-card.accent-amber  { border-left-color: #ef9f27; }
.metric-card.accent-coral  { border-left-color: #d85a30; }

/* Section headers */
.section-header {
    font-size: 13px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #7b8cae;
    margin: 1.8rem 0 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #e8eaf0;
}

/* Chart cards */
.chart-card {
    background: #ffffff;
    border: 1px solid #e8eaf0;
    border-radius: 12px;
    padding: 1.5rem;
}

/* Explanation cards */
.exp-card {
    background: #ffffff;
    border: 1px solid #e8eaf0;
    border-radius: 10px;
    padding: 1rem 1.25rem;
    margin-bottom: 10px;
    border-left: 3px solid #1d9e75;
}
.exp-label {
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #1d9e75;
    margin-bottom: 5px;
}
.exp-text {
    font-size: 14px;
    color: #3d3d4e;
    line-height: 1.6;
}
.exp-card.purple { border-left-color: #7f77dd; }
.exp-card.purple .exp-label { color: #7f77dd; }
.exp-card.amber  { border-left-color: #ef9f27; }
.exp-card.amber  .exp-label { color: #ef9f27; }
.exp-card.coral  { border-left-color: #d85a30; }
.exp-card.coral  .exp-label { color: #d85a30; }
.exp-card.blue   { border-left-color: #378add; }
.exp-card.blue   .exp-label { color: #378add; }

/* Key insight */
.insight-card {
    background: #0f1117;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin-top: 1rem;
    border: 1px solid #1e2130;
}
.insight-card p {
    color: #e0e0e0 !important;
    font-size: 15px !important;
    margin: 0 !important;
    line-height: 1.6;
}
.insight-label {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #1d9e75;
    margin-bottom: 6px;
}

/* What-if card */
.whatif-card {
    background: #f0f7ff;
    border: 1px solid #b5d4f4;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    font-size: 14px;
    color: #0c447c;
    line-height: 1.6;
}

/* Generate button */
[data-testid="stSidebar"] .stButton button {
    background: #1d9e75 !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    padding: 0.6rem !important;
    width: 100%;
    letter-spacing: 0.02em;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: #0f6e56 !important;
}

/* Disclaimer */
.disclaimer {
    font-size: 11px;
    color: #a0a0b0;
    text-align: center;
    margin-top: 2rem;
    padding-top: 1rem;
    border-top: 1px solid #e8eaf0;
}

/* Hide default streamlit elements */
#MainMenu, footer, header { visibility: hidden; }
            
/* Fade + slide up entrance */
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(20px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* Counter pulse */
@keyframes countUp {
    from { opacity: 0; transform: scale(0.85); }
    to   { opacity: 1; transform: scale(1); }
}

/* Staggered card entrance */
@keyframes cardEntrance {
    from { opacity: 0; transform: translateX(-16px); }
    to   { opacity: 1; transform: translateX(0); }
}

/* Pulse glow for what-if */
@keyframes pulseGlow {
    0%   { box-shadow: 0 0 0 0 rgba(29, 158, 117, 0.3); }
    70%  { box-shadow: 0 0 0 10px rgba(29, 158, 117, 0); }
    100% { box-shadow: 0 0 0 0 rgba(29, 158, 117, 0); }
}

/* Shimmer for loading state */
@keyframes shimmer {
    0%   { background-position: -400px 0; }
    100% { background-position: 400px 0; }
}

/* Apply entrance to metric cards */
.metric-card {
    animation: fadeSlideUp 0.5s ease forwards;
}

/* Stagger each metric card */
.metric-card:nth-child(1) { animation-delay: 0.05s; }
.metric-card:nth-child(2) { animation-delay: 0.15s; }
.metric-card:nth-child(3) { animation-delay: 0.25s; }
.metric-card:nth-child(4) { animation-delay: 0.35s; }

/* Metric value count-up feel */
.metric-value {
    animation: countUp 0.6s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

/* Explanation cards stagger in */
.exp-card {
    animation: cardEntrance 0.4s ease forwards;
    opacity: 0;
}
.exp-card:nth-child(1) { animation-delay: 0.1s; }
.exp-card:nth-child(2) { animation-delay: 0.2s; }
.exp-card:nth-child(3) { animation-delay: 0.3s; }
.exp-card:nth-child(4) { animation-delay: 0.4s; }
.exp-card:nth-child(5) { animation-delay: 0.5s; }
.exp-card:nth-child(6) { animation-delay: 0.6s; }

/* Insight card dramatic entrance */
.insight-card {
    animation: fadeSlideUp 0.7s cubic-bezier(0.22, 1, 0.36, 1) 0.7s forwards;
    opacity: 0;
}

/* What-if card pulse when it appears */
.whatif-card {
    animation: fadeSlideUp 0.4s ease forwards,
               pulseGlow 1.5s ease 0.4s;
}

/* Chart cards fade in */
.chart-card {
    animation: fadeSlideUp 0.6s ease 0.1s forwards;
    opacity: 0;
}

/* Header bar subtle entrance */
.header-bar {
    animation: fadeSlideUp 0.5s ease forwards;
}

/* Section headers slide in */
.section-header {
    animation: fadeSlideUp 0.4s ease forwards;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<script>
function animateCounter(el, target, duration) {
    const start = 0;
    const startTime = performance.now();
    const format = target.includes(',');
    const prefix = target.includes('₹') ? '₹' : '';
    const numericTarget = parseInt(target.replace(/[₹,]/g, ''));

    function update(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        const current = Math.floor(eased * numericTarget);
        el.textContent = prefix + current.toLocaleString('en-IN');
        if (progress < 1) requestAnimationFrame(update);
        else el.textContent = target;
    }
    requestAnimationFrame(update);
}

function initCounters() {
    const values = document.querySelectorAll('.metric-value');
    values.forEach(el => {
        const target = el.textContent.trim();
        if (target.includes('₹')) animateCounter(el, target, 1200);
    });
}

const observer = new MutationObserver(() => {
    if (document.querySelector('.metric-value')) {
        initCounters();
        observer.disconnect();
    }
});
observer.observe(document.body, { childList: true, subtree: true });
</script>
""", unsafe_allow_html=True)

# ── header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-bar">
    <div class="header-badge">AI-POWERED</div>
    <h1>FirstPay</h1>
    <p>Your personalised salary roadmap — built for your city, your goals, your life.</p>
</div>
""", unsafe_allow_html=True)

# ── sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### Your profile")
    salary = st.slider("Monthly salary (₹)", 15000, 200000, 45000, step=1000,
                       format="₹%d")
    city = st.selectbox("City", ["Bengaluru", "Mumbai", "Delhi", "Chennai",
                                  "Hyderabad", "Pune", "Kolkata", "Ahmedabad"])
    living = st.radio("Living situation",
                      ["With family", "PG / shared room", "Own flat"])
    emi = st.number_input("Monthly EMI / loan (₹)", min_value=0,
                          max_value=100000, value=0, step=500)
    goals = st.multiselect("Financial goals",
                           ["Travel", "Laptop / gadget", "Emergency fund",
                            "Car", "Higher education", "Wedding savings",
                            "Home down payment"])
    goal_amounts = {}
    for g in goals:
        goal_amounts[g] = st.number_input(f"Target for {g} (₹)",
                                          min_value=1000, value=50000,
                                          step=1000, key=f"goal_{g}")
    st.markdown("---")
    generate = st.button("Generate my roadmap ↗", use_container_width=True)

# ── generate ──────────────────────────────────────────────────────────────────
if generate:
    allocation, error = calculate_allocation(salary, city, living, emi, goals)
    if error:
        st.error(error)
        st.stop()
    st.session_state["allocation"] = allocation
    st.session_state["goals"] = goals
    st.session_state["goal_amounts"] = goal_amounts
    st.session_state["living"] = living
    with st.spinner("Analysing your profile..."):
        explanation = explain_allocation(allocation, goals, living)
        st.session_state["explanation"] = explanation

# ── dashboard ─────────────────────────────────────────────────────────────────
if "allocation" in st.session_state:
    allocation = st.session_state["allocation"]
    goals      = st.session_state["goals"]
    goal_amounts = st.session_state["goal_amounts"]
    explanation  = st.session_state["explanation"]

    # metric cards
    st.markdown('<div class="section-header">Overview</div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        (c1, "Monthly salary",   f"₹{allocation['salary']:,}",       ""),
        (c2, "Fixed expenses",   f"₹{allocation['fixed_expenses']:,}", "accent-purple"),
        (c3, "Investments",      f"₹{allocation['investments']:,}",   "accent-amber"),
        (c4, "Discretionary",    f"₹{allocation['discretionary']:,}", "accent-coral"),
    ]
    for col, label, value, accent in cards:
        with col:
            st.markdown(f"""
            <div class="metric-card {accent}">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>""", unsafe_allow_html=True)

    # charts
    st.markdown('<div class="section-header">Breakdown</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)

    with col1:
        labels = ["Rent", "Transport", "Groceries", "EMI",
                  "Investments", "Discretionary"]
        values = [allocation["rent"], allocation["transport"],
                  allocation["groceries"], allocation["emi"],
                  allocation["investments"], allocation["discretionary"]]
        colors = ["#5DCAA5", "#AFA9EC", "#FAC775",
                  "#F0997B", "#1D9E75", "#7F77DD"]
        fig = go.Figure(go.Pie(
            labels=labels, values=values,
            marker=dict(colors=colors, line=dict(color="#ffffff", width=2)),
            hole=0.55,
            textinfo="label+percent",
            textfont=dict(size=12)
        ))
        fig.update_layout(
            margin=dict(t=20, b=20, l=20, r=20), height=340,
            showlegend=False,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            annotations=[dict(text=f"₹{allocation['salary']:,}",
                              x=0.5, y=0.5, font_size=16,
                              font_color="#0f1117", showarrow=False)]
        )
        st.markdown('<div class="chart-card">', unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        if goals:
            monthly_savings = allocation["investments"]
            rows = []
            for g in goals:
                target = goal_amounts.get(g, 50000)
                months = months_to_goal(target, monthly_savings)
                if months:
                    rows.append({"Goal": g, "Months": months,
                                 "Label": f"{months}m"})
            if rows:
                fig2 = px.bar(rows, x="Months", y="Goal", orientation="h",
                              text="Label",
                              color="Months",
                              color_continuous_scale=["#9FE1CB", "#0F6E56"])
                fig2.update_layout(
                    margin=dict(t=20, b=20, l=20, r=80),
                    height=340,
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    coloraxis_showscale=False,
                    yaxis=dict(showgrid=False),
                    xaxis=dict(showgrid=True, gridcolor="#f0f0f0")
                )
                fig2.update_traces(textposition="outside",
                                   marker_line_width=0)
                st.markdown('<div class="chart-card">', unsafe_allow_html=True)
                st.plotly_chart(fig2, use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="chart-card" style="height:340px;display:flex;
            align-items:center;justify-content:center;color:#7b8cae;
            font-size:14px;">
                Add goals in the sidebar to see your timeline
            </div>""", unsafe_allow_html=True)

    # explanations
    st.markdown('<div class="section-header">Why these numbers</div>',
                unsafe_allow_html=True)

    category_styles = {
        "Rent": "", "Transport": "purple", "Groceries": "amber",
        "Investments": "coral", "Discretionary": "blue", "Emergency fund": ""
    }

    lines = explanation.strip().split("\n")
    insight_text = ""
    for line in lines:
        if not line.strip():
            continue
        if line.startswith("Key insight:"):
            insight_text = line.replace("Key insight:", "").strip()
        elif ":" in line:
            label, _, body = line.partition(":")
            label = label.strip()
            style = category_styles.get(label, "")
            st.markdown(f"""
            <div class="exp-card {style}">
                <div class="exp-label">{label}</div>
                <div class="exp-text">{body.strip()}</div>
            </div>""", unsafe_allow_html=True)

    if insight_text:
        st.markdown(f"""
        <div class="insight-card">
            <div class="insight-label">Key insight</div>
            <p>{insight_text}</p>
        </div>""", unsafe_allow_html=True)

    # what-if simulator
    st.markdown('<div class="section-header">What-if simulator</div>',
                unsafe_allow_html=True)
    cut = st.slider("Cut discretionary spending by", 0, 50, 10, step=5,
                    format="%d%%")
    if cut > 0:
        savings_boost = round(allocation["discretionary"] * cut / 100)
        updated = allocation.copy()
        updated["discretionary"] = allocation["discretionary"] - savings_boost
        updated["investments"]   = allocation["investments"] + savings_boost

        w1, w2, w3 = st.columns(3)
        w1.metric("Savings redirected", f"₹{savings_boost:,}/mo")
        w2.metric("New investments",    f"₹{updated['investments']:,}",
                  delta=f"+₹{savings_boost:,}")
        w3.metric("New discretionary",  f"₹{updated['discretionary']:,}",
                  delta=f"-₹{savings_boost:,}")

        with st.spinner("Calculating impact..."):
            whatif = explain_whatif(allocation, updated,
                        f"cutting discretionary spend by {cut}%")
            st.markdown(f'<div class="whatif-card">{whatif}</div>',
                        unsafe_allow_html=True)

    st.markdown('<div class="disclaimer">FirstPay is for educational purposes only and does not constitute financial advice.</div>',
                unsafe_allow_html=True)

else:
    st.markdown("""
    <div style="text-align:center;padding:4rem 2rem;color:#7b8cae;">
        <div style="font-size:3rem;margin-bottom:1rem;">💸</div>
        <div style="font-size:1.2rem;font-weight:600;color:#0f1117;margin-bottom:0.5rem;">
            Fill in your details to get started
        </div>
        <div style="font-size:14px;">
            Enter your salary, city and goals in the sidebar, then hit Generate.
        </div>
    </div>
    """, unsafe_allow_html=True)
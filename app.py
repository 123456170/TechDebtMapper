import streamlit as st
import pandas as pd
import json

st.set_page_config(
    page_title="TechDebtMapper",
    page_icon="⚙️",
    layout="wide"
)

st.title("⚙️ TechDebtMapper")
st.subheader("AI Engineering Intelligence Dashboard")

st.markdown("""
Analyze technical debt across engineering teams and generate a
prioritized paydown roadmap.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    debt_category = st.selectbox(
        "Debt Category",
        [
            "code_smells",
            "architectural_debt",
            "test_coverage_gaps",
            "documentation_debt",
            "dependency_staleness",
            "build_fragility"
        ]
    )

    team_owner = st.selectbox(
        "Owning Team",
        [
            "Platform Squad",
            "Backend Squad",
            "Frontend Squad",
            "DevOps Squad",
            "Mobile Squad"
        ]
    )

with col2:
    estimated_fix_hours = st.number_input(
        "Estimated Fix Hours",
        min_value=1,
        value=8
    )

    recurrence_rate = st.slider(
        "Recurrence Rate",
        1,
        10,
        5
    )

blast_radius = st.slider(
    "Blast Radius (Affected Modules)",
    1,
    20,
    5
)

sla_risk = st.slider(
    "SLA Risk",
    1,
    10,
    5
)

velocity = st.slider(
    "Average Sprint Velocity (Past 6 Months)",
    10,
    100,
    45
)

problem_statement = st.text_area(
    "Problem Statement",
    placeholder="Describe the technical debt item..."
)

def calculate_score(hours, recurrence, blast, sla):
    score = (
        hours * 0.3 +
        recurrence * 10 * 0.2 +
        blast * 5 * 0.25 +
        sla * 10 * 0.25
    )
    return round(score, 2)

if st.button("Analyze Debt"):

    debt_score = calculate_score(
        estimated_fix_hours,
        recurrence_rate,
        blast_radius,
        sla_risk
    )

    if estimated_fix_hours <= 4:
        roadmap = "QUICK_WINS"
    elif estimated_fix_hours <= 24:
        roadmap = "SPRINT_ITEMS"
    else:
        roadmap = "QUARTERLY_INITIATIVES"

    velocity_gain = round(min(debt_score / 8, 30), 1)

    quarterly_cost = round(
        debt_score * 450,
        2
    )

    result = {
        "debt_category": debt_category,
        "debt_score": debt_score,
        "owner_team": team_owner,
        "estimated_fix_hours": estimated_fix_hours,
        "recurrence_rate": recurrence_rate,
        "blast_radius": blast_radius,
        "sla_risk": sla_risk,
        "current_velocity": velocity,
        "projected_velocity_gain_percent_if_fixed": velocity_gain,
        "cost_per_quarter_if_ignored": f"${quarterly_cost}",
        "roadmap_bucket": roadmap,
        "jira_ticket": {
            "problem_statement": problem_statement,
            "acceptance_criteria": [
                "Root cause identified",
                "Technical debt removed",
                "Regression tests added",
                "Documentation updated"
            ],
            "estimated_effort": f"{estimated_fix_hours} hours",
            "expected_velocity_gain": f"{velocity_gain}%"
        }
    }

    st.success("Analysis Complete")

    st.subheader("Debt Assessment")

    st.json(result)

    roadmap_df = pd.DataFrame(
        {
            "Category": [debt_category],
            "Team": [team_owner],
            "Debt Score": [debt_score],
            "Priority Bucket": [roadmap],
            "Velocity Gain %": [velocity_gain]
        }
    )

    st.subheader("Prioritized Roadmap")

    st.dataframe(
        roadmap_df,
        use_container_width=True
    )

    st.subheader("JIRA / Linear Ticket")

    st.code(
f"""
Title: Resolve {debt_category}

Problem Statement:
{problem_statement}

Acceptance Criteria:
- Root cause resolved
- Tests added
- Documentation updated
- No regression issues

Estimated Effort:
{estimated_fix_hours} hours

Expected Velocity Gain:
{velocity_gain}%

Cost Per Quarter If Ignored:
${quarterly_cost}
"""
    )
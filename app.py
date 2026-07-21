
# App code will be added here

import streamlit as st
import pandas as pd
from io import BytesIO

st.set_page_config(
    page_title="Lumenci AI Claim Chart Assistant",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Lumenci AI Claim Chart Assistant")
st.caption("AI-powered Patent Claim Chart Refinement Prototype")

# -----------------------------
# Session State
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "selected_row" not in st.session_state:
    st.session_state.selected_row = 2

if "pending_update" not in st.session_state:
    st.session_state.pending_update = None

if "uploaded" not in st.session_state:
    st.session_state.uploaded = False

# -----------------------------
# Sample Claim Chart
# -----------------------------
sample_df = pd.DataFrame(
    {
        "Patent Claim Element": [
            "Wireless communication module",
            "Motion sensor for occupancy detection",
            "Machine learning algorithm learning user preferences"
        ],
        "Accused Product Feature": [
            "WiFi-enabled thermostat connects to home network.",
            "Built-in motion sensor detects when users are home.",
            "Auto-Schedule learns preferred temperatures."
        ],
        "AI Reasoning": [
            "WiFi capability satisfies the wireless communication requirement.",
            "Motion sensor directly maps to occupancy detection claim.",
            "Reasoning is weak and requires stronger technical evidence."
        ]
    }
)

if "claim_df" not in st.session_state:
    st.session_state.claim_df = sample_df.copy()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Prototype")

st.sidebar.info(
    """
    **Assignment Demo**

    ✔ Upload documents

    ✔ Chat refinement

    ✔ Human review

    ✔ Updated claim chart

    ✔ Export results
    """
)

# -----------------------------
# Initial Setup
# -----------------------------
st.header("1. Initial Setup")

col1, col2 = st.columns(2)

with col1:

    claim_file = st.file_uploader(
        "Upload Claim Chart (CSV)",
        type=["csv"]
    )

with col2:

    evidence_files = st.file_uploader(
        "Upload Supporting Documents",
        accept_multiple_files=True,
        type=["pdf", "docx", "txt"]
    )

system_prompt = st.text_area(
    "System Instructions",
    value="Refine AI reasoning using stronger technical evidence and clearer patent language.",
    height=90
)

if claim_file is not None:

    st.session_state.claim_df = pd.read_csv(claim_file)
    st.session_state.uploaded = True

elif not st.session_state.uploaded:

    st.session_state.claim_df = sample_df.copy()

st.success("Documents ready for refinement.")

# -----------------------------
# Claim Chart
# -----------------------------
st.header("2. Claim Chart")

edited_df = st.data_editor(
    st.session_state.claim_df,
    use_container_width=True,
    hide_index=True,
    num_rows="fixed"
)

st.session_state.claim_df = edited_df

st.divider()

# -----------------------------
# Chat-Based Refinement
# -----------------------------
st.header("3. AI Refinement Chat")

left_col, right_col = st.columns([2, 1])

with left_col:

    user_prompt = st.text_input(
        "Ask AI to refine the claim chart",
        placeholder="Example: Strengthen the reasoning for the ML algorithm element."
    )

    send = st.button(
        "Send",
        type="primary",
        use_container_width=True
    )

with right_col:

    selected_row = st.selectbox(
        "Claim Element",
        options=range(len(st.session_state.claim_df)),
        format_func=lambda x: f"Element {x+1}"
    )

    st.session_state.selected_row = selected_row

# -----------------------------
# AI Response Logic
# -----------------------------
if send and user_prompt:

    prompt = user_prompt.lower()

    if "motion" in prompt:

        ai_response = (
            "Added stronger technical evidence by referencing the "
            "official hardware specification confirming occupancy detection."
        )

        updated_reasoning = (
            "Technical specifications explicitly document an integrated "
            "PIR motion sensor capable of detecting occupancy, providing "
            "strong evidence that satisfies this claim element."
        )

    elif "wireless" in prompt or "wifi" in prompt:

        ai_response = (
            "Improved reasoning using product documentation describing "
            "wireless communication capabilities."
        )

        updated_reasoning = (
            "The accused product supports IEEE 802.11 WiFi communication, "
            "demonstrating a wireless communication module matching the claim."
        )

    else:

        ai_response = (
            "Enhanced the reasoning with clearer technical language and "
            "recommended stronger supporting documentation."
        )

        updated_reasoning = (
            "The Auto-Schedule feature indicates adaptive learning behavior. "
            "Additional firmware documentation or technical implementation "
            "details would further strengthen infringement evidence."
        )

    st.session_state.pending_update = {
        "row": selected_row,
        "reasoning": updated_reasoning
    }

    st.session_state.chat_history.append(
        ("👤 Analyst", user_prompt)
    )

    st.session_state.chat_history.append(
        ("🤖 Lumenci AI", ai_response)
    )

# -----------------------------
# Conversation History
# -----------------------------
for sender, message in st.session_state.chat_history:

    with st.chat_message("user" if "Analyst" in sender else "assistant"):

        st.markdown(f"**{sender}**")
        st.write(message)


# -----------------------------
# Human Review
# -----------------------------
st.divider()
st.header("4. Human Review")

if st.session_state.pending_update:

    st.info(
        "AI has suggested an update. Review before applying it to the claim chart."
    )

    suggestion = st.session_state.pending_update

    st.markdown("**Proposed AI Reasoning**")

    modified_reasoning = st.text_area(
        "Review / Edit",
        value=suggestion["reasoning"],
        height=140
    )

    c1, c2, c3 = st.columns(3)

    with c1:

        if st.button(
            "✅ Accept",
            use_container_width=True
        ):

            st.session_state.claim_df.loc[
                suggestion["row"],
                "AI Reasoning"
            ] = modified_reasoning

            st.success("Claim chart updated.")

            st.session_state.chat_history.append(
                (
                    "📝 System",
                    f"Element {suggestion['row']+1} updated successfully."
                )
            )

            st.session_state.pending_update = None

            st.rerun()

    with c2:

        if st.button(
            "✖ Reject",
            use_container_width=True
        ):

            st.warning("Suggestion discarded.")

            st.session_state.chat_history.append(
                (
                    "📝 System",
                    "Analyst rejected the AI suggestion."
                )
            )

            st.session_state.pending_update = None

            st.rerun()

    with c3:

        if st.button(
            "💬 Save Modified",
            use_container_width=True
        ):

            st.session_state.claim_df.loc[
                suggestion["row"],
                "AI Reasoning"
            ] = modified_reasoning

            st.success("Modified reasoning saved.")

            st.session_state.chat_history.append(
                (
                    "📝 System",
                    "Analyst modified the AI suggestion before saving."
                )
            )

            st.session_state.pending_update = None

            st.rerun()

else:

    st.caption(
        "No pending AI suggestions."
    )

# -----------------------------
# Updated Claim Chart
# -----------------------------
st.divider()

st.header("5. Updated Claim Chart")

st.dataframe(
    st.session_state.claim_df,
    use_container_width=True,
    hide_index=True
)

# -----------------------------
# Export
# -----------------------------
st.divider()

st.header("6. Export")

csv = st.session_state.claim_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Refined Claim Chart (.csv)",
    data=csv,
    file_name="refined_claim_chart.csv",
    mime="text/csv",
    use_container_width=True
)

if st.button(
    "📄 Export to Word",
    use_container_width=True
):

    st.success(
        "Prototype: Refined claim chart exported successfully."
    )

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "Lumenci AI | Associate Product Manager Assessment Prototype | Built using Streamlit"
)
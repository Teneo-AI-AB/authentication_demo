import streamlit as st
import pandas as pd
import json

import streamlit as st
import pandas as pd
import json


st.set_page_config(
    page_title="2FA Configuration Builder",
    layout="wide",
    page_icon="🔐",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>

/* Hide Streamlit top bar */
header {
    visibility: hidden;
}

/* Remove top padding */
.block-container {
    padding-top: 1rem;
}

/* Optional: hide footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)



# # --- Hot pink styling for checkboxes, toggles, and radios ---
# accent_color = "#ED078D"
# st.markdown(f"""
# <style>
# /* Checkbox - checked box */
# div[data-baseweb="checkbox"] > label > input:checked + span:first-child {{
#     background-color: {accent_color};
#     border-color: {accent_color};
# }}

# /* Toggle switch */
# div[data-baseweb="switch"] > label > input:checked + span:first-child {{
#     background-color: {accent_color};
#     border-color: {accent_color};
# }}
# div[data-baseweb="switch"] > label > input:checked + span:first-child::before {{
#     background-color: white;  /* toggle knob remains visible */
# }}

# /* Radio button - selected circle */
# div[data-baseweb="radio"] > label > input:checked + span:first-child {{
#     background-color: {accent_color};
#     border-color: {accent_color};
# }}

# /* Optional: change the label text color for all widgets */
# .st-ck {{
#     color: {accent_color};
#     font-weight: 600;
# }}
# </style>
# """, unsafe_allow_html=True)


# --------------------------------------------------
# Theme toggle
# --------------------------------------------------
# --- Dark mode state ---
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

dark_mode = st.session_state.dark_mode

dark_mode = st.toggle("🌙 Dark mode", key="dark_mode")

accent_color = "#ED078D"

bg = "#0F172A" if dark_mode else "#FFFFFF"
card = "#1E293B" if dark_mode else "#F3F4F6"
text = "#F1F5F9" if dark_mode else "#323E48"

border_color = "#334155" if dark_mode else "#E5E7EB"
background = "#020617" if dark_mode else "#F9FAFB"


st.markdown(f"""
<style>
.step-container {{
    margin-left: 25px;
    padding: 15px;
    border-left: 3px solid {border_color};
    background: {background};
    border-radius: 10px;
}}
</style>
""", unsafe_allow_html=True)


st.markdown(f"""
<style>
.stApp {{
    background-color: {bg};
}}

h1,h2,h3,p {{
    color: {text} !important;
}}

/* Inputs */
.stTextInput input, .stTextArea textarea {{
    background-color: {card};
    color: {text};
    border-radius: 8px;
    border: 1px solid #ccc;
}}

/* Selectbox */
div[data-baseweb="select"] > div {{
    background-color: {card} !important;
    color: {text} !important;
}}

/* Cards */
.block-container {{
    padding-top: 1rem;
}}
</style>
""", unsafe_allow_html=True)



if dark_mode:
    st.markdown(f"""
    <style>
    .stApp {{
        background-color: #0F172A !important;
        color: #F1F5F9 !important;
    }}

    section[data-testid="stSidebar"] {{
        background-color: #020617 !important;
    }}

    /* Text */
    h1,h2,h3,h4,h5,h6,p {{
        color: #F1F5F9 !important;
    }}

    /* Inputs */
    .stTextInput input, .stTextArea textarea {{
        background-color: #1E293B !important;
        color: #F1F5F9 !important;
        border: 1px solid #475569 !important;
    }}

    /* Dropdown */
    div[data-baseweb="select"] > div {{
        background-color: #1E293B !important;
        color: #F1F5F9 !important;
    }}

    ul[role="listbox"] {{
        background-color: #1E293B !important;
    }}

    /* Buttons */
    button {{
        background-color: {accent_color} !important;
        color: white !important;
        border-radius: 8px;
    }}

    /* Lighter placeholder specifically for guidance column */
.stTextInput input::placeholder {{
        color: #B3BDC9!important;  /* soft gray */
    opacity: 1 !important;
}}       

    </style>
    """, unsafe_allow_html=True)


st.markdown(
    f"""
    <div style="
        display:flex; 
        justify-content:space-between; 
        align-items:center; 
        padding:20px 30px; 
        margin-bottom:20px; 
        border-radius:20px; 
        background-color:{'#1E293B' if dark_mode else '#F3F4F6'}; 
        box-shadow:0 4px 10px rgba(0,0,0,0.08);
    ">
        <div>
            <h1 style='margin:0; font-size:50px; color:{'#F1F5F9' if dark_mode else '#2F286E'};'>🔐 2FA Configuration Builder</h1>
            <p style='margin:6px 0 0 0; font-size:22px; color:{'#F1F5F9' if dark_mode else '#2F286E'};'>Manage Two-Factor Authentication for Teneo Solutions</p>
        </div>
        <div style="display:flex; flex-direction:column; align-items:center;">
            <span style="font-size:24px; font-weight:700; opacity:0.85; margin-bottom:12px;">
                powered by
            </span>
            <img src="https://i.postimg.cc/W4FbXxQM/teneo-ai.png" style="width:180px; border-radius:16px;">
        </div>
    </div>
    """, unsafe_allow_html=True
)

st.markdown(f"""
<style>
            
/* Lighter placeholder specifically for guidance column */
.stTextInput input::placeholder {{
        color: #6B7280 !important;  /* soft gray */
    opacity: 1 !important;
}}        

/* NORMAL BUTTONS */
.stButton > button {{
    background-color: {accent_color} !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
}}

/* DOWNLOAD BUTTONS */
.stDownloadButton > button {{
    background-color: {accent_color} !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
}}

/* BUTTON HOVER */
.stButton > button:hover,
.stDownloadButton > button:hover {{
    opacity: 0.9;
    border: none !important;
}}

/* TOGGLE */
div[data-baseweb="switch"] input:checked + div {{
    background-color: {accent_color} !important;
}}

/* RADIO */
div[data-baseweb="radio"] input:checked + div {{
    background-color: {accent_color} !important;
    border-color: {accent_color} !important;
}}

/* CHECKBOX */
div[data-baseweb="checkbox"] input:checked + div {{
    background-color: {accent_color} !important;
    border-color: {accent_color} !important;
}}

</style>
""", unsafe_allow_html=True)



# =========================================================
# Session State
# =========================================================
if "auth_combos" not in st.session_state:
    st.session_state.auth_combos = [0]

# =========================================================
# Upload CSV
# =========================================================
st.header("1. Upload CSV")

st.markdown("""
Upload a CSV file where each column name represents an authentication method.
""")

uploaded_file = st.file_uploader(
    "Upload CSV",
    type=["csv"],
    help="Each column name should represent an authentication method.",
)

methods = []
matching_config = {}

# =========================================================
# CSV Processing
# =========================================================
if uploaded_file is not None:

    try:

        df = pd.read_csv(uploaded_file)

        st.success("CSV loaded successfully.")

        st.markdown(
            "<div class='small-preview-title'>CSV Preview</div>",
            unsafe_allow_html=True
        )

        st.dataframe(df.tail(3), use_container_width=True)

        # Exclude methods containing "answer"
        methods = [
            col for col in df.columns
            if "answer" not in col.lower()
        ]

        # =========================================================
        # Matching Rules
        # =========================================================
        st.header("2. Config for Primary Authentication")

        st.markdown("""
Choose how each authentication method should be matched
and provide guidance on where the information can be found.
""")

        header1, header2, header3 = st.columns([1.2, 1, 1.5])

        with header1:
            st.markdown(
                "<div style='font-weight:700; padding-bottom:8px;'>Authentication Method</div>",
                unsafe_allow_html=True
            )

        with header2:
            st.markdown(
                "<div style='font-weight:700; padding-bottom:8px;'>Matching Type</div>",
                unsafe_allow_html=True
            )

        with header3:
            st.markdown(
                "<div style='font-weight:700; padding-bottom:8px;'>Where do I find that information?</div>",
                unsafe_allow_html=True
            )

        st.markdown(
            f"""
            <div style="
                border-bottom:1px solid {border_color};
                margin-bottom:12px;
            "></div>
            """,
            unsafe_allow_html=True
        )

        for method in methods:

            col1, col2, col3 = st.columns([1.2, 1, 1.5])

            with col1:
                st.markdown(
                    f"<div style='padding-top:10px; font-weight:600;'>"
                    f"{method.replace('_', ' ').title()}"
                    f"</div>",
                    unsafe_allow_html=True
                )

            with col2:
                matching_config[method] = st.radio(
                    "",
                    options=["Exact Match", "Fuzzy Match"],
                    horizontal=True,
                    key=f"match_{method}",
                    label_visibility="collapsed"
                )

            with col3:
                st.text_input(
                    "",
                    placeholder="e.g. Policy overview, customer portal",
                    key=f"info_location_{method}",
                    label_visibility="collapsed"
                )

        # =========================================================
        # Authentication Mode
        # =========================================================
        st.header("3. Authentication Mode")

        auth_mode = st.radio(
            "Choose authentication mode",
            options=[
                "Single Authentication",
                "2-Factor Authentication",
            ],
            horizontal=True,
        )

        # =========================================================
        # Authentication Combinations
        # =========================================================
        st.header("4. Primary Authentication Combinations")

        st.markdown("""
Create one or more valid authentication combinations.
""")

        def add_combo_row():
            st.session_state.auth_combos.append(
                len(st.session_state.auth_combos)
            )

        for idx in st.session_state.auth_combos:

            st.markdown(
                f"<div class='combo-title'>Combination Set {idx + 1}</div>",
                unsafe_allow_html=True
            )

            st.multiselect(
                "Select authentication methods",
                options=methods,
                key=f"combo_{idx}",
                label_visibility="collapsed"
            )

        st.button(
            "Add Another Combination",
            on_click=add_combo_row,
        )

        # =========================================================
        # 2FA Configuration
        # =========================================================
        require_2fa = False

        if auth_mode == "2-Factor Authentication":

            st.header("5. Secondary Authentication")

            require_2fa = st.toggle(
                "Require 2-Factor Authentication",
                value=True,
            )

            if require_2fa:

                # ---------------------------------------------
                # Primary Contact Method
                # ---------------------------------------------
                primary_contact = st.selectbox(
                    "Primary contact method",
                    options=[
                        "Mail",
                        "SMS",
                        "WhatsApp",
                    ],
                )

                # ---------------------------------------------
                # Fallback Methods
                # ---------------------------------------------
                fallback_methods = st.multiselect(
                    "Fallback contact methods",
                    options=[
                        "Mail",
                        "SMS",
                        "WhatsApp",
                    ],
                    default=["SMS"],
                )

                # ---------------------------------------------
                # Auth Code Length
                # ---------------------------------------------
                st.markdown("### Authentication Code Length")

                slider_col, _ = st.columns([1, 3])

                with slider_col:

                    auth_code_length = st.slider(
                        "Authentication code length",
                        min_value=3,
                        max_value=8,
                        value=4,
                    )

                st.info(
                    f"Authentication codes will use "
                    f"{auth_code_length} digits."
                )

        # =========================================================
        # Update Configuration Button
        # =========================================================
        st.markdown("<br><br>", unsafe_allow_html=True)

        # Center helper container
        st.markdown(
            f"""
            <div style="
                display: flex;
                justify-content: center;
                margin-top: 20px;
                margin-bottom: 10px;
                flex-direction: column;
                align-items: center;
            ">
                <div style="font-size: 14px; color: #9CA3AF; margin-bottom: 10px;">
                    Ready to apply changes?
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            if st.button(
                "🚀 Update 2FA Configuration",
                use_container_width=True,
                key="update_2fa_cta"
            ):

                with st.spinner("Validating..."):
                    import time
                    time.sleep(2)

                st.success(
                    "Publication in process... "
                    "Note that it may take up to 20 minutes to roll out."
                )

    except Exception as e:

        st.error(f"Failed to read CSV: {e}")
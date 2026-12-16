import streamlit as st


def apply_styles():
    st.markdown("""
        <style>
        [data-testid="stAppViewContainer"] {
            background-color: #f0f4f8;
        }

        h1 {
            color: #17365d;
            font-weight: 700;
        }

        h2, h3 {
            color: #24476b;
        }

        [data-testid="stMetric"] {
            background-color: white;
            padding: 20px;
            border-radius: 12px;
            border: 1px solid #dce4ee;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
        }
        </style>
    """, unsafe_allow_html=True)


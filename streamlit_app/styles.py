import streamlit as st


# Anpassa dashboardens utseende
def apply_styles():
    st.markdown("""
        <style>
        [data-testid="stAppViewContainer"] {
            background-color: #3C405B;
            color: #ffffff;
        }

        [data-testid="stSidebar"] {
            background-color: #473345;
        }

        /* All text i sidomenyn (länkar, rubriker, text) */
        [data-testid="stSidebar"] * {
            color: #ffffff;
        }

        /* Huvudytans rubriker, brödtext, captions och etiketter */
        [data-testid="stMain"] h1,
        [data-testid="stMain"] h2,
        [data-testid="stMain"] h3,
        [data-testid="stMain"] p,
        [data-testid="stMain"] label,
        [data-testid="stMain"] span,
        [data-testid="stMain"] [data-testid="stCaptionContainer"] {
            color: #ffffff;
        }

        [data-testid="stMetric"] {
            background-color: rgba(255, 255, 255, 0.10);
            padding: 20px;
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.25);
        }

        [data-testid="stMetricLabel"],
        [data-testid="stMetricValue"] {
            color: #ffffff;
        }

        [data-testid="stSidebar"] [aria-current="page"] {
            background-color: #80566F;
            border-radius: 8px;
        }
        
/* Tabellens bakgrund och text */
[data-testid="stDataFrame"] {
    background-color: #3C405B;
    color: #ffffff;
}

        </style>
    """, unsafe_allow_html=True)

# Anpassa diagrammens layout
def style_chart(fig):
    fig.update_layout(
        font=dict(
            color="#ffffff",
            size=13
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        colorway=["#F4D6E1", "#D58A9D", "#A87591", "#80566F"],
        margin=dict(l=20, r=20, t=30, b=20)
    )

    fig.update_xaxes(
        gridcolor="rgba(255,255,255,0.15)",
        zerolinecolor="rgba(255,255,255,0.2)"
    )

    fig.update_yaxes(
        gridcolor="rgba(255,255,255,0.15)",
        zerolinecolor="rgba(255,255,255,0.2)"
    )

    return fig

def show_table(df):
    st.dataframe(
        df,
        hide_index=True,
        use_container_width=True
    )
import streamlit as st
from components.simulation import render_simulation

from components.network_map import render_network_overview


st.set_page_config(
    page_title="Paris Metro Digital Twin",
    page_icon="🚇",
    layout="wide",
    initial_sidebar_state="expanded"
)


def main():
    st.title("Paris Metro Digital Twin")

    st.caption(
        "Interactive transport network simulation "
        "and passenger demand analytics"
    )

    st.sidebar.title("Navigation")

    page = st.sidebar.radio(
        "Select a module",
        [
            "Network Overview",
            "Digital Twin",
            "Supply & Demand",
            "Demand Forecasting",
            "Spatial Clustering",
            "Network Analysis"
        ]
    )

    st.header(page)

    if page == "Network Overview":
        render_network_overview()

    elif page == "Digital Twin":
        render_simulation()

    else:
        st.info("Module under development.")


if __name__ == "__main__":
    main()
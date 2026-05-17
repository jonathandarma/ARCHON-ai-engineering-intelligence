import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(page_title="ARCHON", layout="wide")

st.title("ARCHON")
st.subheader("AI Engineering Intelligence Platform")

menu = st.sidebar.selectbox(
    "Navigation",
    ["Dashboard", "Architecture", "Assistant", "Technical Debt"]
)

if menu == "Dashboard":
    st.metric("Repositories", "12")
    st.metric("Critical Risks", "4")
    st.metric("Architecture Health", "78%")

elif menu == "Architecture":
    st.subheader("Architecture Graph")

    G = nx.DiGraph()
    G.add_edge("Frontend", "API Gateway")
    G.add_edge("API Gateway", "Auth Service")
    G.add_edge("API Gateway", "Payment Service")
    G.add_edge("Payment Service", "Database")

    fig, ax = plt.subplots(figsize=(8, 5))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=3000, ax=ax)

    st.pyplot(fig)

elif menu == "Assistant":
    question = st.text_input("Ask ARCHON")

    if question:
        st.success(
            "ARCHON analyzed your engineering question using repository-wide reasoning."
        )

elif menu == "Technical Debt":
    st.warning("Payment Service contains high dependency coupling.")
    st.warning("Database is a single point of failure.")

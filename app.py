import streamlit as st
from graph import graph

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide"
)

st.markdown("""
<style>

.main {
    background-color: #f8fafc;
}

.hero {
    padding: 2rem;
    border-radius: 15px;
    background: linear-gradient(
        135deg,
        #4f46e5,
        #7c3aed
    );
    color: white;
    text-align: center;
    margin-bottom: 2rem;
}

.hero h1 {
    font-size: 3rem;
}

.hero p {
    font-size: 1.1rem;
}

.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 3px 10px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.footer {
    margin-top: 50px;
    text-align: center;
    color: gray;
    padding: 20px;
}

.stButton>button {
    background: #4f46e5;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton>button:hover {
    background: #4338ca;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🔬 Multi-Agent AI Research Assistant</h1>
    <p>
        Search • Analyze • Fact Check • Generate Reports
    </p>
</div>
""", unsafe_allow_html=True)

query = st.text_input(
    "Enter a Research Topic",
    placeholder="e.g. Latest AI trends in healthcare"
)

if st.button("🚀 Start Research"):

    if query.strip() == "":
        st.warning("Please enter a topic.")
        st.stop()

    with st.spinner("Agents are researching..."):

        result = graph.invoke({
            "query": query
        })

    st.success("Research Complete!")

    # SUMMARY

    st.markdown("""
    <div class="card">
        <h2 style="color:#4f46e5; font-weight:700;">
            📄 Summary
        </h2>
    </div>
    """, unsafe_allow_html=True)

    st.write(result["summary"])

    # FACT CHECK

    st.markdown("""
    <div class="card">
        <h2 style="color:#4f46e5; font-weight:700;">
            ✅ Fact Check
        </h2>
    </div>
    """, unsafe_allow_html=True)

    st.write(result["factcheck"])

    # FINAL REPORT

    st.markdown("""
    <div class="card">
        <h2 style="color:#4f46e5; font-weight:700;">
            📚 Final Research Report
        </h2>
    </div>
    """, unsafe_allow_html=True)

    st.write(result["final_report"])

with st.sidebar:

    st.title("⚡ Features")

    st.markdown("""
    - Web Research
    - AI Summarization
    - Fact Checking
    - Report Generation
    - Multi-Agent Workflow
    """)

    st.divider()

    st.info(
        "Built using LangGraph, Tavily, Groq and Streamlit."
    )

st.markdown("""
<div class="footer">
    Built with ❤️ using LangGraph • Groq • Tavily • Streamlit
</div>
""", unsafe_allow_html=True)
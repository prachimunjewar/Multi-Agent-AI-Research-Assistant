import streamlit as st
from graph import graph

st.set_page_config(page_title="AI Research Assistant", page_icon="🔬", layout="wide")

# session state
for k, v in [("stage", "input"), ("thread_id", "thread_1"), ("result", None)]:
    if k not in st.session_state:
        st.session_state[k] = v

st.title("🔬 Multi-Agent AI Research Assistant")
st.caption("Search • Summarize • Fact Check • Approve • Report")

# sidebar
with st.sidebar:
    st.title("⚡ Agent Pipeline")
    stages = ["search", "summarize", "factcheck", "approval", "report"]
    current = st.session_state.stage
    icons = {"search": "🌐", "summarize": "📝", "factcheck": "✅", "approval": "👤", "report": "📚"}
    for s in stages:
        if s == current:
            st.markdown(f"**→ {icons[s]} {s.capitalize()}** *(running)*")
        else:
            st.markdown(f"  {icons[s]} {s.capitalize()}")
    st.divider()
    st.info("Built using LangGraph, Tavily, Groq and Streamlit.")

config = {"configurable": {"thread_id": st.session_state.thread_id}}

# STAGE 1 — input
if st.session_state.stage == "input":
    query = st.text_input("Enter a Research Topic", placeholder="e.g. Latest AI trends in healthcare")
    if st.button("🚀 Start Research"):
        if not query.strip():
            st.warning("Please enter a topic.")
            st.stop()
        with st.spinner("🌐 Search agent running..."):
            st.session_state.stage = "search"
            result = graph.invoke({"query": query, "approved": False}, config=config)
            st.session_state.result = result
            st.session_state.stage = "approval"
            st.rerun()

# STAGE 2 — show summary + factcheck, ask for approval
elif st.session_state.stage == "approval":
    result = st.session_state.result

    st.success("Agents completed — Search, Summarize, Fact Check done!")

    with st.expander("📝 Summary", expanded=True):
        st.write(result["summary"])

    with st.expander("✅ Fact Check", expanded=True):
        st.write(result["factcheck"])

    st.markdown("---")
    st.markdown("### 👤 Human Approval Required")
    st.info("Review the summary and fact check above. Approve to generate the final report, or re-run to search again.")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Approve — Generate Report"):
            with st.spinner("📚 Report agent running..."):
                final = graph.invoke(None, config=config)
                st.session_state.result = final
                st.session_state.stage = "report"
                st.rerun()
    with col2:
        if st.button("🔄 Re-run Research"):
            st.session_state.stage = "input"
            st.session_state.result = None
            st.session_state.thread_id = f"thread_{hash(str(st.session_state))}"
            st.rerun()

# STAGE 3 — final report
elif st.session_state.stage == "report":
    result = st.session_state.result
    st.success("✅ Research Complete!")

    with st.expander("📝 Summary", expanded=False):
        st.write(result["summary"])

    with st.expander("✅ Fact Check", expanded=False):
        st.write(result["factcheck"])

    st.markdown("### 📚 Final Research Report")
    st.write(result["final_report"])

    if st.button("🔁 Start New Research"):
        st.session_state.stage = "input"
        st.session_state.result = None
        st.rerun()

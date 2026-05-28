from tools import search_web
from agents import llm
from prompts import *

# Agent 1
def search_agent(state):

    query = state["query"]

    results = search_web(query)

    return {
        "search_results": results
    }


# Agent 2
def summarize_agent(state):

    content = ""

    for r in state["search_results"]:

        content += f"""
        Title: {r.get('title')}
        Content: {r.get('content')}
        """

    prompt = SUMMARY_PROMPT.format(
        content=content
    )

    response = llm.invoke(prompt)

    return {
        "summary": response.content
    }


# Agent 3
def factcheck_agent(state):

    prompt = FACTCHECK_PROMPT.format(
        summary=state["summary"]
    )

    response = llm.invoke(prompt)

    return {
        "factcheck": response.content
    }


# Agent 4
def report_agent(state):

    prompt = REPORT_PROMPT.format(
        research=state["summary"],
        factcheck=state["factcheck"]
    )

    response = llm.invoke(prompt)

    return {
        "final_report": response.content
    }
SUMMARY_PROMPT = """
You are a professional research analyst.

Summarize the following content.

CONTENT:
{content}
"""

FACTCHECK_PROMPT = """
You are a fact checker.

Check whether the following summary contains
unsupported claims.

SUMMARY:
{summary}
"""

REPORT_PROMPT = """
Generate a professional research report.

Research:
{research}

Fact Check:
{factcheck}
"""
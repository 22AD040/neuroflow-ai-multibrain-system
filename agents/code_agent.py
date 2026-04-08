from core.config import MODEL
import re

def clean_code(text):
    text = re.sub(r"```python", "", text)
    text = re.sub(r"```", "", text)
    return text.strip()

def detect_language(query):
    q = query.lower()
    if "java" in q:
        return "java"
    elif "c++" in q:
        return "cpp"
    elif "c#" in q:
        return "csharp"
    else:
        return "python"

def code_agent(query):
    lang = detect_language(query)

    prompt = f"""
Generate ONLY {lang} code.
No explanation.

Task:
{query}
"""

    response = MODEL.generate_content(prompt)
    code = clean_code(response.text)

    return {
        "language": lang,
        "code": code
    }
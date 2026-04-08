from core.config import MODEL

def reasoning_agent(query):
    try:
        prompt = f"""
Explain clearly with headings and bullet points.

Topic: {query}
"""
        response = MODEL.generate_content(prompt)

        return f"🧠 Explanation:\n\n{response.text}"

    except Exception:
        return "⚠️ Gemini quota exceeded. Please try again later or switch agent."
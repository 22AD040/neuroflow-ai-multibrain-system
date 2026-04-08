import streamlit as st
from core.graph import run_graph
from tools.weather_tool import get_weather

st.set_page_config(page_title="NeuroFlow AI", layout="wide")

st.title("🚀 NeuroFlow Multi-Agent AI")


if "result" not in st.session_state:
    st.session_state.result = None

if "agent" not in st.session_state:
    st.session_state.agent = "Auto"

if "input_box" not in st.session_state:
    st.session_state.input_box = ""

if "clear_input" not in st.session_state:
    st.session_state.clear_input = False

agent = st.sidebar.selectbox(
    "Choose Agent",
    ["Auto", "Code", "Math", "Reasoning", "Weather"]
)

if st.session_state.agent != agent:
    st.session_state.agent = agent
    st.session_state.result = None
    st.session_state.input_box = ""
    st.session_state.clear_input = False


with st.expander("📘 How this AI works"):
    st.markdown("""
### 🧠 Agent System

- **Auto Mode** → Automatically selects best agent  
- **Code Agent** → Generates code  
- **Math Agent** → Solves problems step-by-step  
- **Reasoning Agent** → Explains concepts  
- **Weather Agent** → Gives real-time weather  

---

### 💡 Examples

- Auto → "Write Python code for Fibonacci"  
- Code → "Write Java program for factorial"  
- Math → "2x + 5 = 15"  
- Reasoning → "Explain Machine Learning"  
- Weather → "Chennai"  
""")


if st.session_state.clear_input:
    query = st.text_area("Enter your query", value="", key="input_box")
    st.session_state.clear_input = False
else:
    query = st.text_area("Enter your query", key="input_box")


if st.button("Run"):
    user_query = st.session_state.input_box

    if user_query.strip():
        with st.spinner("Processing..."):
            if agent == "Weather":
                result = get_weather(user_query)
            else:
                result = run_graph(user_query)

        st.session_state.result = result
        st.session_state.clear_input = True


if st.session_state.result:
    st.subheader("💡 Output")

    res = st.session_state.result

   
    if isinstance(res, dict) and "code" in res:
        st.markdown(f"### 💻 {res.get('language', 'Code').upper()} Code")
        st.code(res["code"])

   
    elif isinstance(res, dict) and "steps" in res:
        st.markdown("### 🧮 Step-by-Step Solution")
        for s in res["steps"]:
            st.write(f"• {s}")

        st.markdown("### ✅ Final Answer")
        st.success(res["answer"])

   
    elif isinstance(res, str) and "Weather Report" in res:
        st.markdown("### 🌦 Weather Report")
        st.success(res)

 
    else:
        st.markdown("### 🧠 Explanation")
        st.write(res)
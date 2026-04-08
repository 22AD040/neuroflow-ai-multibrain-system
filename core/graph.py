from agents.router_agent import router
from agents.code_agent import code_agent
from agents.math_agent import math_agent
from agents.reasoning_agent import reasoning_agent
from tools.weather_tool import get_weather

def run_graph(query):
    route = router(query)

    if route == "code":
        return code_agent(query)
    elif route == "math":
        return math_agent(query)
    elif route == "weather":
        return get_weather(query)
    else:
        return reasoning_agent(query)
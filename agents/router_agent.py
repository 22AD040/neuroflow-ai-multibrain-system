def router(query):
    q = query.lower()

    if any(x in q for x in ["weather", "temperature", "rain"]):
        return "weather"

    elif any(x in q for x in ["code", "python", "java", "c++", "program"]):
        return "code"

    elif any(x in q for x in ["solve", "calculate", "+", "-", "*", "/", "=", "^"]):
        return "math"

    else:
        return "reason"
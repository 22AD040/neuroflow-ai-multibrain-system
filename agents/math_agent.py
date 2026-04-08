from tools.calculator_tool import calculate

def math_agent(query):
    result = calculate(query)

    return {
        "steps": result["steps"],
        "answer": result["answer"]
    }
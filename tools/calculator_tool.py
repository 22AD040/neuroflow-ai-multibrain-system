import sympy as sp
import re

def preprocess(expr):
    expr = expr.lower()
    expr = re.sub(r"what is|solve|calculate|find", "", expr)
    expr = re.sub(r'(\d)([a-z])', r'\1*\2', expr)
    return expr.strip()

def calculate(expr):
    try:
        expr = preprocess(expr)

        if "=" in expr:
            left, right = expr.split("=")

            left_expr = sp.sympify(left)
            right_expr = sp.sympify(right)

            symbol = list(left_expr.free_symbols)[0]

            steps = []
            steps.append(f"{left} = {right}")

            expanded = sp.expand(left_expr)
            coeff = expanded.coeff(symbol)
            constant = expanded - coeff * symbol

            new_right = right_expr - constant
            steps.append(f"{coeff}{symbol} = {new_right}")

            solution = new_right / coeff
            steps.append(f"{symbol} = {new_right} / {coeff}")
            steps.append(f"{symbol} = {solution}")

            return {
                "steps": steps,
                "answer": solution
            }

        result = sp.sympify(expr)

        return {
            "steps": [f"{expr}", f"Result = {result}"],
            "answer": float(result)
        }

    except Exception as e:
        return {
            "steps": [f"Error: {str(e)}"],
            "answer": "❌ Invalid input"
        }
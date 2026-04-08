import sys
import io

def run_python(code):
    try:
        old_stdout = sys.stdout
        sys.stdout = io.StringIO()

        exec(code, {})

        output = sys.stdout.getvalue()
        sys.stdout = old_stdout

        return output if output else "No output"

    except Exception as e:
        return f"❌ Error:\n{str(e)}"
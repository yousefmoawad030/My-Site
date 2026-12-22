import ast

def analyze_code(source_code):
    if not isinstance(source_code, str):
        return {
            "success": False,
            "message": "Invalid input.",
            "error": {
                "type": "InputError",
                "details": "Code must be a string."
            }
        }

    if not source_code.strip():
        return {
            "success": False,
            "message": "Empty input.",
            "error": {
                "type": "InputError",
                "details": "Code cannot be empty."
            }
        }

    try:
        ast.parse(source_code)
        return {
            "success": True,
            "message": "No syntax errors found.",
            "error": None
        }

    except SyntaxError as error:
        return {
            "success": False,
            "message": "Syntax error detected.",
            "error": {
                "type": "SyntaxError",
                "line": error.lineno,
                "column": error.offset,
                "details": error.msg
            }
        }

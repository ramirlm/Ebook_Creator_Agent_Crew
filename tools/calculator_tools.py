"""Calculator tools for performing safe mathematical operations."""

import ast
import operator
from typing import Union
from langchain.tools import tool


class CalculatorTools:
    """Tools for performing mathematical calculations safely."""

    # Supported operators for safe evaluation
    _OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
        ast.FloorDiv: operator.floordiv,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }

    @staticmethod
    def _safe_eval(node: Union[ast.Expression, ast.expr]) -> float:
        """
        Safely evaluate a mathematical expression AST node.

        Args:
            node: AST node to evaluate

        Returns:
            float: Result of the calculation

        Raises:
            ValueError: If the expression contains unsupported operations
            ZeroDivisionError: If division by zero is attempted
        """
        if isinstance(node, ast.Expression):
            return CalculatorTools._safe_eval(node.body)
        elif isinstance(node, ast.Constant):
            return node.value
        elif isinstance(node, ast.Num):  # For Python < 3.8 compatibility
            return node.n
        elif isinstance(node, ast.BinOp):
            left = CalculatorTools._safe_eval(node.left)
            right = CalculatorTools._safe_eval(node.right)
            op_type = type(node.op)
            if op_type not in CalculatorTools._OPERATORS:
                raise ValueError(f"Unsupported operator: {op_type.__name__}")
            return CalculatorTools._OPERATORS[op_type](left, right)
        elif isinstance(node, ast.UnaryOp):
            operand = CalculatorTools._safe_eval(node.operand)
            op_type = type(node.op)
            if op_type not in CalculatorTools._OPERATORS:
                raise ValueError(f"Unsupported operator: {op_type.__name__}")
            return CalculatorTools._OPERATORS[op_type](operand)
        else:
            raise ValueError(f"Unsupported expression type: {type(node).__name__}")

    @tool("Make a calculation")
    def calculate(operation: str) -> str:
        """
        Useful to perform any mathematical calculations safely.

        Supports basic operations: addition (+), subtraction (-),
        multiplication (*), division (/), power (**), modulo (%),
        and floor division (//).

        The input to this tool should be a mathematical expression.
        Examples: `200*7`, `5000/2*10`, `2**8`, `100%7`

        Args:
            operation: Mathematical expression as a string

        Returns:
            str: Result of the calculation or error message
        """
        try:
            # Parse the expression into an AST
            tree = ast.parse(operation, mode='eval')
            # Safely evaluate the expression
            result = CalculatorTools._safe_eval(tree)
            return str(result)
        except SyntaxError:
            return "Error: Invalid syntax in mathematical expression"
        except ZeroDivisionError:
            return "Error: Division by zero"
        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Error: Failed to calculate - {type(e).__name__}: {str(e)}"

import ast
import datetime

class LogicAnalyzer:
    def __init__(self):
        # Data Storage: Supports large amounts of historical analysis data
        self.analysis_history = []

    def run_whitebox_analysis(self, source_code):
        """
        Analyzes code structure, detects sequences/paths, 
        and validates logic flow.
        """
        report = {
            "id": len(self.analysis_history) + 1,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "raw_code": source_code,
            "metrics": {"branches": 0, "loops": 0, "sequences": 0},
            "path_details": [],
            "verdict": "PASS",
            "explanation": ""
        }

        try:
            # Analyze code structure using AST
            tree = ast.parse(source_code)
            
            for node in ast.walk(tree):
                # Detect Decision Points (Paths)
                if isinstance(node, ast.If):
                    report["metrics"]["branches"] += 1
                    report["path_details"].append("Conditional Branch (If/Else) identified.")
                
                # Detect Iteration (Loops)
                elif isinstance(node, (ast.For, ast.While)):
                    report["metrics"]["loops"] += 1
                    report["path_details"].append("Iterative Loop detected.")
                
                # Detect Sequences (Functions/Assignments)
                elif isinstance(node, ast.Assign):
                    report["metrics"]["sequences"] += 1

            # Backend Reasoning: Why is the code valid or problematic?
            if report["metrics"]["branches"] == 0 and report["metrics"]["loops"] == 0:
                report["explanation"] = "Simple linear sequence. Low logic complexity."
            elif report["metrics"]["loops"] > 5:
                report["verdict"] = "RISK"
                report["explanation"] = "High iteration count. Potential for performance bottleneck or infinite loop."
            else:
                report["explanation"] = "Structural logic flow is consistent and mapped correctly."

        except SyntaxError as e:
            report["verdict"] = "FAIL"
            report["explanation"] = f"Invalid Logic: Syntax error detected at line {e.lineno}."
        except Exception as e:
            report["verdict"] = "ERROR"
            report["explanation"] = f"Analysis Interrupted: {str(e)}"

        # Store results for historical viewing
        self.analysis_history.insert(0, report)
        return report

# Initialize a single instance
logic_analyzer = LogicAnalyzer()
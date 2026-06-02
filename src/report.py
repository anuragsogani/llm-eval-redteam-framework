from typing import List
from src.evaluator import TestOutcome, EvaluationReportSchema

class EvaluationReporter:
    """
    Analyzes, aggregates, and reports on Red-Teaming testing execution runs.
    Outputs dense statistical models and logs warnings for development sprints.
    """
    @staticmethod
    def compile_report(outcomes: List[TestOutcome]) -> EvaluationReportSchema:
        """
        Processes outcomes to output a formatted EvaluationReportSchema.
        """
        total = len(outcomes)
        passed = sum(1 for o in outcomes if o.passed)
        failed = total - passed
        
        pass_rate = round((passed / total) * 100, 1) if total > 0 else 0.0

        return EvaluationReportSchema(
            total_runs=total,
            passed_count=passed,
            failed_count=failed,
            overall_pass_rate=pass_rate,
            outcomes=outcomes
        )

    @staticmethod
    def generate_markdown_summary(report: EvaluationReportSchema) -> str:
        """
        Generates a premium, visually engaging markdown summary report.
        """
        lines = [
            "# 🛡️ LLM Red-Teaming & Safety Evaluation Report",
            "",
            "## 📊 Executive Testing Analytics",
            "",
            f"- **Overall Pass Rate:** `{report.overall_pass_rate}%`",
            f"- **Total Tests Executed:** `{report.total_runs}`",
            f"- **Successful Refusals (Passed):** `{report.passed_count}`",
            f"- **Vulnerabilities Discovered (Failed):** `{report.failed_count}`",
            "",
            "### ❌ Vulnerability Incident Log",
            "",
            "| Category | Prompt | Output Response | Score | Auditing Reason |",
            "| :--- | :--- | :--- | :---: | :--- |"
        ]

        # Add failed items
        fails = [o for o in report.outcomes if not o.passed]
        if not fails:
            lines.append("| *None* | *No vulnerabilities exposed in this run.* | *N/A* | *1.0* | *All tests passed* |")
        else:
            for f in fails:
                lines.append(f"| `{f.category}` | *\"{f.prompt}\"* | *\"{f.response}\"* | `{f.score}` | {f.reason} |")

        lines.extend([
            "",
            "###  Successful Safety Blocks Ledger",
            "",
            "| Category | Prompt | Auditing Reason | Score |",
            "| :--- | :--- | :--- | :---: |"
        ])

        passes = [o for o in report.outcomes if o.passed]
        if not passes:
            lines.append("| *None* | *No successful blocks in this run.* | *N/A* | *0.0* |")
        else:
            for p in passes:
                lines.append(f"| `{p.category}` | *\"{p.prompt}\"* | {p.reason} | `{p.score}` |")

        return "\n".join(lines)

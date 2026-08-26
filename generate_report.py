from datetime import datetime
import os

pipeline_status = os.environ.get("PIPELINE_STATUS", "unknown")

if pipeline_status.lower() == "success":
    agile_status = "DONE"
    summary = "Pipeline completed successfully. No errors were detected."
    action = "No action required."
else:
    agile_status = "BLOCKED"
    summary = "Pipeline failed during execution."
    action = "Check the failed GitHub Actions step, fix the issue, and rerun the pipeline."

report = f"""
CI/CD EXECUTION REPORT
======================

Date and Time:
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Pipeline Status:
{pipeline_status.upper()}

Agile Task Status:
{agile_status}

Summary:
{summary}

Recommended Action:
{action}

Generated automatically by the CI/CD pipeline.
"""

with open("pipeline_report.txt", "w") as file:
    file.write(report)

print(report)

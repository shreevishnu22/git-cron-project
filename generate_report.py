from datetime import datetime
import os

status = os.environ.get("PIPELINE_STATUS", "UNKNOWN")

if status == "success":
    task_status = "DONE"
    message = "Pipeline completed successfully. No errors detected."
    action = "No action required."
else:
    task_status = "BLOCKED"
    message = "Pipeline failed. Errors were detected during execution."
    action = "Check the workflow logs, identify the failed step, fix the issue, and rerun the pipeline."

report = f"""
CI/CD EXECUTION REPORT
======================

Date and Time: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

Pipeline Status: {status.upper()}

Agile Task Status: {task_status}

Summary:
{message}

Recommended Action:
{action}

Generated automatically by the CI/CD pipeline.
"""

with open("pipeline_report.txt", "w") as file:
    file.write(report)

print(report)

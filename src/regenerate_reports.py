import asyncio
import json
import sys
import uuid
sys.path.insert(0, '/root/.openclaw/workspace/mcp-audit-pro/src')

from report_generator import ReportGenerator

reporter = ReportGenerator()

# Load existing scan results and regenerate reports with full vulnerability details
with open("/root/.openclaw/workspace/mcp-audit-pro/reports/audit_summary_small.json") as f:
    results = json.load(f)

print("📄 Regenerating reports with full vulnerability details...\n")

for result in results:
    repo_name = result.get("repo", "")
    scan_result = result.get("scan_result", {})
    
    if scan_result.get("status") == "completed":
        summary = scan_result.get("summary", {})
        total = summary.get("total", len(scan_result.get("vulnerabilities", [])))
        
        if total > 0:
            report_html = reporter.generate(result)
            safe_name = repo_name.replace("/", "_")
            report_path = f"/root/.openclaw/workspace/mcp-audit-pro/reports/report_{safe_name}.html"
            with open(report_path, "w") as f:
                f.write(report_html)
            print(f"✅ {repo_name}: {total} vulns → {report_path}")

print("\n🎉 All reports regenerated!")

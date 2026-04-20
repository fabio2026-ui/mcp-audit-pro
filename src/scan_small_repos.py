import asyncio
import json
import sys
import uuid
sys.path.insert(0, '/root/.openclaw/workspace/mcp-audit-pro/src')

from auditor import MCPAuditor
from report_generator import ReportGenerator

async def main():
    auditor = MCPAuditor(guardian_url="http://localhost:8002")
    reporter = ReportGenerator()
    
    # Target smaller MCP servers more likely to have vulnerabilities
    target_repos = [
        "chernistry/bernstein",           # Python, 108 stars
        "star-ga/mind-mem",               # Python, 10 stars
        "lynnlangit/precision-medicine-mcp", # Python, 12 stars
        "zgsm-ai/everything-ai-coding",   # Python, 47 stars
        "ClickDevTech/CELERITY-panel",    # JavaScript, 101 stars
        "shopwareLabs/ai-coding-tools",   # Shell, 22 stars
        "vitas/evidra",                   # Go, 12 stars
    ]
    
    results = []
    print("🔍 Scanning smaller MCP servers for vulnerabilities...\n")
    
    for repo_name in target_repos:
        try:
            unique_email = f"audit+{uuid.uuid4().hex[:8]}@mcp-audit.pro"
            result = await auditor.audit_repo(repo_name, email=unique_email)
            results.append(result)
            
            scan_result = result.get("scan_result", {})
            if scan_result.get("status") == "completed":
                summary = scan_result.get("summary", {})
                total = summary.get("total", 0)
                critical = summary.get("critical", 0)
                high = summary.get("high", 0)
                vulns = scan_result.get("vulnerabilities", [])
                # Fallback if summary.total is missing
                if total == 0:
                    total = len(vulns)
                
                status_emoji = "🔴" if critical > 0 else "🟠" if high > 0 else "🟡" if total > 0 else "✅"
                print(f"{status_emoji} {repo_name}: {total} vulns (Critical: {critical}, High: {high})")
                
                if total > 0:
                    # Generate report for vulnerable repos
                    report_html = reporter.generate(result)
                    safe_name = repo_name.replace("/", "_")
                    report_path = f"/root/.openclaw/workspace/mcp-audit-pro/reports/report_{safe_name}.html"
                    with open(report_path, "w") as f:
                        f.write(report_html)
                    print(f"     📄 Report saved: reports/report_{safe_name}.html")
            else:
                print(f"  ⚠️ {repo_name}: {scan_result.get('status', 'unknown')}")
                
        except Exception as e:
            print(f"  ❌ {repo_name}: {e}")
    
    # Save summary
    summary_path = "/root/.openclaw/workspace/mcp-audit-pro/reports/audit_summary_small.json"
    with open(summary_path, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📊 Scan complete! {len(results)} repos scanned.")
    
    # Count findings
    total_vulns = 0
    critical_found = 0
    high_found = 0
    for r in results:
        scan = r.get("scan_result", {})
        if scan.get("status") == "completed":
            summary = scan.get("summary", scan)
            total_vulns += summary.get("total", 0)
            critical_found += summary.get("critical", 0)
            high_found += summary.get("high", 0)
    
    print(f"🔴 Total Critical: {critical_found}")
    print(f"🟠 Total High: {high_found}")
    print(f"📋 Total All: {total_vulns}")

if __name__ == "__main__":
    asyncio.run(main())

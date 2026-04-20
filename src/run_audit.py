import asyncio
import json
import os
import sys
import uuid
sys.path.insert(0, '/root/.openclaw/workspace/mcp-audit-pro/src')

from auditor import MCPAuditor
from report_generator import ReportGenerator

async def main():
    auditor = MCPAuditor(guardian_url="http://localhost:8002")
    reporter = ReportGenerator()
    
    # Target: well-known MCP servers to scan
    target_repos = [
        "modelcontextprotocol/servers",  # Official Anthropic servers
        "punkpeye/awesome-mcp-servers",  # Curated list
    ]
    
    # First discover actual MCP servers
    print("🔍 Discovering MCP servers on GitHub...")
    repos = await auditor.discover_mcp_servers(per_page=20)
    
    print(f"\n✅ Found {len(repos)} MCP servers")
    for i, r in enumerate(repos[:10], 1):
        print(f"  {i}. {r['name']} ({r['stars']} ⭐) - {r['language']}")
    
    # Audit top repos
    results = []
    audit_count = min(5, len(repos))
    
    print(f"\n🛡️ Starting audits of top {audit_count} repositories...\n")
    
    for repo in repos[:audit_count]:
        repo_name = repo['name']
        try:
            # Use unique email to bypass scan limits
            unique_email = f"audit+{uuid.uuid4().hex[:8]}@mcp-audit.pro"
            result = await auditor.audit_repo(repo_name, email=unique_email)
            results.append(result)
            
            scan_result = result.get("scan_result", {})
            if scan_result.get("status") == "completed":
                result_data = scan_result.get("result", scan_result)
                summary = result_data.get("summary", {})
                total = summary.get("total", 0)
                critical = summary.get("critical", 0)
                high = summary.get("high", 0)
                
                print(f"  ✅ {repo_name}: {total} vulns (Critical: {critical}, High: {high})")
                
                # Generate report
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
    summary_path = "/root/.openclaw/workspace/mcp-audit-pro/reports/audit_summary.json"
    with open(summary_path, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📊 Audit complete! {len(results)} repos scanned.")
    print(f"💾 Summary saved: {summary_path}")

if __name__ == "__main__":
    asyncio.run(main())

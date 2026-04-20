import asyncio
import sys
sys.path.insert(0, '/root/.openclaw/workspace/mcp-audit-pro/src')

from auditor import MCPAuditor
from report_generator import ReportGenerator

# Focus on smaller, community-built MCP servers where vulns are more likely
target_repos = [
    "modelcontextprotocol/servers",  # Official but let's see
    "mcp-use/mcp-use",
    "r-huijts/mcp-server-database",
    "secretive-dev/mcp-testing",
    "anthropics/mcp-server-mysql",
]

async def main():
    auditor = MCPAuditor(guardian_url="http://localhost:8002")
    reporter = ReportGenerator()
    
    print("🛡️ Deep auditing smaller MCP server implementations...\n")
    
    for repo_name in target_repos:
        try:
            result = await auditor.audit_repo(repo_name, email="audit@mcp-audit.pro")
            scan_result = result.get("scan_result", {})
            
            if scan_result.get("status") == "completed":
                result_data = scan_result.get("result", scan_result)
                summary = result_data.get("summary", {})
                total = summary.get("total", 0)
                critical = summary.get("critical", 0)
                high = summary.get("high", 0)
                
                print(f"✅ {repo_name}: {total} vulns (Critical: {critical}, High: {high})")
                
                if total > 0:
                    vulns = result_data.get("vulnerabilities", [])
                    for v in vulns[:3]:
                        print(f"     🔴 {v['name']} (CVSS {v['cvss']})")
                
                report_html = reporter.generate(result)
                safe_name = repo_name.replace("/", "_")
                report_path = f"/root/.openclaw/workspace/mcp-audit-pro/reports/report_{safe_name}.html"
                with open(report_path, "w") as f:
                    f.write(report_html)
            else:
                print(f"⚠️ {repo_name}: {scan_result.get('status', 'unknown')} - {scan_result.get('detail', '')}")
        except Exception as e:
            print(f"❌ {repo_name}: {e}")

if __name__ == "__main__":
    asyncio.run(main())

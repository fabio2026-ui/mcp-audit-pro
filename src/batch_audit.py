import asyncio
import json
import sys
import uuid
sys.path.insert(0, '/root/.openclaw/workspace/mcp-audit-pro/src')

from auditor import MCPAuditor

async def main():
    auditor = MCPAuditor(guardian_url="http://localhost:8002")
    
    print("🔍 Discovering small-to-mid MCP servers on GitHub...")
    
    # Multiple queries to find diverse MCP servers
    queries = [
        "mcp-server stars:10..500",
        "mcp server python stars:5..300",
        "modelcontextprotocol stars:10..1000",
        "mcp typescript stars:10..500",
    ]
    
    all_repos = []
    seen = set()
    
    async with auditor._new_session() as session:
        for query in queries:
            url = "https://api.github.com/search/repositories"
            params = {
                "q": query,
                "sort": "updated",
                "order": "desc",
                "per_page": 15
            }
            async with session.get(url, params=params, headers=auditor.headers) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    for item in data.get("items", []):
                        name = item["full_name"]
                        if name not in seen:
                            seen.add(name)
                            all_repos.append({
                                "name": name,
                                "stars": item["stargazers_count"],
                                "language": item["language"],
                            })
    
    print(f"✅ Found {len(all_repos)} unique repos")
    
    # Audit top 15
    target_count = min(15, len(all_repos))
    results = []
    
    print(f"\n🛡️ Auditing {target_count} repositories...\n")
    
    for repo in all_repos[:target_count]:
        repo_name = repo["name"]
        try:
            unique_email = f"audit+{uuid.uuid4().hex[:8]}@mcp-audit.pro"
            result = await auditor.audit_repo(repo_name, email=unique_email)
            results.append(result)
            
            scan_result = result.get("scan_result", {})
            if scan_result.get("status") == "completed":
                summary = scan_result.get("summary", {})
                total = summary.get("total", len(scan_result.get("vulnerabilities", [])))
                critical = summary.get("critical", 0)
                high = summary.get("high", 0)
                
                status = "🔴" if critical > 0 else "🟠" if high > 0 else "🟡" if total > 0 else "✅"
                print(f"{status} {repo_name}: {total} vulns (C:{critical} H:{high})")
            else:
                print(f"  ⚠️ {repo_name}: {scan_result.get('status', 'unknown')}")
        except Exception as e:
            print(f"  ❌ {repo_name}: {e}")
    
    # Save raw results
    with open("/root/.openclaw/workspace/mcp-audit-pro/reports/batch_audit_15.json", "w") as f:
        json.dump(results, f, indent=2)
    
    # Generate summary stats
    total_scanned = len(results)
    with_vulns = 0
    total_vulns = 0
    critical_total = 0
    high_total = 0
    medium_total = 0
    low_total = 0
    
    for r in results:
        sr = r.get("scan_result", {})
        if sr.get("status") == "completed":
            summary = sr.get("summary", {})
            tv = summary.get("total", len(sr.get("vulnerabilities", [])))
            if tv > 0:
                with_vulns += 1
            total_vulns += tv
            critical_total += summary.get("critical", 0)
            high_total += summary.get("high", 0)
            medium_total += summary.get("medium", 0)
            low_total += summary.get("low", 0)
    
    print(f"\n{'='*50}")
    print(f"📊 BATCH AUDIT SUMMARY")
    print(f"{'='*50}")
    print(f"Total scanned: {total_scanned}")
    print(f"With vulnerabilities: {with_vulns} ({with_vulns/total_scanned*100:.1f}%)")
    print(f"Total findings: {total_vulns}")
    print(f"  🔴 Critical: {critical_total}")
    print(f"  🟠 High: {high_total}")
    print(f"  🟡 Medium: {medium_total}")
    print(f"  🟢 Low: {low_total}")
    print(f"{'='*50}")

if __name__ == "__main__":
    asyncio.run(main())

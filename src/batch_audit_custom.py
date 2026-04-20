import asyncio
import json
import sys
import os
sys.path.insert(0, '/root/.openclaw/workspace/mcp-audit-pro/src')

from auditor import MCPAuditor

async def main():
    auditor = MCPAuditor(guardian_url="http://localhost:8002")
    
    with open('repos_batch5_clean.txt') as f:
        repo_names = [line.strip() for line in f if line.strip()]
    
    print(f"🛡️ Auditing {len(repo_names)} repositories...\n")
    
    results = []
    vuln_count = 0
    
    for name in repo_names:
        print(f"🔍 Auditing {name}...")
        try:
            report = await auditor.audit_repo(name)
            findings = report.get("findings", [])
            
            critical = sum(1 for f in findings if f.get("severity") == "critical")
            high = sum(1 for f in findings if f.get("severity") == "high")
            medium = sum(1 for f in findings if f.get("severity") == "medium")
            total = len(findings)
            
            if total > 0:
                vuln_count += 1
                print(f"🟠 {name}: {total} vulns (C:{critical} H:{high} M:{medium})")
            else:
                print(f"✅ {name}: 0 vulns (C:0 H:0)")
            
            results.append(report)
        except Exception as e:
            print(f"❌ {name}: ERROR - {e}")
    
    # Save results
    os.makedirs("reports", exist_ok=True)
    output_path = f"reports/batch_audit_5.json"
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)
    
    # Summary
    total_repos = len(results)
    total_vulns = sum(len(r.get("findings", [])) for r in results)
    critical_total = sum(sum(1 for f in r.get("findings", []) if f.get("severity") == "critical") for r in results)
    high_total = sum(sum(1 for f in r.get("findings", []) if f.get("severity") == "high") for r in results)
    medium_total = sum(sum(1 for f in r.get("findings", []) if f.get("severity") == "medium") for r in results)
    
    rate = (vuln_count / total_repos * 100) if total_repos else 0
    
    summary = {
        "total_repositories": total_repos,
        "vulnerable_repositories": vuln_count,
        "vulnerability_rate": round(rate, 1),
        "total_findings": total_vulns,
        "critical": critical_total,
        "high": high_total,
        "medium": medium_total,
        "output": output_path,
        "repositories": [
            {
                "name": r["repository"],
                "findings": len(r.get("findings", [])),
                "critical": sum(1 for f in r.get("findings", []) if f.get("severity") == "critical"),
                "high": sum(1 for f in r.get("findings", []) if f.get("severity") == "high"),
                "medium": sum(1 for f in r.get("findings", []) if f.get("severity") == "medium"),
            }
            for r in results
        ]
    }
    
    summary_path = "reports/batch_audit_5_summary.json"
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    
    print(f"\n📊 Summary:")
    print(f"   Repositories: {total_repos}")
    print(f"   Vulnerable: {vuln_count} ({rate:.1f}%)")
    print(f"   Total findings: {total_vulns} (C:{critical_total} H:{high_total} M:{medium_total})")
    print(f"\n💾 Saved to {output_path} and {summary_path}")

if __name__ == "__main__":
    asyncio.run(main())

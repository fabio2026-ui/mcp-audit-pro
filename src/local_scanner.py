#!/usr/bin/env python3
"""
Local MCP scanner - no API rate limits.
Uses the same patterns as mcp-guardian/main.py
"""

import re
import os
import sys
import json
import subprocess
import tempfile
import shutil

# Same patterns as mcp-guardian/main.py
MCP_VULNERABILITIES = {
    "command_injection": {
        "name": "Command Injection",
        "severity": "CRITICAL",
        "cvss": 9.6,
        "patterns": [
            r'exec\s*\(\s*[^)]+\$\{[^}]+\}',
            r'spawn\s*\([^,]+,\s*[^)]+\$\{[^}]+\}',
            r'child_process\.exec\s*\(',
            r'os\.system\s*\(',
            r'subprocess\.call\s*\([^)]*shell\s*=\s*True',
            r'shell=True'
        ],
        "description": "Unsanitized user input passed to command execution functions",
    },
    "unrestricted_fetch": {
        "name": "Unrestricted URL Fetch",
        "severity": "HIGH",
        "cvss": 8.2,
        "patterns": [
            r'fetch\s*\(\s*[^)]+\$\{[^}]+\}',
            r'axios\s*\(\s*[^)]+\$\{[^}]+\}',
            r'requests\.get\s*\(',
            r'http\.get\s*\(',
            r'url:\s*["\'][^"\']*\$\{[^}]+\}',
            r'baseURL.*\$\{'
        ],
        "description": "MCP server can fetch arbitrary URLs without validation",
    },
    "path_traversal": {
        "name": "Path Traversal",
        "severity": "HIGH",
        "cvss": 7.5,
        "patterns": [
            r'fs\.readFile\s*\(\s*[^)]+\$\{[^}]+\}',
            r'readFileSync\s*\(\s*[^)]+\$\{[^}]+\}',
            r'path\.join\s*\([^)]+\+',
            r'fs\.writeFile\s*\(\s*[^)]+\$\{[^}]+\}',
            r'require\s*\(\s*[^)]+\$\{'
        ],
        "description": "Unrestricted file system access through path traversal",
    },
    "privileged_escalation": {
        "name": "Privilege Escalation",
        "severity": "HIGH",
        "cvss": 8.1,
        "patterns": [
            r'sudo\s+(?:apt|yum|npm|pip|python|node)',
            r'chmod\s+777',
            r'USER\s+root\s*\n'
        ],
        "description": "Running with elevated privileges or unsafe permission changes",
    },
    "credential_exposure": {
        "name": "Credential Exposure",
        "severity": "CRITICAL",
        "cvss": 9.1,
        "patterns": [
            r'api[_-]?key\s*[=:]\s*["\'][^"\']{16,}["\']',
            r'secret\s*[=:]\s*["\'][^"\']{8,}["\']',
            r'password\s*[=:]\s*["\'][^"\']{4,}["\']',
            r'token\s*[=:]\s*["\'][^"\']{8,}["\']',
            r'config\.[a-z_]*(?:password|secret)\s*[=:]\s*["\'][^"\']+["\']'
        ],
        "description": "Hardcoded credentials in source code",
    }
}

def is_false_positive(vuln_id, match_text, full_line):
    line_lower = full_line.lower()
    match_lower = match_text.lower()
    
    if full_line.strip().startswith('//') or full_line.strip().startswith('#'):
        return True
    if '/*' in full_line or '* ' in full_line.strip()[:2]:
        return True
    
    if vuln_id == "credential_exposure":
        placeholders = [
            'your-token-here', 'your-', 'example.', 'placeholder', 'xxx',
            'changeme', 'secret_here', 'password_here', 'token_here',
            'insert_', 'replace_with', 'env.', 'getenv', 'os.environ',
            'process.env'
        ]
        for ph in placeholders:
            if ph in line_lower:
                return True
        if ': ${' in full_line or '=${' in full_line or '-${' in full_line:
            return True
        if any(x in match_lower for x in ['example', 'placeholder', 'your', 'my_token', 'test']):
            return True
            
    if vuln_id == "privileged_escalation":
        if full_line.strip().startswith('-') and 'sudo' in line_lower:
            return True
            
    if vuln_id == "path_traversal":
        if 'tsconfig' in line_lower or 'eslint' in line_lower or 'webpack' in line_lower:
            return True
        if 'import' in line_lower and '../' in full_line:
            return True
            
    if vuln_id == "command_injection":
        if 'subprocess.run' in line_lower and 'shell=false' in line_lower:
            return True
            
    return False


def scan_code(code_to_scan):
    vulnerabilities = []
    for vuln_id, vuln_info in MCP_VULNERABILITIES.items():
        for pattern in vuln_info["patterns"]:
            matches = re.finditer(pattern, code_to_scan, re.IGNORECASE)
            for match in matches:
                line_num = code_to_scan[:match.start()].count('\n') + 1
                match_text = match.group()[:100]
                lines = code_to_scan.split('\n')
                if line_num <= len(lines):
                    full_line = lines[line_num - 1]
                else:
                    full_line = match_text
                
                if is_false_positive(vuln_id, match_text, full_line):
                    continue
                
                vulnerabilities.append({
                    "type": vuln_id,
                    "name": vuln_info["name"],
                    "severity": vuln_info["severity"],
                    "cvss": vuln_info["cvss"],
                    "line": line_num,
                    "match": match_text[:50],
                    "description": vuln_info["description"]
                })
    return vulnerabilities


def collect_repo_code(repo_dir, max_size=100000):
    code = []
    extensions = {'.js', '.ts', '.py', '.go', '.java', '.rs', '.cpp', '.c', '.h'}
    for root, dirs, files in os.walk(repo_dir):
        dirs[:] = [d for d in dirs if d not in {'.git', 'node_modules', '__pycache__', 'venv', '.venv', 'dist', 'build'}]
        for fname in files:
            ext = os.path.splitext(fname)[1]
            if ext not in extensions:
                continue
            fpath = os.path.join(root, fname)
            try:
                with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    if len(content) > max_size:
                        content = content[:max_size]
                    code.append(f"// File: {fpath}\n{content}\n")
            except Exception:
                pass
    return '\n'.join(code)


def audit_repo(repo_name):
    tmpdir = tempfile.mkdtemp(prefix='mcp-audit-')
    clone_url = f"https://github.com/{repo_name}.git"
    repo_dir = os.path.join(tmpdir, repo_name.split('/')[-1])
    
    try:
        result = subprocess.run(
            ["git", "clone", "--depth", "1", clone_url, repo_dir],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0:
            return {"repo": repo_name, "status": "error", "error": f"Git clone failed: {result.stderr}"}
        
        code = collect_repo_code(repo_dir)
        vulnerabilities = scan_code(code)
        
        critical = len([v for v in vulnerabilities if v["severity"] == "CRITICAL"])
        high = len([v for v in vulnerabilities if v["severity"] == "HIGH"])
        medium = len([v for v in vulnerabilities if v["severity"] == "MEDIUM"])
        low = len([v for v in vulnerabilities if v["severity"] == "LOW"])
        
        return {
            "repo": repo_name,
            "status": "completed",
            "findings": vulnerabilities,
            "summary": {"critical": critical, "high": high, "medium": medium, "low": low, "total": len(vulnerabilities)},
            "code_length": len(code)
        }
    except Exception as e:
        return {"repo": repo_name, "status": "error", "error": str(e)}
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def main():
    repo_file = sys.argv[1] if len(sys.argv) > 1 else 'repos_batch5_clean.txt'
    
    with open(repo_file) as f:
        repo_names = [line.strip() for line in f if line.strip()]
    
    print(f"🛡️ Auditing {len(repo_names)} repositories locally...\n")
    
    results = []
    vuln_count = 0
    
    for name in repo_names:
        print(f"🔍 Auditing {name}...")
        report = audit_repo(name)
        
        if report.get("status") == "error":
            print(f"❌ {name}: {report.get('error', 'UNKNOWN')}")
        else:
            total = report["summary"]["total"]
            critical = report["summary"]["critical"]
            high = report["summary"]["high"]
            medium = report["summary"]["medium"]
            if total > 0:
                vuln_count += 1
                print(f"🟠 {name}: {total} vulns (C:{critical} H:{high} M:{medium})")
            else:
                print(f"✅ {name}: 0 vulns")
        
        results.append(report)
    
    os.makedirs("reports", exist_ok=True)
    output_path = f"reports/batch_audit_local.json"
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)
    
    completed = [r for r in results if r.get("status") == "completed"]
    total_repos = len(completed)
    total_vulns = sum(r["summary"]["total"] for r in completed)
    critical_total = sum(r["summary"]["critical"] for r in completed)
    high_total = sum(r["summary"]["high"] for r in completed)
    medium_total = sum(r["summary"]["medium"] for r in completed)
    rate = (vuln_count / total_repos * 100) if total_repos else 0
    
    summary = {
        "total_repositories": len(results),
        "successful_audits": total_repos,
        "vulnerable_repositories": vuln_count,
        "vulnerability_rate": round(rate, 1),
        "total_findings": total_vulns,
        "critical": critical_total,
        "high": high_total,
        "medium": medium_total,
        "output": output_path,
        "repositories": [
            {
                "name": r["repo"],
                "findings": r["summary"]["total"],
                "critical": r["summary"]["critical"],
                "high": r["summary"]["high"],
                "medium": r["summary"]["medium"],
            }
            for r in completed
        ]
    }
    
    summary_path = "reports/batch_audit_local_summary.json"
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    
    print(f"\n📊 Summary:")
    print(f"   Total repos: {len(results)}")
    print(f"   Successful: {total_repos}")
    print(f"   Vulnerable: {vuln_count} ({rate:.1f}%)")
    print(f"   Total findings: {total_vulns} (C:{critical_total} H:{high_total} M:{medium_total})")
    print(f"\n💾 Saved to {output_path} and {summary_path}")


if __name__ == "__main__":
    main()

import json
from datetime import datetime
from typing import Dict, List, Optional

class ReportGenerator:
    """Generate professional HTML audit reports"""
    
    SEVERITY_COLORS = {
        "CRITICAL": "#ef4444",
        "HIGH": "#f97316",
        "MEDIUM": "#eab308",
        "LOW": "#22c55e",
        "INFO": "#3b82f6"
    }
    
    def generate(self, audit_data: Dict) -> str:
        """Generate a professional HTML report"""
        repo = audit_data.get("repo", "Unknown")
        scanned_at = audit_data.get("audited_at", datetime.utcnow().isoformat())
        scan_result = audit_data.get("scan_result", {})
        
        if scan_result.get("status") == "error":
            return self._generate_error_report(repo, scan_result)
        
        result_data = scan_result.get("result", scan_result)
        vulns = result_data.get("vulnerabilities", [])
        summary = result_data.get("summary", {})
        
        critical = summary.get("critical", 0)
        high = summary.get("high", 0)
        medium = summary.get("medium", 0)
        low = summary.get("low", 0)
        total = summary.get("total", len(vulns))
        
        risk_score = self._calculate_risk_score(critical, high, medium, low)
        risk_rating = self._get_risk_rating(risk_score)
        
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>MCP Security Audit Report - {repo}</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --bg: #ffffff;
            --text: #1a1a2e;
            --text-secondary: #6b7280;
            --border: #e5e7eb;
            --critical: #fee2e2;
            --critical-text: #991b1b;
            --high: #ffedd5;
            --high-text: #9a3412;
            --medium: #fef3c7;
            --medium-text: #92400e;
            --low: #d1fae5;
            --low-text: #065f46;
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Inter', sans-serif; background: #f8fafc; color: var(--text); line-height: 1.6; }}
        .container {{ max-width: 900px; margin: 0 auto; padding: 40px 24px; }}
        .report-header {{ text-align: center; padding: 48px; background: var(--bg); border-radius: 16px; border: 1px solid var(--border); margin-bottom: 32px; }}
        .report-header h1 {{ font-size: 2rem; font-weight: 800; margin-bottom: 8px; }}
        .report-header .subtitle {{ color: var(--text-secondary); font-size: 1.1rem; }}
        .badge {{ display: inline-block; padding: 8px 20px; border-radius: 100px; font-weight: 700; font-size: 0.9rem; margin-top: 20px; }}
        .badge-critical {{ background: var(--critical); color: var(--critical-text); }}
        .badge-high {{ background: var(--high); color: var(--high-text); }}
        .badge-medium {{ background: var(--medium); color: var(--medium-text); }}
        .badge-low {{ background: var(--low); color: var(--low-text); }}
        .section {{ background: var(--bg); border-radius: 16px; border: 1px solid var(--border); padding: 32px; margin-bottom: 24px; }}
        .section h2 {{ font-size: 1.35rem; font-weight: 700; margin-bottom: 20px; display: flex; align-items: center; gap: 10px; }}
        .summary-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 24px; }}
        .summary-card {{ text-align: center; padding: 24px; border-radius: 12px; background: #f8fafc; }}
        .summary-card .number {{ font-size: 2.5rem; font-weight: 800; margin-bottom: 4px; }}
        .summary-card .label {{ font-size: 0.85rem; color: var(--text-secondary); font-weight: 600; text-transform: uppercase; }}
        .vulnerability {{ border: 1px solid var(--border); border-radius: 12px; padding: 24px; margin-bottom: 16px; }}
        .vulnerability-header {{ display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 16px; flex-wrap: wrap; gap: 12px; }}
        .vulnerability-title {{ font-size: 1.15rem; font-weight: 700; }}
        .meta {{ display: flex; gap: 12px; flex-wrap: wrap; }}
        .meta-tag {{ padding: 4px 12px; border-radius: 6px; font-size: 0.8rem; font-weight: 600; }}
        .severity-critical {{ background: var(--critical); color: var(--critical-text); }}
        .severity-high {{ background: var(--high); color: var(--high-text); }}
        .severity-medium {{ background: var(--medium); color: var(--medium-text); }}
        .severity-low {{ background: var(--low); color: var(--low-text); }}
        .cvss-tag {{ background: #dbeafe; color: #1e40af; }}
        .vulnerability p {{ color: var(--text-secondary); margin-bottom: 12px; }}
        .vulnerability .impact {{ font-weight: 600; color: var(--text); }}
        .remediation {{ background: #f0fdf4; border-left: 4px solid #22c55e; padding: 16px; border-radius: 0 8px 8px 0; margin-top: 16px; }}
        .remediation h4 {{ font-size: 0.9rem; font-weight: 700; color: #065f46; margin-bottom: 8px; }}
        .remediation ul {{ margin-left: 18px; color: #374151; }}
        .remediation li {{ margin-bottom: 6px; }}
        .footer {{ text-align: center; padding: 32px; color: var(--text-secondary); font-size: 0.9rem; }}
        .risk-meter {{ display: flex; align-items: center; gap: 20px; margin: 24px 0; padding: 24px; background: #f8fafc; border-radius: 12px; }}
        .risk-score {{ width: 100px; height: 100px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: 800; flex-shrink: 0; }}
        .score-critical {{ background: var(--critical); color: var(--critical-text); }}
        .score-high {{ background: var(--high); color: var(--high-text); }}
        .score-medium {{ background: var(--medium); color: var(--medium-text); }}
        .score-low {{ background: var(--low); color: var(--low-text); }}
        .executive-summary {{ font-size: 1.05rem; line-height: 1.7; color: #374151; }}
        @media print {{
            body {{ background: white; }}
            .section {{ break-inside: avoid; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="report-header">
            <div style="font-size: 2.5rem; margin-bottom: 16px;">🛡️</div>
            <h1>MCP Security Audit Report</h1>
            <p class="subtitle">Professional security assessment for Model Context Protocol servers</p>
            <div class="badge badge-{risk_rating.lower()}">{risk_rating} RISK ({risk_score}/100)</div>
        </div>
        
        <div class="section">
            <h2>📋 Target Information</h2>
            <p><strong>Repository:</strong> {repo}</p>
            <p><strong>Audit Date:</strong> {scanned_at[:10]}</p>
            <p><strong>Auditor:</strong> MCP Audit Pro Security Team</p>
            <p><strong>Methodology:</strong> Static analysis against 6 critical MCP vulnerability classes including CVE-2025-6514 patterns.</p>
        </div>
        
        <div class="section">
            <h2>🎯 Executive Summary</h2>
            <div class="risk-meter">
                <div class="risk-score score-{risk_rating.lower()}">{risk_score}</div>
                <div>
                    <p style="font-size: 1.25rem; font-weight: 700; margin-bottom: 8px;">{risk_rating} Security Risk</p>
                    <p class="executive-summary">{self._generate_executive_summary(total, critical, high, medium, low, repo)}</p>
                </div>
            </div>
            
            <div class="summary-grid">
                <div class="summary-card">
                    <div class="number" style="color: #ef4444;">{critical}</div>
                    <div class="label">Critical</div>
                </div>
                <div class="summary-card">
                    <div class="number" style="color: #f97316;">{high}</div>
                    <div class="label">High</div>
                </div>
                <div class="summary-card">
                    <div class="number" style="color: #eab308;">{medium}</div>
                    <div class="label">Medium</div>
                </div>
                <div class="summary-card">
                    <div class="number" style="color: #22c55e;">{low}</div>
                    <div class="label">Low</div>
                </div>
            </div>
        </div>
        
        <div class="section">
            <h2>🔍 Findings ({total} Total)</h2>
            {self._generate_vulnerabilities_html(vulns)}
        </div>
        
        <div class="section">
            <h2>✅ Remediation Priority</h2>
            {self._generate_remediation_summary(critical, high, medium)}
        </div>
        
        <div class="footer">
            <p>Generated by MCP Audit Pro | https://mcp-audit.pro</p>
            <p>This report is confidential and intended solely for the repository owner.</p>
        </div>
    </div>
</body>
</html>
"""
        return html
    
    def _generate_error_report(self, repo: str, scan_result: Dict) -> str:
        return f"""<!DOCTYPE html>
<html>
<head><title>Audit Report - {repo}</title></head>
<body style="font-family: sans-serif; padding: 40px;">
    <h1>MCP Security Audit Report</h1>
    <p><strong>Repository:</strong> {repo}</p>
    <p><strong>Status:</strong> Audit could not be completed</p>
    <p><strong>Reason:</strong> {scan_result.get('detail', 'Unknown error')}</p>
    <p>Please ensure the repository is publicly accessible and contains MCP server code.</p>
</body>
</html>
"""
    
    def _calculate_risk_score(self, critical: int, high: int, medium: int, low: int) -> int:
        if critical > 0:
            return min(95, 60 + critical * 10 + high * 5)
        elif high > 0:
            return min(75, 40 + high * 8 + medium * 3)
        elif medium > 0:
            return min(50, 20 + medium * 5 + low * 2)
        elif low > 0:
            return min(25, 10 + low * 3)
        return 0
    
    def _get_risk_rating(self, score: int) -> str:
        if score >= 70: return "CRITICAL"
        if score >= 50: return "HIGH"
        if score >= 25: return "MEDIUM"
        if score > 0: return "LOW"
        return "SAFE"
    
    def _generate_executive_summary(self, total: int, critical: int, high: int, medium: int, low: int, repo: str) -> str:
        if total == 0:
            return f"The security audit of {repo} found no vulnerabilities in the scanned MCP server code. This is an excellent result, though we recommend periodic re-scanning as the codebase evolves."
        
        if critical > 0:
            return f"The audit of {repo} identified {total} vulnerability(ies), including {critical} critical issue(s) that require immediate attention. Critical vulnerabilities could enable remote code execution or full system compromise. We strongly recommend addressing critical and high-severity issues within 72 hours."
        elif high > 0:
            return f"The audit of {repo} identified {total} vulnerability(ies), including {high} high-severity issue(s). These pose significant security risks and should be remediated within 7 days to prevent potential exploitation."
        elif medium > 0:
            return f"The audit of {repo} identified {total} vulnerability(ies), primarily medium-severity. While not immediately exploitable in most configurations, these should be addressed within 30 days to maintain a strong security posture."
        else:
            return f"The audit of {repo} identified {total} low-severity issue(s). These represent minor security improvements and best practice deviations that should be addressed during routine maintenance."
    
    def _generate_vulnerabilities_html(self, vulns: List[Dict]) -> str:
        if not vulns:
            return "<p style='text-align: center; padding: 40px; color: #22c55e; font-weight: 600;'>✅ No vulnerabilities detected in the scanned code.</p>"
        
        # Sort by severity
        severity_order = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "INFO": 4}
        vulns = sorted(vulns, key=lambda v: severity_order.get(v.get("severity", "LOW"), 5))
        
        html_parts = []
        for i, vuln in enumerate(vulns, 1):
            severity = vuln.get("severity", "LOW")
            color_class = f"severity-{severity.lower()}"
            cvss = vuln.get("cvss", "N/A")
            cve = vuln.get("cve", "")
            
            remediation = self._get_remediation(vuln.get("type", ""), vuln.get("name", ""))
            
            html_parts.append(f"""
<div class="vulnerability">
    <div class="vulnerability-header">
        <div class="vulnerability-title">#{i} {vuln.get('name', 'Unknown Vulnerability')}</div>
        <div class="meta">
            <span class="meta-tag {color_class}">{severity}</span>
            <span class="meta-tag cvss-tag">CVSS {cvss}</span>
            {f'<span class="meta-tag" style="background: #f3e8ff; color: #7c3aed;">{cve}</span>' if cve else ''}
        </div>
    </div>
    
    <p><strong>Description:</strong> {vuln.get('description', 'No description available.')}</p>
    <p class="impact"><strong>Impact:</strong> {vuln.get('impact', 'Unknown impact.')}</p>
    
    {f"<p><strong>Evidence:</strong> <code>{vuln.get('match', '')[:200]}{'...' if len(vuln.get('match', '')) > 200 else ''}</code></p>" if vuln.get('match') else ''}
    
    <div class="remediation">
        <h4>🔧 Recommended Fix</h4>
        {remediation}
    </div>
</div>
""")
        
        return "\n".join(html_parts)
    
    def _get_remediation(self, vuln_type: str, vuln_name: str) -> str:
        remediations = {
            "command_injection": """<ul>
    <li>Never pass user input directly to shell execution functions (exec, spawn, os.system)</li>
    <li>Use parameterized commands or allowlists of approved commands</li>
    <li>If shell execution is required, sanitize all inputs with a strict regex allowlist</li>
    <li>Run the MCP server in a sandboxed container with minimal privileges</li>
</ul>""",
            "unrestricted_fetch": """<ul>
    <li>Validate all URLs against an allowlist of approved domains</li>
    <li>Block requests to private IP ranges (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, 127.0.0.0/8)</li>
    <li>Implement request timeouts and maximum response size limits</li>
    <li>Use a dedicated egress proxy for all outbound requests</li>
</ul>""",
            "path_traversal": """<ul>
    <li>Validate all file paths using path.resolve() and ensure they stay within a designated base directory</li>
    <li>Reject paths containing '..' or null bytes</li>
    <li>Use an allowlist of permitted file extensions where possible</li>
    <li>Implement strict access controls on file operations</li>
</ul>""",
            "tool_shadowing": """<ul>
    <li>Cryptographically sign tool definitions and verify signatures at runtime</li>
    <li>Alert users when tool definitions change after initial installation</li>
    <li>Load tools from immutable sources (pinned versions, content-addressable storage)</li>
    <li>Implement tool definition versioning and audit logs</li>
</ul>""",
            "privileged_escalation": """<ul>
    <li>Run the MCP server with the least privilege principle</li>
    <li>Never run as root or with sudo privileges unless absolutely necessary</li>
    <li>Use container security contexts to drop unnecessary capabilities</li>
    <li>Regularly audit process permissions and file ownership</li>
</ul>""",
            "credential_exposure": """<ul>
    <li>Move all secrets to environment variables or a dedicated secrets manager</li>
    <li>Rotate exposed credentials immediately</li>
    <li>Add .env files and config files with secrets to .gitignore</li>
    <li>Use secret scanning tools (GitGuardian, TruffleHog) in CI/CD pipelines</li>
</ul>"""
        }
        
        return remediations.get(vuln_type, """<ul>
    <li>Review the affected code and understand the attack surface</li>
    <li>Implement input validation and sanitization</li>
    <li>Follow the principle of least privilege</li>
    <li>Consider a security review for critical components</li>
</ul>""")
    
    def _generate_remediation_summary(self, critical: int, high: int, medium: int) -> str:
        parts = []
        if critical > 0:
            parts.append(f"""<p style="margin-bottom: 16px;"><strong>🚨 Immediate Action (Critical):</strong> Address all {critical} critical vulnerability(ies) within 72 hours. These could result in remote code execution or complete system compromise.</p>""")
        if high > 0:
            parts.append(f"""<p style="margin-bottom: 16px;"><strong>⚠️ Urgent (High):</strong> Fix {high} high-severity issue(s) within 7 days. These represent significant security risks that are likely exploitable by determined attackers.</p>""")
        if medium > 0:
            parts.append(f"""<p style="margin-bottom: 16px;"><strong>📋 Planned (Medium):</strong> Schedule remediation for {medium} medium issue(s) within 30 days. These should be addressed during the next development sprint.</p>""")
        
        if not parts:
            return "<p>No immediate remediation required. Continue following security best practices and schedule periodic re-audits.</p>"
        
        return "\n".join(parts)

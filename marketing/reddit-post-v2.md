## MCP Security Research: Analysis of Open-Source MCP Servers

I've been analyzing open-source MCP (Model Context Protocol) servers on GitHub to understand the current security posture of the ecosystem.

### Updated Findings (Post False-Positive Fix)

**15 repositories analyzed**
- **46.7% had at least one security issue** (7 out of 15)
- **56 total findings**
- **13 Critical, 35 High, 8 Medium**

### Vulnerability Breakdown

| Type | Count | Description |
|------|-------|-------------|
| Path Traversal | 34 | Unrestricted file system operations |
| Privilege Escalation | 13 | Running with elevated privileges |
| Credential Exposure | 8 | Hardcoded secrets |
| Unrestricted Fetch | 1 | SSRF via arbitrary URL fetching |

### Most Concerning Repositories

- **opentabs-dev/opentabs**: 6 vulns (5 Critical, 1 High)
- **oracle/mcp**: 17 vulns (1 Critical, 16 High)
- **vespo92/OPNSenseMCP**: 14 vulns (12 High)
- **Palm1r/llmcore**: 5 vulns (2 Critical, 3 High)
- **chernistry/bernstein**: 3 vulns (3 Critical)
- **avelino/mcp**: 6 vulns (1 Critical, 3 High)
- **Snowflake-Labs/mcp**: 5 vulns (1 Critical)

### Key Takeaways

1. **Path traversal is the most common issue** - Many MCP servers read/write files without proper path validation
2. **Privilege escalation is prevalent** - Dockerfiles and setup scripts often use sudo unnecessarily
3. **Even big-name repos have issues** - Snowflake and Oracle's official MCP servers had vulnerabilities

### Free Scanner

I built a tool to check your MCP server: https://mcp-audit.pro/scanner

- Client-side only (code never leaves browser)
- Checks 5 vulnerability categories
- Filters false positives (environment variables, placeholders, etc.)

### Professional Audit

For a comprehensive audit with CVSS scoring: https://mcp-audit.pro

- $49 Starter - Basic scan with PDF report
- $149 Professional - Deep analysis with remediation guide

---

*All data from publicly available repositories. No private code was scanned.*

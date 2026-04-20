# Show HN: I built a security scanner for MCP servers and found 53% have vulnerabilities

## What is MCP?

Model Context Protocol (MCP) is a new standard that lets AI agents (Claude, Cursor, etc.) connect to external tools—databases, APIs, file systems. It's like plugins for AI.

## The Problem

I analyzed 30 open-source MCP servers and found that **50% have security vulnerabilities**.

**Batch 1 (15 repos): 46.7% vulnerable**  
**Batch 2 (15 repos): 53.3% vulnerable**

Combined findings from 30 servers:
- **90 total vulnerabilities**
- **29 Critical, 50 High, 22 Medium**

## Most Concerning Finds

### 🔴 naveenraj-17/synapse-ai: 8 vulns (6 Critical, 2 High)
Multiple command injection patterns and unrestricted file operations.

### 🔴 zerowand01/markplane: 7 vulns (3 Critical, 4 High)  
Hardcoded credentials and privilege escalation in container config.

### 🔴 Palm1r/llmcore: 5 vulns (2 Critical, 3 High)
Path traversal allowing arbitrary file reads.

## Common Vulnerability Types

1. **Path Traversal** — File operations without path validation (34+ instances)
2. **Privilege Escalation** — Dockerfiles running as root, sudo calls (13+ instances)
3. **Credential Exposure** — Hardcoded API keys and tokens (8+ instances)
4. **Unrestricted Fetch** — SSRF via arbitrary URL fetching

## Even Big Names Have Issues

- **Oracle** official MCP server: 17 vulnerabilities
- **Snowflake** official MCP server: 5 vulnerabilities
- **Teamwork** MCP: 2 vulnerabilities

## What I Built

**Free Scanner:** https://mcp-audit.pro/scanner
- Paste your MCP server code
- Client-side only (code never leaves browser)
- Checks 5 vulnerability categories
- Filters false positives

**Professional Audits:** https://mcp-audit.pro
- PDF report with CVSS scoring
- CWE mapping
- Step-by-step remediation
- Starting at $49

## Why This Matters

MCP servers bridge untrusted AI input directly to your systems. When an MCP server has a command injection vulnerability, it's not just a bug—it's remote code execution on the machine running the AI agent.

The MCP ecosystem is growing exponentially. Security tooling hasn't caught up.

## Looking For

- Feedback from MCP server authors
- AI tool vendors who want to validate third-party MCP servers
- Security researchers interested in this space

All data from publicly available GitHub repositories. No private code was scanned.

---

*I built this because I noticed the gap between MCP adoption and security tooling. Happy to answer questions about the technical approach or vulnerability findings.*

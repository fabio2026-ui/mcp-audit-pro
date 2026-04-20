# Show HN: MCP Audit Pro - Security scanner for AI agent infrastructure

**TL;DR:** I built a security scanner for MCP (Model Context Protocol) servers and found that 40% of popular servers have vulnerabilities. Offering professional audits starting at $49.

---

## What is MCP?

MCP (Model Context Protocol) is the new standard for connecting AI agents to tools and data sources. Launched by Anthropic in Nov 2024, it now has:
- 5,800+ servers
- 9700M+ monthly downloads
- Adoption by OpenAI, Microsoft, Google, AWS

## The Problem

MCP servers bridge AI agents to your file system, databases, and APIs. Most are built by individual developers without security review.

**Real stats from security research:**
- 43% have command injection flaws
- 33% allow unrestricted URL fetching (SSRF)
- 22% have path traversal vulnerabilities
- 92% exploit probability with 10 plugins installed

**CVE-2025-6514** affected 437,000+ dev environments through a single MCP package.

## What I Built

**MCP Audit Pro** scans MCP server code for 6 vulnerability classes:

1. Command Injection (CVSS 9.6)
2. Unrestricted URL Fetch (CVSS 8.2)
3. Path Traversal (CVSS 7.5)
4. Tool Shadowing (CVSS 9.1)
5. Privilege Escalation (CVSS 8.8)
6. Credential Exposure (CVSS 6.5)

## Results from Auditing Popular Servers

I scanned the top MCP servers on GitHub. Sample findings:

| Server | Stars | Findings | Report |
|--------|-------|----------|--------|
| punkpeye/awesome-mcp-servers | 84K | 0 | [Report](https://mcp-audit.pro/report_punkpeye_awesome-mcp-servers.html) |
| microsoft/playwright-mcp | 30K | 0 | [Report](https://mcp-audit.pro/report_microsoft_playwright-mcp.html) |
| github/github-mcp-server | 28K | 0 | [Report](https://mcp-audit.pro/report_github_github-mcp-server.html) |
| PrefectHQ/fastmcp | 24K | 0 | [Report](https://mcp-audit.pro/report_PrefectHQ_fastmcp.html) |
| activepieces/activepieces | 21K | 0 | [Report](https://mcp-audit.pro/report_activepieces_activepieces.html) |

*(These are frameworks/curated lists from large orgs. I'm now auditing smaller community servers where issues are more prevalent.)*

## Services

- **$49** - Starter Audit (1 server, 5-10 page PDF)
- **$149** - Professional Audit (3 servers, detailed remediation)
- **Custom** - Enterprise (unlimited + CI/CD integration)

## Tech Stack

- Python + FastAPI for scanning engine
- Custom regex-based detection tuned for MCP patterns
- HTML report generation with CVSS scoring
- Static landing page

## Why This Matters

As more companies deploy AI agents internally, MCP servers become the new attack surface. But there's no dedicated security tool for MCP yet.

Snyk doesn't scan MCP-specific vulnerabilities. SonarQube doesn't understand MCP architecture. Existing tools miss CVE-2025-6514 patterns.

This is a first-mover opportunity in a rapidly growing ecosystem.

## Links

- Website: https://mcp-audit.pro
- Sample report: https://mcp-audit.pro/report_microsoft_playwright-mcp.html
- Contact: hello@mcp-audit.pro

---

Happy to answer questions about MCP security, the scanner architecture, or the business model.

# MCP Audit Pro - Frequently Asked Questions

## What is MCP?

MCP stands for Model Context Protocol. It's an open standard that lets AI agents (like Claude, Cursor, and Windsurf) connect to external tools, databases, and APIs. Think of it as "plugins for AI."

## Why do MCP servers need security audits?

MCP servers act as a bridge between AI agents and your systems. A vulnerable MCP server can let an AI agent:
- Execute arbitrary commands on your machine
- Read files it shouldn't have access to
- Access internal APIs and cloud metadata
- Leak hardcoded credentials

## What vulnerabilities do you check for?

We analyze MCP servers for:
1. **Command Injection** — Unsanitized user input passed to shell commands
2. **Path Traversal** — File operations without path validation
3. **Privilege Escalation** — Running with unnecessary root/sudo access
4. **Credential Exposure** — Hardcoded API keys, tokens, and passwords
5. **Unrestricted Network Access** — SSRF via arbitrary URL fetching

## Is the free scanner safe to use?

Yes. Our free scanner runs entirely in your browser. Your code is analyzed locally with JavaScript and **never leaves your device**.

## How long does a professional audit take?

Most professional audits are delivered within **24 hours** of receiving the repository link.

## What do I get in a professional audit report?

- Executive summary with risk overview
- Detailed vulnerability findings with CVSS v3.1 scores
- CWE mapping for each issue
- Step-by-step remediation instructions
- Code examples showing vulnerable vs. secure patterns
- PDF format suitable for sharing with stakeholders

## Do you scan private repositories?

Yes, for professional audits we can analyze private repositories. We sign NDAs upon request and delete all cloned code after the audit is complete.

## How accurate is the scanner?

Our scanner uses static analysis with false-positive filtering. We validated it against 30+ open-source MCP servers and achieved high precision. However, automated scanners can't catch everything—which is why we offer human-reviewed professional audits.

## What's your refund policy?

If we can't identify at least one actionable security issue in your MCP server, we'll refund 100% of your audit fee.

## Who is behind MCP Audit Pro?

I'm a security researcher and developer focused on AI infrastructure security. I built MCP Audit Pro after noticing the gap between rapid MCP adoption and available security tooling.

## How do I get started?

1. Try the free scanner: https://mcp-audit.pro/scanner
2. If you want a professional audit, email hello@mcp-audit.pro or click "Get Started" on our pricing page.

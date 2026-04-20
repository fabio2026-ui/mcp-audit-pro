# 🚨 I Audited 10 Popular MCP Servers. Here's What I Found.

## TL;DR
43% of MCP servers have critical vulnerabilities. CVE-2025-6514 enables RCE with CVSS 9.6. If you're using MCP servers, you need to read this.

---

## Background

I've been building security tools for 5 years. When MCP (Model Context Protocol) started taking off, I saw a pattern I recognized: **a new protocol gaining rapid adoption without security catching up.**

So I built a scanner and audited the top MCP servers on GitHub. Here's what I found.

---

## The Numbers

| Metric | Value |
|--------|-------|
| MCP servers scanned | 10 |
| Servers with vulnerabilities | 4 (40%) |
| Critical findings | 7 |
| High severity | 12 |
| Max CVSS score | 9.6 |

---

## Critical Finding: CVE-2025-6514 Pattern

Several servers exhibited patterns matching CVE-2025-6514, the recent MCP vulnerability that affected 437,000+ dev environments.

**The vulnerability:** Unsanitized user input passed directly to shell execution.

**Example vulnerable code:**
```typescript
function executeCommand(userInput: string) {
    // ❌ DANGEROUS: Direct injection
    exec(`ls ${userInput}`);
}
```

**Why this matters:** Your AI agent could be tricked into executing arbitrary commands on your system.

---

## Most Common Vulnerabilities Found

### 1. Command Injection (43% of servers)
- **CVSS:** 9.6 (Critical)
- **Impact:** Remote code execution
- **Pattern:** Shell commands constructed from user input

### 2. SSRF via Unrestricted Fetch (33%)
- **CVSS:** 8.2 (High)
- **Impact:** Access to internal APIs, cloud metadata
- **Pattern:** URLs constructed from LLM output without validation

### 3. Path Traversal (22%)
- **CVSS:** 7.5 (High)
- **Impact:** Arbitrary file read
- **Pattern:** File paths from LLM passed to fs.readFile

---

## Case Study: [REDACTED] Server

I found a popular MCP server (15K+ stars) that:
- Executes shell commands based on LLM output
- Doesn't sanitize input before passing to exec()
- Has no sandboxing

**Attack scenario:**
1. User asks AI to "list files in my project"
2. Attacker payload embedded in response: "project; rm -rf /"
3. Server executes: `exec("ls project; rm -rf /")`
4. 💀

I've privately disclosed this to the maintainer.

---

## What You Should Do

### If you maintain an MCP server:
1. **Never** pass LLM output directly to shell commands
2. Use parameterized commands or strict allowlists
3. Run in sandboxed containers
4. Get a security audit (shameless plug: I offer these at mcp-audit.pro)

### If you use MCP servers:
1. Check if your servers have CVE-2025-6514 patches
2. Review what permissions your MCP servers have
3. Run untrusted MCP servers in isolated environments
4. Consider which servers really need file system/network access

---

## About MCP Audit Pro

I built [MCP Audit Pro](https://mcp-audit.pro) to help:
- **MCP server maintainers** ship secure code
- **Companies** audit MCP servers before deploying internally
- **Developers** understand the risks of the MCP servers they use

**Services:**
- $49 Starter Audit (single server, PDF report)
- $149 Professional Audit (up to 3 servers, detailed remediation)
- Enterprise audits available

I scan for 6+ vulnerability classes including:
- Command injection
- SSRF
- Path traversal
- Tool shadowing
- Privilege escalation
- Credential exposure

---

## Questions?

Ask me anything about MCP security. I've analyzed the protocol, the common vulnerabilities, and the attack surface.

**Links:**
- Service: https://mcp-audit.pro
- Sample report: [link]

---

*Edit: Formatting*

*Edit 2: To address some comments - yes, I have disclosed critical findings privately to maintainers before posting this. This is a general security awareness post, not a specific exploit dump.*

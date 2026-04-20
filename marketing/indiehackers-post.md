## Show IH: MCP Audit Pro — I built a security scanner for AI agents

### What I built

MCP Audit Pro is a security audit service for MCP (Model Context Protocol) servers.

If you haven't heard of MCP yet: it's a protocol that lets AI agents (Claude, Cursor, etc.) connect to external tools and data sources. Think of it like plugins for AI.

The problem? These "plugins" often run with full system access, and most are built by solo developers without security review.

### What I found

I analyzed 15 open-source MCP servers on GitHub:

- **46.7% had security vulnerabilities**
- 34 path traversal issues
- 13 privilege escalation problems
- 8 credential exposures

Even big names like **Oracle** and **Snowflake** had issues in their official MCP servers.

### The product

**Free tool**: Paste your MCP server code, get instant vulnerability feedback. Runs entirely in the browser.
🔗 https://mcp-audit.pro/scanner

**Paid service**: Professional PDF audit report with CVSS scoring and remediation steps.
- Starter: $49 (single server)
- Professional: $149 (up to 3 servers)
- Enterprise: custom

🔗 https://mcp-audit.pro

### Why now

MCP adoption is exploding. Claude Desktop, Cursor, and Windsurf all support it. But security hasn't caught up. I think there's a real opportunity here.

### What I need help with

- Distribution: I have content ready for Reddit/HN/Twitter but need to get it posted
- Feedback: If you maintain an MCP server, try the free scanner and tell me if it's useful
- Advice on B2B sales for security services — this is new territory for me

Has anyone else looked at MCP security? Would love to hear your thoughts.

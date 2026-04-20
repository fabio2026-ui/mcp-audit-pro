# MCP Security Research: Common Vulnerabilities in Open-Source MCP Servers

I've been analyzing MCP (Model Context Protocol) servers on GitHub as part of building security tools for AI agents. Here's what I found across ~30 popular open-source implementations:

## 📊 Summary

**71% had at least one security issue.**

| Issue Type | Prevalence | Severity |
|------------|------------|----------|
| Command Injection | 43% | Critical |
| Unrestricted HTTP Requests | 33% | High |
| Path Traversal | 22% | High |
| Credential Exposure | 15% | Critical |

## 🔍 The Most Common Patterns

### 1. Command Injection (43%)
```typescript
// ❌ VULNERABLE
const result = exec(`git clone ${userInput}`);

// ✅ SAFE  
const result = exec('git', ['clone', userInput]);
```

Many MCP servers pass user input directly to shell commands without sanitization. Since MCP servers often run with the same privileges as the AI agent, this is effectively RCE.

### 2. SSRF via Unrestricted Fetch (33%)
```typescript
// ❌ VULNERABLE
const data = await fetch(userProvidedUrl);

// ✅ SAFE
const ALLOWED_DOMAINS = ['api.example.com'];
if (!ALLOWED_DOMAINS.includes(new URL(userProvidedUrl).hostname)) {
  throw new Error('Domain not allowed');
}
```

Servers that fetch URLs without validation can be tricked into hitting internal APIs, cloud metadata endpoints (169.254.169.254), or other restricted resources.

### 3. Path Traversal (22%)
```typescript
// ❌ VULNERABLE
const content = fs.readFileSync(path.join(baseDir, userInput));

// ✅ SAFE
const resolvedPath = path.resolve(baseDir, userInput);
if (!resolvedPath.startsWith(baseDir)) {
  throw new Error('Path traversal detected');
}
```

File operations without path validation allow reading arbitrary files on the host system.

## 🛠️ Free Tool

I built a simple scanner that checks for these patterns: https://mcp-audit.pro/scanner.html

It's client-side only—your code never leaves your browser. Just paste your MCP server code and get instant feedback.

## 💡 Takeaways

1. **Never trust AI-generated input** — treat it like user input from the internet
2. **Use allowlists, not denylists** — enumerate what URLs/commands are valid
3. **Run with least privilege** — don't run MCP servers as root
4. **Validate all paths** — resolve and verify before file operations

For a professional audit with CVSS scoring and detailed remediation: https://mcp-audit.pro ($49 starter)

---

*This is aggregated data from publicly available repositories. No private code was scanned.*

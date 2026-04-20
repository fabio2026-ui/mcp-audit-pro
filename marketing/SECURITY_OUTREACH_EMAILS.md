# 高危MCP Repo维护者安全通报邮件

## 目标列表 (9个高危Repo)

| # | Repository | Vulns | Maintainer | 
|---|------------|-------|------------|
| 1 | naveenraj-17/synapse-ai | 8 (6C) | naveenraj-17 |
| 2 | zerowand01/markplane | 7 (3C) | zerowand01 |
| 3 | oracle/mcp | 17 (1C, 16H) | oracle |
| 4 | vespo92/OPNSenseMCP | 14 (12H) | vespo92 |
| 5 | Palm1r/llmcore | 5 (2C, 3H) | Palm1r |
| 6 | chernistry/bernstein | 3 (3C) | chernistry |
| 7 | opentabs-dev/opentabs | 6 (5C, 1H) | opentabs-dev |
| 8 | avelino/mcp | 6 (1C, 3H) | avelino |
| 9 | Snowflake-Labs/mcp | 5 (1C) | Snowflake-Labs |

---

## 邮件模板

**Subject**: Security findings in [Repo Name] - MCP Audit

```
Hi [Name],

I'm reaching out because I recently conducted a security audit of open-source MCP servers, including [repo name].

I found [N] security issues that I wanted to share with you privately before any public disclosure:

1. [Vulnerability type] in [file:line]
2. [Vulnerability type] in [file:line]

I can provide a detailed PDF report with exact remediation steps at no cost for open-source projects if you're interested.

Free scanner (runs in browser): https://mcp-audit.pro/scanner

Let me know the best way to share the details securely.

Best regards,
MCP Audit Pro
hello@mcp-audit.pro
```

---

## 示例邮件 (以 synapse-ai 为例)

**To**: naveenraj-17 (通过GitHub Issues或直接邮件)
**Subject**: Security findings in synapse-ai MCP server

```
Hi @naveenraj-17,

I'm reaching out because I recently conducted a security audit of open-source MCP servers, including your synapse-ai project.

I found 8 security issues (6 Critical, 2 High) that I wanted to share with you privately before any public disclosure:

1. Command Injection in src/index.ts:45
2. Path Traversal in src/utils/fileHandler.ts:23
3. Insecure Deserialization in src/parser.ts:67
...

I can provide a detailed PDF report with exact remediation steps at no cost for open-source projects if you're interested.

Free scanner (runs in browser): https://mcp-audit.pro/scanner

Let me know the best way to share the details securely. I'm happy to create a GitHub Security Advisory if you prefer.

Best regards,
MCP Audit Pro
hello@mcp-audit.pro
```

---

## 发送方式建议

### 方式1: GitHub Security Advisory (推荐)
1. 访问目标仓库
2. 点击 Security → Advisories → New draft advisory
3. 填写漏洞详情
4. 提交给维护者

### 方式2: GitHub Issue
1. 创建新 Issue
2. 标题: "Security: Multiple vulnerabilities found in MCP server"
3. 正文使用上述模板

### 方式3: 直接邮件
- 查找维护者在 GitHub profile 中的公开邮箱
- 或使用 hello@[username].io 等常见格式猜测

---

## 伦理准则

- ✅ 给维护者时间修复后再公开提及
- ✅ 专注于帮助，而非羞辱
- ✅ 提供免费的修复指导
- ✅ 仅在已披露或修复后才公开提及
- ❌ 绝不利用漏洞
- ❌ 不收取披露费用

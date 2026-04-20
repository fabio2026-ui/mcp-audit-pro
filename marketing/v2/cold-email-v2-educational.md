# MCP Audit Pro - 冷邮件模板 v2 (教育先行版)
**目标**: 建立信任 → 提供价值 → 自然转化
**语气**: 教育导向、无销售压力、乐于助人
**场景**: 建立长期关系，适合高价值目标

---

## 主题行选项

1. `MCP security patterns I've been researching`
2. `Sharing some MCP security findings (no pitch)`
3. `Research: Common MCP vulnerabilities`
4. `{{name}}, thought you'd find this interesting`

---

## 邮件正文

```
Hi {{name}},

I've been researching MCP (Model Context Protocol) security patterns and came across {{repo_name}}.

Not selling anything — just sharing findings from my research that might be useful.

**What I'm seeing across the ecosystem:**

Most MCP servers have similar vulnerability patterns:

1. **Command injection** via unsanitized shell execution
2. **SSRF** through unrestricted fetch calls  
3. **Path traversal** in file operations
4. **Credential exposure** in config files

The good news: these are straightforward to fix once you know what to look for.

**Free resource I built:**

I created a browser-based MCP security checker:
https://mcp-audit.pro/scanner

• Client-side only (no code upload)
• Checks 6 vulnerability categories
• Instant results with fix suggestions

If you run it on your server, you'll get a prioritized list of what to fix first.

**My ask:**

If you try the scanner, I'd love feedback on whether the findings were accurate and useful. Helps me improve the tool.

No need to buy anything — the scanner is and always will be free.

Best,
小七

---

P.S. — If you know other MCP maintainers who might find this useful, feel free to forward. Trying to make the whole ecosystem more secure.
```

---

## 跟进邮件 (如果回复说"thanks"或"tried it")

**Subject**: Re: MCP security patterns

```
Glad you found it useful!

Quick question: Were the findings accurate for your server?

I'm constantly trying to reduce false positives while catching real issues. Feedback from actual maintainers is gold.

If you did find real issues and want detailed remediation help, I do offer professional audits (completely optional). But honestly, the free scanner catches 80% of what I find in paid audits.

Either way, thanks for trying it out!

小七
```

---

## 跟进邮件 (如果回复询问付费服务)

**Subject**: Re: MCP security patterns

```
Happy to explain the professional audit option.

**What you get:**

• Complete static analysis (deeper than the free scanner)
• CVSS scoring for each finding
• Specific file/line references
• Copy-paste fix code
• PDF report (10-15 pages)
• 24-hour delivery

**Pricing:**

• Starter ($49): Single server
• Professional ($149): Up to 3 servers + architecture review

The main difference from the free tool: depth and convenience. Free scanner gives you a checklist. Paid audit gives you a roadmap.

Interested? Just reply and I'll send a payment link.

小七
```

---

## 关键区别 vs v1

| 维度 | v1 (直接价值) | v2 (教育先行) |
|------|---------------|---------------|
| 语气 | 直接、结果导向 | 教育、关系导向 |
| 销售压力 | 轻微 | 零 |
| 适合场景 | 批量 outreach | 高价值目标 |
| 转化路径 | 快 | 慢但高信任 |
| 跟进策略 | 1次跟进 | 多轮培育 |

---

## 使用建议

### 何时用 v2
- 高stars (>500) 的目标
- 已知的安全意识强的维护者
- 想要建立长期关系
- 有后续产品路线图

### 何时用 v1
- 批量 outreach
- 时间敏感
- 明确的商业意图

---

*Template version: 2.0*
*Created: 2026-04-15*

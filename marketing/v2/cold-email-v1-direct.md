# MCP Audit Pro - 冷邮件模板 v1 (直接价值版)
**目标**: 快速建立价值 → 引导免费扫描
**语气**: 简洁、专业、无销售压力
**场景**: 第一次接触MCP维护者

---

## 主题行选项

1. `Quick security scan of {{repo_name}}`
2. `Found some issues in {{repo_name}} (free scanner included)`
3. `MCP security check: {{repo_name}}`
4. `{{name}}, quick heads up about {{repo_name}} security`

---

## 邮件正文

```
Hi {{name}},

Came across {{repo_name}} on GitHub — noticed it's gaining traction in the MCP community.

I built a security scanner for MCP servers and ran a quick analysis. Found some issues worth fixing:

{{#findings}}
• {{type}} ({{severity}}): {{brief_description}}
{{/findings}}

{{#has_critical}}
⚠️ The critical/high severity issues should be prioritized — they could allow arbitrary code execution or data access.
{{/has_critical}}

**Free scanner:** https://mcp-audit.pro/scanner

Runs entirely client-side (code never leaves your browser). Takes 10 seconds.

If you want a detailed PDF report with CVSS scoring and step-by-step fixes, I offer professional audits at $49.

Either way, thought you'd want to know. The MCP ecosystem is growing fast but security tooling hasn't caught up yet.

Best,
小七

---

P.S. — If you found this useful, a mention on Twitter/LinkedIn would help spread awareness about MCP security. Trying to make the ecosystem safer for everyone.
```

---

## 变量说明

| 变量 | 来源 | 示例 |
|------|------|------|
| `{{name}}` | GitHub profile or repo owner | "Hi Alex," |
| `{{repo_name}}` | GitHub repo full name | "yourname/mcp-server" |
| `{{findings}}` | Scan result | 3-5 bullet points |
| `{{has_critical}}` | Boolean | Shows warning if critical issues |

---

## 发送策略

### 目标选择
- 筛选: Stars > 50 的MCP服务器
- 排除: 已有安全审计声明的
- 优先: 近期活跃提交 (last 30 days)

### 发送时间
- **最佳**: 周二-周四, 9-11am (维护者时区)
- **避免**: 周一早晨, 周五下午, 周末

### 发送频率
- 每天最多 10封 (避免被标记为spam)
- 使用不同主题行轮换
- 跟踪打开率/回复率

---

## 跟进序列

### 如果无回复 (3天后)
**Subject**: Re: Quick security scan of {{repo_name}}

```
Hi {{name}},

Just following up on my email from Tuesday about security findings in {{repo_name}}.

No pressure — I know维护开源项目很忙.

The free scanner is always available if you want to check yourself: https://mcp-audit.pro/scanner

Best,
小七
```

### 如果仍无回复 (7天后)
不再跟进。标记为"无兴趣"，排除未来 outreach。

### 如果回复 "thanks"
**回复模板**:
```
You're welcome! Let me know if you have questions about any of the findings.

If you end up implementing fixes, I'd love to hear how it went — helps me improve the scanner.

小七
```

### 如果回复询问详情
**回复模板** (引导到付费审计):
```
Happy to help!

For detailed analysis with specific line numbers, CVSS scoring, and remediation code, I offer professional audits at $49.

The report includes:
• Specific file/line for each issue
• CVSS severity scores
• Copy-paste fix examples
• 24-hour delivery

Interested? I can start immediately: https://mcp-audit.pro

小七
```

---

## 法律/伦理边界

### ✅ 可以做
- 扫描公开代码
- 分享 findings 给维护者
- 提供免费工具
- 提供付费服务

### ❌ 绝对不做
- 扫描私有/非公开代码
- 在未授权情况下公开披露漏洞
- 威胁或施压 ("fix this or else")
- 在GitHub开issue作为广告
- 多次跟进无回复的目标

---

## 效果追踪

### KPIs
| 指标 | 目标 | 追踪方式 |
|------|------|----------|
| 打开率 | >40% | 邮件平台像素 |
| 回复率 | >10% | 收件箱计数 |
| 扫描转化率 | >30% | 扫描器日志 |
| 付费转化率 | >5% | Stripe events |

### A/B测试清单
- [ ] 主题行长度 (短 vs 长)
- [ ] 个性化程度 (姓名 vs 无姓名)
- [ ] CTA位置 (开头 vs 结尾)
- [ ] 紧迫性 (CVE引用 vs 无引用)
- [ ] P.S.内容 (社交证明 vs 无P.S.)

---

## 工具集成

### 发送工具
- **推荐**: Instantly.ai / Smartlead / Apollo
- **备选**: 手动 Gmail + Mail merge

### 追踪工具
- **打开追踪**: 邮件平台自带
- **点击追踪**: UTM参数 + Plausible
- **转化追踪**: Stripe webhooks

---

*Template version: 1.0*
*Created: 2026-04-15*

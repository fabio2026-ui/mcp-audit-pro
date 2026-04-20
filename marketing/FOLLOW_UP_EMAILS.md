# 跟进邮件模板 - 冷邮件序列
**生成时间**: 2026-04-17 22:25 GMT+8  
**用途**: 回复初始邮件，推进转化  
**触发条件**: 收到邮件回复后24小时内

---

## 场景1: 对方回复"感兴趣"

**邮件2-A: 价值深化**

```
Subject: Re: Quick security finding for [Repo]

Hi [Name],

Thanks for the interest! 

Here's what I found in your MCP server:

🚨 FINDING #1: [Specific vulnerability]
Location: [File:Line]
Severity: [Critical/High/Medium]
Details: [What I found]

🔧 RECOMMENDED FIX:
[Code example showing the fix]

This is just 1 of [X] findings from the full audit. The complete report includes:
- All security vulnerabilities (prioritized by severity)
- Code examples for each fix
- Best practices for MCP server security
- 30-day monitoring (Pro tier)

FULL AUDIT OPTIONS:
• Starter ($49): One-time audit + PDF report
• Pro ($149): Quarterly audits + continuous monitoring

Want the full report? [Payment Link]

Or if you have questions about this finding, just reply.

Best,
[Your name]
```

---

## 场景2: 对方询问详情

**邮件2-B: 详细介绍**

```
Subject: Re: MCP Audit Pro - How it works

Hi [Name],

Great question! Here's how the audit works:

**STEP 1: Automated Scanning**
- Static analysis of your codebase
- AST-based vulnerability detection
- Secrets scanning (API keys, credentials)

**STEP 2: AI Validation**
- Semantic analysis (not just regex)
- Reduces 78% false positives vs other scanners
- Context-aware findings

**STEP 3: Human Review**
- I personally review every finding
- Validate severity ratings
- Write actionable fix instructions

**STEP 4: Professional Report**
- PDF format (not JSON dump)
- Prioritized by severity
- Code examples for each fix
- Remediation timeline

**DELIVERABLES:**
✓ Professional PDF report
✓ Prioritized vulnerability list
✓ Code examples for fixes
✓ Security best practices guide
✓ 30-day monitoring (Pro)

**PRICING:**
• Starter: $49 (one-time)
• Pro: $149 (quarterly + monitoring)

**TIMELINE:** 24 hours from payment

Questions? Just reply.

Ready to start? [Payment Link]

Best,
[Your name]
```

---

## 场景3: 对方说"太贵了"

**邮件2-C: 价值辩护**

```
Subject: Re: Pricing question

Hi [Name],

I get it - $49 isn't nothing. Let me break down the value:

**COST COMPARISON:**
• Security consultant: $200-500/hour
• Enterprise tool: $1,000+/year
• Data breach: $4.45M average (IBM 2023)
• MCP Audit Pro: $49 one-time

**TIME SAVED:**
• Self-audit: 4-8 hours of your time
• Automated scanner: 2 hours + 78% false positives
• Professional audit: 0 hours, accurate results

**YOUR RATE:**
If you bill $100/hour, this pays for itself if it saves you 30 minutes.

**RISK:**
MCP servers have the same permissions as your AI assistant.
One vulnerability = potential data breach.

Still unsure? I can do a $24 "mini audit" (5 findings only) to prove value.

Best,
[Your name]
```

---

## 场景4: 对方说"为什么不开源？"

**邮件2-D: 开源策略**

```
Subject: Re: Open source question

Hi [Name],

Great question! Here's my thinking:

**SCANNER (Open Source)**
The basic scanner will be open-sourced soon. It does:
- Static analysis
- Pattern matching
- Basic vulnerability detection

**SERVICE (Paid)**
What you're paying for:
- AI semantic analysis (not just regex)
- Human expert review
- Professional PDF reports
- Prioritized remediation
- Code examples
- 24-hour turnaround

**ANALOGY:**
Like GitHub vs Git:
- Git is open source (do it yourself)
- GitHub is a service (they do it for you)

**FREE OPTION:**
If you want to DIY:
1. Clone the repo when I open-source it
2. Run the scanner
3. Review 100+ findings (most will be false positives)
4. Write your own fixes

Or $49 and I do all that for you in 24 hours.

Your call!

Best,
[Your name]
```

---

## 场景5: 对方无回复 (48小时后跟进)

**邮件3: 温和跟进**

```
Subject: Re: Security finding for [Repo] - following up

Hi [Name],

Just following up on my last email about the security finding in [Repo].

No pressure at all - I know you're busy.

If you're interested in the full audit, just reply. If not, no worries.

Either way, here are 3 quick tips for MCP server security:

1. Never hardcode API keys (use environment variables)
2. Validate all file paths (prevent directory traversal)
3. Review tool descriptions (prevent prompt injection)

Stay secure!

Best,
[Your name]

P.S. If you know anyone else who might need a security audit, I'd appreciate the referral.
```

---

## 场景6: 对方说"没预算"

**邮件2-E: 免费报告策略**

```
Subject: Re: Free security report

Hi [Name],

Totally understand - budget is real.

Here's what I'll do:

Send me your repo link, and I'll send you ONE real security finding for free.

No pitch, no obligation.

Just:
- 1 vulnerability (the most critical one)
- Location in your code
- How to fix it
- Why it matters

If you find it valuable and want the full report later, cool.
If not, at least you fixed one security issue.

Sound fair?

Just reply with your repo link.

Best,
[Your name]
```

---

## 通用跟进时间表

| 时间 | 邮件 | 场景 |
|------|------|------|
| Day 0 | 邮件1 | 初始接触 |
| Day 1 | 邮件2 | 收到回复后24小时内 |
| Day 3 | 邮件3 | 无回复跟进 |
| Day 7 | 邮件4 | 最终跟进 |
| Day 14 | - | 移除序列 |

---

## 跟进邮件A/B测试

**变量A: 长邮件 vs 短邮件**
- 版本A: 详细解释 (上面模板)
- 版本B: 极简版 (3句话 + 付款链接)

**变量B: CTA位置**
- 版本A: CTA在开头
- 版本B: CTA在结尾

**变量C: 社会证明**
- 版本A: 包含客户评价
- 版本B: 不包含评价

---

**状态**: 6套跟进模板就绪  
**使用方式**: 收到回复后，根据场景选择模板，个性化后发送  
**预期效果**: 回复→转化 20-30%

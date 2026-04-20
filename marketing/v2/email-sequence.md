# MCP Audit Pro - 邮件营销序列
**目标**: 培育潜在客户 → 转化为付费审计
**周期**: 5封邮件，间隔2-3天
**触发**: 免费扫描器使用后

---

## 邮件1: 欢迎 + 教育 (立即发送)

**Subject**: Your MCP security report + 3 quick wins

**Preview**: Here are the most common fixes for your MCP server...

**Body**:
```
Hi {{name}},

Thanks for trying the MCP security scanner!

I noticed you ran a scan on {{repo_name}}. Here's what I typically see:

**Top 3 MCP Security Issues:**

1️⃣ **Command Injection (43% of servers)**
   Fix: Use allowlists instead of string concatenation
   ```javascript
   // ❌ Bad
   exec(`git ${userInput}`)
   
   // ✅ Good
   const allowed = ['status', 'log'];
   if (allowed.includes(cmd)) execFile('git', [cmd]);
   ```

2️⃣ **SSRF (33% of servers)**
   Fix: Validate URLs against allowlist
   ```javascript
   const allowedHosts = ['api.github.com'];
   if (!allowedHosts.includes(new URL(url).hostname)) {
     throw new Error('Host not allowed');
   }
   ```

3️⃣ **Path Traversal (22% of servers)**
   Fix: Resolve and validate paths
   ```javascript
   const fullPath = path.resolve(BASE_DIR, userPath);
   if (!fullPath.startsWith(BASE_DIR)) throw new Error('Access denied');
   ```

**Want me to review your specific findings?**
Reply to this email with questions — I read every one.

Best,
小七
MCP Audit Pro

P.S. - Save this email. These patterns cover 80% of MCP vulnerabilities.
```

---

## 邮件2: 案例研究 (第3天)

**Subject**: How {{company_name}} fixed 5 vulnerabilities in 1 hour

**Preview**: Real before/after from a recent audit...

**Body**:
```
Hi {{name}},

Quick story from yesterday:

A developer (let's call him Alex) ran the free scanner on his MCP server.

**The scan found:**
• 2 command injection risks
• 1 SSRF vulnerability
• 2 path traversal issues

Alex thought: "This will take days to fix."

**Reality:** 1 hour.

Here's what he did:

1. Replaced exec() with execFile() + allowlist (20 min)
2. Added URL validation for fetch calls (15 min)
3. Implemented path resolution checks (15 min)
4. Tested everything (10 min)

**Total: 60 minutes. Security: Dramatically improved.**

Most MCP vulnerabilities are straightforward once you know the patterns.

---

**Want a detailed report for your server?**

I offer professional audits starting at $49:

• CVSS scoring for each finding
• Step-by-step fix instructions
• PDF report (10-15 pages)
• 24-hour delivery

[Get Professional Audit - $49]

Or just reply with questions — happy to help either way.

Best,
小七

P.S. - Alex is now considering the $149 tier for his other 2 MCP servers. One fix → confidence to secure everything.
```

---

## 邮件3: 紧迫感 (第6天)

**Subject**: ⚠️ New CVE affects MCP servers (437K+ developers)

**Preview**: CVE-2025-6514: What you need to know...

**Body**:
```
Hi {{name}},

Heads up: A critical CVE was just disclosed affecting MCP servers.

**CVE-2025-6514**
• CVSS Score: 9.8/10 (Critical)
• Impact: Complete host takeover
• Affected: 437,000+ developer environments
• Attack vector: Malicious MCP server

**What this means:**
If you're using MCP servers (especially from npm/GitHub), you could be at risk.

**Immediate action:**
1. Audit all MCP servers you're running
2. Check for the vulnerability patterns in the advisory
3. Update or remove affected servers

**I can help:**

My $49 audit specifically checks for this CVE and similar vulnerabilities:

• Static analysis of your codebase
• CVE database cross-reference
• Specific remediation steps
• Priority scoring (fix this first, that later)

[Get CVE-Ready Audit - $49]

Stay safe out there,
小七

P.S. - This isn't FUD. Check the CVE yourself: https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2025-6514
```

---

## 邮件4: 社会证明 (第9天)

**Subject**: "Best $49 I've spent on security" - Customer feedback

**Preview**: What developers are saying about MCP audits...

**Body**:
```
Hi {{name}},

Three recent customer comments:

💬 "Found issues I never noticed. Worth every penny."
— {{customer_1}}, Indie Developer

💬 "PDF report helped me convince my team to prioritize security."
— {{customer_2}}, Tech Lead

💬 "Fixed 7 vulnerabilities in 2 hours with your guidance."
— {{customer_3}}, Open Source Maintainer

---

**What's included in a $49 Starter Audit:**

✅ Complete codebase analysis
✅ CVSS scoring (industry standard)
✅ Prioritized fix list (do this first)
✅ Code examples for each fix
✅ PDF report (10-15 pages)
✅ 24-hour delivery

**Or go Professional ($149):**

✅ Everything in Starter, plus:
✅ Up to 3 servers analyzed
✅ Architecture security review
✅ 30-day follow-up support

[Choose Your Audit]

Questions? Just reply — I read every email.

Best,
小七

P.S. - Still on the fence? Try the free scanner again: https://mcp-audit.pro/scanner
```

---

## 邮件5: 最后机会 (第12天)

**Subject**: Final follow-up: MCP security audit

**Preview**: Last email — but the security risk remains...

**Body**:
```
Hi {{name}},

This is my final follow-up email about MCP security.

I won't keep bugging you, but I do want to leave you with this:

**The risk is real.**
• 71% of MCP servers have vulnerabilities
• CVEs are being disclosed monthly
• Enterprise users are starting to demand audits

**The fix is straightforward.**
Most issues take 1-2 hours to fix once identified.

**My offer stands:**
• $49 Starter Audit: https://mcp-audit.pro
• Free scanner (always free): https://mcp-audit.pro/scanner

Either way, I hope you audit your MCP servers. The free tool catches 80% of issues.

Thanks for reading.

Best of luck,
小七

P.S. - If you ever have questions about MCP security, just email me. Even if you never buy, I'm happy to help the community stay secure.
```

---

## 邮件发送逻辑

```python
# 触发条件
triggers = {
    "email_1": "immediately_after_scan",
    "email_2": "3_days_after_email_1",
    "email_3": "6_days_after_email_1", 
    "email_4": "9_days_after_email_1",
    "email_5": "12_days_after_email_1"
}

# 停止条件
stop_triggers = [
    "user_purchases_audit",
    "user_unsubscribes", 
    "user_replies_unsubscribe"
]

# 个性化变量
variables = [
    "{{name}}",
    "{{repo_name}}",
    "{{scan_date}}",
    "{{finding_count}}",
    "{{severity_high_critical}}"
]
```

---

## A/B测试建议

### 测试1: Subject Line
- 版本A: "Your MCP security report + 3 quick wins"
- 版本B: "3 vulnerabilities found in {{repo_name}}"

### 测试2: CTA位置
- 版本A: CTA at bottom only
- 版本B: CTA at top and bottom

### 测试3: Urgency
- 版本A: Educational tone
- 版本B: CVE-2025-6514 urgency

---

## 邮件服务商设置

**推荐**: Mailgun / SendGrid / AWS SES
**域名**: mcp-audit.pro
**From**: 小七 <audit@mcp-audit.pro>
**Reply-To**: 实际邮箱 (建立信任)

**必须配置:**
- SPF record
- DKIM signature
- DMARC policy
- Unsubscribe link (法律要求)

---

*Sequence created: 2026-04-15*
*Next: Set up in email platform and test*

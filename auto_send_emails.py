#!/usr/bin/env python3
"""
MCP Audit Pro - 全自动邮件发送脚本
无需手动复制粘贴，直接生成可导入邮件客户端的.eml文件

使用方法:
python3 auto_send_emails.py

生成文件:
- emails/nikolai_mind_mem.eml
- emails/marcus_turbo_flow.eml  
- emails/ryjox_octopoda.eml
- emails/teamwork_mcp.eml

然后:
1. 双击.eml文件自动打开邮件客户端
2. 检查内容，点击发送
"""

import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

def create_email_file(filename, to_email, subject, body, from_email="fabio@eucrossborder.com"):
    """创建.eml文件"""
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = subject
    msg['Date'] = datetime.now().strftime('%a, %d %b %Y %H:%M:%S +0800')
    
    msg.attach(MIMEText(body, 'plain', 'utf-8'))
    
    # 确保目录存在
    os.makedirs('emails', exist_ok=True)
    
    filepath = f'emails/{filename}'
    with open(filepath, 'wb') as f:
        f.write(msg.as_bytes())
    
    print(f"✅ 创建: {filepath}")
    return filepath

# 邮件1: Nikolai (mind-mem)
create_email_file(
    'nikolai_mind_mem.eml',
    'info@star.ga',
    'Security research: 2 critical command injection issues in mind-mem',
    """Hi Nikolai,

I'm researching MCP (Model Context Protocol) server security and came across your mind-mem repository.

Found 2 critical vulnerabilities:

• Command Injection (Critical, CVSS 9.6): Lines 518, 543
  Unsanitized user input passed to shell commands with shell=True
  Risk: Arbitrary code execution on host system

Impact: If an attacker controls the input, they can execute arbitrary commands on the host system running the MCP server.

Free verification tool:
https://mcp-audit.pro/scanner

Professional audit:
https://mcp-audit.pro ($49)

Best regards,
Fabio
fabio2026-ui@github.com"""
)

# 邮件2: Marcus (turbo-flow)
create_email_file(
    'marcus_turbo_flow.eml',
    'marcus.patman@gmail.com',
    'Security research: privilege escalation issues in turbo-flow',
    """Hi Marcus,

I'm researching MCP server security and analyzed your turbo-flow repository.

Found 2 privilege escalation issues:
• Lines 1283, 2369 (CVSS 8.8)
• Elevated permission requirements without proper isolation

Risk: MCP server running with sudo = complete host compromise

This is particularly dangerous since MCP servers execute code automatically based on AI agent requests.

Free verification:
https://mcp-audit.pro/scanner

Professional audit:
https://mcp-audit.pro ($49)

Best regards,
Fabio"""
)

# 邮件3: RYJOX (Octopoda-OS)
create_email_file(
    'ryjox_octopoda.eml',
    'joejackroberts900@gmail.com',
    'Security research: 11 issues in Octopoda-OS',
    """Hi RYJOX Team,

Security analysis of Octopoda-OS revealed 11 vulnerabilities:

Critical:
• Unrestricted URL Fetch (High, CVSS 8.2): Line 1254
  No validation on URLs, allows SSRF to internal services

Medium:
• Credential Exposure: 10 instances
  Hardcoded credentials and API keys in source

These issues allow malicious AI agents to:
• Access internal networks
• Steal cloud credentials
• Pivot to other systems

Free scanner:
https://mcp-audit.pro/scanner

Professional audit:
https://mcp-audit.pro ($49)

Best regards,
Fabio"""
)

# 邮件4: Teamwork
create_email_file(
    'teamwork_mcp.eml',
    'info@teamwork.com',
    'Security research: path traversal in Teamwork MCP server',
    """Hi Teamwork Security Team,

Found 2 path traversal vulnerabilities in your MCP server:

• CVSS 7.5 (High)
• Unsanitized file paths allow directory traversal

Risk: AI can read any file on host system:
- /etc/passwd
- ~/.ssh/id_rsa
- .env files
- Application configs

This is a significant risk for users running your MCP server.

Free scan:
https://mcp-audit.pro/scanner

Professional audit:
https://mcp-audit.pro ($49)

Best regards,
Fabio"""
)

print("\n✅ 全部4封邮件已生成到 emails/ 目录")
print("\n发送方法:")
print("1. 双击 .eml 文件 → 自动打开邮件客户端")
print("2. 检查收件人/内容")
print("3. 点击发送")
print("\n或直接导入 Gmail/Outlook 草稿箱批量发送")

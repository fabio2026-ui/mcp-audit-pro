#!/usr/bin/env python3
"""
邮件发送脚本 - 使用系统邮件或SMTP
尝试多种方式发送邮件，直到成功
"""

import smtplib
import subprocess
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# 邮件配置
EMAILS = [
    {
        "to": "info@star.ga",
        "subject": "Security research: 2 critical command injection issues in mind-mem",
        "body": """Hi Nikolai,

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
Security Researcher"""
    },
    {
        "to": "marcus.patman@gmail.com",
        "subject": "Security research: privilege escalation issues in turbo-flow",
        "body": """Hi Marcus,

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
    },
    {
        "to": "joejackroberts900@gmail.com",
        "subject": "Security research: 11 issues in Octopoda-OS",
        "body": """Hi RYJOX Team,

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
    },
    {
        "to": "info@teamwork.com",
        "subject": "Security research: path traversal in Teamwork MCP server",
        "body": """Hi Teamwork Security Team,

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
    }
]

def send_with_sendmail(to, subject, body):
    """尝试使用系统sendmail发送"""
    try:
        msg = MIMEMultipart()
        msg['From'] = 'fabio@eucrossborder.com'
        msg['To'] = to
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        
        # 尝试sendmail
        process = subprocess.Popen(
            ['/usr/sbin/sendmail', '-t'],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        process.communicate(msg.as_bytes())
        
        if process.returncode == 0:
            return True
    except Exception as e:
        print(f"sendmail failed: {e}")
    return False

def send_with_mail(to, subject, body):
    """尝试使用mail命令发送"""
    try:
        process = subprocess.Popen(
            ['mail', '-s', subject, to],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        process.communicate(body.encode())
        
        if process.returncode == 0:
            return True
    except Exception as e:
        print(f"mail command failed: {e}")
    return False

def send_with_smtp(to, subject, body, smtp_host='localhost', smtp_port=25):
    """尝试使用SMTP发送"""
    try:
        msg = MIMEMultipart()
        msg['From'] = 'fabio@eucrossborder.com'
        msg['To'] = to
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        
        server = smtplib.SMTP(smtp_host, smtp_port, timeout=5)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        print(f"SMTP failed: {e}")
    return False

def main():
    print("🚀 Starting Email Send Process")
    print("=" * 50)
    
    success_count = 0
    
    for i, email in enumerate(EMAILS, 1):
        print(f"\n📧 Email {i}/4: {email['to']}")
        sent = False
        
        # 尝试多种发送方式
        if not sent:
            print("  Trying sendmail...")
            sent = send_with_sendmail(email['to'], email['subject'], email['body'])
            if sent:
                print("  ✅ Sent via sendmail")
        
        if not sent:
            print("  Trying mail command...")
            sent = send_with_mail(email['to'], email['subject'], email['body'])
            if sent:
                print("  ✅ Sent via mail command")
        
        if not sent:
            print("  Trying local SMTP...")
            sent = send_with_smtp(email['to'], email['subject'], email['body'])
            if sent:
                print("  ✅ Sent via SMTP")
        
        if sent:
            success_count += 1
        else:
            print("  ❌ All methods failed")
    
    print("\n" + "=" * 50)
    print(f"✅ Successfully sent: {success_count}/4")
    
    if success_count < 4:
        print("\n⚠️  Some emails failed. Alternative:")
        print("  1. Use the .eml files in emails/ directory")
        print("  2. Double-click to open in mail client")
        print("  3. Click send")
    
    return success_count

if __name__ == "__main__":
    main()

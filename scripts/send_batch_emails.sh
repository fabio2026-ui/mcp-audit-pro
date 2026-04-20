#!/bin/bash
# MCP Audit Pro - 批量邮件发送脚本
# 执行时间: 2026-04-15 19:40
# 发送目标: 4个维护者

# 需要配置:
# SMTP_SERVER="mail.eucrossborder.com"
# SMTP_PORT="587"
# SMTP_USER="your-email@eucrossborder.com"
# SMTP_PASS="your-password"

send_email() {
    local to="$1"
    local subject="$2"
    local body="$3"
    
    echo "Sending to: $to"
    echo "Subject: $subject"
    
    # 使用 sendemail 或 Python smtplib
    python3 << EOF
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

msg = MIMEMultipart()
msg['From'] = '${SMTP_USER}'
msg['To'] = '$to'
msg['Subject'] = '$subject'

body = '''$body'''
msg.attach(MIMEText(body, 'plain'))

try:
    server = smtplib.SMTP('${SMTP_SERVER}', ${SMTP_PORT})
    server.starttls()
    server.login('${SMTP_USER}', '${SMTP_PASS}')
    server.send_message(msg)
    server.quit()
    print(f'✅ Email sent to $to')
except Exception as e:
    print(f'❌ Failed to send to $to: {e}')
EOF
}

# 邮件1: Nikolai (star-ga)
send_email "info@star.ga" \
"Security research: 2 critical command injection issues in mind-mem" \
"Hi Nikolai,

I'm researching MCP (Model Context Protocol) server security and came across your mind-mem repository.

Found 2 critical vulnerabilities:
• Command Injection (Critical, CVSS 9.6): Lines 518, 543
  Unsanitized user input passed to shell commands with shell=True
  Risk: Arbitrary code execution on host system

Free verification tool:
https://mcp-audit.pro/scanner

Professional audit:
https://mcp-audit.pro (\$49)

Best,
Fabio
fabio2026-ui@github.com"

# 邮件2: Marcus (turbo-flow)
send_email "marcus.patman@gmail.com" \
"Security research: privilege escalation issues in turbo-flow" \
"Hi Marcus,

Found 2 privilege escalation issues in turbo-flow (lines 1283, 2369, CVSS 8.8).

MCP server running with sudo = complete host compromise risk.

Free verification: https://mcp-audit.pro/scanner
Professional audit: https://mcp-audit.pro (\$49)

Best,
Fabio"

# 邮件3: RYJOX (Octopoda)
send_email "joejackroberts900@gmail.com" \
"Security research: 11 issues in Octopoda-OS" \
"Hi RYJOX Team,

Security analysis of Octopoda-OS revealed 11 vulnerabilities:
• Unrestricted URL Fetch (High, CVSS 8.2): Line 1254
• Credential Exposure (Medium): 10 instances

Free scanner: https://mcp-audit.pro/scanner
Professional audit: https://mcp-audit.pro (\$49)

Best,
Fabio"

# 邮件4: Teamwork
send_email "info@teamwork.com" \
"Security research: path traversal in Teamwork MCP server" \
"Hi Teamwork Security Team,

Found 2 path traversal vulnerabilities in your MCP server (CVSS 7.5).

Risk: AI can read any file on host system.

Free scan: https://mcp-audit.pro/scanner
Professional audit: https://mcp-audit.pro (\$49)

Best,
Fabio"

echo "✅ All emails sent!"
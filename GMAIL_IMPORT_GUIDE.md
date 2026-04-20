# MCP Audit Pro - Gmail 一键导入指南

## 方法一: 通过 Thunderbird 批量导入 (推荐)

### 步骤1: 安装 Thunderbird
1. 下载: https://www.thunderbird.net/
2. 配置你的 Gmail 账号

### 步骤2: 导入邮件草稿
1. 打开 Thunderbird
2. 文件 → 打开已保存的邮件
3. 选择 `emails/` 目录下的4个 .eml 文件
4. 邮件会出现在草稿箱
5. 检查内容后点击发送

---

## 方法二: Python 脚本自动发送 (需Gmail密码)

### 步骤1: 创建发送脚本
```python
# send_via_gmail.py
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# 配置你的Gmail
GMAIL_USER = "your-email@gmail.com"  # 修改这里
GMAIL_PASS = "your-app-password"     # 修改这里 (需要应用专用密码)

def send_email(to, subject, body):
    msg = MIMEMultipart()
    msg['From'] = GMAIL_USER
    msg['To'] = to
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))
    
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(GMAIL_USER, GMAIL_PASS)
    server.send_message(msg)
    server.quit()
    print(f"✅ 已发送给 {to}")

# 邮件内容
emails = [
    {
        "to": "info@star.ga",
        "subject": "Security research: 2 critical command injection issues in mind-mem",
        "body": """Hi Nikolai,

I'm researching MCP (Model Context Protocol) server security and came across your mind-mem repository.

Found 2 critical vulnerabilities:
• Command Injection (Critical, CVSS 9.6): Lines 518, 543
  Unsanitized user input passed to shell commands with shell=True
  Risk: Arbitrary code execution on host system

Free verification tool:
https://mcp-audit.pro/scanner

Professional audit:
https://mcp-audit.pro ($49)

Best regards,
Fabio"""
    },
    # ... 其他3封邮件
]

# 批量发送
for email in emails:
    send_email(email["to"], email["subject"], email["body"])

print("✅ 全部4封邮件已发送!")
```

### 步骤2: 获取Gmail应用专用密码
1. 访问: https://myaccount.google.com/apppasswords
2. 登录你的Gmail
3. 选择应用: "邮件"
4. 选择设备: "其他 (自定义名称)"
5. 输入: "MCP Audit"
6. 复制生成的16位密码
7. 粘贴到脚本中的 `GMAIL_PASS`

### 步骤3: 运行脚本
```bash
pip install secure-smtplib
python3 send_via_gmail.py
```

---

## 方法三: Outlook 批量导入

### 步骤1: 打开 Outlook
1. 文件 → 打开 → Outlook 数据文件
2. 选择 .eml 文件

### 步骤2: 拖拽到草稿箱
1. 将邮件文件拖拽到 Outlook 草稿箱
2. 检查收件人和内容
3. 点击发送

---

## 方法四: 命令行发送 (Linux/Mac)

### 使用 sendmail (需配置)
```bash
# 安装 sendmail
sudo apt-get install sendmail  # Ubuntu/Debian
brew install sendmail          # Mac

# 测试发送
echo "Test body" | mail -s "Test subject" info@star.ga
```

---

## 快速选择

| 方法 | 难度 | 时间 | 推荐度 |
|------|------|------|--------|
| Thunderbird | 低 | 2分钟 | ⭐⭐⭐⭐⭐ |
| Gmail脚本 | 中 | 5分钟 | ⭐⭐⭐⭐ |
| Outlook | 低 | 3分钟 | ⭐⭐⭐⭐ |
| 命令行 | 高 | 10分钟 | ⭐⭐⭐ |

---

**最推荐**: Thunderbird - 双击导入，一键发送

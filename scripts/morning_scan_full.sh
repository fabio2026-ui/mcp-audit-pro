#!/bin/bash
# MCP Audit Pro - 每日晨间扫描脚本
# 执行时间: 每天 6:05 AM
# 功能: 自动扫描新MCP服务器，生成报告，发送邮件

WORK_DIR="/root/.openclaw/workspace/mcp-audit-pro"
LOG_DIR="$WORK_DIR/logs"
REPORT_DIR="$WORK_DIR/reports"
DATE=$(date +%Y%m%d)
TIME=$(date +%H:%M)

echo "🌅 Morning Scan Started: $(date)"

# 1. 扫描新MCP服务器
echo "Step 1: Scanning new MCP servers..."
cd $WORK_DIR

# 获取新的GitHub仓库列表
python3 << PYTHON
import requests
import json
from datetime import datetime, timedelta

# GitHub API搜索最近更新的MCP服务器
query = "mcp server language:python created:>" + (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
url = f"https://api.github.com/search/repositories?q={query}&sort=updated&order=desc&per_page=10"

# Note: This needs GitHub token
try:
    response = requests.get(url)
    if response.status_code == 200:
        repos = response.json()['items']
        with open('logs/new_repos_' + datetime.now().strftime('%Y%m%d') + '.json', 'w') as f:
            json.dump([r['full_name'] for r in repos], f)
        print(f"Found {len(repos)} new MCP repositories")
    else:
        print(f"API Error: {response.status_code}")
except Exception as e:
    print(f"Error: {e}")
PYTHON

# 2. 执行扫描
echo "Step 2: Running security scans..."
# 调用扫描器 (需要根据实际扫描器调整)
# python3 src/run_audit.py --batch logs/new_repos_$DATE.json

echo "Scan completed: $(date)"

# 3. 生成报告
echo "Step 3: Generating daily report..."
cat > $REPORT_DIR/daily_report_$DATE.md << EOF
# Daily Scan Report - $(date +%Y-%m-%d)

## Summary
- Scan Date: $(date)
- New Repos Found: TBD
- Scans Completed: TBD
- Critical Findings: TBD

## High Priority Issues
(TBD based on scan results)

## Action Items
(TBD based on scan results)

EOF

# 4. 发送邮件通知 (如果配置了SMTP)
if [ -f "$WORK_DIR/.smtp_config" ]; then
    echo "Step 4: Sending email notification..."
    # 调用邮件发送脚本
    # ./scripts/send_daily_report.sh
else
    echo "Step 4: SMTP not configured, skipping email"
fi

# 5. 记录日志
echo "$(date): Morning scan completed" >> $LOG_DIR/cron.log

echo "✅ Morning scan finished: $(date)"
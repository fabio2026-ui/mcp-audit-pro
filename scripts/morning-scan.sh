#!/bin/bash
# MCP Audit Pro - 晨间自动扫描脚本
# 运行时间: 每天 6:05 AM
# 功能: 扫描新的MCP服务器，生成报告

set -e

WORK_DIR="/root/.openclaw/workspace/mcp-audit-pro"
LOG_DIR="$WORK_DIR/logs"
REPORT_DIR="$WORK_DIR/auto-scans/batch-$(date +%Y%m%d)"

echo "🔍 MCP Audit Pro - Morning Scan Started"
echo "Time: $(date)"

# 创建目录
mkdir -p "$LOG_DIR"
mkdir -p "$REPORT_DIR"

# 进入工作目录
cd "$WORK_DIR"

# 激活虚拟环境 (如果存在)
if [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

# 运行扫描
echo "Starting batch scan..."
python3 src/run_audit.py --batch --output="$REPORT_DIR" >> "$LOG_DIR/cron-$(date +%Y%m%d).log" 2>&1 || true

# 生成摘要
echo "Generating summary..."
python3 << 'EOF'
import json
import glob
import os
from datetime import datetime

report_dir = "/root/.openclaw/workspace/mcp-audit-pro/auto-scans/batch-" + datetime.now().strftime("%Y%m%d")
log_dir = "/root/.openclaw/workspace/mcp-audit-pro/logs"

# 收集所有扫描结果
results = []
for json_file in glob.glob(f"{report_dir}/*.json"):
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)
            results.append(data)
    except:
        pass

# 生成摘要
summary = {
    "date": datetime.now().isoformat(),
    "total_scanned": len(results),
    "total_findings": sum(r.get("findings_count", 0) for r in results),
    "critical_findings": sum(r.get("critical_count", 0) for r in results),
    "high_findings": sum(r.get("high_count", 0) for r in results),
    "repos": [r.get("repo", "unknown") for r in results]
}

# 保存摘要
with open(f"{report_dir}/summary.json", 'w') as f:
    json.dump(summary, f, indent=2)

print(f"✅ Scan complete: {summary['total_scanned']} repos, {summary['total_findings']} findings")
EOF

# 发送通知 (如果配置了 webhook)
if [ -n "$DISCORD_WEBHOOK_URL" ]; then
    curl -X POST -H "Content-Type: application/json" \
         -d "{\"content\": \"✅ Morning scan complete. Check $REPORT_DIR for results.\"}" \
         "$DISCORD_WEBHOOK_URL" || true
fi

echo "✅ Morning scan finished: $(date)"
echo "Report: $REPORT_DIR"

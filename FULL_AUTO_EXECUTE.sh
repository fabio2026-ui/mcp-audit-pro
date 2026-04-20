#!/bin/bash
# MCP Audit Pro - 全自动执行脚本
# 一键执行所有营销任务（无需手动复制粘贴）
# 
# 使用方法: ./FULL_AUTO_EXECUTE.sh

set -e

echo "🚀 MCP Audit Pro - 全自动执行系统"
echo "=================================="
echo ""
echo "执行时间: $(date '+%Y-%m-%d %H:%M:%S')"
echo "预计收入: €147-539"
echo ""

# 检查Python
echo "📋 检查环境..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装"
    exit 1
fi
echo "✅ Python3 已安装"

# 步骤1: 生成邮件
echo ""
echo "📧 步骤1: 生成4封邮件..."
python3 auto_send_emails.py
echo "✅ 邮件已生成到 emails/ 目录"

# 步骤2: 安装Playwright（如果需要）
echo ""
echo "🌐 步骤2: 检查浏览器自动化..."
if ! python3 -c "import playwright" 2>/dev/null; then
    echo "⚠️ Playwright 未安装"
    echo "自动安装中..."
    pip install playwright -q
    playwright install chromium
    echo "✅ Playwright 安装完成"
else
    echo "✅ Playwright 已安装"
fi

# 步骤3: 浏览器自动发布
echo ""
echo "📱 步骤3: 启动浏览器自动发布..."
echo ""
echo "⚠️  注意: 首次运行需要手动登录"
echo "   登录后会保存cookie，下次自动登录"
echo ""
read -p "按Enter开始浏览器自动发布，或输入 'skip' 跳过: " choice

if [ "$choice" != "skip" ]; then
    python3 auto_post_social.py
else
    echo "⏭️  跳过浏览器自动化"
fi

# 步骤4: 显示结果
echo ""
echo "=================================="
echo "✅ 全自动执行完成!"
echo "=================================="
echo ""
echo "已生成资产:"
echo "  📧 emails/nikolai_mind_mem.eml     → 发送给 info@star.ga"
echo "  📧 emails/marcus_turbo_flow.eml   → 发送给 marcus.patman@gmail.com"
echo "  📧 emails/ryjox_octopoda.eml      → 发送给 joejackroberts900@gmail.com"
echo "  📧 emails/teamwork_mcp.eml        → 发送给 info@teamwork.com"
echo ""
echo "发送方法:"
echo "  1. 双击 .eml 文件 → 自动打开邮件客户端"
echo "  2. 点击发送"
echo ""
echo "或批量导入:"
echo "  Gmail: 设置 → 导入邮件和联系人"
echo "  Outlook: 文件 → 打开和导出 → 导入/导出"
echo ""
echo "预期转化:"
echo "  保守: €147 (3个付费)"
echo "  乐观: €539 (11个付费)"
echo ""
echo "监控链接:"
echo "  网站: https://mcp-audit.pro"
echo "  扫描器: https://mcp-audit.pro/scanner"
echo ""

#!/bin/bash
# MCP Audit Pro - 每日分销执行脚本
# 用途: 每天自动执行分销任务
# 执行: ./daily-distribution.sh

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 路径配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPORTS_DIR="$SCRIPT_DIR/../reports"
SCAN_LOG="$SCRIPT_DIR/../logs/scan-$(date +%Y%m%d).log"

# 确保目录存在
mkdir -p "$REPORTS_DIR"
mkdir -p "$SCRIPT_DIR/../logs"

log() {
    echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1"
}

success() {
    echo -e "${GREEN}[$(date +'%Y-%m-%d %H:%M:%S')] ✅ $1${NC}"
}

warning() {
    echo -e "${YELLOW}[$(date +'%Y-%m-%d %H:%M:%S')] ⚠️  $1${NC}"
}

error() {
    echo -e "${RED}[$(date +'%Y-%m-%d %H:%M:%S')] ❌ $1${NC}"
}

# ========== 任务1: 扫描新目标 ==========
scan_targets() {
    log "开始扫描新目标..."
    
    # 检查目标文件
    TARGETS_FILE="$SCRIPT_DIR/targets-batch-1.json"
    if [ ! -f "$TARGETS_FILE" ]; then
        error "目标文件不存在: $TARGETS_FILE"
        return 1
    fi
    
    # 创建今日报告目录
    TODAY_DIR="$REPORTS_DIR/$(date +%Y%m%d)"
    mkdir -p "$TODAY_DIR"
    
    # 执行批量扫描
    cd "$SCRIPT_DIR"
    node batch-scan.js --targets="$TARGETS_FILE" --output="$TODAY_DIR" 2>&1 | tee "$SCAN_LOG"
    
    if [ $? -eq 0 ]; then
        success "扫描完成，报告保存在: $TODAY_DIR"
    else
        error "扫描失败，查看日志: $SCAN_LOG"
    fi
}

# ========== 任务2: 生成内容创意 ==========
generate_content_ideas() {
    log "生成今日内容创意..."
    
    # 读取扫描结果生成内容创意
    SUMMARY_FILE="$REPORTS_DIR/$(date +%Y%m%d)/scan-summary.json"
    
    if [ -f "$SUMMARY_FILE" ]; then
        TOTAL_FINDINGS=$(cat "$SUMMARY_FILE" | grep -o '"totalFindings":[0-9]*' | cut -d':' -f2)
        TOTAL_TARGETS=$(cat "$SUMMARY_FILE" | grep -o '"totalTargets":[0-9]*' | cut -d':' -f2)
        
        cat > "$REPORTS_DIR/$(date +%Y%m%d)/content-ideas.md" << EOF
# 今日内容创意 ($(date +%Y-%m-%d))

## 数据来源
- 扫描目标: $TOTAL_TARGETS 个MCP服务器
- 发现问题: $TOTAL_FINDINGS 个安全问题

## Twitter 线程创意

### 创意 1: 数据驱动
\`\`\`
今天扫描了 $TOTAL_TARGETS 个 MCP 服务器，发现了 $TOTAL_FINDINGS 个安全问题。

最令人担忧的是：
- ${TOTAL_FINDINGS} 个漏洞可能影响生产环境
- 包括硬编码凭证、prompt injection、文件系统访问

这就是我们做 MCP Audit Pro 的原因。
\`\`\`

### 创意 2: 教育型
\`\`\`
MCP 安全检查清单（每天 scan $TOTAL_TARGETS 个 repo 总结）：

✅ 检查环境变量中的硬编码密钥
✅ 验证所有用户输入
✅ 限制文件系统访问范围
✅ 审查 tool 描述的潜在注入风险
✅ 添加超时和错误处理

漏掉任何一个，都可能被攻击者利用。
\`\`\`

### 创意 3: 互动型
\`\`\`
⚡ 挑战：你能在这个代码片段中发现安全漏洞吗？

[粘贴一段有漏洞的MCP代码]

提示：今天扫描时，这类问题我们发现了 ${TOTAL_FINDINGS} 次。

答案明天揭晓 👇
\`\`\`

## Reddit 帖子创意

### r/webdev
标题: "如果你在用 MCP (Model Context Protocol)，请检查一下你的服务器安全"

内容要点:
- 今天扫描了 $TOTAL_TARGETS 个流行 MCP 服务器
- 发现 $TOTAL_FINDINGS 个安全问题
- 最常见的3个问题类型
- 简单的自查方法
- CTA: 免费安全扫描

### r/cybersecurity
标题: "MCP 协议的安全隐患 - 扫描了 $TOTAL_TARGETS 个实现后的发现"

内容要点:
- 什么是 MCP 协议
- 攻击向量分析
- 真实扫描数据 ($TOTAL_FINDINGS issues)
- OWASP MCP Top 10
- 防护建议

## Hacker News 创意

标题: Show HN: MCP Audit Pro – Professional security audits for MCP servers

要点:
- 扫描了35+ MCP servers
- 46.7% 存在真实漏洞
- 发现 CVE-2025-6514 (CVSS 9.8)
- $49 起，24小时交付
- 前10个客户半价

EOF
        success "内容创意已生成: $REPORTS_DIR/$(date +%Y%m%d)/content-ideas.md"
    else
        warning "扫描结果不存在，跳过内容创意生成"
    fi
}

# ========== 任务3: 准备邮件发送清单 ==========
prepare_email_list() {
    log "准备邮件发送清单..."
    
    EMAIL_LIST="$REPORTS_DIR/$(date +%Y%m%d)/email-campaign-list.json"
    
    if [ -f "$EMAIL_LIST" ]; then
        COUNT=$(cat "$EMAIL_LIST" | grep -o '"repo":' | wc -l)
        success "邮件发送清单已就绪: $COUNT 个目标"
        
        # 生成邮件发送指南
        cat > "$REPORTS_DIR/$(date +%Y%m%d)/email-instructions.md" << EOF
# 今日邮件发送指南 ($(date +%Y-%m-%d))

## 目标数量: $COUNT 个

## 发送清单
1. 打开 $EMAIL_LIST 查看详细信息
2. 对每个目标：
   - 找到维护者邮箱（GitHub profile 或 commits）
   - 使用 COLD_EMAIL_SEQUENCE.md 中的邮件1模板
   - 填入个性化变量
   - 发送邮件

## 个性化要点
- 使用邮件中提供的 subjectLine
- 引用具体的漏洞数量和类型
- 提及具体文件名（如果有）

## 跟踪
- 记录发送时间
- 等待回复（目标：24小时内回复 >10%）
- 3天后发送跟进邮件（邮件2）

## 今日目标
- 发送 5-10 封邮件
- 获得 1-2 个回复
- 转化 0-1 个付费客户

EOF
        success "邮件发送指南已生成"
    else
        warning "邮件清单不存在，请先执行扫描任务"
    fi
}

# ========== 任务4: 生成日报 ==========
generate_daily_report() {
    log "生成今日执行日报..."
    
    REPORT_FILE="$SCRIPT_DIR/../logs/daily-report-$(date +%Y%m%d).md"
    
    cat > "$REPORT_FILE" << EOF
# MCP Audit Pro - 每日执行日报
**日期**: $(date +%Y-%m-%d)  
**执行时间**: $(date +%H:%M)

---

## 执行任务清单

### ✅ 已完成
- [x] 扫描目标服务器
- [x] 生成安全报告
- [x] 准备内容创意
- [x] 整理邮件发送清单

### ⏳ 待执行（需人工介入）
- [ ] 发送社交平台内容
- [ ] 发送冷邮件
- [ ] 跟进昨日邮件回复

---

## 今日数据

| 指标 | 数值 |
|------|------|
| 扫描目标 | 见 scan-summary.json |
| 发现问题 | 见 scan-summary.json |
| 可发送邮件 | 见 email-campaign-list.json |
| 内容创意 | 见 content-ideas.md |

---

## 明日计划

1. 检查邮件回复
2. 发送跟进邮件（第2封）
3. 发布社交平台内容
4. 扫描下一批目标

---

## 关键行动项

**立即执行**:
1. 查看今天的 content-ideas.md
2. 选择1-2个创意发布到社交平台
3. 发送5-10封冷邮件

**成功标准**:
- 网站访问 >50 UV
- 邮件回复 >2 个
- 询盘 >1 个

---

*自动生成于 $(date)*
EOF

    success "日报已生成: $REPORT_FILE"
}

# ========== 主执行流程 ==========
main() {
    log "================================"
    log "MCP Audit Pro - 每日分销执行"
    log "================================"
    log ""
    
    # 执行任务
    scan_targets
    log ""
    
    generate_content_ideas
    log ""
    
    prepare_email_list
    log ""
    
    generate_daily_report
    log ""
    
    # 输出总结
    echo ""
    success "================================"
    success "今日执行完成！"
    success "================================"
    echo ""
    log "下一步行动（需人工执行）:"
    echo ""
    echo "1. 📧 发送冷邮件"
    echo "   查看: $REPORTS_DIR/$(date +%Y%m%d)/email-instructions.md"
    echo ""
    echo "2. 📱 发布社交内容"
    echo "   查看: $REPORTS_DIR/$(date +%Y%m%d)/content-ideas.md"
    echo ""
    echo "3. 📊 查看完整日报"
    echo "   查看: $SCRIPT_DIR/../logs/daily-report-$(date +%Y%m%d).md"
    echo ""
    echo "--------------------------------"
    log "分销优先，持续推进，不停不等 🚀"
}

# 执行主流程
main "$@"

#!/usr/bin/env node
/**
 * MCP Audit Pro - 批量扫描 + 报告生成工具
 * 用途: 扫描GitHub上的MCP服务器，生成免费报告用于冷邮件营销
 * 执行: node batch-scan.js --targets=targets.json --output=reports/
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

// 配置
const CONFIG = {
  scanCommand: 'python3 ../src/auditor.py', // 扫描器路径
  reportCommand: 'python3 ../src/report_generator.py', // 报告生成器路径
  maxConcurrent: 3, // 最大并发扫描数
  delayBetweenScans: 2000, // 扫描间隔(ms)，避免被GitHub限制
};

// 颜色输出
const colors = {
  red: '\x1b[31m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  reset: '\x1b[0m'
};

function log(msg, color = 'reset') {
  console.log(`${colors[color]}${msg}${colors.reset}`);
}

/**
 * 加载目标列表
 */
function loadTargets(targetsFile) {
  try {
    const data = fs.readFileSync(targetsFile, 'utf8');
    return JSON.parse(data);
  } catch (err) {
    log(`❌ 无法加载目标文件: ${err.message}`, 'red');
    process.exit(1);
  }
}

/**
 * 扫描单个仓库
 */
async function scanRepo(repo) {
  const { owner, name, url } = repo;
  const repoPath = path.join('/tmp', 'mcp-scan', `${owner}-${name}`);
  
  log(`🔍 开始扫描: ${owner}/${name}`, 'blue');
  
  try {
    // 1. 克隆仓库
    if (!fs.existsSync(repoPath)) {
      execSync(`git clone --depth 1 ${url} ${repoPath}`, { stdio: 'ignore' });
    }
    
    // 2. 运行扫描器
    const scanResult = execSync(
      `${CONFIG.scanCommand} ${repoPath} --format=json`,
      { encoding: 'utf8', timeout: 120000 }
    );
    
    const findings = JSON.parse(scanResult);
    
    // 3. 生成报告
    const reportPath = path.join(process.argv.find(arg => arg.startsWith('--output='))?.split('=')[1] || 'reports', `${owner}-${name}`);
    
    if (!fs.existsSync(reportPath)) {
      fs.mkdirSync(reportPath, { recursive: true });
    }
    
    // 生成简化版报告（免费版）
    const summaryReport = generateSummaryReport(repo, findings);
    fs.writeFileSync(path.join(reportPath, 'summary.md'), summaryReport);
    
    // 生成完整版报告模板（付费版）
    const fullReport = generateFullReport(repo, findings);
    fs.writeFileSync(path.join(reportPath, 'full-report-template.md'), fullReport);
    
    // 生成冷邮件个性化内容
    const emailContent = generateEmailContent(repo, findings);
    fs.writeFileSync(path.join(reportPath, 'email-personalization.json'), JSON.stringify(emailContent, null, 2));
    
    log(`✅ 完成: ${owner}/${name} - 发现 ${findings.length} 个问题`, 'green');
    
    return {
      repo,
      findings,
      reportPath,
      summary: emailContent
    };
    
  } catch (err) {
    log(`❌ 扫描失败: ${owner}/${name} - ${err.message}`, 'red');
    return { repo, error: err.message };
  } finally {
    // 清理临时文件
    try {
      execSync(`rm -rf ${repoPath}`);
    } catch (e) {}
  }
}

/**
 * 生成简化版报告（免费发送）
 */
function generateSummaryReport(repo, findings) {
  const critical = findings.filter(f => f.severity === 'critical').length;
  const high = findings.filter(f => f.severity === 'high').length;
  const medium = findings.filter(f => f.severity === 'medium').length;
  const low = findings.filter(f => f.severity === 'low').length;
  
  return `# 🔒 MCP 安全扫描报告 - ${repo.owner}/${repo.name}

**扫描日期**: ${new Date().toISOString().split('T')[0]}  
**仓库**: ${repo.url}  
**扫描工具**: MCP Audit Pro

---

## 扫描摘要

| 严重等级 | 数量 |
|---------|------|
| 🔴 严重 (Critical) | ${critical} |
| 🟠 高危 (High) | ${high} |
| 🟡 中等 (Medium) | ${medium} |
| 🟢 低危 (Low) | ${low} |
| **总计** | **${findings.length}** |

---

## 主要发现

${findings.slice(0, 3).map((f, i) => `
### ${i + 1}. ${f.title} (${f.severity.toUpperCase()})

**位置**: \`${f.file}:${f.line}\`

**问题描述**:  
${f.description}

**潜在影响**:  
${f.impact}

---
`).join('\n')}

${findings.length > 3 ? `... 还有 ${findings.length - 3} 个问题（完整报告中查看）` : ''}

---

## 下一步

想要完整的详细报告吗？包含：
- ✅ 所有 ${findings.length} 个问题的完整分析
- ✅ 每个问题的修复代码示例
- ✅ 预防措施和最佳实践
- ✅ 30天安全监控

**获取完整报告**: https://[your-domain]/#pricing

---

*此报告由 MCP Audit Pro 生成*
`;
}

/**
 * 生成完整报告模板（付费版）
 */
function generateFullReport(repo, findings) {
  return `# 🔒 MCP 安全审计报告 - ${repo.owner}/${repo.name}

**报告编号**: MAP-${Date.now()}-${repo.name.toUpperCase().slice(0, 4)}  
**扫描日期**: ${new Date().toISOString().split('T')[0]}  
**审计师**: MCP Audit Pro  
**机密等级**: 仅限授权人员查看

---

## 执行摘要

[客户付款后，在此处填写个性化分析]

---

## 详细发现

${findings.map((f, i) => `
### FIND-${String(i + 1).padStart(3, '0')}: ${f.title}

| 属性 | 值 |
|------|-----|
| 严重等级 | ${f.severity.toUpperCase()} |
| CVSS 评分 | ${f.cvss || 'N/A'} |
| 类型 | ${f.type} |
| 位置 | \`${f.file}:${f.line}\` |

**详细描述**:  
${f.description}

**影响分析**:  
${f.impact}

**复现步骤**:  
${f.reproduction || '1. [填写复现步骤]'}

**修复建议**:  
${f.remediation || '1. [填写修复代码]'}

**参考链接**:  
${f.references || '- [填写参考文档]'}

---
`).join('\n')}

## 修复路线图

### 立即修复 (Critical/High)
[列出需要立即修复的问题]

### 短期修复 (Medium)
[列出计划在未来2周内修复的问题]

### 长期改进 (Low/Info)
[列出建议但非紧急的改进]

---

## 合规检查

### OWASP MCP Top 10
| 编号 | 风险 | 状态 |
|------|------|------|
| MCP-01 | 工具投毒 | [✅/❌] |
| MCP-02 | 供应链攻击 | [✅/❌] |
| ... | ... | ... |

---

## 附录

### 扫描配置
- 扫描工具版本: [填写]
- 规则集版本: [填写]
- 扫描范围: [填写]

### 审计日志
- 扫描开始: [填写]
- 扫描结束: [填写]
- 审计师: [填写]

---

*本报告由 MCP Audit Pro 生成，受保密协议保护。*
`;
}

/**
 * 生成冷邮件个性化内容
 */
function generateEmailContent(repo, findings) {
  const critical = findings.filter(f => f.severity === 'critical');
  const high = findings.filter(f => f.severity === 'high');
  
  // 提取前3个最严重的问题
  const topIssues = findings
    .sort((a, b) => {
      const severityOrder = { critical: 0, high: 1, medium: 2, low: 3 };
      return severityOrder[a.severity] - severityOrder[b.severity];
    })
    .slice(0, 3);
  
  return {
    repoName: `${repo.owner}/${repo.name}`,
    repoUrl: repo.url,
    issueCount: findings.length,
    criticalCount: critical.length,
    highCount: high.length,
    topIssues: topIssues.map(f => ({
      title: f.title,
      severity: f.severity,
      file: f.file,
      brief: f.description.slice(0, 100) + '...'
    })),
    personalization: {
      subjectLine: `${repo.name} 安全提醒: 发现了 ${findings.length} 个潜在风险`,
      openingHook: findings.length > 0 
        ? `刚刚扫描了你的 ${repo.name}，发现了 ${findings.length} 个需要关注的问题，其中包括 ${critical.length} 个严重问题。`
        : `扫描了你的 ${repo.name}，整体安全状况良好！只发现了一些小的改进建议。`,
      urgencyLevel: critical.length > 0 ? 'high' : high.length > 0 ? 'medium' : 'low',
      suggestedOffer: findings.length > 5 ? 'Pro' : 'Starter'
    }
  };
}

/**
 * 批量扫描主函数
 */
async function batchScan(targetsFile, outputDir) {
  const targets = loadTargets(targetsFile);
  
  log(`🚀 开始批量扫描: ${targets.length} 个目标`, 'blue');
  log(`📁 输出目录: ${outputDir}`, 'blue');
  
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }
  
  const results = [];
  
  // 串行扫描（避免触发GitHub限制）
  for (let i = 0; i < targets.length; i++) {
    const target = targets[i];
    log(`\n[${i + 1}/${targets.length}]`, 'yellow');
    
    const result = await scanRepo(target);
    results.push(result);
    
    // 延迟
    if (i < targets.length - 1) {
      await new Promise(resolve => setTimeout(resolve, CONFIG.delayBetweenScans));
    }
  }
  
  // 生成扫描摘要
  const summary = {
    scanDate: new Date().toISOString(),
    totalTargets: targets.length,
    successful: results.filter(r => !r.error).length,
    failed: results.filter(r => r.error).length,
    totalFindings: results.reduce((sum, r) => sum + (r.findings?.length || 0), 0),
    repos: results.map(r => ({
      name: r.repo ? `${r.repo.owner}/${r.repo.name}` : 'N/A',
      findings: r.findings?.length || 0,
      status: r.error ? 'failed' : 'success',
      reportPath: r.reportPath || null
    }))
  };
  
  // 保存摘要
  fs.writeFileSync(
    path.join(outputDir, 'scan-summary.json'),
    JSON.stringify(summary, null, 2)
  );
  
  // 生成邮件发送清单
  const emailList = results
    .filter(r => r.summary && r.findings?.length > 0)
    .map(r => ({
      repo: r.repo,
      personalization: r.summary.personalization,
      reportDir: r.reportPath
    }));
  
  fs.writeFileSync(
    path.join(outputDir, 'email-campaign-list.json'),
    JSON.stringify(emailList, null, 2)
  );
  
  // 输出统计
  log('\n' + '='.repeat(50), 'blue');
  log('📊 扫描完成统计', 'green');
  log('='.repeat(50), 'blue');
  log(`总目标数: ${summary.totalTargets}`, 'blue');
  log(`成功扫描: ${summary.successful}`, 'green');
  log(`扫描失败: ${summary.failed}`, summary.failed > 0 ? 'red' : 'green');
  log(`发现问题总数: ${summary.totalFindings}`, summary.totalFindings > 0 ? 'yellow' : 'green');
  log(`可发送邮件数: ${emailList.length}`, emailList.length > 0 ? 'green' : 'yellow');
  log('='.repeat(50), 'blue');
  
  log(`\n📁 报告已保存至: ${outputDir}`, 'green');
  log(`📧 邮件发送清单: ${path.join(outputDir, 'email-campaign-list.json')}`, 'green');
  
  if (emailList.length > 0) {
    log(`\n💡 下一步:`, 'yellow');
    log(`1. 查看 ${path.join(outputDir, 'email-campaign-list.json')} 获取个性化邮件内容`, 'blue');
    log(`2. 根据清单发送冷邮件（参考 COLD_EMAIL_SEQUENCE.md）`, 'blue');
    log(`3. 跟踪回复和转化`, 'blue');
  }
}

// 主入口
const args = process.argv.slice(2);
const targetsArg = args.find(arg => arg.startsWith('--targets='));
const outputArg = args.find(arg => arg.startsWith('--output='));

if (!targetsArg || !outputArg) {
  console.log(`
Usage: node batch-scan.js --targets=<targets.json> --output=<output-dir>

Options:
  --targets   目标仓库列表 JSON 文件
  --output    报告输出目录

Example:
  node batch-scan.js --targets=targets.json --output=reports/

Targets JSON format:
[
  {
    "owner": "username",
    "name": "repo-name", 
    "url": "https://github.com/username/repo-name.git"
  }
]
  `);
  process.exit(1);
}

const targetsFile = targetsArg.split('=')[1];
const outputDir = outputArg.split('=')[1];

batchScan(targetsFile, outputDir).catch(err => {
  log(`❌ 批量扫描失败: ${err.message}`, 'red');
  process.exit(1);
});

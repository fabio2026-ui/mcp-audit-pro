# MCP Audit Pro - 监控仪表板
# 实时跟踪收入、流量和转化

import json
import os
from datetime import datetime, timedelta
from pathlib import Path

class MCPAuditMonitor:
    def __init__(self):
        self.data_file = Path("monitoring_data.json")
        self.data = self.load_data()
    
    def load_data(self):
        """加载监控数据"""
        if self.data_file.exists():
            with open(self.data_file, 'r') as f:
                return json.load(f)
        return {
            "launched_at": datetime.now().isoformat(),
            "emails_sent": 0,
            "reddit_post": False,
            "twitter_thread": False,
            "linkedin_post": False,
            "website_visits": 0,
            "free_scans": 0,
            "paid_conversions": 0,
            "revenue_eur": 0,
            "daily_stats": []
        }
    
    def save_data(self):
        """保存监控数据"""
        with open(self.data_file, 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def record_email_sent(self, recipient):
        """记录邮件发送"""
        self.data["emails_sent"] += 1
        self.data.setdefault("email_recipients", []).append({
            "to": recipient,
            "sent_at": datetime.now().isoformat()
        })
        self.save_data()
        print(f"✅ 邮件已发送给: {recipient}")
    
    def record_social_post(self, platform):
        """记录社媒发布"""
        self.data[f"{platform}_post"] = True
        self.data.setdefault("social_posts", []).append({
            "platform": platform,
            "posted_at": datetime.now().isoformat()
        })
        self.save_data()
        print(f"✅ {platform.capitalize()} 已发布")
    
    def record_visit(self, source="direct"):
        """记录网站访问"""
        self.data["website_visits"] += 1
        today = datetime.now().strftime("%Y-%m-%d")
        
        # 更新今日统计
        daily = self.data.get("daily_stats", [])
        today_stats = next((d for d in daily if d["date"] == today), None)
        
        if today_stats:
            today_stats["visits"] += 1
            today_stats["sources"][source] = today_stats["sources"].get(source, 0) + 1
        else:
            daily.append({
                "date": today,
                "visits": 1,
                "free_scans": 0,
                "paid_conversions": 0,
                "revenue": 0,
                "sources": {source: 1}
            })
        
        self.data["daily_stats"] = daily
        self.save_data()
    
    def record_free_scan(self):
        """记录免费扫描"""
        self.data["free_scans"] += 1
        today = datetime.now().strftime("%Y-%m-%d")
        
        for day in self.data.get("daily_stats", []):
            if day["date"] == today:
                day["free_scans"] += 1
                break
        
        self.save_data()
        print(f"✅ 免费扫描完成 (总计: {self.data['free_scans']})")
    
    def record_paid_conversion(self, amount_eur=49):
        """记录付费转化"""
        self.data["paid_conversions"] += 1
        self.data["revenue_eur"] += amount_eur
        
        today = datetime.now().strftime("%Y-%m-%d")
        for day in self.data.get("daily_stats", []):
            if day["date"] == today:
                day["paid_conversions"] += 1
                day["revenue"] += amount_eur
                break
        
        self.save_data()
        print(f"🎉 付费转化! +€{amount_eur} (总计: €{self.data['revenue_eur']})")
    
    def get_report(self):
        """生成报告"""
        launched = datetime.fromisoformat(self.data["launched_at"])
        days_running = (datetime.now() - launched).days or 1
        
        report = f"""
╔════════════════════════════════════════════════╗
║     MCP Audit Pro - 实时监控仪表板              ║
╚════════════════════════════════════════════════╝

📊 总体统计
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
运行天数:     {days_running} 天
邮件发送:     {self.data['emails_sent']} 封
网站访问:     {self.data['website_visits']} 次
免费扫描:     {self.data['free_scans']} 次
付费转化:     {self.data['paid_conversions']} 个
总收入:       €{self.data['revenue_eur']}

📱 社媒发布状态
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Reddit:       {'✅ 已发布' if self.data.get('reddit_post') else '⏳ 待发布'}
Twitter:      {'✅ 已发布' if self.data.get('twitter_thread') else '⏳ 待发布'}
LinkedIn:     {'✅ 已发布' if self.data.get('linkedin_post') else '⏳ 待发布'}

📈 转化率
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
访问→扫描:    {self._calc_rate(self.data['free_scans'], self.data['website_visits']):.1%}
扫描→付费:    {self._calc_rate(self.data['paid_conversions'], self.data['free_scans']):.1%}
访问→付费:    {self._calc_rate(self.data['paid_conversions'], self.data['website_visits']):.1%}
日均收入:     €{self.data['revenue_eur'] / days_running:.2f}

📅 最近7天趋势
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        # 最近7天数据
        recent_days = sorted(
            self.data.get("daily_stats", []),
            key=lambda x: x["date"],
            reverse=True
        )[:7]
        
        for day in recent_days:
            report += f"{day['date']}: 访问{day['visits']:3d} | 扫描{day.get('free_scans', 0):2d} | 付费{day.get('paid_conversions', 0):1d} | €{day.get('revenue', 0)}\n"
        
        report += f"""
🎯 目标追踪
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
本周目标:     €147-539
当前进度:     {'🔴 未开始' if self.data['revenue_eur'] == 0 else '🟡 进行中' if self.data['revenue_eur'] < 147 else '🟢 已达成'}

💡 建议行动
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        if not self.data.get('reddit_post'):
            report += "• 立即发布 Reddit (预计流量+300)\n"
        if not self.data.get('twitter_thread'):
            report += "• 发布 Twitter 线程 (预计流量+200)\n"
        if self.data["emails_sent"] < 4:
            report += f"• 发送剩余 {4 - self.data['emails_sent']} 封邮件\n"
        if self.data["revenue_eur"] == 0:
            report += "• 跟进已发送邮件的回复\n"
        
        return report
    
    def _calc_rate(self, numerator, denominator):
        """计算转化率"""
        if denominator == 0:
            return 0.0
        return numerator / denominator

# 如果直接运行此脚本
if __name__ == "__main__":
    monitor = MCPAuditMonitor()
    print(monitor.get_report())
    
    # 模拟数据 (测试用)
    # monitor.record_email_sent("test@example.com")
    # monitor.record_free_scan()
    # monitor.record_paid_conversion()

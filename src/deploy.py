import shutil
import os

# Deploy landing page to public directory for GitHub Pages
source = "/root/.openclaw/workspace/mcp-audit-pro/landing/index.html"
dest_dir = "/root/.openclaw/workspace/mcp-audit-pro/public"
report_dir = "/root/.openclaw/workspace/mcp-audit-pro/reports"

os.makedirs(dest_dir, exist_ok=True)

# Copy landing page
shutil.copy(source, os.path.join(dest_dir, "index.html"))

# Copy sample reports
for report in os.listdir(report_dir):
    if report.endswith('.html'):
        shutil.copy(
            os.path.join(report_dir, report),
            os.path.join(dest_dir, report)
        )
        print(f"✅ Copied {report}")

print(f"\n📁 Deployed to: {dest_dir}")
print(f"🚀 Ready for GitHub Pages or static hosting")

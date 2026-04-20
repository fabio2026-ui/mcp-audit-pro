import asyncio
import aiohttp
import json
import os
import re
import subprocess
import tempfile
import shutil
from datetime import datetime
from typing import List, Dict, Optional

class MCPAuditor:
    """Professional MCP Server Security Auditor"""
    
    def __init__(self, guardian_url="http://localhost:8002"):
        self.guardian_url = guardian_url
        self.github_token = os.getenv("GITHUB_TOKEN", "")
        self.headers = {
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "MCP-Audit-Pro"
        }
        if self.github_token:
            self.headers["Authorization"] = f"token {self.github_token}"
    
    def _new_session(self):
        """Create a new aiohttp session"""
        return aiohttp.ClientSession()
    
    async def discover_mcp_servers(self, query="mcp server", per_page=30) -> List[Dict]:
        """Discover public MCP servers on GitHub"""
        url = f"https://api.github.com/search/repositories"
        params = {
            "q": query,
            "sort": "stars",
            "order": "desc",
            "per_page": per_page
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url, params=params, headers=self.headers) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    return [
                        {
                            "name": item["full_name"],
                            "url": item["html_url"],
                            "stars": item["stargazers_count"],
                            "description": item["description"] or "",
                            "language": item["language"],
                            "clone_url": item["clone_url"],
                            "default_branch": item["default_branch"]
                        }
                        for item in data.get("items", [])
                    ]
                return []
    
    def clone_repo(self, clone_url: str) -> str:
        """Clone a repo to a temp directory using git"""
        temp_dir = tempfile.mkdtemp(prefix="mcp-audit-")
        result = subprocess.run(
            ["git", "clone", "--depth", "1", clone_url, temp_dir],
            capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0:
            raise Exception(f"Git clone failed: {result.stderr}")
        return temp_dir
    
    def collect_repo_code(self, repo_dir: str) -> str:
        """Collect relevant code files from cloned repo"""
        code_parts = []
        allowed_exts = ('.ts', '.js', '.py', '.go', '.rs', '.java', '.json', '.md', '.yaml', '.yml')
        skip_dirs = ('node_modules', '.git', 'dist', 'build', '__pycache__', 'venv', '.venv', 'coverage', '.next')
        
        for root, dirs, files in os.walk(repo_dir):
            # Skip unwanted directories
            dirs[:] = [d for d in dirs if d not in skip_dirs]
            
            for filename in files:
                if filename.endswith(allowed_exts):
                    filepath = os.path.join(root, filename)
                    relpath = os.path.relpath(filepath, repo_dir)
                    try:
                        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                        if content.strip():
                            code_parts.append(f"// === {relpath} ===\n{content}\n")
                    except Exception:
                        pass
        
        return "\n".join(code_parts)
    
    async def scan_with_guardian(self, email: str, code: str, scan_depth: str = "deep") -> Optional[Dict]:
        """Scan code using MCP Guardian and fetch full details"""
        url = f"{self.guardian_url}/api/scan"
        payload = {
            "email": email,
            "code": code,
            "scan_depth": scan_depth
        }
        
        async with aiohttp.ClientSession() as session:
            try:
                async with session.post(url, json=payload, timeout=aiohttp.ClientTimeout(total=120)) as resp:
                    if resp.status in (200, 201):
                        data = await resp.json()
                        scan_id = data.get("scan_id")
                        if scan_id:
                            # Fetch full details including vulnerabilities list
                            async with session.get(f"{self.guardian_url}/api/scan/{scan_id}", timeout=aiohttp.ClientTimeout(total=30)) as detail_resp:
                                if detail_resp.status == 200:
                                    detail_data = await detail_resp.json()
                                    return {
                                        "status": "completed",
                                        "scan_id": scan_id,
                                        "summary": detail_data.get("summary", {}),
                                        "vulnerabilities": detail_data.get("vulnerabilities", [])
                                    }
                        return data
                    return {"status": "error", "detail": await resp.text()}
            except Exception as e:
                return {"status": "error", "detail": str(e)}
    
    async def audit_repo(self, repo_name: str, email: str = "audit@mcp-audit.pro") -> Dict:
        """Perform a full professional audit on a GitHub repo"""
        parts = repo_name.split("/")
        if len(parts) != 2:
            return {"error": "Invalid repo format. Use owner/repo"}
        
        owner, repo = parts
        clone_url = f"https://github.com/{owner}/{repo}.git"
        repo_dir = None
        
        print(f"🔍 Auditing {repo_name}...")
        try:
            repo_dir = self.clone_repo(clone_url)
            code = self.collect_repo_code(repo_dir)
            
            if not code or len(code) < 100:
                return {
                    "repo": repo_name,
                    "status": "insufficient_data",
                    "code_length": len(code),
                    "error": "Could not fetch sufficient code for analysis"
                }
            
            # Limit code size for API
            if len(code) > 80000:
                code = code[:80000] + "\n// [truncated for analysis]"
            
            scan_result = await self.scan_with_guardian(email, code, "deep")
            
            return {
                "repo": repo_name,
                "audited_at": datetime.utcnow().isoformat(),
                "code_length": len(code),
                "status": "completed",
                "scan_result": scan_result
            }
        except Exception as e:
            return {
                "repo": repo_name,
                "status": "error",
                "error": str(e)
            }
        finally:
            if repo_dir and os.path.exists(repo_dir):
                shutil.rmtree(repo_dir, ignore_errors=True)


if __name__ == "__main__":
    auditor = MCPAuditor()
    
    # Quick test
    async def test():
        repos = await auditor.discover_mcp_servers(per_page=10)
        print(f"Found {len(repos)} MCP servers")
        for r in repos[:5]:
            print(f"  - {r['name']} ({r['stars']} stars)")
    
    asyncio.run(test())

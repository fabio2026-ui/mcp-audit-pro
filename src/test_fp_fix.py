import re

MCP_VULNERABILITIES = {
    "command_injection": {
        "patterns": [
            r'exec\s*\(\s*[^)]+\$\{[^}]+\}',
            r'spawn\s*\([^,]+,\s*[^)]+\$\{[^}]+\}',
            r'child_process\.exec\s*\(',
            r'os\.system\s*\(',
            r'subprocess\.call\s*\([^)]*shell\s*=\s*True',
            r'shell=True'
        ],
    },
    "path_traversal": {
        "patterns": [
            r'fs\.readFile\s*\(\s*[^)]+\$\{[^}]+\}',
            r'readFileSync\s*\(\s*[^)]+\$\{[^}]+\}',
            r'path\.join\s*\([^)]+\+',
            r'fs\.writeFile\s*\(\s*[^)]+\$\{[^}]+\}',
            r'require\s*\(\s*[^)]+\$\{'
        ],
    },
    "privileged_escalation": {
        "patterns": [
            r'sudo\s+(?:apt|yum|npm|pip|python|node)',
            r'chmod\s+777',
            r'chown\s+root',
            r'privileged:\s*true',
            r'USER\s+root\s*\n',
            r'runAsUser:\s*0'
        ],
    },
    "credential_exposure": {
        "patterns": [
            r'(?i)(?:password|secret|token|api_key)\s*[=:]\s*["\'][^"\']{8,}["\']',
            r'API_KEY\s*=\s*["\'][^"\']+["\']',
            r'process\.env\.[A-Z_]*(?:KEY|SECRET|TOKEN)\s*[=:]\s*["\'][^"\']+["\']',
            r'config\.[a-z_]*(?:password|secret)\s*[=:]\s*["\'][^"\']+["\']'
        ],
    }
}

def is_false_positive(vuln_id, match_text, full_line):
    line_lower = full_line.lower()
    match_lower = match_text.lower()
    
    if full_line.strip().startswith('//') or full_line.strip().startswith('#'):
        return True
    if '/*' in full_line or '* ' in full_line.strip()[:2]:
        return True
    
    if vuln_id == "credential_exposure":
        placeholders = [
            'your-token-here', 'your-', 'example.', 'placeholder', 'xxx',
            'changeme', 'secret_here', 'password_here', 'token_here',
            'insert_', 'replace_with', 'env.', 'getenv', 'os.environ'
        ]
        for ph in placeholders:
            if ph in line_lower:
                return True
        if ': ${' in full_line or '=${' in full_line or '-${' in full_line:
            return True
        if any(x in match_lower for x in ['example', 'placeholder', 'your', 'my_token', 'test']):
            return True
            
    if vuln_id == "privileged_escalation":
        if full_line.strip().startswith('-') and 'sudo' in line_lower:
            return True
            
    if vuln_id == "path_traversal":
        if 'tsconfig' in line_lower or 'eslint' in line_lower or 'webpack' in line_lower:
            return True
        if 'import' in line_lower and '../' in full_line:
            return True
            
    if vuln_id == "command_injection":
        if 'subprocess.run' in line_lower and 'shell=false' in line_lower:
            return True
            
    return False

test_cases = [
    ("admin password FP", "# Example\nadmin;password", False, None),
    ("sudo install FP", "- sudo apt-get update", False, None),
    ("token placeholder FP", 'const token = "your-token-here"', False, None),
    ("import path FP", 'import { x } from "../utils"', False, None),
    ("env var FP", "ADMIN_PASSWORD: ${GRAFANA_ADMIN_PASSWORD}", False, None),
    ("tsconfig FP", '"extends": "../tsconfig.base.json"', False, None),
    ("real command injection", "const result = exec(`git clone ${userInput}`)", True, "command_injection"),
    ("real credential", 'const API_KEY = "sk-live-abc123xyz789"', True, "credential_exposure"),
]

print("=" * 65)
detected_count = 0
filtered_count = 0

for name, code, should_detect, expected_vuln in test_cases:
    print(f"\n📁 {name}")
    findings = []
    for vuln_id, vuln_info in MCP_VULNERABILITIES.items():
        for pattern in vuln_info["patterns"]:
            matches = re.finditer(pattern, code, re.IGNORECASE)
            for match in matches:
                line_num = code[:match.start()].count('\n') + 1
                match_text = match.group()[:100]
                lines = code.split('\n')
                full_line = lines[line_num - 1] if line_num <= len(lines) else match_text
                
                if is_false_positive(vuln_id, match_text, full_line):
                    findings.append(("FILTERED", vuln_id, match_text[:40]))
                    filtered_count += 1
                else:
                    findings.append(("DETECTED", vuln_id, match_text[:40]))
                    detected_count += 1
    
    for status, vuln_id, text in findings:
        icon = "✅" if status == "DETECTED" else "🚫"
        print(f"   {icon} {status}: {vuln_id}")
    
    if should_detect and not any(f[0] == "DETECTED" for f in findings):
        print("   ⚠️ MISSED: Should have detected a vulnerability!")
    elif not should_detect and any(f[0] == "DETECTED" for f in findings):
        print("   ⚠️ FALSE POSITIVE: Should NOT have detected!")

print(f"\n{'=' * 65}")
print(f"📊 Summary: {detected_count} detected, {filtered_count} filtered")
print(f"   Precision: {detected_count / (detected_count + filtered_count) * 100:.1f}%")

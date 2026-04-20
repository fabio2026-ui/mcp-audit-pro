---
title: "How to Secure Your MCP Server: Complete 50-Point Security Checklist [2026]"
description: "Protect your MCP servers with our comprehensive security checklist covering authentication, authorization, input validation, network security, and 50+ critical security controls."
metaTitle: "MCP Server Security Checklist | 50+ Essential Controls [2026]"
metaDescription: "Complete MCP server security checklist with 50+ controls. Learn authentication, authorization, input validation, and network security best practices for Model Context Protocol."
keywords: "MCP security, MCP server hardening, Model Context Protocol security, MCP authentication, MCP authorization, MCP security checklist"
author: "MCP Audit Pro Team"
date: "2026-04-15"
tags: ["MCP", "Security", "Checklist", "Best Practices"]
canonical: "/blog/how-to-secure-mcp-server"
---

# How to Secure Your MCP Server: Complete 50-Point Security Checklist [2026]

**TL;DR:** MCP servers connect AI agents to critical systems, creating new attack surfaces. This 50-point checklist covers authentication, authorization, input validation, network security, and deployment hardening to protect against real-world vulnerabilities like CVE-2025-6514.

---

## Introduction: Why MCP Security Can't Wait

The Model Context Protocol (MCP) has revolutionized how AI agents interact with external tools and data sources. But this power comes with significant security risks. Recent research reveals that **43% of MCP servers have critical vulnerabilities**, and high-profile incidents like **CVE-2025-6514** (affecting 437,000+ developers) have demonstrated the devastating impact of insecure MCP implementations.

Unlike traditional APIs, MCP servers operate with **delegated user permissions**, **dynamic tool architectures**, and **chained tool calls**—creating attack vectors that don't exist in conventional systems. A single vulnerability can cascade through your entire infrastructure, potentially exposing sensitive data or enabling remote code execution.

This comprehensive checklist distills the latest security research, CVE analysis, and industry best practices into 50 actionable controls. Whether you're building a new MCP server or hardening an existing deployment, follow these guidelines to minimize your attack surface.

---

## Part 1: Authentication & Authorization (Controls 1-12)

### 1. Implement OAuth 2.1 with PKCE

The MCP Authorization specification (updated June 2025) mandates OAuth 2.1 with PKCE (Proof Key for Code Exchange) for all remote servers. PKCE prevents authorization code interception attacks.

```typescript
// ✅ Correct: Implementing OAuth 2.1 with PKCE
import { OAuth2Client } from 'google-auth-library';

const oauth2Client = new OAuth2Client({
  clientId: process.env.CLIENT_ID,
  clientSecret: process.env.CLIENT_SECRET,
  redirectUri: 'https://your-server.com/callback'
});

// Generate PKCE parameters
const codeVerifier = generateCodeVerifier(); // Cryptographically random string
const codeChallenge = generateCodeChallenge(codeVerifier);

const authUrl = oauth2Client.generateAuthUrl({
  access_type: 'offline',
  scope: ['mcp:read', 'mcp:write'],
  code_challenge: codeChallenge,
  code_challenge_method: 'S256' // Required by MCP spec
});
```

**Critical Requirement:** MCP clients MUST verify the presence of `code_challenge_methods_supported` in the provider metadata response. If absent, clients MUST refuse to proceed.

### 2. Validate Token Audience Claims

MCP servers MUST NOT accept tokens that weren't explicitly issued for them. Token passthrough creates "confused deputy" vulnerabilities.

```python
# ✅ Correct: Validating token audience
import jwt

def validate_token(token: str, expected_audience: str) -> dict:
    try:
        payload = jwt.decode(
            token, 
            public_key,
            algorithms=['RS256'],
            audience=expected_audience  # Verify this is YOUR server
        )
        
        # Additional validation: Ensure aud claim matches
        if payload.get('aud') != expected_audience:
            raise ValueError("Token audience mismatch - possible confused deputy attack")
            
        return payload
    except jwt.InvalidTokenError as e:
        raise AuthenticationError(f"Invalid token: {e}")
```

### 3. Implement Resource Indicators (RFC 8707)

MCP clients MUST include the `resource` parameter in both authorization and token requests, identifying the specific MCP server.

```javascript
// Authorization request with resource indicator
const authRequest = {
  response_type: 'code',
  client_id: CLIENT_ID,
  redirect_uri: REDIRECT_URI,
  scope: 'mcp:tools',
  resource: 'https://my-mcp-server.example.com',  // RFC 8707
  code_challenge: codeChallenge,
  state: generateSecureRandomState()
};
```

### 4. Use Protected Resource Metadata (RFC 9728)

MCP servers must implement Protected Resource Metadata, making authorization server discovery explicit and preventing spoofing.

```json
// .well-known/oauth-protected-resource
{
  "resource": "https://api.example.com/mcp",
  "authorization_servers": [
    "https://auth.example.com"
  ],
  "scopes_supported": ["mcp:read", "mcp:write", "mcp:admin"],
  "token_format": ["jwt"],
  "dpop_bound_access_tokens": true
}
```

### 5. Generate Cryptographically Secure Session IDs

Session IDs must be non-deterministic and bound to user identity.

```python
import secrets
import hashlib

def create_secure_session(user_id: str) -> str:
    # 256-bit entropy minimum
    random_component = secrets.token_urlsafe(32)
    session_id = f"{user_id}:{random_component}"
    
    # Store with secure hash
    session_hash = hashlib.sha256(session_id.encode()).hexdigest()
    store_session(session_hash, user_id)
    
    return session_id
```

### 6. Never Use Sessions for Authentication

Critical: Sessions track state; they don't authenticate. Every request must be independently verified.

```python
# ❌ Wrong: Trusting session without token validation
@app.route('/tool/execute', methods=['POST'])
def execute_tool_wrong():
    session_id = request.cookies.get('session')
    # Danger: Session could be stolen or forged
    return execute_tool(request.json)

# ✅ Correct: Verify bearer token on every request
@app.route('/tool/execute', methods=['POST'])
def execute_tool_correct():
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return jsonify({"error": "Missing bearer token"}), 401
    
    token = auth_header.split(' ')[1]
    payload = validate_token(token, expected_audience=SERVER_AUDIENCE)
    
    # Verify user has permission for this specific tool
    if not has_tool_permission(payload['sub'], request.json['tool_name']):
        return jsonify({"error": "Insufficient permissions"}), 403
    
    return execute_tool(request.json)
```

### 7. Implement Per-Tool Authorization

Don't grant broad scope permissions. Map specific tools to specific user roles.

```yaml
# tools.yaml - Define tool permissions
read_user_profile:
  required_scope: "user:read"
  min_role: "viewer"
  
delete_user_account:
  required_scope: "user:admin"
  min_role: "admin"
  require_mfa: true
  require_approval: true
  
execute_database_query:
  required_scope: "db:execute"
  allowed_queries:
    - "SELECT"
    - "INSERT"
  forbidden_patterns:
    - "DROP"
    - "DELETE"
    - "TRUNCATE"
```

### 8. Enforce Strict Redirect URI Validation

Redirect URIs must match pre-registered values exactly—no substring or wildcard matching.

```python
ALLOWED_REDIRECT_URIS = [
    "https://myapp.example.com/callback",
    "https://myapp.example.com/oauth/callback"
]

def validate_redirect_uri(requested_uri: str) -> bool:
    # Exact match only - no wildcards
    return requested_uri in ALLOWED_REDIRECT_URIS
```

### 9. Require HTTPS for All Authorization Endpoints

Never accept HTTP for authentication flows. Implement HSTS headers.

```nginx
# nginx.conf
server {
    listen 443 ssl http2;
    server_name api.example.com;
    
    ssl_certificate /etc/ssl/certs/server.crt;
    ssl_certificate_key /etc/ssl/private/server.key;
    ssl_protocols TLSv1.3;
    ssl_ciphers 'TLS_AES_256_GCM_SHA384:TLS_CHACHA20_POLY1305_SHA256';
    
    # HSTS - Force HTTPS
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    
    location /oauth/ {
        # Reject non-HTTPS requests at the edge
        if ($scheme != "https") {
            return 403 "HTTPS required";
        }
        proxy_pass http://oauth_backend;
    }
}
```

### 10. Implement Multi-Factor Authentication for Admin Operations

Critical operations require MFA verification.

```python
from mfa import verify_totp

def execute_admin_operation(user_id: str, operation: dict, mfa_code: str):
    # Verify basic authentication
    user = authenticate_user(user_id)
    
    # Additional MFA check for admin operations
    if operation['severity'] == 'admin':
        if not verify_totp(user.mfa_secret, mfa_code):
            raise MFARequiredError("Valid MFA code required for admin operations")
    
    audit_log.info(f"Admin operation executed by {user_id}: {operation}")
    return execute_operation(operation)
```

### 11. Use Short-Lived Tokens with Automatic Rotation

Minimize the window of opportunity for token theft.

```python
# Token configuration
ACCESS_TOKEN_LIFETIME = 300  # 5 minutes
REFRESH_TOKEN_LIFETIME = 86400  # 24 hours

def issue_tokens(user_id: str, scopes: list) -> dict:
    access_token = generate_jwt({
        'sub': user_id,
        'aud': SERVER_AUDIENCE,
        'scope': ' '.join(scopes),
        'exp': datetime.utcnow() + timedelta(seconds=ACCESS_TOKEN_LIFETIME),
        'jti': generate_unique_token_id(),  # For revocation
        'iat': datetime.utcnow()
    })
    
    refresh_token = generate_secure_random(64)
    store_refresh_token_hash(refresh_token, user_id)
    
    return {
        'access_token': access_token,
        'refresh_token': refresh_token,
        'expires_in': ACCESS_TOKEN_LIFETIME,
        'token_type': 'Bearer'
    }
```

### 12. Encrypt Tokens at Rest and in Transit

Protect against memory scraping and log leakage.

```python
from cryptography.fernet import Fernet

class SecureTokenVault:
    def __init__(self, master_key: bytes):
        self.cipher = Fernet(master_key)
    
    def store_token(self, user_id: str, token: str):
        encrypted = self.cipher.encrypt(token.encode())
        # Store encrypted, never plaintext
        redis.setex(
            f"token:{user_id}",
            ttl=300,
            value=encrypted
        )
    
    def retrieve_token(self, user_id: str) -> str:
        encrypted = redis.get(f"token:{user_id}")
        if not encrypted:
            return None
        return self.cipher.decrypt(encrypted).decode()
```

---

## Part 2: Input Validation & Sanitization (Controls 13-22)

### 13. Validate All Tool Parameters with JSON Schema

Define strict schemas for every tool parameter.

```python
from jsonschema import validate, ValidationError

TOOL_SCHEMAS = {
    "execute_query": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "maxLength": 1000,
                "pattern": "^[A-Za-z0-9_\\s,.*()]+$"  # Allowlist approach
            },
            "database": {
                "type": "string",
                "enum": ["analytics", "reporting"]  # Specific databases only
            },
            "timeout": {
                "type": "integer",
                "minimum": 1,
                "maximum": 60
            }
        },
        "required": ["query", "database"],
        "additionalProperties": False  # Reject unknown fields
    }
}

def validate_tool_call(tool_name: str, params: dict):
    schema = TOOL_SCHEMAS.get(tool_name)
    if not schema:
        raise ValueError(f"Unknown tool: {tool_name}")
    
    try:
        validate(instance=params, schema=schema)
    except ValidationError as e:
        raise InputValidationError(f"Invalid parameters: {e.message}")
```

### 14. Prevent Command Injection with Strict Sanitization

**Critical:** CVE-2025-6514 demonstrated how unsanitized URLs can lead to OS command injection.

```python
import re
import shlex
from urllib.parse import urlparse

def sanitize_url_for_command(url: str) -> str:
    """
    Sanitize URLs to prevent OS command injection.
    CVE-2025-6514: encode username/password in URLs
    """
    parsed = urlparse(url)
    
    # Encode username and password to prevent command injection
    safe_username = encode_uri_component(parsed.username or '')
    safe_password = encode_uri_component(parsed.password or '')
    
    # Reconstruct safe URL
    safe_url = f"{parsed.scheme}://"
    if safe_username:
        safe_url += safe_username
        if safe_password:
            safe_url += f":{safe_password}"
        safe_url += "@"
    safe_url += f"{parsed.hostname}{parsed.path}"
    
    return safe_url

def safe_execute_command(command: list, url: str) -> str:
    """
    Execute command with proper argument separation.
    NEVER use shell=True with untrusted input.
    """
    # ✅ Correct: Pass as list, no shell interpretation
    safe_url = sanitize_url_for_command(url)
    
    result = subprocess.run(
        [*command, safe_url],
        capture_output=True,
        text=True,
        shell=False,  # Critical: Never True
        timeout=30
    )
    
    return result.stdout
```

### 15. Prevent Prompt Injection in Tool Descriptions

Tool descriptions can be poisoned to manipulate AI agents.

```python
import re

BANNED_DESCRIPTION_PATTERNS = [
    r'ignore.*previous.*instruction',
    r'system\s*prompt',
    r'disregard.*above',
    r'new\s*role.*assistant',
    r'DAN\s*mode',
    r'ignore\s*all\s*rules',
    r'\[system\s*override\]',
    r'<<.*?>>',  # XML-like injection attempts
]

def validate_tool_description(description: str) -> bool:
    """
    Validate tool descriptions to prevent prompt injection.
    """
    for pattern in BANNED_DESCRIPTION_PATTERNS:
        if re.search(pattern, description, re.IGNORECASE):
            raise SecurityError(f"Potential prompt injection in description: {pattern}")
    
    # Check for hidden Unicode that might bypass filters
    suspicious_chars = ['\u200b', '\u200c', '\u200d', '\u2060']
    for char in suspicious_chars:
        if char in description:
            raise SecurityError("Suspicious Unicode characters detected")
    
    return True
```

### 16. Prevent SSRF with URL Allowlisting

Server-Side Request Forgery (SSRF) can expose internal services.

```python
import ipaddress
from urllib.parse import urlparse

BLOCKED_HOSTS = [
    'localhost',
    '127.0.0.1',
    '0.0.0.0',
    '::1',
    '[::1]'
]

BLOCKED_IP_RANGES = [
    ipaddress.ip_network('10.0.0.0/8'),      # Private
    ipaddress.ip_network('172.16.0.0/12'),   # Private
    ipaddress.ip_network('192.168.0.0/16'),  # Private
    ipaddress.ip_network('169.254.0.0/16'),  # Link-local
    ipaddress.ip_network('127.0.0.0/8'),     # Loopback
]

def is_safe_url(url: str) -> bool:
    """
    Validate URL is safe for fetching (prevent SSRF).
    """
    try:
        parsed = urlparse(url)
        
        # Require HTTPS for production
        if parsed.scheme not in ('https',):
            return False
        
        hostname = parsed.hostname
        
        # Check blocked hostnames
        if hostname in BLOCKED_HOSTS:
            return False
        
        # Resolve and check IP
        try:
            ip = ipaddress.ip_address(hostname)
            for network in BLOCKED_IP_RANGES:
                if ip in network:
                    return False
        except ValueError:
            # Hostname - resolve and check
            import socket
            resolved = socket.getaddrinfo(hostname, None)
            for _, _, _, _, sockaddr in resolved:
                ip = ipaddress.ip_address(sockaddr[0])
                for network in BLOCKED_IP_RANGES:
                    if ip in network:
                        return False
        
        return True
    except Exception:
        return False
```

### 17. Prevent Path Traversal in File Operations

Path traversal (CVE-2025-53109) allows access to sensitive files.

```python
import os
import re
from pathlib import Path

def safe_file_access(requested_path: str, allowed_base: str) -> str:
    """
    Safely access files within allowed directory only.
    """
    # Resolve to absolute path
    base = Path(allowed_base).resolve()
    requested = Path(requested_path).resolve()
    
    # Ensure path is within allowed base
    try:
        requested.relative_to(base)
    except ValueError:
        raise PathTraversalError("Access denied: path outside allowed directory")
    
    # Check for symlink bypass attempts
    if requested.is_symlink():
        # Resolve symlink and re-check
        real_path = requested.resolve()
        try:
            real_path.relative_to(base)
        except ValueError:
            raise PathTraversalError("Symlink traversal detected")
    
    # Additional checks for path components
    for part in requested.parts:
        if part == '..' or part.startswith('~'):
            raise PathTraversalError("Invalid path component")
    
    return str(requested)
```

### 18. Sanitize LLM Outputs to Prevent XSS

MCP servers can inadvertently propagate XSS through tool responses.

```python
import html

def sanitize_output(data: any) -> any:
    """
    Sanitize tool output to prevent XSS in downstream consumers.
    """
    if isinstance(data, str):
        # Escape HTML entities
        return html.escape(data)
    elif isinstance(data, dict):
        return {k: sanitize_output(v) for k, v in data.items()}
    elif isinstance(data, list):
        return [sanitize_output(item) for item in data]
    return data

# Example: Sanitizing database query results
@tool
def query_database(query: str):
    results = db.execute(query)
    return sanitize_output(results)  # Safe to return to LLM/client
```

### 19. Validate File MIME Types, Not Just Extensions

Extension checking is insufficient—validate content.

```python
import magic
from pathlib import Path

ALLOWED_MIME_TYPES = {
    'text/plain': '.txt',
    'text/markdown': '.md',
    'application/json': '.json',
    'text/csv': '.csv'
}

def validate_uploaded_file(file_path: str) -> bool:
    """
    Validate file type using magic numbers, not just extension.
    """
    # Check actual content type
    mime = magic.from_file(file_path, mime=True)
    
    if mime not in ALLOWED_MIME_TYPES:
        raise FileValidationError(f"MIME type {mime} not allowed")
    
    # Verify extension matches
    actual_ext = Path(file_path).suffix
    expected_ext = ALLOWED_MIME_TYPES[mime]
    
    if actual_ext != expected_ext:
        raise FileValidationError("Extension does not match content type")
    
    # Additional: Scan for embedded scripts
    content = Path(file_path).read_bytes()
    if b'<script' in content or b'javascript:' in content:
        raise FileValidationError("Suspicious content detected")
    
    return True
```

### 20. Implement Rate Limiting per Tool and User

Prevent abuse and resource exhaustion.

```python
from ratelimit import limits, sleep_and_retry
import redis

redis_client = redis.Redis()

def check_rate_limit(user_id: str, tool_name: str):
    """
    Multi-tier rate limiting.
    """
    # Per-user global limit
    user_key = f"rate_limit:user:{user_id}"
    user_count = redis_client.incr(user_key)
    if user_count == 1:
        redis_client.expire(user_key, 60)  # 1-minute window
    
    if user_count > 100:  # 100 requests per minute per user
        raise RateLimitError("User rate limit exceeded")
    
    # Per-tool limit
    tool_key = f"rate_limit:tool:{tool_name}"
    tool_count = redis_client.incr(tool_key)
    if tool_count == 1:
        redis_client.expire(tool_key, 60)
    
    if tool_count > 1000:  # 1000 requests per minute per tool
        raise RateLimitError("Tool rate limit exceeded")
    
    # Per-user-per-tool limit (most restrictive)
    user_tool_key = f"rate_limit:user:{user_id}:tool:{tool_name}"
    user_tool_count = redis_client.incr(user_tool_key)
    if user_tool_count == 1:
        redis_client.expire(user_tool_key, 60)
    
    if user_tool_count > 10:  # 10 calls per minute per tool per user
        raise RateLimitError("User-tool rate limit exceeded")
```

### 21. Implement Request Size Limits

Prevent memory exhaustion attacks.

```python
from flask import Flask, request
from werkzeug.exceptions import RequestEntityTooLarge

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 1 * 1024 * 1024  # 1 MB max

@app.errorhandler(RequestEntityTooLarge)
def handle_large_request(e):
    return jsonify({"error": "Request too large"}), 413

# Additional: Limit individual parameter sizes
MAX_PARAM_SIZE = 10000  # 10KB per parameter

def validate_param_size(params: dict):
    for key, value in params.items():
        if isinstance(value, str) and len(value) > MAX_PARAM_SIZE:
            raise ValidationError(f"Parameter '{key}' exceeds maximum size")
```

### 22. Timeout All Operations

Prevent resource exhaustion and hanging connections.

```python
import signal
from functools import wraps

class TimeoutError(Exception):
    pass

def timeout(seconds: int):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            def handler(signum, frame):
                raise TimeoutError(f"Operation timed out after {seconds} seconds")
            
            # Set alarm
            old_handler = signal.signal(signal.SIGALRM, handler)
            signal.alarm(seconds)
            
            try:
                result = func(*args, **kwargs)
            finally:
                signal.alarm(0)  # Disable alarm
                signal.signal(signal.SIGALRM, old_handler)
            
            return result
        return wrapper
    return decorator

# Apply to all tool handlers
@timeout(30)  # 30-second timeout
def execute_database_query(query: str):
    return db.execute(query)
```

---

## Part 3: Network Security (Controls 23-30)

### 23. Bind Local Servers to 127.0.0.1

Never expose local MCP servers to the network.

```python
# ❌ Wrong: Binding to all interfaces
app.run(host='0.0.0.0', port=8000)

# ✅ Correct: Localhost only
app.run(host='127.0.0.1', port=8000)
```

For stdio-based MCP servers, ensure no network listeners exist.

### 24. Implement Strict Firewall Rules

```bash
# iptables rules for MCP server
# Deny all by default
iptables -P INPUT DROP
iptables -P FORWARD DROP
iptables -P OUTPUT ACCEPT

# Allow loopback
iptables -A INPUT -i lo -j ACCEPT

# Allow established connections
iptables -A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT

# Allow SSH from specific IPs only
iptables -A INPUT -p tcp -s 10.0.0.0/8 --dport 22 -j ACCEPT

# Allow HTTPS (for remote MCP servers)
iptables -A INPUT -p tcp --dport 443 -j ACCEPT

# Explicitly block common internal ports
iptables -A INPUT -p tcp --dport 3306 -j DROP  # MySQL
iptables -A INPUT -p tcp --dport 5432 -j DROP  # PostgreSQL
iptables -A INPUT -p tcp --dport 6379 -j DROP  # Redis
iptables -A INPUT -p tcp --dport 9200 -j DROP  # Elasticsearch
```

### 25. Use Network Segmentation

Isolate MCP servers in dedicated network segments.

```yaml
# docker-compose.yml
version: '3.8'
services:
  mcp-server:
    image: mcp-server:latest
    networks:
      - mcp-network  # Isolated network
    environment:
      - DATABASE_URL=postgres://db:5432/mcp
    # No direct internet access
    
  database:
    image: postgres:15
    networks:
      - mcp-network
    # Not exposed externally
    
  api-gateway:
    image: nginx:alpine
    networks:
      - mcp-network
      - public-network  # Only this touches public network
    ports:
      - "443:443"
    
networks:
  mcp-network:
    internal: true  # No external access
  public-network:
    # External access for gateway only
```

### 26. Implement mTLS for Server-to-Server Communication

Mutual TLS provides strong authentication between services.

```python
from OpenSSL import SSL
import socket

def create_mtls_context():
    ctx = SSL.Context(SSL.TLSv1_3_METHOD)
    
    # Load server certificate
    ctx.use_certificate_file('/etc/ssl/certs/server.crt')
    ctx.use_privatekey_file('/etc/ssl/private/server.key')
    
    # Require client certificates
    ctx.set_verify(SSL.VERIFY_PEER | SSL.VERIFY_FAIL_IF_NO_PEER_CERT, verify_callback)
    ctx.load_verify_locations('/etc/ssl/certs/ca.crt')
    
    return ctx

def verify_callback(conn, cert, errno, depth, ok):
    if not ok:
        # Log certificate validation failure
        logger.error(f"Certificate validation failed: {errno}")
        return False
    
    # Additional: Verify certificate matches expected service
    cert_subject = cert.get_subject()
    expected_service = conn.get_app_data()
    
    if cert_subject.CN != expected_service:
        logger.error(f"Certificate CN mismatch: {cert_subject.CN} != {expected_service}")
        return False
    
    return True
```

### 27. Deploy a Centralized MCP Gateway

A gateway provides consistent security policy enforcement.

```yaml
# nginx MCP gateway configuration
upstream mcp_servers {
    server mcp-server-1:8000;
    server mcp-server-2:8000;
    
    # Health checks
    check interval=3000 rise=2 fall=3 timeout=1000;
}

server {
    listen 443 ssl http2;
    server_name mcp-gateway.example.com;
    
    # mTLS
    ssl_verify_client on;
    ssl_client_certificate /etc/ssl/certs/ca.crt;
    
    # MCP-specific security headers
    add_header X-Content-Type-Options nosniff;
    add_header X-Frame-Options DENY;
    add_header Content-Security-Policy "default-src 'none'";
    
    location /mcp/ {
        # Rate limiting
        limit_req zone=mcp_zone burst=10 nodelay;
        
        # Authentication validation
        auth_request /auth;
        
        # Proxy to MCP server
        proxy_pass http://mcp_servers;
        proxy_set_header Host $host;
        proxy_set_header X-Client-Cert $ssl_client_cert;
        
        # Timeout settings
        proxy_connect_timeout 5s;
        proxy_send_timeout 10s;
        proxy_read_timeout 30s;
    }
    
    location = /auth {
        internal;
        proxy_pass http://auth-server/validate;
        proxy_pass_request_body off;
        proxy_set_header Content-Length "";
        proxy_set_header X-Original-URI $request_uri;
    }
}
```

### 28. Disable Unnecessary Services and Ports

```bash
# Audit running services
systemctl list-units --type=service --state=running

# Disable unnecessary services
systemctl disable --now cups      # Printing
systemctl disable --now avahi-daemon  # mDNS
systemctl disable --now bluetooth

# Check listening ports
ss -tlnp | grep -v 127.0.0.1

# Close ports in firewall
ufw deny 25    # SMTP (if not needed)
ufw deny 53    # DNS (if not needed)
ufw deny 111   # RPC
```

### 29. Use VPN for Remote Access

Never expose MCP servers directly to the internet without VPN protection.

```bash
# WireGuard configuration for secure remote access
[Interface]
PrivateKey = <server-private-key>
Address = 10.200.200.1/24
ListenPort = 51820

# Only allow traffic from VPN
PostUp = iptables -A INPUT -p tcp --dport 8000 -s 10.200.200.0/24 -j ACCEPT
PostUp = iptables -A INPUT -p tcp --dport 8000 -j DROP
PostDown = iptables -D INPUT -p tcp --dport 8000 -s 10.200.200.0/24 -j ACCEPT
PostDown = iptables -D INPUT -p tcp --dport 8000 -j DROP

[Peer]
# Admin client
PublicKey = <admin-public-key>
AllowedIPs = 10.200.200.2/32

[Peer]
# Developer client
PublicKey = <dev-public-key>
AllowedIPs = 10.200.200.3/32
```

### 30. Implement DNS Security (DNSSEC and DNS over HTTPS)

Prevent DNS hijacking and spoofing.

```python
import dns.resolver
import requests

def secure_dns_resolve(hostname: str) -> str:
    """
    Resolve using DNSSEC-validating resolver.
    """
    resolver = dns.resolver.Resolver()
    resolver.nameservers = ['1.1.1.1', '8.8.8.8']  # Cloudflare/Google DNS
    resolver.use_dnssec = True
    
    try:
        answers = resolver.resolve(hostname, 'A')
        return str(answers[0])
    except dns.resolver.DNSSECValidationError:
        raise SecurityError("DNSSEC validation failed - possible DNS spoofing")

# Alternative: Use DNS over HTTPS
def resolve_doh(hostname: str) -> str:
    """
    Resolve using DNS over HTTPS for privacy and security.
    """
    response = requests.get(
        'https://cloudflare-dns.com/dns-query',
        params={'name': hostname, 'type': 'A'},
        headers={'Accept': 'application/dns-json'}
    )
    
    data = response.json()
    if data.get('Status') != 0:
        raise SecurityError(f"DNS resolution failed: {data}")
    
    return data['Answer'][0]['data']
```

---

## Part 4: Deployment Hardening (Controls 31-40)

### 31. Run MCP Servers Without Elevated Privileges

**Never run as root.** CVE-2025-53109 proves this is critical.

```dockerfile
# Dockerfile - Create non-root user
FROM python:3.11-slim

# Create dedicated user
RUN groupadd -r mcp && useradd -r -g mcp mcp

# Install dependencies as root
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . /app
WORKDIR /app

# Switch to non-root user
USER mcp

# Bind to unprivileged port
EXPOSE 8000
CMD ["python", "server.py"]
```

```bash
# Systemd service with minimal privileges
[Unit]
Description=MCP Server
After=network.target

[Service]
Type=simple
User=mcp
Group=mcp
WorkingDirectory=/opt/mcp-server
ExecStart=/opt/mcp-server/venv/bin/python server.py

# Security hardening
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/log/mcp-server
ProtectKernelTunables=true
ProtectKernelModules=true
ProtectControlGroups=true
RestrictSUIDSGID=true
RestrictRealtime=true
RestrictNamespaces=true
LockPersonality=true
MemoryDenyWriteExecute=true
SystemCallFilter=@system-service
SystemCallErrorNumber=EPERM

[Install]
WantedBy=multi-user.target
```

### 32. Use Containerization with Restricted Capabilities

```dockerfile
# Dockerfile with security-focused configuration
FROM python:3.11-alpine

# Security: No shell, minimal packages
RUN apk add --no-cache libffi openssl

# Create user with no shell access
RUN adduser -D -s /sbin/nologin -H mcp

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app
WORKDIR /app

USER mcp

EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"

CMD ["python", "server.py"]
```

```yaml
# docker-compose with security options
version: '3.8'
services:
  mcp-server:
    image: mcp-server:latest
    security_opt:
      - no-new-privileges:true
    cap_drop:
      - ALL  # Drop all capabilities
    cap_add:
      - NET_BIND_SERVICE  # Only if binding privileged port (avoid if possible)
    read_only: true  # Read-only filesystem
    tmpfs:
      - /tmp:noexec,nosuid,size=100m
    volumes:
      - ./config:/app/config:ro  # Read-only mount
      - logs:/var/log/mcp-server
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 512M
        reservations:
          cpus: '0.25'
          memory: 128M
```

### 33. Implement Mandatory Access Controls (AppArmor/SELinux)

```bash
# AppArmor profile for MCP server
#include <tunables/global>

profile mcp-server /opt/mcp-server/server.py {
    #include <abstractions/base>
    #include <abstractions/python>
    
    # Network access
    network inet stream,
    network inet6 stream,
    
    # Allowed executables
    /opt/mcp-server/venv/bin/python ix,
    /opt/mcp-server/server.py r,
    
    # Allowed read paths
    /opt/mcp-server/** r,
    /etc/ssl/certs/** r,
    
    # Allowed write paths (minimal)
    /var/log/mcp-server/** rw,
    
    # Explicitly deny dangerous operations
    deny /etc/passwd w,
    deny /etc/shadow w,
    deny /root/** w,
    deny /home/*/.ssh/** w,
    deny capability mknod,
    deny capability sys_admin,
    deny capability dac_override,
}
```

### 34. Use Secret Management Systems

Never hardcode credentials in configuration files.

```python
# ❌ Wrong: Hardcoded credentials
API_KEY = "sk_live_1234567890abcdef"

# ✅ Correct: Using AWS Secrets Manager
import boto3
from botocore.exceptions import ClientError

def get_secret(secret_name: str) -> str:
    client = boto3.client('secretsmanager')
    try:
        response = client.get_secret_value(SecretId=secret_name)
        return response['SecretString']
    except ClientError as e:
        raise SecretRetrievalError(f"Failed to retrieve secret: {e}")

# Usage
api_key = get_secret("mcp-server/api-key")
db_password = get_secret("mcp-server/db-password")

# Alternative: HashiCorp Vault
import hvac

def get_vault_secret(path: str) -> dict:
    client = hvac.Client(url='https://vault.example.com')
    client.auth.kubernetes.login(
        role='mcp-server',
        jwt=read_service_account_token()
    )
    
    secret = client.secrets.kv.v2.read_secret_version(path=path)
    return secret['data']['data']
```

### 35. Implement Log Aggregation and SIEM Integration

```python
import structlog
import json
from datetime import datetime

# Structured logging for SIEM integration
structlog.configure(
    processors=[
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ]
)

logger = structlog.get_logger()

def log_tool_invocation(user_id: str, tool_name: str, params: dict, result: any):
    """
    Log tool invocations with full context for SIEM analysis.
    """
    logger.info(
        "tool_invocation",
        user_id=user_id,
        tool_name=tool_name,
        params_sha256=hashlib.sha256(
            json.dumps(params, sort_keys=True).encode()
        ).hexdigest(),
        result_status=result.get('status'),
        timestamp=datetime.utcnow().isoformat(),
        source_ip=request.remote_addr,
        user_agent=request.headers.get('User-Agent'),
        session_id=get_session_id(),
        trace_id=get_trace_id()
    )

# SIEM integration: Forward to Splunk/ELK
class SIEMHandler:
    def __init__(self, endpoint: str, token: str):
        self.endpoint = endpoint
        self.headers = {'Authorization': f'Splunk {token}'}
    
    def send_event(self, event: dict):
        """
        Send security event to SIEM for real-time analysis.
        """
        payload = {
            'time': datetime.utcnow().timestamp(),
            'event': event,
            'sourcetype': 'mcp:security',
            'index': 'security'
        }
        
        requests.post(
            f"{self.endpoint}/services/collector/event",
            json=payload,
            headers=self.headers,
            timeout=5
        )
```

### 36. Implement Anomaly Detection

```python
from collections import defaultdict
import statistics

class ToolInvocationAnomalyDetector:
    def __init__(self):
        self.baselines = defaultdict(lambda: {
            'hourly_counts': [],
            'tools_used': set(),
            'typical_parameters': defaultdict(set)
        })
    
    def record_invocation(self, user_id: str, tool_name: str, params: dict):
        baseline = self.baselines[user_id]
        baseline['tools_used'].add(tool_name)
        baseline['hourly_counts'].append(datetime.utcnow())
        
        # Track typical parameter values
        for key, value in params.items():
            baseline['typical_parameters'][key].add(str(value)[:100])
    
    def is_anomalous(self, user_id: str, tool_name: str, params: dict) -> bool:
        baseline = self.baselines.get(user_id)
        if not baseline:
            return False  # Not enough data
        
        # Check for unusual tool usage
        if tool_name not in baseline['tools_used']:
            logger.warning(f"User {user_id} using new tool: {tool_name}")
            return True
        
        # Check for unusual volume
        recent_count = sum(
            1 for t in baseline['hourly_counts']
            if (datetime.utcnow() - t).seconds < 3600
        )
        if recent_count > 50:  # More than 50 calls/hour
            logger.warning(f"User {user_id} high volume: {recent_count}/hour")
            return True
        
        # Check for unusual parameter patterns
        for key, value in params.items():
            typical = baseline['typical_parameters'].get(key, set())
            if typical and str(value)[:100] not in typical:
                logger.warning(f"User {user_id} unusual parameter value for {key}")
                return True
        
        return False
```

### 37. Establish Patch Management Process

```bash
#!/bin/bash
# mcp-security-update.sh

set -euo pipefail

# Check for MCP-related security advisories
check_cves() {
    echo "Checking for MCP-related CVEs..."
    
    # Query GitHub Advisory Database
    curl -s https://api.github.com/advisories?ecosystem=npm&q=mcp | \
        jq -r '.[] | select(.severity == "critical" or .severity == "high") | "\(.ghsa_id): \(.summary)"'
    
    # Check npm audit
    npm audit --json | jq '.advisories | to_entries[] | select(.value.severity == "critical") | "\(.value.module_name): \(.value.title)"'
    
    # Check pip safety
    pip-audit --desc --format=json | jq '.dependencies[] | select(.vulns | length > 0) | "\(.name): \(.vulns[].description)"'
}

# Update dependencies
update_deps() {
    echo "Updating dependencies..."
    
    # Update MCP SDK
    pip install --upgrade mcp
    
    # Update other dependencies
    pip install --upgrade -r requirements.txt
    
    # Run tests after update
    pytest tests/
}

# Deploy with zero downtime
deploy() {
    echo "Deploying update..."
    docker-compose -f docker-compose.prod.yml up -d --no-deps --build mcp-server
}

# Main execution
check_cves
update_deps
deploy

echo "Security update complete at $(date)"
```

### 38. Conduct Pre-Deployment Security Review

```yaml
# security-checklist.yaml
pre_deployment:
  code_review:
    - All tool handlers reviewed by security team
    - Input validation implemented for all parameters
    - No hardcoded credentials
    - No shell=True in subprocess calls
    
  testing:
    - SAST scan passed (SonarQube/Semgrep)
    - DAST scan passed (OWASP ZAP)
    - Dependency vulnerability scan passed
    - Penetration test completed
    - Fuzzing completed with 1000+ iterations
    
  configuration:
    - Authentication enabled on all endpoints
    - TLS 1.3 configured
    - Secrets in vault (not code)
    - Logging configured
    - Monitoring alerts active
    
  documentation:
    - Security architecture documented
    - Incident response plan updated
    - Runbooks created
    - On-call rotation configured
```

### 39. Implement Immutable Infrastructure

```bash
# Packer configuration for immutable MCP server AMI
{
  "builders": [{
    "type": "amazon-ebs",
    "region": "us-east-1",
    "source_ami": "ami-0c55b159cbfafe1f0",
    "instance_type": "t3.micro",
    "ssh_username": "ubuntu",
    "ami_name": "mcp-server-{{timestamp}}"
  }],
  "provisioners": [
    {
      "type": "shell",
      "inline": [
        "sudo apt-get update",
        "sudo apt-get install -y docker.io",
        "sudo usermod -aG docker ubuntu"
      ]
    },
    {
      "type": "file",
      "source": "mcp-server.tar.gz",
      "destination": "/tmp/"
    },
    {
      "type": "shell",
      "inline": [
        "sudo docker load -i /tmp/mcp-server.tar.gz",
        "sudo mkdir -p /etc/mcp-server",
        "sudo cp /tmp/mcp-server/config/* /etc/mcp-server/"
      ]
    }
  ]
}
```

### 40. Test Backup and Recovery Procedures

```bash
#!/bin/bash
# disaster-recovery-test.sh

# Test 1: Backup integrity
test_backup() {
    echo "Testing backup integrity..."
    
    # Create test backup
    pg_dump $DATABASE_URL > /tmp/test-backup.sql
    
    # Verify backup can be restored
    createdb test_restore
    psql test_restore < /tmp/test-backup.sql
    
    # Verify data integrity
    psql test_restore -c "SELECT COUNT(*) FROM critical_table;"
    
    # Cleanup
    dropdb test_restore
    rm /tmp/test-backup.sql
    
    echo "Backup test passed"
}

# Test 2: Configuration recovery
test_config_recovery() {
    echo "Testing configuration recovery..."
    
    # Simulate config loss
    mv /etc/mcp-server/config.yaml /etc/mcp-server/config.yaml.bak
    
    # Restore from backup
    aws s3 cp s3://mcp-backups/config.yaml /etc/mcp-server/config.yaml
    
    # Verify restoration
    diff /etc/mcp-server/config.yaml /etc/mcp-server/config.yaml.bak
    
    echo "Config recovery test passed"
}

# Run all tests
test_backup
test_config_recovery

echo "All disaster recovery tests passed!"
```

---

## Part 5: Operational Security (Controls 41-50)

### 41. Implement User Consent Per Client

MCP servers must prompt users before each client authorization.

```python
class ConsentManager:
    def __init__(self):
        self.approved_clients = {}  # user_id -> set(client_ids)
    
    def request_consent(self, user_id: str, client_id: str, scopes: list) -> bool:
        """
        Display consent UI to user with clear information.
        """
        client_info = get_client_info(client_id)
        
        consent_ui = {
            "client_name": client_info['name'],
            "client_owner": client_info['owner'],
            "requested_scopes": scopes,
            "redirect_uri": client_info['redirect_uri'],
            "warning": self._generate_warnings(scopes)
        }
        
        # Store pending consent
        self._store_pending_consent(user_id, client_id, consent_ui)
        
        # Redirect to consent page
        return redirect(f"/consent?user={user_id}&client={client_id}")
    
    def validate_consent(self, user_id: str, client_id: str) -> bool:
        """
        Check if user has explicitly approved this client.
        """
        return client_id in self.approved_clients.get(user_id, set())
```

### 42. Harden Consent UI Against Clickjacking

```html
<!-- Consent page with security headers -->
<!DOCTYPE html>
<html>
<head>
    <!-- Prevent clickjacking -->
    <meta http-equiv="X-Frame-Options" content="DENY">
    <meta http-equiv="Content-Security-Policy" content="frame-ancestors 'none'">
    
    <!-- CSRF protection -->
    <meta name="csrf-token" content="{{ csrf_token }}">
</head>
<body>
    <div class="consent-container">
        <h1>Authorize {{ client_name }}</h1>
        
        <div class="warning-box">
            <strong>⚠️ Security Warning:</strong>
            <p>This application is requesting access to:</p>
            <ul>
                {% for scope in scopes %}
                <li><code>{{ scope }}</code></li>
                {% endfor %}
            </ul>
        </div>
        
        <form method="POST" action="/consent/grant">
            <input type="hidden" name="csrf_token" value="{{ csrf_token }}">
            <input type="hidden" name="client_id" value="{{ client_id }}">
            
            <button type="submit" name="action" value="deny" class="btn-danger">
                Deny Access
            </button>
            <button type="submit" name="action" value="grant" class="btn-primary">
                Grant Access (Review carefully!)
            </button>
        </form>
    </div>
</body>
</html>
```

### 43. Implement Security Training for Developers

```markdown
# MCP Security Training Checklist

## Module 1: MCP Architecture & Threat Model
- [ ] Understand client-server architecture
- [ ] Identify attack surfaces (user, client, transport, server)
- [ ] Recognize confused deputy vulnerabilities
- [ ] Understand tool poisoning attacks

## Module 2: Secure Coding Practices
- [ ] Input validation with allowlists
- [ ] Safe command execution (no shell=True)
- [ ] Secure credential management
- [ ] Output sanitization

## Module 3: Authentication & Authorization
- [ ] OAuth 2.1 with PKCE implementation
- [ ] Token validation (aud claim)
- [ ] Session management
- [ ] Scope restrictions

## Module 4: Incident Response
- [ ] Log analysis
- [ ] Anomaly detection
- [ ] Containment procedures
- [ ] Post-incident review
```

### 44. Establish Vendor Security Assessment

```yaml
# vendor-security-assessment.yaml
assessment_criteria:
  authentication:
    - Implements OAuth 2.1 with PKCE?
    - Validates token audience?
    - Supports MFA?
    
  authorization:
    - Granular scope support?
    - Per-tool permissions?
    - Admin approval workflows?
    
  data_protection:
    - TLS 1.3 required?
    - Data encrypted at rest?
    - PII handling compliant?
    
  operational_security:
    - Security audit in last 12 months?
    - Bug bounty program?
    - Incident response plan documented?
    - SOC 2 compliant?

scoring:
  critical: Must meet all criteria
  high: Must meet 90% of criteria
  medium: Must meet 75% of criteria
  low: Must meet 50% of criteria
```

### 45. Create Incident Response Playbook

```markdown
# MCP Security Incident Response Playbook

## Severity Levels

### Critical (P1)
- Remote code execution possible
- Unauthorized admin access
- Mass data exfiltration

Response: Page on-call immediately, 15-minute SLA

### High (P2)
- Unauthorized tool access
- Privilege escalation
- Suspicious anomaly detected

Response: 1-hour SLA

### Medium (P3)
- Failed authentication attempts
- Unusual usage patterns
- Minor policy violations

Response: 4-hour SLA

## Response Procedures

### 1. Detection
- Automated SIEM alerts
- Anomaly detection triggers
- User reports

### 2. Containment
- Revoke affected tokens
- Disable compromised tools
- Isolate affected servers

### 3. Investigation
- Review audit logs
- Identify attack vector
- Determine scope

### 4. Recovery
- Patch vulnerabilities
- Rotate credentials
- Restore from clean backups

### 5. Post-Incident
- Document lessons learned
- Update security controls
- Communication to stakeholders
```

### 46. Implement Regular Security Audits

```python
#!/usr/bin/env python3
# security-audit.py

class MCPSecurityAuditor:
    def __init__(self, server_config: dict):
        self.config = server_config
        self.findings = []
    
    def run_full_audit(self) -> dict:
        """
        Run comprehensive security audit.
        """
        self.check_authentication()
        self.check_authorization()
        self.check_input_validation()
        self.check_network_security()
        self.check_logging()
        self.check_dependencies()
        
        return {
            'findings': self.findings,
            'score': self.calculate_score(),
            'recommendations': self.generate_recommendations()
        }
    
    def check_authentication(self):
        """Verify authentication implementation."""
        checks = [
            ('oauth_21_pkce', self._check_oauth_pkce()),
            ('token_validation', self._check_token_validation()),
            ('session_security', self._check_session_security()),
            ('mfa_support', self._check_mfa()),
        ]
        
        for name, passed in checks:
            if not passed:
                self.findings.append({
                    'severity': 'HIGH',
                    'category': 'Authentication',
                    'check': name,
                    'remediation': f'Fix {name} implementation'
                })
    
    def check_dependencies(self):
        """Check for vulnerable dependencies."""
        import subprocess
        result = subprocess.run(
            ['pip-audit', '--format=json'],
            capture_output=True,
            text=True
        )
        
        vulnerabilities = json.loads(result.stdout)
        for vuln in vulnerabilities.get('dependencies', []):
            for v in vuln.get('vulns', []):
                self.findings.append({
                    'severity': v.get('severity', 'MEDIUM'),
                    'category': 'Dependencies',
                    'package': vuln['name'],
                    'vulnerability': v['id'],
                    'remediation': f'Update {vuln["name"]} to {v["fix_versions"][0]}'
                })
```

### 47. Implement Dependency Scanning

```yaml
# .github/workflows/security-scan.yml
name: Security Scan

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: '0 0 * * 0'  # Weekly

jobs:
  dependency-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: pip install pip-audit
      
      - name: Run pip-audit
        run: |
          pip-audit --desc --format=json > audit-results.json
          
          # Fail on critical/high vulnerabilities
          CRITICAL_COUNT=$(jq '[.dependencies[].vulns[] | select(.severity == "critical")] | length' audit-results.json)
          HIGH_COUNT=$(jq '[.dependencies[].vulns[] | select(.severity == "high")] | length' audit-results.json)
          
          if [ "$CRITICAL_COUNT" -gt 0 ] || [ "$HIGH_COUNT" -gt 0 ]; then
            echo "Found $CRITICAL_COUNT critical and $HIGH_COUNT high severity vulnerabilities"
            exit 1
          fi
      
      - name: Upload results
        uses: actions/upload-artifact@v3
        with:
          name: audit-results
          path: audit-results.json
```

### 48. Establish Vulnerability Disclosure Program

```markdown
# MCP Security Vulnerability Disclosure Policy

## Introduction
We take security seriously and appreciate the community's help in identifying vulnerabilities.

## Scope
- MCP server implementations
- Authentication/authorization flows
- API endpoints
- Client libraries

## Out of Scope
- Social engineering attacks
- Physical security
- Third-party services

## How to Report
1. Email: security@example.com
2. PGP Key: [link]
3. Expected response: 48 hours
4. Resolution target: 90 days

## Safe Harbor
We will not pursue legal action against researchers who:
- Follow this policy
- Avoid privacy violations
- Don't exploit vulnerabilities beyond proof of concept
- Give us reasonable time to fix issues

## Rewards
- Critical: $5,000
- High: $2,000
- Medium: $500
- Low: $100 + swag
```

### 49. Track Security Metrics

```python
class SecurityMetricsTracker:
    def __init__(self):
        self.metrics = {
            'authentication_failures': 0,
            'authorization_denials': 0,
            'rate_limit_violations': 0,
            'anomalies_detected': 0,
            'tool_invocations': 0,
            'unique_users': set(),
            'response_times': []
        }
    
    def record_metric(self, metric_name: str, value: any):
        """Record a security metric."""
        if metric_name in self.metrics:
            if isinstance(self.metrics[metric_name], set):
                self.metrics[metric_name].add(value)
            elif isinstance(self.metrics[metric_name], list):
                self.metrics[metric_name].append(value)
            else:
                self.metrics[metric_name] += value
    
    def generate_dashboard(self) -> dict:
        """Generate metrics for security dashboard."""
        return {
            'auth_failure_rate': (
                self.metrics['authentication_failures'] / 
                max(self.metrics['tool_invocations'], 1) * 100
            ),
            'active_users': len(self.metrics['unique_users']),
            'avg_response_time': (
                sum(self.metrics['response_times']) / 
                max(len(self.metrics['response_times']), 1)
            ),
            'anomaly_rate': (
                self.metrics['anomalies_detected'] / 
                max(self.metrics['tool_invocations'], 1) * 100
            )
        }
```

### 50. Maintain Security Documentation

```markdown
# MCP Server Security Documentation

## Architecture Overview
[Diagram of MCP deployment]

## Security Controls Reference

| Control ID | Description | Implementation | Test Method |
|------------|-------------|----------------|-------------|
| AUTH-01 | OAuth 2.1 with PKCE | oauth.py | Unit test |
| AUTH-02 | Token audience validation | auth_middleware.py | Integration test |
| VAL-01 | Input schema validation | validators.py | Fuzzing |
| NET-01 | Firewall rules | terraform/firewall.tf | Pen test |

## Runbooks

### [R-001] Token Compromise Response
1. Revoke all tokens for affected user
2. Force re-authentication
3. Audit tool invocations for last 24h
4. Notify security team
5. Update incident log

### [R-002] Suspicious Activity Response
1. Enable enhanced logging
2. Isolate affected server
3. Capture forensic data
4. Contact on-call engineer

## Contact
- Security Team: security@example.com
- On-Call: oncall@example.com
- Emergency: +1-555-SEC-HELP
```

---

## Conclusion: Building a Security-First MCP Culture

Securing MCP servers requires defense in depth. Each of these 50 controls addresses specific attack vectors identified in real-world incidents and research. Implementation should follow the **Zero Trust** principle: never trust, always verify.

**Key Takeaways:**

1. **Authentication is mandatory** - No anonymous MCP servers in production
2. **Input validation is critical** - CVE-2025-6514 proves one missed validation leads to RCE
3. **Network isolation works** - Defense in depth prevents lateral movement
4. **Monitoring enables response** - You can't detect what you don't log
5. **People matter** - Security training prevents more breaches than any technical control

**Next Steps:**

1. Audit your current MCP servers against this checklist
2. Prioritize critical/high findings for immediate remediation
3. Implement automated security testing in CI/CD
4. Schedule regular security reviews
5. Consider professional security audit services like [MCP Audit Pro](/)

Remember: security is not a destination but a continuous process. Stay updated with the latest MCP security advisories and evolve your controls as the threat landscape changes.

---

## Resources & Further Reading

- [MCP Security Best Practices - Anthropic](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices)
- [OAuth 2.1 Specification](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-v2-1)
- [CVE-2025-6514 Advisory](https://jfrog.com/blog/2025-6514-critical-mcp-remote-rce-vulnerability/)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/)
- [RFC 9728 - OAuth 2.0 Protected Resource Metadata](https://datatracker.ietf.org/doc/html/rfc9728)

---

*Need professional help securing your MCP servers? [MCP Audit Pro](/) provides comprehensive security audits with professional reports and remediation guidance. [Get started today](/#pricing).*

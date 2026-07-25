---
name: host_header_injection
description: Host header injection attacks affecting password reset poisoning, SSRF, cache poisoning, and authentication bypass
---

# Host Header Injection

The Host header is trusted by many applications for URL generation, password reset links, virtual host routing, and CORS decisions. Injecting a malicious Host header can poison password reset flows, bypass access controls, and enable SSRF.

## Attack Surface

**Direct Injection Points**
- HTTP Host header on any request
- X-Forwarded-Host, X-Host, X-Original-Host, X-Real-IP headers
- Forwarded: by=...;for=...;host=...;proto=... headers

**Affected Features**
- Password reset email link generation
- Email notification URLs
- CORS origin validation
- Virtual host routing
- Link generation in HTML emails
- Webhook/callback URL construction
- OAuth redirect_uri validation

## Key Vulnerabilities

### Password Reset Poisoning

```
POST /password/reset HTTP/1.1
Host: evil.com

email=victim@example.com
```

If the application generates a reset link like `https://{Host}/reset/token=abc123`, the victim receives `https://evil.com/reset/token=abc123`. The attacker can host a phishing page or intercept the token.

### SSRF via Virtual Host Routing

```
GET / HTTP/1.1
Host: internal-admin-panel:8080
```

When behind a reverse proxy, injecting an internal hostname can route requests to internal services that are not exposed externally.

### Cache Poisoning via Host

```
GET / HTTP/1.1
Host: evil.com
```

If the application reflects the Host header in responses without validation, and the CDN caches on Host, this poisons the cache for all users.

### CORS Bypass

```
GET /api/data HTTP/1.1
Origin: https://evil.com
Host: victim.com
```

Some CORS implementations validate Origin against the Host header. If the check is flawed, injecting a matching Host can bypass restrictions.

## Bypass Techniques

**Port Variants**
- `Host: victim.com:443` vs `Host: victim.com` — different normalization
- `Host: victim.com:80` on HTTPS — may bypass port checks

**Encoding and Case**
- `HOST: evil.com` — case-insensitive header parsing differences
- `Host: evil.com.` — trailing dot normalization
- Tab/whitespace injection: `Host: evil.com\t`

**HTTP/2 Specific**
- HTTP/2 pseudo-headers (`:authority`) may bypass Host-based filters
- Multiple `:authority` headers in malformed requests

**Double Host Headers**
- Some servers use the first Host, others use the last
- `Host: victim.com\r\nHost: evil.com`

## Testing Methodology

1. **Identify Host reflection** — send custom Host header, check if it appears in responses
2. **Test password reset** — trigger reset with poisoned Host, check if link uses injected host
3. **Test URL generation** — look for absolute URLs in responses that use the Host header
4. **Test virtual host routing** — try internal hostnames, default vhosts, IP addresses
5. **Test CORS** — send requests with different Origin headers matching poisoned Host
6. **Chain for impact** — combine with open redirect, credential theft, or internal network access

## Validation

1. Demonstrate the Host header value is used in URL generation or routing decisions
2. Show password reset links, webhook URLs, or notification emails contain the injected Host
3. Prove the attacker can control the destination of generated URLs
4. Quantify the impact (credential theft, SSRF, cache poisoning)

## False Positives

- Application validates Host header against a strict allowlist
- Reverse proxy normalizes Host before application processing
- Framework default behavior rejects mismatched Host headers
- Password reset uses a fixed base URL from configuration, not the Host header

## Impact

- Password reset token theft and account takeover
- SSRF to internal services and cloud metadata
- Cache poisoning affecting all users
- Open redirect chains
- OAuth token theft via redirect_uri manipulation

## Pro Tips

1. Test password reset flows first — they're the highest-impact target for Host injection
2. Check email templates for links that use the Host header value
3. Test both the Host header and X-Forwarded-Host — applications may trust one but not the other
4. Behind reverse proxies, test both the direct Host and the forwarded headers
5. Look for webhook/callback URL configuration that uses the Host header as default

## Summary

The Host header is one of the most trusted yet easily injectable HTTP headers. Focus on password reset flows, URL generation, virtual host routing, and any place where the application constructs URLs from the incoming request.

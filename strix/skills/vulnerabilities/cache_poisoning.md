---
name: cache_poisoning
description: Web cache poisoning and cache deception attacks targeting shared caches, CDN layers, and reverse proxies
---

# Cache Poisoning

Web cache poisoning weaponizes a server-side cache to serve poisoned responses to other users. Cache deception tricks caches into storing sensitive dynamically-generated pages under attacker-controlled URLs.

## Attack Surface

**Cache Layers**
- CDN caches (Cloudflare, Akamai, Fastly, CloudFront)
- Reverse proxy caches (Varnish, Nginx, HAProxy)
- Browser caches
- Intermediate corporate proxies

**Poisoning Vectors**
- Unkeyed headers (X-Forwarded-Host, X-Original-URL, X-Rewrite-URL)
- HTTP/2 request smuggling to inject unkeyed headers
- CRLF injection to poison cache keys
- Web server routing quirks (path normalization, case sensitivity)
- Cache key manipulation via URL parameters

## Key Vulnerabilities

### Header-Based Poisoning

**X-Forwarded-Host**
```
GET / HTTP/1.1
Host: victim.com
X-Forwarded-Host: evil.com
```
If the backend uses X-Forwarded-Host to generate absolute URLs and the cache keys only on Host, the poisoned response serves links to evil.com.

**X-Original-URL / X-Rewrite-URL**
```
GET /admin HTTP/1.1
Host: victim.com
X-Original-URL: /admin
```
Bypasses frontend access controls; if cached, all users receive admin content.

### Cache Deception

**Classic Deception**
```
GET /account.css HTTP/1.1
Host: victim.com
```
If the server falls through to a dynamic handler that returns user content (like a profile page) with a 200 status and CSS content-type, the CDN caches it as a static asset.

**Path Confusion**
- `/page.js` when the app routes `/page` dynamically
- `/style.css?/../account` path traversal
- `/page~` or `/page;js` suffix manipulation

### HTTP Smuggling + Cache

- CL.TE smuggling where the front-end caches the request but the back-end processes a different one
- TE.CL with chunked transfer to inject unkeyed headers
- HTTP/2 smuggling with pseudo-header manipulation

## Bypass Techniques

### Cache Key Bypass

- Add unkeyed but reflected parameters
- Use path normalization differences (encoded slashes, double encoding)
- Case sensitivity in path matching
- Parameter removal vs. parameter pollution

### Cache Window Exploitation

- Race conditions between poisoning and serving
- Short TTL caches require rapid payload delivery
- Use WebSocket or persistent connections to monitor cache state

## Testing Methodology

1. **Map cache behavior** — send requests with unique parameters, observe if responses vary based on cache hits
2. **Identify unkeyed inputs** — test every request header for reflection in cached responses
3. **Test path normalization** — try encoded characters, case variations, path traversal
4. **Verify cache key structure** — determine what inputs affect the cache key
5. **Poison and verify** — craft poisoning request, then verify other users receive poisoned response
6. **Chain for impact** — combine with open redirect, XSS, or credential injection

## Validation

1. Demonstrate poisoned response served to a different client/session
2. Show the cache key does not include the poisoning vector
3. Quantify the cache TTL window and user exposure
4. Prove the poisoned content affects other users, not just the attacker

## False Positives

- CDN correctly keys on the full URL including poisoned headers
- Vary header properly configured to prevent cache pollution
- Backend rejects unkeyed headers before caching layer

## Impact

- Mass credential theft via poisoned login pages
- Mass XSS delivery through cached JavaScript files
- Open redirect chains affecting all cache visitors
- SEO spam and defacement at CDN scale

## Pro Tips

1. Test with unique identifiers in headers (e.g., `X-Forwarded-Host: evil-TEST123`) and check if they appear in cached responses to other sessions
2. Vary the protocol (HTTP/1.0 vs HTTP/1.1 vs HTTP/2) — caching behavior often differs
3. Check for `Cache-Control: public` on dynamic responses — that's a red flag
4. Use timing to detect cache hits (cached responses are faster)
5. Test multiple CDN providers — they all have different key normalization

## Summary

Cache poisoning turns a single attacker request into thousands of poisoned responses. Focus on unkeyed inputs, path normalization quirks, and the gap between what the cache keys on and what the backend uses.

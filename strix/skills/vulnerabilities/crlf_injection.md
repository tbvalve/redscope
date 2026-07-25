---
name: crlf_injection
description: CRLF injection and HTTP response splitting attacks for cache poisoning, XSS, session fixation, and header injection
---

# CRLF Injection

CRLF injection (HTTP Response Splitting) occurs when user input is reflected in HTTP headers without proper sanitization. The carriage return (\r) and line feed (\n) characters can terminate the current response and inject arbitrary headers or even a second HTTP response.

## Attack Surface

**Direct Injection Points**
- HTTP headers that reflect user input (Location, Set-Cookie, Content-Type)
- Redirect parameters (302/301 responses with user-controlled URLs)
- Error pages that include user input in headers
- API responses that set custom headers from user data

**Indirect Injection Points**
- URL parameters that influence response headers
- Form data reflected in headers
- Cookie values reflected in Set-Cookie headers
- JSONP callback responses with custom headers

## Key Vulnerabilities

### HTTP Response Splitting

```
GET /page?name=foo%0d%0a%0d%0a<script>alert(1)</script> HTTP/1.1
```

If the application sets `Location: foo\r\n\r\n<script>alert(1)</script>`, this terminates the headers and injects a body containing XSS.

### Header Injection

```
GET /redirect?url=http://evil.com%0d%0aX-Injected:true HTTP/1.1
```

Injects additional headers into the response, potentially bypassing security controls.

### Cache Poisoning

```
GET /page?lang=fr%0d%0aCache-Control:%20no-store HTTP/1.1
```

Injecting Cache-Control headers can poison or purge cached responses.

### Session Fixation via Set-Cookie

```
GET /login?redirect=/home%0d%0aSet-Cookie:session=attacker-controlled HTTP/1.1
```

Injects a Set-Cookie header that sets a session identifier controlled by the attacker.

## Bypass Techniques

**Encoding Variants**
- URL encoding: `%0d%0a`
- Double URL encoding: `%250d%250a`
- Unicode: `%e5%98%8a` (virtual line separator)
- Null bytes: `%00%0d%0a`
- UTF-8 overlong encoding

**Line Folding (HTTP/1.1)**
- Tab characters: `%09`
- Space characters: `%20`
- Line folding with whitespace

**Character Set Variants**
- `\r\n` (CRLF) — standard
- `\n` (LF only) — some parsers treat this as line terminator
- `\r` (CR only) — rare but possible

## Testing Methodology

1. **Identify header reflection** — inject CRLF sequences into parameters that influence response headers
2. **Test redirect parameters** — inject into redirect URLs and Location headers
3. **Test error pages** — inject into parameters that appear in error responses with custom headers
4. **Test cookie values** — inject into values that are set via Set-Cookie
5. **Test API endpoints** — inject into parameters that set custom response headers
6. **Chain for impact** — combine with XSS, cache poisoning, or session fixation

## Validation

1. Demonstrate arbitrary header injection in HTTP responses
2. Show response splitting with injected body content
3. Prove cache poisoning through injected cache-control headers
4. Demonstrate session fixation via injected Set-Cookie

## False Positives

- Application encodes CRLF characters before including in headers
- Framework automatically sanitizes header values
- Response headers use hardcoded values, not user input
- Output encoding properly handles special characters

## Impact

- Cross-site scripting via response splitting
- Cache poisoning and cache defacement
- Session fixation and credential theft
- Security control bypass through injected headers
- Open redirect via Location header injection

## Pro Tips

1. Test all redirect endpoints — they're the most common CRLF injection point
2. Check error pages — they often reflect input in headers without sanitization
3. Test both URL-encoded and double-encoded CRLF sequences
4. Look for APIs that set custom headers from user input
5. Test JSONP endpoints — they often have permissive header handling

## Summary

CRLF injection is a versatile vulnerability that enables XSS, cache poisoning, session fixation, and header injection. Focus on redirect endpoints, error pages, and any place where user input influences response headers.

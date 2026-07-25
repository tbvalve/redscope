---
name: oauth_attacks
description: OAuth 2.0 and OpenID Connect attacks including redirect_uri manipulation, token theft, and flow bypass
---

# OAuth Attacks

OAuth 2.0 and OpenID Connect are the backbone of modern authentication and authorization. Implementation flaws can lead to token theft, account takeover, and unauthorized access to protected resources.

## Attack Surface

**Flows**
- Authorization Code Flow (most common)
- Implicit Flow (deprecated but still used)
- Client Credentials Flow
- Device Authorization Flow
- Resource Owner Password Credentials (ROPC)

**Components**
- Authorization Server (AS)
- Resource Server (RS)
- Client Application
- User Agent (Browser)

**Key Parameters**
- `redirect_uri` — where the authorization code/token is sent
- `client_id` — identifies the application
- `scope` — requested permissions
- `state` — CSRF protection token
- `code_verifier` / `code_challenge` — PKCE parameters

## Key Vulnerabilities

### Redirect URI Manipulation

**Open Redirect**
```
GET /authorize?
  response_type=code&
  client_id=legitimate-app&
  redirect_uri=https://legitimate-app.com/callback
  &state=abc123
```
Change to:
```
redirect_uri=https://evil.com/callback
```

**Parameter Pollution**
```
redirect_uri=https://legitimate-app.com/callback&redirect_uri=https://evil.com/callback
```

**Subdomain takeover**
```
redirect_uri=https://expired.legitimate-app.com/callback
```

### Authorization Code Theft

**Interception via Referrer**
- Code in URL parameters leaks via Referer header
- Mitigation: use PKCE, short-lived codes

**Browser History**
- Authorization codes in URLs persist in browser history
- Mitigation: use form_post response mode

**Open Redirect Chain**
```
legitimate-app.com → evil.com → legitimate-app.com/callback
```

### Token Theft

**Token in URL Fragment (Implicit Flow)**
```
GET /callback#access_token=abc123
```
Fragment not sent to server, but accessible via JavaScript or Referer.

**Token Leakage via Logs**
- Access tokens logged in server access logs
- Referrer headers containing tokens

### CSRF / Session Fixation

**Missing State Parameter**
```
GET /authorize?response_type=code&client_id=app
```
No state parameter — attacker can perform login CSRF.

**Weak State Validation**
- State is guessable or predictable
- State is not bound to user session
- State is not validated after callback

### Scope Escalation

```
GET /authorize?scope=admin+write+read
```
Requesting higher scope than the application needs.

### PKCE Bypass

**Missing PKCE Enforcement**
- Server doesn't require PKCE for public clients
- Code verifier not validated after code exchange

**Code Verifier Prediction**
- Weak random generation for code_verifier
- Predictable challenge calculation

## Bypass Techniques

**Redirect URI Bypass**
- Subdomain matching: `evil.app.com` matches `*.app.com`
- Path traversal: `legitimate-app.com/../../../evil.com`
- Fragment injection: `legitimate-app.com/callback#evil.com`
- URL parsing differences: `@evil.com` vs `legitimate-app.com@evil.com`

**Token Bypass**
- Bearer token in query parameter (logged in Referer)
- Token in URL fragment (accessible via JavaScript)
- Token in custom headers (CORS misconfiguration)

## Testing Methodology

1. **Map OAuth endpoints** — discover authorization, token, and callback endpoints
2. **Test redirect_uri** — try open redirect, subdomain takeover, parameter pollution
3. **Test state parameter** — verify CSRF protection, check for weak/guessable state
4. **Test scope** — request excessive scopes, check for scope validation
5. **Test PKCE** — verify code_verifier validation, check for bypass
6. **Test token storage** — check for tokens in URLs, logs, localStorage
7. **Test refresh tokens** — check for refresh token reuse, rotation, revocation
8. **Chain for impact** — combine with open redirect, XSS, or CSRF for account takeover

## Validation

1. Demonstrate redirect_uri manipulation that redirects to attacker-controlled URL
2. Show authorization code or token leakage through Referer, logs, or URLs
3. Prove CSRF via missing or weak state parameter
4. Demonstrate scope escalation beyond intended permissions

## False Positives

- Redirect URI is strictly validated against a pre-registered allowlist
- State parameter is cryptographically random and bound to user session
- PKCE is enforced for all public clients
- Tokens are only transmitted in response body, not URLs
- Refresh tokens are rotated and revoked on use

## Impact

- Account takeover via token theft
- Unauthorized access to protected resources
- Privilege escalation via scope manipulation
- Session hijacking via CSRF

## Pro Tips

1. Always check the redirect_uri validation — it's the most common OAuth vulnerability
2. Test with multiple redirect_uri variants (subdomains, paths, fragments)
3. Check if state parameter is required and validated
4. Test PKCE enforcement — many implementations skip it for "trusted" clients
5. Look for tokens in URLs, logs, and Referer headers
6. Test refresh token rotation and revocation

## Summary

OAuth attacks exploit implementation flaws in redirect URI validation, state management, and token handling. Focus on redirect_uri manipulation, CSRF via state bypass, and token leakage through URLs and logs.

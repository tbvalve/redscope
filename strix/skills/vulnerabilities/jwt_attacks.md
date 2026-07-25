---
name: jwt_attacks
description: JWT-specific attacks including algorithm confusion, key confusion, none algorithm, and token manipulation
---

# JWT Attacks

JSON Web Tokens (JWT) are widely used for authentication and authorization. Common implementation flaws include algorithm confusion, weak signing keys, improper validation, and insecure token handling.

## Attack Surface

**Token Components**
- Header (algorithm, key ID, type)
- Payload (claims, expiration, issuer)
- Signature (verification)

**Common Locations**
- Authorization: Bearer header
- Cookies (session tokens)
- URL parameters (less common)
- Local storage / session storage

## Key Vulnerabilities

### Algorithm None Attack

If the server accepts the `none` algorithm:
```
Header: {"alg":"none","typ":"JWT"}
Payload: {"sub":"admin","iat":1234567890}
```
The token has no signature, but the server accepts it as valid.

### Algorithm Confusion (RSA to HMAC)

If the server uses RSA to verify but accepts HMAC:
1. Obtain the server's public key (often in JWKS endpoint)
2. Sign the token using HMAC with the public key as the secret
3. The server verifies with the public key (as HMAC secret) — matches

### Weak Secret Brute Force

HMAC-signed tokens with weak secrets can be brute-forced:
```bash
# Using hashcat
hashcat -m 16500 jwt.txt wordlist.txt
```

### Key Confusion

- RS256 to HS256 confusion (see above)
- JKU (JWK Set URL) manipulation
- x5u (X.509 URL) manipulation

### Claim Manipulation

- `exp` (expiration) bypass — server doesn't validate expiration
- `iss` (issuer) bypass — server doesn't validate issuer
- `aud` (audience) bypass — server doesn't validate audience
- `jti` (JWT ID) reuse — no revocation mechanism
- `sub` (subject) manipulation — change user identity

### JWKS Poisoning

```
GET /.well-known/jwks.json HTTP/1.1
Host: evil.com
```

If the server fetches JWKS from a URL in the token's `jku` claim without validation, the attacker can host their own JWKS and sign tokens with their private key.

## Bypass Techniques

**Key Extraction**
- JWKS endpoints (`/.well-known/jwks.json`)
- Public key files in source code
- RSA public keys from certificates
- Default/hardcoded secrets in documentation

**Token Manipulation**
- Base64 decode, modify, re-encode
- Remove signature (none algorithm)
- Change algorithm in header
- Modify claims (exp, sub, iss, aud)

**Timing Attacks**
- Compare token validity with/without signature
- Measure response time differences for valid/invalid tokens

## Testing Methodology

1. **Decode tokens** — examine header and payload for algorithm, claims, key ID
2. **Test none algorithm** — remove signature, set alg to "none"
3. **Test algorithm confusion** — try signing with public key as HMAC secret
4. **Test weak secrets** — brute-force HMAC secret with common wordlists
5. **Test claim validation** — modify exp, iss, aud, sub and check server response
6. **Test JWKS endpoint** — check if server fetches keys from untrusted URLs
7. **Test token storage** — check for insecure storage (localStorage, URL params)
8. **Chain for impact** — escalate from token manipulation to account takeover

## Validation

1. Demonstrate valid token with manipulated claims
2. Show successful authentication with forged token
3. Prove algorithm confusion or weak secret
4. Demonstrate privilege escalation via claim manipulation

## False Positives

- Server validates algorithm against an allowlist
- Server uses asymmetric cryptography with proper key management
- Token expiration is properly enforced
- JWKS endpoint is hardcoded, not fetched from token
- Strong, randomly-generated signing secrets

## Impact

- Authentication bypass and account takeover
- Privilege escalation via claim manipulation
- Token forgery and session hijacking
- Access to protected resources with forged tokens

## Pro Tips

1. Always decode and examine JWT structure before testing
2. Check if the server exposes public keys (JWKS, certificates)
3. Test with common secrets (secret, key, password, etc.) before brute force
4. Check token storage location — localStorage is vulnerable to XSS
5. Look for token refresh mechanisms that may have weaker validation
6. Test if the server validates all claims (exp, iss, aud, sub, nbf)

## Summary

JWT attacks exploit implementation flaws in token validation. Focus on algorithm confusion, weak secrets, claim validation, and key management. The most critical test is whether the server enforces the expected algorithm.

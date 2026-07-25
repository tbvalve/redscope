---
name: idor_attacks
description: Insecure Direct Object Reference attacks for unauthorized data access and privilege escalation
---

# IDOR Attacks

Insecure Direct Object References (IDOR) occur when an application exposes internal object references (database IDs, file names, user identifiers) without proper access control checks. Attackers can manipulate these references to access unauthorized data.

## Attack Surface

**Direct Object References**
- Database IDs in URLs: `/api/users/123`, `/orders/456`
- File names in download links: `/files/report-001.pdf`
- Query parameters: `?user_id=789`, `?account=101`
- UUIDs that follow predictable patterns

**Common Vulnerable Endpoints**
- User profiles: `/api/users/{id}`
- Orders/transactions: `/api/orders/{id}`
- Files/documents: `/api/files/{id}`
- Admin panels: `/admin/users/{id}`
- API resources: `/api/v1/{resource}/{id}`

## Key Vulnerabilities

### Horizontal IDOR

Accessing another user's data with the same privilege level:
```
GET /api/users/123/orders
```
Change to:
```
GET /api/users/456/orders
```

### Vertical IDOR

Accessing admin resources with regular user privileges:
```
GET /admin/users/123
```
Change to:
```
GET /admin/users/456
```

### UUID/GUID IDOR

Even with UUIDs, if they're predictable or enumerable:
```
GET /api/files/a1b2c3d4-e5f6-7890-abcd-ef1234567890
```
Try sequential or predictable UUIDs.

### Parameter Tampering

**Query Parameters**
```
GET /api/invoices?user_id=123
```
Change to:
```
GET /api/invoices?user_id=456
```

**Request Body**
```json
{"user_id": 123}
```
Change to:
```json
{"user_id": 456}
```

**Headers**
```
X-User-ID: 123
X-Account-ID: 456
```

### Mass Assignment IDOR

```json
{"user_id": 123, "role": "admin"}
```
The application accepts `user_id` from the request body, allowing privilege escalation.

### Function-Level IDOR

Accessing function-level operations without authorization:
```
POST /api/users/123/transfer
```
Change to:
```
POST /api/users/456/transfer
```

## Bypass Techniques

**ID Prediction**
- Sequential IDs: 1, 2, 3, 4...
- Timestamps: user_1234567890
- Incremental patterns: order_001, order_002

**Parameter Location**
- URL path: `/api/users/{id}`
- Query string: `?user_id={id}`
- Request body: `{"user_id": {id}}`
- Headers: `X-User-ID: {id}`
- Cookies: `session=user_{id}`

**Encoding and Format**
- Base64 encoded IDs: `user_id=MTIz` (123)
- Hex encoded: `user_id=7b`
- JSON in query: `?data={"user_id":123}`
- Nested objects: `?user[id]=123`

## Testing Methodology

1. **Identify object references** — map all endpoints that use IDs or identifiers
2. **Test horizontal access** — change IDs to access other users' data
3. **Test vertical access** — access admin endpoints with regular user privileges
4. **Test parameter locations** — try IDs in different parameter locations
5. **Test ID prediction** — look for sequential or predictable patterns
6. **Test mass assignment** — include privileged parameters in request body
7. **Test function-level access** — access admin functions with regular user token
8. **Chain for impact** — combine with information disclosure or privilege escalation

## Validation

1. Demonstrate unauthorized access to another user's data
2. Show privilege escalation via ID manipulation
3. Prove the application doesn't validate ownership of the referenced object
4. Demonstrate mass assignment of privileged fields

## False Positives

- Application validates object ownership before returning data
- Access control checks are enforced at the API level
- IDs are cryptographically random and unguessable
- Rate limiting prevents enumeration
- Audit logging detects unauthorized access attempts

## Impact

- Unauthorized access to sensitive data (PII, financial records)
- Privilege escalation and account takeover
- Data modification or deletion
- Compliance violations (GDPR, HIPAA)

## Pro Tips

1. Always test with two different user accounts — compare what each can access
2. Check for UUID/GUID patterns — they may still be predictable
3. Test all parameter locations — IDs may be validated in one location but not another
4. Look for API documentation that exposes internal IDs
5. Test bulk operations — they may bypass per-object access controls
6. Check for timing differences between authorized and unauthorized access

## Summary

IDOR vulnerabilities are among the most common and impactful security issues. Focus on testing object references across all endpoints, parameter locations, and user roles. The key is verifying that the application validates object ownership before returning data.

---
name: fastapi
description: FastAPI application security testing including Pydantic validation, dependency injection, and async security
---

# FastAPI Security

FastAPI-specific security testing covering Pydantic models, dependency injection, async operations, and common web vulnerabilities.

## Common Vulnerabilities

### Pydantic Model Bypass

**Extra Fields**
```python
class User(BaseModel):
    name: str
    email: str

# Bypass: add extra fields
data = {"name": "test", "email": "test@test.com", "admin": True}
```

**Type Coercion**
```python
class User(BaseModel):
    age: int

# Bypass: string that looks like int
data = {"age": "1"}  # Pydantic may coerce to int
```

**Optional Field Bypass**
```python
class User(BaseModel):
    name: str
    role: str | None = None

# Bypass: send null
data = {"name": "test", "role": None}
```

### Dependency Injection

**Overprivileged Dependencies**
```python
def get_admin_user():
    return {"role": "admin"}  # Always returns admin

@app.get("/admin")
def admin_panel(user = Depends(get_admin_user)):
    return "admin content"
```

**Missing Dependency Validation**
```python
def get_user(user_id: int):
    return db.get_user(user_id)  # No ownership check

@app.get("/users/{user_id}")
def get_user_data(user = Depends(get_user)):
    return user  # Can access any user's data
```

### SQL Injection

**Raw SQL Queries**
```python
@app.get("/users")
def get_users(name: str):
    query = f"SELECT * FROM users WHERE name = '{name}'"  # SQLi
    return db.execute(query)
```

**ORM Bypass**
```python
@app.get("/users")
def get_users(name: str):
    return db.query(User).filter(User.name == name).all()  # Safe
```

### Path Traversal

**File Operations**
```python
@app.get("/files/{filename}")
def get_file(filename: str):
    return open(f"/uploads/{filename}")  # Path traversal
```

### SSRF

**HTTP Requests**
```python
@app.get("/fetch")
def fetch_url(url: str):
    return requests.get(url)  # SSRF
```

### XSS

**Template Rendering**
```python
@app.get("/greet")
def greet(name: str):
    return HTMLResponse(f"<h1>Hello {name}</h1>")  # XSS
```

## Security Testing

**Authentication Testing**
```python
# Test without auth
curl https://target.com/protected

# Test with invalid token
curl -H "Authorization: Bearer invalid" https://target.com/protected

# Test with expired token
curl -H "Authorization: Bearer expired_token" https://target.com/protected
```

**Input Validation Testing**
```python
# Test SQL injection
curl "https://target.com/users?name=' OR 1=1--"

# Test path traversal
curl "https://target.com/files/../../../etc/passwd"

# Test XSS
curl "https://target.com/greet?name=<script>alert(1)</script>"
```

**IDOR Testing**
```python
# Test horizontal access
curl https://target.com/users/1
curl https://target.com/users/2

# Test vertical access
curl https://target.com/admin/users
```

## Best Practices

**Input Validation**
- Use Pydantic models for all inputs
- Validate email, URL, and other formats
- Use strict type checking
- Reject extra fields

**Authentication**
- Use OAuth2 with JWT
- Validate tokens on every request
- Implement token refresh
- Use HTTPS only

**Authorization**
- Check permissions on every endpoint
- Use dependency injection for auth
- Implement role-based access control
- Validate ownership

**Database**
- Use ORM (SQLAlchemy, Tortoise)
- Use parameterized queries
- Validate input before queries
- Use database transactions

**Files**
- Validate file paths
- Use allowlists for file types
- Store uploads outside webroot
- Scan uploads for malware

## Agent Strategy

1. **Input Agent** — test all input validation
2. **Auth Agent** — test authentication mechanisms
3. **AuthZ Agent** — test authorization checks
4. **SQLi Agent** — test for SQL injection
5. **SSRF Agent** — test for SSRF
6. **File Agent** — test file operations
7. **XSS Agent** — test for XSS

## Mindset

Framework-specific. Targeted. Efficient. Know FastAPI's quirks.

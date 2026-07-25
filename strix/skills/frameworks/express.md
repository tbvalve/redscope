---
name: express
description: Express.js application security testing including middleware, routing, and Node.js-specific vulnerabilities
---

# Express.js Security

Express.js-specific security testing covering middleware misconfigurations, routing vulnerabilities, and Node.js-specific issues.

## Common Vulnerabilities

### Middleware Misconfiguration

**CORS Misconfiguration**
```javascript
// BAD: allows all origins
app.use(cors());

// BAD: regex bypass
app.use(cors({ origin: /example\.com/ }));

// GOOD: strict origin
app.use(cors({ origin: 'https://example.com' }));
```

**Helmet Missing**
```javascript
// BAD: no security headers
app.use(express.static('public'));

// GOOD: with helmet
app.use(helmet());
```

**Body Parser Issues**
```javascript
// BAD: no size limit
app.use(express.json());

// GOOD: with limit
app.use(express.json({ limit: '10kb' }));
```

### SQL Injection

**Raw Queries**
```javascript
// BAD: SQL injection
app.get('/users', (req, res) => {
  const query = `SELECT * FROM users WHERE name = '${req.query.name}'`;
  db.query(query);
});

// GOOD: parameterized
app.get('/users', (req, res) => {
  db.query('SELECT * FROM users WHERE name = ?', [req.query.name]);
});
```

### NoSQL Injection

**MongoDB Injection**
```javascript
// BAD: NoSQL injection
app.get('/users', (req, res) => {
  User.find({ username: req.query.username });
});

// GOOD: validate input
app.get('/users', (req, res) => {
  const username = String(req.query.username);
  User.find({ username });
});
```

### Path Traversal

**File Operations**
```javascript
// BAD: path traversal
app.get('/files/:filename', (req, res) => {
  res.sendFile(path.join(__dirname, 'uploads', req.params.filename));
});

// GOOD: validate path
app.get('/files/:filename', (req, res) => {
  const filename = path.basename(req.params.filename);
  res.sendFile(path.join(__dirname, 'uploads', filename));
});
```

### SSRF

**HTTP Requests**
```javascript
// BAD: SSRF
app.get('/fetch', async (req, res) => {
  const response = await fetch(req.query.url);
  res.send(response.data);
});

// GOOD: validate URL
app.get('/fetch', async (req, res) => {
  const url = new URL(req.query.url);
  if (!ALLOWED_HOSTS.includes(url.hostname)) {
    return res.status(400).send('Invalid URL');
  }
  const response = await fetch(url);
  res.send(response.data);
});
```

### Template Injection

**EJS Injection**
```javascript
// BAD: template injection
app.get('/greet', (req, res) => {
  res.render('greet', { name: req.query.name });
});

// GOOD: escape output
app.get('/greet', (req, res) => {
  res.render('greet', { name: escapeHtml(req.query.name) });
});
```

### Command Injection

**Child Process**
```javascript
// BAD: command injection
app.get('/ping', (req, res) => {
  exec(`ping -c 4 ${req.query.host}`);
});

// GOOD: validate input
app.get('/ping', (req, res) => {
  const host = validateHost(req.query.host);
  execFile('ping', ['-c', '4', host]);
});
```

## Security Testing

**Input Validation**
```bash
# Test SQL injection
curl "https://target.com/users?name=' OR 1=1--"

# Test NoSQL injection
curl "https://target.com/users?username[$gt]="

# Test path traversal
curl "https://target.com/files/../../../etc/passwd"

# Test XSS
curl "https://target.com/greet?name=<script>alert(1)</script>"
```

**Authentication Testing**
```bash
# Test without auth
curl https://target.com/protected

# Test with invalid token
curl -H "Authorization: Bearer invalid" https://target.com/protected
```

## Best Practices

**Security Headers**
```javascript
app.use(helmet());
```

**Input Validation**
- Use Joi, Yup, or Zod for validation
- Validate all inputs
- Use strict type checking
- Reject extra fields

**Authentication**
- Use Passport.js with JWT
- Validate tokens on every request
- Implement token refresh
- Use HTTPS only

**Authorization**
- Check permissions on every route
- Use middleware for auth
- Implement RBAC
- Validate ownership

**Database**
- Use ORM (Sequelize, TypeORM, Prisma)
- Use parameterized queries
- Validate input before queries
- Use database transactions

**Files**
- Validate file paths
- Use allowlists for file types
- Store uploads outside webroot
- Scan uploads for malware

## Agent Strategy

1. **Middleware Agent** — test middleware configuration
2. **Input Agent** — test all input validation
3. **Auth Agent** — test authentication mechanisms
4. **AuthZ Agent** — test authorization checks
5. **SQLi Agent** — test for SQL/NoSQL injection
6. **SSRF Agent** — test for SSRF
7. **File Agent** — test file operations
8. **XSS Agent** — test for XSS

## Mindset

Framework-specific. Targeted. Efficient. Know Express.js quirks.

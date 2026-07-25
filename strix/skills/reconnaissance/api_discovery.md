---
name: api_discovery
description: REST and GraphQL API endpoint discovery, documentation extraction, and attack surface mapping
---

# API Discovery

Discovering and mapping API endpoints, documentation, and attack surface for comprehensive security testing.

## Discovery Techniques

**OpenAPI/Swagger**
```bash
curl -s https://target.com/swagger.json
curl -s https://target.com/api-docs
curl -s https://target.com/openapi.json
curl -s https://target.com/swagger-ui/
```

**GraphQL Introspection**
```curl
curl -X POST https://target.com/graphql \
  -H "Content-Type: application/json" \
  -d '{"query":"{ __schema { types { name fields { name type { name } } } } }"}'
```

**WADL/WSDL**
```bash
curl -s https://target.com/application.wadl
curl -s https://target.com/service?wsdl
```

## Common API Paths

**Versioned APIs**
- `/api/v1/`, `/api/v2/`, `/api/v3/`
- `/v1/`, `/v2/`, `/v3/`
- `/rest/v1/`, `/rest/v2/`

**Documentation Endpoints**
- `/swagger.json`, `/swagger.yaml`
- `/openapi.json`, `/openapi.yaml`
- `/api-docs`, `/docs`, `/documentation`
- `/redoc`, `/swagger-ui`

**GraphQL Endpoints**
- `/graphql`, `/graphiql`, `/playground`
- `/api/graphql`, `/gql`

**Management Endpoints**
- `/admin`, `/management`, `/actuator`
- `/health`, `/metrics`, `/info`
- `/env`, `/config`, `/properties`

## JavaScript API Discovery

**Source Map Analysis**
```bash
# Download source maps
curl -s https://target.com/static/js/main.js.map > main.map

# Extract endpoints from source
cat main.map | jq '.sources[]' | grep -i api
```

**Bundle Analysis**
```bash
# Download JavaScript bundles
curl -s https://target.com/static/js/main.js > main.js

# Extract API URLs
grep -oP 'https?://[^"'\''`]+api[^"'\''`]*' main.js
grep -oP '/api/[a-zA-Z0-9/_-]+' main.js
```

**Endpoint Extraction**
```bash
# Use katana for crawling
katana -u https://target.com -d 3 -jc -o katana_results.txt

# Extract API endpoints
grep -oP '/api/[a-zA-Z0-9/_-]+' katana_results.txt | sort -u
```

## Parameter Discovery

**Query Parameters**
```bash
arjun -u https://target.com/api -o arjun_results.txt
```

**Hidden Parameters**
```bash
ffuf -u https://target.com/api?FUZZ=test -w wordlist.txt -mc 200
```

**JSON Parameters**
```bash
# Test JSON endpoints
curl -X POST https://target.com/api \
  -H "Content-Type: application/json" \
  -d '{"test":"value"}'
```

## Authentication Testing

**Token-Based**
```bash
# Test without token
curl https://target.com/api/protected

# Test with token
curl -H "Authorization: Bearer TOKEN" https://target.com/api/protected
```

**API Key**
```bash
# Test with API key
curl -H "X-API-Key: KEY" https://target.com/api/protected
```

**Cookie-Based**
```bash
# Test with session cookie
curl -b "session=VALUE" https://target.com/api/protected
```

## Rate Limiting Detection

**Basic Rate Limit Test**
```bash
for i in $(seq 1 100); do
  curl -s -o /dev/null -w "%{http_code}\n" https://target.com/api
done
```

**Concurrent Rate Limit Test**
```bash
ab -n 1000 -c 10 https://target.com/api
```

## Output Documentation

Generate API documentation:
- Complete endpoint list with methods and parameters
- Authentication requirements per endpoint
- Request/response examples
- Rate limiting information
- Error handling patterns

## Agent Strategy

1. **Discovery Agent** — find API endpoints and documentation
2. **Documentation Agent** — extract and parse OpenAPI/Swagger
3. **Endpoint Agent** — enumerate all API endpoints
4. **Parameter Agent** — discover hidden parameters
5. **Authentication Agent** — test auth mechanisms

## Mindset

Comprehensive. Systematic. Exhaustive. Document everything.

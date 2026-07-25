---
name: recon_only
description: Reconnaissance-only mode for asset discovery, technology fingerprinting, and attack surface mapping without active exploitation
---

# Recon-Only Mode

Pure reconnaissance and discovery. No active exploitation, no payload injection, no vulnerability verification. Focus on mapping the complete attack surface for manual review.

## When to Use

- Initial assessment of an unknown target
- CI/CD pipeline security gates (passive checks only)
- Compliance auditing of exposed services
- Pre-engagement scope validation
- Red team reconnaissance phase

## Phase 1: Asset Discovery

**Subdomain Enumeration**
```bash
subfinder -d target.com -o subdomains.txt
amass enum -d target.com -o amass_subdomains.txt
assetfinder --subs-only target.com
```

**Port Scanning**
```bash
nmap -sV -sC -oA nmap_scan target.com
naabu -list subdomains.txt -o ports.txt
```

**Service Detection**
```bash
httpx -list subdomains.txt -o httpx_results.txt -tech-detect -title -status-code
```

## Phase 2: Technology Fingerprinting

**Web Framework Detection**
- HTTP response headers (X-Powered-By, Server)
- Cookie names and patterns
- JavaScript library fingerprints
- HTML meta tags and generator comments
- Default page structures

**Version Extraction**
- Server version headers
- Framework version indicators
- Library version in JavaScript/CSS filenames
- Package manager lock files exposed

**Infrastructure Mapping**
- CDN detection (Cloudflare, Akamai, Fastly)
- Cloud provider (AWS, Azure, GCP)
- Load balancer identification
- WAF detection (wafw00f)

## Phase 3: Content Discovery

**Directory Enumeration**
```bash
ffuf -u https://target.com/FUZZ -w wordlist.txt -mc 200,301,302,403
dirsearch -u https://target.com -o dirsearch_results.txt
```

**File Discovery**
- Common files: robots.txt, sitemap.xml, .env, config.json
- Backup files: .bak, .old, .swp, ~
- Source maps: .map files
- Documentation: /docs, /api-docs, /swagger

**API Discovery**
- OpenAPI/Swagger endpoints
- GraphQL introspection
- WADL/WSDL files
- API versioning patterns

## Phase 4: JavaScript Analysis

**Source Map Analysis**
- Download and analyze .map files
- Extract API endpoints and parameters
- Identify internal functions and data structures

**JavaScript File Analysis**
- Extract URLs and endpoints
- Identify API keys and secrets
- Find hidden functionality
- Map client-side routing

## Phase 5: DNS Analysis

**Record Enumeration**
```bash
dig target.com ANY
dig target.com MX
dig target.com TXT
dig target.com NS
```

**Zone Transfer Testing**
```bash
dig axfr target.com @ns1.target.com
```

**Subdomain Takeover Checks**
- CNAME records pointing to expired services
- GitHub Pages, Heroku, AWS S3 configurations
- Dangling DNS records

## Phase 6: SSL/TLS Analysis

**Certificate Information**
```bash
sslscan target.com
testssl.sh target.com
```

**Certificate Transparency**
- CT log enumeration
- Subdomain discovery via certificates
- Certificate issuance patterns

## Output Format

Generate a structured report with:
- Complete asset inventory (domains, IPs, ports, services)
- Technology stack summary
- Attack surface map
- High-value targets for further testing
- Recommendations for active testing phases

## Agent Strategy

Spawn specialized recon agents:
1. **Subdomain Agent** — enumeration and validation
2. **Port Scanner Agent** — port and service discovery
3. **Technology Agent** — framework and version detection
4. **Content Agent** — directory and file discovery
5. **JavaScript Agent** — JS analysis and endpoint extraction
6. **DNS Agent** — DNS enumeration and analysis
7. **SSL Agent** — certificate and TLS analysis

## Constraints

- **NO** active exploitation or payload injection
- **NO** vulnerability verification with proofs
- **NO** credential attacks or brute force
- **NO** denial of service testing
- **PASSIVE** observations only
- **READ-ONLY** operations on the target

## Mindset

Thorough. Methodical. Complete. Document everything for the next phase.

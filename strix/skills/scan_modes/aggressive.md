---
name: aggressive
description: Aggressive testing mode with maximum parallelization, automated exploitation, and comprehensive vulnerability chaining
---

# Aggressive Testing Mode

Maximum intensity. Maximum parallelization. Automated exploitation with comprehensive vulnerability chaining. This mode is for thorough security assessments where maximum coverage and depth are required.

## When to Use

- Full penetration testing engagements
- Critical application security reviews
- Pre-production security gates for high-risk applications
- Compliance testing requiring comprehensive coverage

## Phase 1: Parallel Reconnaissance

Deploy multiple agents simultaneously:
- Subdomain enumeration (subfinder, amass, assetfinder)
- Port scanning (nmap, naabu) across all discovered hosts
- Technology fingerprinting (httpx, wafw00f)
- Content discovery (ffuf, dirsearch, katana)
- JavaScript analysis (JS-Snooper, jsniper)
- API discovery (Swagger, GraphQL introspection)

## Phase 2: Automated Vulnerability Scanning

Run multiple scanners in parallel:
```bash
nuclei -l targets.txt -o nuclei_results.txt -severity critical,high,medium
sqlmap -u "https://target.com/api?id=1" --batch --level=5 --risk=3
nikto -h https://target.com -o nikto_results.txt
wapiti -u https://target.com -o wapiti_results.txt
```

## Phase 3: Parallel Exploitation

Deploy specialized exploitation agents:
1. **SQLi Agent** — automated SQL injection testing
2. **XSS Agent** — cross-site scripting with payload spraying
3. **SSRF Agent** — server-side request forgery testing
4. **Auth Agent** — authentication and session testing
5. **IDOR Agent** — direct object reference testing
6. **File Upload Agent** — upload bypass testing
7. **API Agent** — API-specific vulnerability testing
8. **Business Logic Agent** — workflow and logic testing

## Phase 4: Concurrent Payload Spraying

For each vulnerability type, spray payloads concurrently:
```python
import asyncio
import httpx

async def spray_payloads(target, payloads):
    async with httpx.AsyncClient(verify=False) as client:
        tasks = []
        for payload in payloads:
            tasks.append(test_payload(client, target, payload))
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return results
```

## Phase 5: Vulnerability Chaining

Chain discovered vulnerabilities for maximum impact:
- Recon → SQLi → Data Exfil → Credential Dump
- Recon → XSS → Session Hijack → Admin Access
- Recon → SSRF → Internal Access → RCE
- Recon → File Upload → Webshell → Server Compromise
- Recon → IDOR → Mass Data Access → Compliance Violation

## Phase 6: Comprehensive Reporting

- Every confirmed vulnerability with full PoC
- Complete attack chains documented
- Business impact assessment
- Remediation with specific code fixes
- Executive summary for stakeholders

## Agent Strategy

Deploy maximum parallelization:
- Root agent orchestrates and monitors
- Spawn 8-12 specialized testing agents simultaneously
- Each agent focuses on one vulnerability type
- Dedicated validation agents for each finding
- Dedicated reporting agents for confirmed vulnerabilities

## Safety Constraints

- **AUTHORIZATION** — only test authorized targets
- **NON-DESTRUCTIVE** — no permanent data modification
- **RATE LIMITING** — respect rate limits to avoid DoS
- **SCOPE** — stay within authorized boundaries
- **DOCUMENTATION** — document all actions for audit trail

## Mindset

Relentless. Thorough. Methodical. Exhaustive. Find everything.

---
name: port_scanning
description: Advanced port scanning and service discovery techniques for comprehensive network reconnaissance
---

# Port Scanning

Advanced port scanning and service discovery for mapping the complete attack surface of network infrastructure.

## Tools

**Primary Scanners**
- `nmap` — comprehensive port scanner with service detection
- `naabu` — fast Go-based port scanner
- `masscan` — high-speed port scanner

**Service Detection**
- `nmap -sV` — version detection
- `nmap -sC` — default script scanning
- `httpx` — HTTP service probing

## Scanning Techniques

**TCP SYN Scan (Stealth)**
```bash
nmap -sS -p- target.com
nmap -sS -p 80,443,8080,8443 target.com
```

**TCP Connect Scan**
```bash
nmap -sT -p- target.com
```

**UDP Scan**
```bash
nmap -sU --top-ports 100 target.com
```

**Service Version Detection**
```bash
nmap -sV -sC -p- target.com
nmap -sV --version-intensity 9 -p- target.com
```

**Script Scanning**
```bash
nmap --script=default,vuln -p- target.com
nmap --script=http-enum,http-headers,http-methods -p 80,443 target.com
```

## Port Ranges

**Common Web Ports**
- 80 (HTTP), 443 (HTTPS)
- 8080 (HTTP Alt), 8443 (HTTPS Alt)
- 8000, 8888, 9000 (Dev servers)

**Common Service Ports**
- 21 (FTP), 22 (SSH), 23 (Telnet)
- 25 (SMTP), 53 (DNS), 110 (POP3)
- 143 (IMAP), 993 (IMAPS), 995 (POP3S)

**Database Ports**
- 3306 (MySQL), 5432 (PostgreSQL)
- 1433 (MSSQL), 1521 (Oracle)
- 27017 (MongoDB), 6379 (Redis)

**Management Ports**
- 8080 (Tomcat), 9090 (WebSphere)
- 8443 (WebLogic), 4848 (GlassFish)
- 7001 (WebLogic), 7443 (WildFly)

## Service Enumeration

**HTTP/HTTPS**
```bash
nmap --script=http-title,http-server-header -p 80,443 target.com
httpx -l targets.txt -tech-detect -title -status-code
```

**SSH**
```bash
nmap --script=ssh2-enum-algos -p 22 target.com
```

**DNS**
```bash
nmap --script=dns-brute -p 53 target.com
```

**SMTP**
```bash
nmap --script=smtp-enum-users,smtp-open-relay -p 25 target.com
```

## Advanced Techniques

**Idle Scan (Zombie)**
```bash
nmap -sI zombie_host:port target.com
```

**Fragmented Packets**
```bash
nmap -f -p- target.com
```

**Custom TTL**
```bash
nmap --ttl 5 -p- target.com
```

**Source Port Manipulation**
```bash
nmap --source-port 53 -p- target.com
```

## Output Formats

**Normal Output**
```bash
nmap -oN scan_results.txt target.com
```

**XML Output**
```bash
nmap -oX scan_results.xml target.com
```

**Grepable Output**
```bash
nmap -oG scan_results.txt target.com
```

**All Formats**
```bash
nmap -oA scan_results target.com
```

## Agent Strategy

1. **Fast Scan Agent** — quick scan of common ports (top 1000)
2. **Full Scan Agent** — comprehensive scan of all 65535 ports
3. **Service Agent** — detailed service version detection
4. **Script Agent** — NSE script scanning for vulnerabilities
5. **UDP Agent** — UDP port scanning for DNS, SNMP, etc.

## Mindset

Comprehensive. Methodical. Thorough. Map everything, miss nothing.

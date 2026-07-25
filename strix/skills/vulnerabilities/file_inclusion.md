---
name: file_inclusion
description: Local and remote file inclusion attacks including path traversal, LFI/RFI, and directory traversal
---

# File Inclusion

File inclusion vulnerabilities allow attackers to include files from the server filesystem or remote sources. Local File Inclusion (LFI) reads server files; Remote File Inclusion (RFI) loads attacker-controlled files.

## Attack Surface

**Direct Inclusion Points**
- URL parameters: page, file, template
- Form data: file upload paths, template selection
- Headers: Cookie values, custom headers used in file paths

**Common Vulnerable Functions**
- PHP: include, require, include_once, require_once
- Node.js: fs.readFile, path.join with user input
- Python: open, importlib, render_template_string
- Java: RequestDispatcher, include

## Key Vulnerabilities

### Basic Path Traversal

Sequences like ../ traverse parent directories. Multiple variants exist:
- Standard: ../../../../etc/passwd
- Double dots: ....//....//....//etc/passwd
- URL encoded: ..%2f..%2f..%2fetc%2fpasswd

### Null Byte Injection (Legacy PHP)

Appending a null byte terminates the string at the null byte, bypassing extension checks.

### Double Encoding

Encoding the percent sign itself creates double-encoded sequences that may bypass filters.

### PHP Wrappers

php://filter reads files as base64, bypassing content filters.
php://input allows arbitrary input via POST body.
data:// URIs embed inline content.

### Path Traversal Variants

Directory traversal via path parameters, file traversal via download parameters, symlink traversal, and glob expansion attacks.

### Remote File Inclusion (RFI)

Direct RFI loads external URLs. Via PHP wrappers, attackers can include remote resources through php://input or data:// URIs.

### Log Poisoning

Apache access log injection places PHP code in log files, then includes the log file to execute it.
SSH log poisoning works similarly by placing code in auth logs.

## Bypass Techniques

**Encoding Bypass**
- URL encoding
- Double URL encoding
- Unicode encoding
- UTF-8 overlong sequences

**Path Manipulation**
- Null bytes
- Suffix appending
- Case variations
- Backslash (Windows)

**Wrapper Bypass**
- php://filter with various converters
- data:// with base64 encoding
- phar:// for archive-based inclusion

## Testing Methodology

1. Identify inclusion points - test all parameters for file path handling
2. Test basic traversal with common sensitive files
3. Test encoding variants (URL, double, Unicode)
4. Test wrappers (php, data, phar)
5. Test null bytes to bypass extension checks
6. Test RFI with remote URLs
7. Test log poisoning for code execution
8. Chain with file upload and code execution

## Validation

1. Demonstrate reading of sensitive files
2. Show code execution via file inclusion
3. Prove RFI by including remote files
4. Demonstrate log poisoning for code execution

## False Positives

- Application validates file paths against an allowlist
- Path traversal sequences are sanitized before use
- File inclusion uses hardcoded paths, not user input
- Input validation prevents directory traversal characters
- Web server blocks access to sensitive directories

## Impact

- Remote code execution via file inclusion
- Information disclosure via sensitive file reading
- Server compromise via log poisoning
- Data exfiltration via file download

## Pro Tips

1. Always test with /etc/passwd first - it is the universal LFI test case
2. Test encoding variants - applications often filter ../ but not encoded variants
3. Check for PHP wrappers - they are the most common LFI escalation path
4. Test log poisoning if LFI is confirmed - it is the most reliable RCE path
5. Test RFI with external URLs - some applications allow remote includes
6. Check file upload functionality - uploaded files may be includable

## Summary

File inclusion vulnerabilities range from information disclosure to remote code execution. Focus on path traversal, wrapper abuse, and log poisoning. The most critical escalation is from LFI to RCE via PHP wrappers or log poisoning.

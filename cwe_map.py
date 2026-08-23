"""
Maps common Bandit test IDs to human-readable CWE-style vulnerability
categories, for grouping and charting.
"""

CWE_MAP = {
    "B101": "Assert Used",
    "B102": "Exec Used",
    "B103": "Bad File Permissions",
    "B104": "Hardcoded Bind All Interfaces",
    "B105": "Hardcoded Password",
    "B106": "Hardcoded Password (func arg)",
    "B107": "Hardcoded Password (default)",
    "B108": "Insecure Temp File",
    "B110": "Try/Except Pass",
    "B112": "Try/Except Continue",
    "B201": "Flask Debug True",
    "B301": "Insecure Pickle",
    "B303": "Insecure Hash (MD5/SHA1)",
    "B304": "Insecure Cipher",
    "B305": "Insecure Cipher Mode",
    "B306": "Insecure mktemp",
    "B307": "Eval Used",
    "B310": "URL Open (SSRF risk)",
    "B311": "Insecure Random",
    "B312": "Telnet Usage",
    "B318": "XML minidom (XXE risk)",
    "B319": "XML pulldom (XXE risk)",
    "B320": "XML etree (XXE risk)",
    "B321": "FTP Usage",
    "B324": "Insecure Hash Function",
    "B401": "Import Telnetlib",
    "B403": "Import Pickle",
    "B404": "Import Subprocess",
    "B405": "Import XML (unsafe)",
    "B408": "Import XML minidom",
    "B501": "SSL Cert Verification Disabled",
    "B502": "SSL/TLS Weak Version",
    "B506": "YAML Load (unsafe)",
    "B601": "Shell Injection (paramiko)",
    "B602": "Subprocess with shell=True",
    "B603": "Subprocess without shell equals True",
    "B604": "Function with Shell Injection Risk",
    "B605": "OS System Command",
    "B606": "Start Process No Shell",
    "B607": "Partial Path Command",
    "B608": "SQL Injection (string build)",
    "B609": "Wildcard Injection",
    "B610": "Django extra() SQLi",
    "B611": "Django RawSQL",
    "B701": "Jinja2 Autoescape Off",
    "B702": "Mako Templates (XSS risk)",
    "B703": "Django mark_safe (XSS risk)",
}


def categorize(test_id: str) -> str:
    return CWE_MAP.get(test_id, f"Other ({test_id})")
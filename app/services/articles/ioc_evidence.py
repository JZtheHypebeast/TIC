"""Is a value in an article really an indicator of compromise?

Articles are full of values that only look like indicators: links to documentation, Windows' own
programs, hunting queries, fixed version numbers, contact addresses. So a candidate is kept only on
positive evidence that it belongs to the attacker:

    defanged            the author defanged it, which nobody does to a harmless value
    indicator_section   it is in an "Indicators of Compromise" section or table
    file_hash           it is a well-formed file hash, or a file name in the same row as one
    context             the text around it presents it as the attacker's (C2, payload, phishing, ...)

Hard exclusions apply first, whatever the evidence: non-public addresses, CDN and public DNS
addresses, major services (config/ioc_benign_domains.txt), and well-known system programs. Everything
dropped is reported with its reason so a run can be audited.
"""

from __future__ import annotations

import ipaddress
import re
from bisect import bisect_left, bisect_right
from functools import lru_cache
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from app.services.articles.sections import ADVICE, INDICATORS, map_sections, section_at

HIGH_CONFIDENCE = {"defanged", "indicator_section", "file_hash"}
_SHORT_LINE_WORDS = 14
_LONG_PARAGRAPH_WORDS = 120
_ROLE_WINDOW = 70
_BROADEST_IPV4_NETWORK = 12

# Cues that mark a whole paragraph as being about attacker infrastructure.
_STRONG_CUE = re.compile(
    r"\b(?:c2|c&c|cnc|command[- ](?:and|&)[- ]control|attacker[- ]controlled|actor[- ]controlled|malicious|malware|phish\w*|exfiltrat\w*|payloads?|"
    r"backdoor\w*|implants?|loaders?|droppers?|stealers?|skimmers?|drainers?|typosquat\w*|look-?alike|spoof\w*|threat actors?|trojan\w*|ransomware|botnet)\b",
    re.IGNORECASE,
)
# Weaker cues that only count in the value's own sentence.
_SENTENCE_CUE = re.compile(
    r"\b(?:attackers?|adversar\w+|hackers?|operators?|campaigns?|hosted|hosting|hosts?|connect\w*|contact\w*|communicat\w*|beacon\w*|callbacks?|resolv\w*|redirect\w*|"
    r"download\w*|fetch\w*|retriev\w*|registered|domains?|servers?|infrastructure|sinkhol\w*|seiz\w*|block\w*|warrants?|fake|rogue|lures?|impersonat\w*|"
    r"indicators?|iocs?|blocklist\w*|investigat\w*|victims?|compromised|stolen|drain\w*|skim\w*)\b",
    re.IGNORECASE,
)
_IP_CUE = re.compile(
    r"\b(?:ips?|ipv4|ipv6|c2|c&c|servers?|address(?:es)?|hosts?|hosted|connects?|connect(?:ed|ing|ion|ions)|beacon\w*|callback|ports?|resolv\w*|infrastructure|scann\w*|"
    r"exploit\w*|attack\w*|originat\w*|contact\w*|communicat\w*|download\w*|exfiltrat\w*|proxy|proxies|geolocat\w*|block\w*|tcp|udp)\b",
    re.IGNORECASE,
)
_FILE_CUE = re.compile(
    r"\b(?:malicious|malware|payloads?|droppers?|dropp(?:ed|ing|s)|drops|loaders?|stealers?|backdoor\w*|implants?|trojan\w*|disguis\w*|masquerad\w*|mimic\w*|named|called|"
    r"file ?names?|hidden|ransom notes?|web ?shells?|side-?load\w*|executes?|lures?|attachments?|persist\w*|check for|hunt for|look for|search for|marker file|defacement|weaponi[sz]ed|"
    r"attackers?|hackers?|threat actors?|operators?|plugins?|modules?|samples?|loads?|loaded|reflective\w*|sav(?:e|es|ed|ing)|writ(?:e|es|ing|ten)|stor(?:e|es|ed|ing)|installed (?:\S+ ){0,5}as)\b",
    re.IGNORECASE,
)
# File names that are data or source code say little by themselves, so they need a stronger cue.
_WEAK_FILE_EXTENSIONS = {
    "txt", "js", "json", "xml", "html", "htm", "ini", "conf", "cfg", "config", "properties", "yaml", "yml", "toml", "lock", "md", "java", "go", "c", "h", "cpp", "hpp", "rs",
    "cs", "ts", "tsx", "jsx", "class", "ico", "so", "php", "jsp", "asp", "aspx",
}
_WEAK_FILE_CUE = re.compile(_STRONG_CUE.pattern + r"|\b(?:attackers?|hackers?|operators?)\b", re.IGNORECASE)
# A file named after an exact release is the vendor's download, unless a report lists it with its hash.
_RELEASE_FILE_NAME = re.compile(r"\d+\.\d+\.\d+")
_FRAMEWORK_LIBRARY = re.compile(r"^(?:microsoft|system|windows)\.[\w.]+\.dll$")
_PACKAGE_CUE = re.compile(
    r"\b(?:malicious|malware|trojan\w*|backdoor\w*|compromised|impacted|infected|typosquat\w*|poison\w*|stealers?|victims?|told to run|tricked|supply[- ]chain)\b",
    re.IGNORECASE,
)
_EMAIL_CUE = re.compile(r"\b(?:sent from|sender|lures?|phish\w*|registered|registrant|attackers?|threat actors?|operators?|contact(?:ed)? the|ransom\w*|negotiat\w*|extort\w*|spam\w*|malicious|fake)\b", re.IGNORECASE)
_WALLET_CUE = re.compile(r"\b(?:wallets?|drain\w*|stolen|stole|theft|launder\w*|attackers?|hackers?|ransom\w*|sent to|transferred)\b", re.IGNORECASE)
_REGISTRY_CUE = re.compile(r"\b(?:persist\w*|malware|malicious|backdoor\w*|payloads?|attackers?|threat actors?|run key|autostart)\b", re.IGNORECASE)
# Remediation talk names fixed versions and update scripts, not indicators.
_REMEDIATION = re.compile(
    r"\b(?:upgrad\w+|updat(?:e|es|ed|ing) (?:to|your|the|their|by|using)|patch(?:ed|es)?\b|fixed (?:in|by|version)|install the latest|apply the|hotfix|run the following|remediat\w+|"
    r"update(?:s)? available|security update)\b",
    re.IGNORECASE,
)
# Words directly before a value that make it a reference rather than something the attacker owns.
_REFERENCE_LEFT = re.compile(
    r"(?:according to|reported by|published (?:by|on)|researchers? (?:at|from|with)|analysts? (?:at|from)|legitimate|official|genuine|the real|credit:|source:|courtesy of|image:|visit|website|maintained by|provided by)\W*(?:\w+\W+){0,2}$",
    re.IGNORECASE,
)
_NOT_A_FILE_HASH = re.compile(r"\b(?:guid|uuid|clsid|appid|app id|user ?id|account|token|api[- ]?key|secret|session|request id|trace id|tenant|ticket|commit|revision)\b", re.IGNORECASE)
_EXPLICIT_INDICATOR = re.compile(r"\b(?:indicators?|iocs?|malicious|c2|c&c)\b", re.IGNORECASE)
_PLACEHOLDER = re.compile(r"[<>{}\[\]]|\.\.\.|%s|\$\{|\bexample\b", re.IGNORECASE)
# Extensions that double as country TLDs or read as code: "libphp.so", "os.name", "user.email".
_AMBIGUOUS_TLDS = {"so", "rw", "name", "email", "properties", "domains", "py", "sh", "md", "pl", "rs", "cc", "mov", "zip", "java", "class", "system", "run", "object", "config", "link"}
_CODE_FIRST_LABELS = {"os", "sys", "java", "javax", "self", "this", "user", "system", "net", "org", "com", "android", "ios", "kernel", "ctx", "req", "res", "obj", "util", "utils", "app", "main", "foo", "bar"}
_REVERSED_DOMAIN_PREFIXES = {"com", "org", "net", "android", "io"}
_ROLE_MAILBOXES = {
    "security", "secure", "support", "info", "help", "abuse", "admin", "contact", "press", "media", "privacy", "tips", "tip", "disclosure", "psirt", "cert", "csirt",
    "noreply", "no-reply", "sales", "legal", "hello", "team", "feedback", "webmaster", "postmaster", "newsletter", "research", "editor", "news",
}
_DOCUMENTATION_HOST = re.compile(r"^(?:learn|docs?|support|help|developers?|developer|kb|community|blog|blogs|techcommunity|answers|wiki|academy|status|forum|forums)\.", re.IGNORECASE)
SANDBOX_HOSTS = ("talosintelligence.com", "virustotal.com", "bazaar.abuse.ch", "hybrid-analysis.com", "any.run", "joesandbox.com", "tria.ge", "malshare.com", "otx.alienvault.com")

# Addresses shared by a very large part of the internet: blocking one blocks thousands of sites.
_SHARED_NETWORKS = tuple(
    ipaddress.ip_network(value)
    for value in (
        # Cloudflare
        "173.245.48.0/20", "103.21.244.0/22", "103.22.200.0/22", "103.31.4.0/22", "141.101.64.0/18", "108.162.192.0/18", "190.93.240.0/20", "188.114.96.0/20",
        "197.234.240.0/22", "198.41.128.0/17", "162.158.0.0/15", "104.16.0.0/13", "104.24.0.0/14", "172.64.0.0/13", "131.0.72.0/22",
        # Public DNS resolvers
        "8.8.8.8/32", "8.8.4.4/32", "1.1.1.1/32", "1.0.0.1/32", "9.9.9.9/32", "149.112.112.112/32", "208.67.222.222/32", "208.67.220.220/32", "4.2.2.2/32",
    )
)
# Programs every system has, and well-known legitimate tools. Attackers run them, but a program's name
# alone identifies nothing. A masquerading copy is caught by its path instead (C:\Windows\Temp\svchost.exe).
SYSTEM_PROGRAMS = frozenset(
    """
    cmd.exe powershell.exe pwsh.exe powershell_ise.exe wscript.exe cscript.exe mshta.exe rundll32.exe regsvr32.exe regasm.exe regsvcs.exe msbuild.exe msiexec.exe installutil.exe
    certutil.exe bitsadmin.exe schtasks.exe at.exe sc.exe net.exe net1.exe netsh.exe netstat.exe nltest.exe ipconfig.exe whoami.exe tasklist.exe taskkill.exe systeminfo.exe wmic.exe
    wmiprvse.exe reg.exe regedit.exe vssadmin.exe wbadmin.exe bcdedit.exe wevtutil.exe fsutil.exe forfiles.exe findstr.exe curl.exe wget.exe tar.exe ssh.exe scp.exe sftp.exe ftp.exe
    svchost.exe lsass.exe services.exe smss.exe csrss.exe wininit.exe winlogon.exe explorer.exe dllhost.exe conhost.exe taskhost.exe taskhostw.exe taskeng.exe userinit.exe spoolsv.exe
    runtimebroker.exe searchindexer.exe searchapp.exe sihost.exe ctfmon.exe consent.exe werfault.exe wermgr.exe dwm.exe notepad.exe calc.exe mspaint.exe winword.exe excel.exe outlook.exe
    powerpnt.exe onedrive.exe teams.exe msteams.exe chrome.exe msedge.exe firefox.exe iexplore.exe safari.exe opera.exe brave.exe java.exe javaw.exe python.exe pythonw.exe node.exe bun.exe
    php.exe perl.exe ruby.exe git.exe code.exe sqlservr.exe sqlcmd.exe w3wp.exe httpd.exe nginx.exe vshost.exe vshost32.exe csc.exe vbc.exe cvtres.exe ngen.exe msdtc.exe nslookup.exe ping.exe
    tracert.exe arp.exe route.exe hostname.exe quser.exe qwinsta.exe mstsc.exe rdpclip.exe winrm.exe winrs.exe wsmprovhost.exe
    fodhelper.exe computerdefaults.exe eventvwr.exe sdclt.exe cmstp.exe slui.exe wusa.exe odbcconf.exe pcalua.exe fsquirt.exe printfilterpipelinesvc.exe wpcmon.exe jscript9.dll
    mavinject.exe bash.exe sh.exe zsh.exe sudo.exe
    quickassist.exe anydesk.exe teamviewer.exe rclone.exe screenconnect.exe atera.exe rustdesk.exe winscp.exe putty.exe filezilla.exe 7z.exe 7za.exe winrar.exe rar.exe nircmd.exe psexec.exe
    psexec64.exe procdump.exe procdump64.exe adfind.exe vcruntime140.dll vcruntime140_1.dll
    comsvcs.dll ntdll.dll kernel32.dll kernelbase.dll user32.dll advapi32.dll ws2_32.dll wininet.dll winhttp.dll ole32.dll oleaut32.dll shell32.dll msvcrt.dll mscoree.dll msi.dll
    amsi.dll dbghelp.dll wow64.dll clr.dll system.dll mscorlib.dll system.management.automation.dll mpclient.dll faultrep.dll version.dll cryptbase.dll secur32.dll samlib.dll netapi32.dll
    http.sys ntoskrnl.exe win32k.sys ntfs.sys tcpip.sys
    libc.so libdl.so libssl.so libcrypto.so libphp.so ld.so
    """.split()
)
# Names so common that they identify nothing on their own.
GENERIC_FILE_NAMES = frozenset(
    """
    index.php index.html index.htm index.js index.jsp index.asp index.aspx default.aspx default.asp logon.aspx login.php login.html login.aspx admin.php config.php config.json config.yaml
    config.yml config.toml config.ini config.xml settings.json settings.py package.json package-lock.json yarn.lock pnpm-lock.yaml composer.json composer.lock requirements.txt setup.py
    pyproject.toml poetry.lock uv.lock cargo.toml cargo.lock go.mod go.sum makefile dockerfile readme.md readme.txt license license.txt changelog.md changelog.txt claude.md agents.md
    manifest.json background.js content.js service-worker.js serviceworker.js extension.js main.js app.js server.js client.js bundle.js script.js test.py test.js test.sh main.py app.py
    run.sh install.sh update.sh setup.sh start.sh build.sh exploit.py poc.py wp-config.php wp-login.php xmlrpc.php web.config php.ini htaccess robots.txt sitemap.xml favicon.ico ads.txt app-ads.txt
    sellers.json authorized_keys tar.gz key.php action.php processor.php hosts passwd shadow id_rsa data.json output.txt log.txt debug.log error.log access.log application.properties
    logins.json profiles.ini winscp.ini key3.db key4.db cookies.sqlite wallet.dat places.sqlite profile.json resolv.conf main.go
    """.split()
)
_PATH_SYSTEM_LOCATION = re.compile(r"^(?:c:\\windows\\(?:system32|syswow64)\\|c:\\program files(?: \(x86\))?\\(?:microsoft|windows|common files|google\\chrome|mozilla)|/usr/(?:s?bin|lib)/|/s?bin/|/lib(?:64)?/)", re.IGNORECASE)
_GENERIC_REGISTRY_TAIL = re.compile(r"\\(?:run|runonce|runservices|currentversion|policies|software|microsoft|windows|windows nt|services|system|ndp|v4|full|overrides|controlset\d*|currentcontrolset)$", re.IGNORECASE)
_ETH_WALLET = re.compile(r"^0x[a-fA-F0-9]{40}$")
_BTC_WALLET = re.compile(r"^(?:bc1[a-z0-9]{25,62}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})$")
_TRON_WALLET = re.compile(r"^T[1-9A-HJ-NP-Za-km-z]{33}$")
# Types whose extractors already demand explicit wording such as 'mutex named "X"'.
_EXPLICIT_TYPES = {"mutex", "campaign_id", "k8s_daemonset", "container_name"}
_ROLES: tuple[tuple[str, re.Pattern[str]], ...] = tuple(
    (label, re.compile(pattern, re.IGNORECASE))
    for label, pattern in (
        ("C2", r"\b(?:c2|c&c|cnc|command[- ](?:and|&)[- ]control|beacon\w*|callback)\b"),
        ("Exfiltration", r"\bexfiltrat\w*"),
        ("Phishing", r"\b(?:phish\w*|lures?|spoof\w*|impersonat\w*|typosquat\w*|look-?alike|fake)\b"),
        ("Skimmer or drainer", r"\b(?:skimmers?|drainers?|magecart)\b"),
        ("Web shell", r"\bweb ?shells?\b"),
        ("Exploitation source", r"\b(?:exploit\w* attempts?|exploitation attempts?|scann\w*|brute[- ]?forc\w*)\b"),
        ("Ransom note", r"\bransom notes?\b"),
        ("Backdoor", r"\b(?:backdoor\w*|implants?|rat)\b"),
        ("Stealer", r"\bstealers?\b"),
        ("Payload delivery", r"\b(?:payloads?|droppers?|downloaders?|stagers?|loaders?|staging)\b"),
    )
)


@lru_cache(maxsize=1)
def _domain_lists() -> tuple[frozenset[str], frozenset[str]]:
    """(benign domains, shared platforms) from config/ioc_benign_domains.txt."""
    path = Path(__file__).resolve().parents[3] / "config" / "ioc_benign_domains.txt"
    lists: dict[str, set[str]] = {"benign": set(), "shared": set()}
    current = "benign"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return frozenset(), frozenset()
    for raw in lines:
        line = raw.strip().lower()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            current = line[1:-1]
            continue
        lists.setdefault(current, set()).add(line)
    return frozenset(lists["benign"]), frozenset(lists["shared"])


def _under(host: str, domains: frozenset[str]) -> str:
    """The listed domain that `host` is, or is a subdomain of; "" when there is none."""
    labels = host.lower().rstrip(".").split(".")
    for index in range(len(labels) - 1):
        candidate = ".".join(labels[index:])
        if candidate in domains:
            return candidate
    return ""


def is_benign_host(host: str) -> bool:
    """A major service that is not an indicator even as a subdomain."""
    return bool(_under(host, _domain_lists()[0]))


def public_address(value: str) -> tuple[bool, str]:
    """(usable as an indicator, reason when not) for an IP address or network."""
    try:
        network = ipaddress.ip_network(value, strict=False)
    except ValueError:
        return False, "invalid_address"
    if not network.is_global or network.is_multicast or network.is_reserved or network.network_address.is_unspecified:
        return False, "non_public_address"
    if network.version == 4 and network.prefixlen < _BROADEST_IPV4_NETWORK:
        return False, "network_too_broad"
    if any(network.version == shared.version and network.subnet_of(shared) for shared in _SHARED_NETWORKS):
        return False, "shared_cdn_or_dns"
    return True, ""


def is_excluded_value(kind: str, value: str) -> bool:
    """Today's hard exclusions, for a value an earlier run kept: the lists grow, stored runs do not change."""
    if kind in {"ip", "cidr"}:
        return not public_address(value)[0]
    if kind == "domain":
        return is_benign_host(value) or value.lower() in _domain_lists()[1]
    return False


def hash_is_plausible(value: str) -> bool:
    """A file hash looks random: digits and letters mixed, many distinct characters."""
    if value.isdigit() or value.isalpha():
        return False
    return len(set(value.lower())) >= 6


class IocScreen:
    """Judges indicator candidates against one article's text."""

    def __init__(self, text: str, defang_marks: list[int] | None = None, source_domains: set[str] | None = None) -> None:
        self.text = text
        self.lower = text.lower()
        self.marks = defang_marks or []
        self.source_domains = source_domains or set()
        self.sections = map_sections(text)
        self.line_starts = [0]
        for match in re.finditer(r"\n", text):
            self.line_starts.append(match.end())
        self.lines = text.split("\n")
        self.hash_lines = {index for index, line in enumerate(self.lines) if re.search(r"\b[a-fA-F0-9]{32,128}\b|\b[a-fA-F0-9]{16,64} [a-fA-F0-9]{16,64}\b", line)}

    def screen(self, candidates: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
        """(kept candidates, annotated with their evidence; dropped values with the reason)."""
        kept: list[dict[str, Any]] = []
        dropped: list[dict[str, str]] = []
        for candidate in candidates:
            evidence, role, reason = self.judge(candidate)
            if evidence:
                item = dict(candidate)
                item["evidence"] = evidence
                item["confidence"] = "high" if evidence in HIGH_CONFIDENCE else "medium"
                if role:
                    item["role"] = role
                kept.append(item)
            else:
                dropped.append({"type": str(candidate.get("type")), "value": str(candidate.get("value")), "reason": reason})
        return kept, dropped

    def judge(self, candidate: dict[str, Any]) -> tuple[str, str, str]:
        """(evidence or "", role, reason when dropped)."""
        kind = str(candidate.get("type") or "")
        value = str(candidate.get("value") or "")
        if kind == "hash":
            return self._judge_hash(value)
        if kind in {"ip", "cidr"}:
            return self._judge_address(kind, value)
        if kind == "domain":
            return self._judge_domain(value)
        if kind == "url":
            return self._judge_url(value)
        if kind == "email":
            return self._judge_email(value)
        if kind == "filetype":
            return self._judge_file(value)
        if kind == "path":
            return self._judge_path(value)
        if kind == "registry_key":
            return self._judge_registry(value)
        if kind == "package":
            return self._judge_package(value)
        if kind == "wallet":
            return self._judge_wallet(value)
        if kind in _EXPLICIT_TYPES:
            return "context", "", ""
        return "", "", "not_an_indicator_type"

    # -- one judgement per type --------------------------------------------------------------

    def _judge_hash(self, value: str) -> tuple[str, str, str]:
        if not hash_is_plausible(value):
            return "", "", "not_random_enough_for_a_hash"
        for position in self._positions(value, boundary=r"(?<![a-z0-9])", end_boundary=r"(?![a-z0-9])") or [-1]:
            if position >= 0 and _NOT_A_FILE_HASH.search(self.lower[max(0, position - 40) : position]):
                return "", "", "identifier_not_a_file_hash"
        return "file_hash", "", ""

    def _judge_address(self, kind: str, value: str) -> tuple[str, str, str]:
        usable, reason = public_address(value)
        if not usable:
            return "", "", reason
        positions = self._positions(value.split("/", 1)[0], boundary=r"(?<![\w.:])", end_boundary=r"(?![\w]|\.\d)")
        evidence = self._strong_evidence(positions)
        if evidence:
            return evidence, self._role_at(positions), ""
        for position in positions:
            after = self.text[position + len(value) : position + len(value) + 7]
            sentence = self._sentence(position)
            if re.match(r"\s*:\s*\d{2,5}\b", after) or _IP_CUE.search(sentence) or _STRONG_CUE.search(sentence):
                return "context", self._role_at(positions), ""
        return "", "", "no_evidence"

    def _judge_domain(self, value: str) -> tuple[str, str, str]:
        if _looks_like_address(value):
            return "", "", "address_typed_as_domain"
        benign, shared = _domain_lists()
        if value in self.source_domains or _under(value, benign):
            return "", "", "benign_service"
        if value in shared:
            return "", "", "shared_platform"
        first, tld = value.split(".", 1)[0], value.rsplit(".", 1)[-1]
        positions = self._positions(value, boundary=r"(?<![\w.-])", end_boundary=r"(?![\w-])")
        if first in _REVERSED_DOMAIN_PREFIXES and not any(self._defanged(position) for position in positions):
            return "", "", "reads_as_code_or_file"  # com.abc.nexus is an app package, even in an indicator table
        evidence = self._strong_evidence(positions)
        if evidence:
            return evidence, self._role_at(positions), ""
        if tld in _AMBIGUOUS_TLDS or first in _CODE_FIRST_LABELS:
            return "", "", "reads_as_code_or_file"
        if self._context_evidence(positions):
            return "context", self._role_at(positions), ""
        return "", "", "no_evidence"

    def _judge_url(self, value: str) -> tuple[str, str, str]:
        if _PLACEHOLDER.search(value):
            return "", "", "placeholder"
        try:
            parsed = urlparse(value)
        except ValueError:
            return "", "", "invalid_url"
        host = (parsed.hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        benign, shared = _domain_lists()
        if host in self.source_domains:
            return "", "", "benign_service"
        positions = self._positions(value, boundary=r"", end_boundary=r"")
        evidence = self._strong_evidence(positions)
        known = _under(host, benign) or (host if host in shared else "")
        if known:
            # A harmless host needs an explicit listing and a path that names something on it.
            if _DOCUMENTATION_HOST.match(host) or not evidence or len(parsed.path.strip("/")) < 3:
                return "", "", "benign_service"
            return evidence, self._role_at(positions), ""
        if evidence:
            return evidence, self._role_at(positions), ""
        if _DOCUMENTATION_HOST.match(host):
            return "", "", "reference_link"
        if any(_STRONG_CUE.search(self._sentence(position)) or _SENTENCE_CUE.search(self._sentence(position)) for position in positions if self._section(position) != ADVICE):
            return "context", self._role_at(positions), ""
        return "", "", "no_evidence"

    def _judge_email(self, value: str) -> tuple[str, str, str]:
        local, _, domain = value.lower().partition("@")
        benign, _shared = _domain_lists()
        if local in _ROLE_MAILBOXES or domain in self.source_domains or _under(domain, benign):
            return "", "", "contact_address"
        positions = self._positions(value, boundary=r"(?<![\w.+-])", end_boundary=r"(?![\w-])")
        evidence = self._strong_evidence(positions)
        if evidence:
            return evidence, self._role_at(positions), ""
        if any(_EMAIL_CUE.search(self._paragraph(position)) for position in positions):
            return "context", self._role_at(positions), ""
        return "", "", "no_evidence"

    def _judge_file(self, value: str) -> tuple[str, str, str]:
        name = value.lower()
        if name in SYSTEM_PROGRAMS or _FRAMEWORK_LIBRARY.match(name):
            return "", "", "system_program"
        if name in GENERIC_FILE_NAMES:
            return "", "", "generic_file_name"
        if _under(name, _domain_lists()[1]) or _under(name, _domain_lists()[0]):
            return "", "", "shared_platform"  # transfer.sh is a file-sharing site, not a shell script
        positions = self._positions(value, boundary=r"(?<![\w-])", end_boundary=r"(?![\w-])")
        # Inside a URL the file is already covered by the URL itself.
        standalone = [position for position in positions if "://" not in self._token(position)]
        for position in standalone:
            if self._next_to_hash(position):
                return "file_hash", "", ""
        evidence = self._strong_evidence(standalone)
        if evidence:
            return evidence, "", ""
        if _RELEASE_FILE_NAME.search(name):
            return "", "", "no_evidence"
        cue = _WEAK_FILE_CUE if name.rsplit(".", 1)[-1] in _WEAK_FILE_EXTENSIONS else _FILE_CUE
        for position in standalone:
            sentence = self._sentence(position)
            if self._section(position) != ADVICE and cue.search(sentence) and not _REMEDIATION.search(sentence):
                return "context", self._role_at([position]), ""
        return "", "", "no_evidence"

    def _judge_path(self, value: str) -> tuple[str, str, str]:
        name = re.split(r"[\\/]", value)[-1].lower()
        if _PATH_SYSTEM_LOCATION.match(value) and (name in SYSTEM_PROGRAMS or "." not in name):
            return "", "", "system_program"
        if _PLACEHOLDER.search(value):
            return "", "", "placeholder"
        positions = self._positions(value, boundary=r"(?<![\w-])", end_boundary=r"(?![\w-])")
        evidence = self._strong_evidence(positions)
        if evidence:
            return evidence, "", ""
        for position in positions:
            sentence = self._sentence(position)
            # A full path is far less ambiguous than a bare file name, so the paragraph may carry the cue.
            if self._section(position) != ADVICE and (_FILE_CUE.search(sentence) or _STRONG_CUE.search(self._paragraph(position))) and not _REMEDIATION.search(sentence):
                return "context", self._role_at([position]), ""
        return "", "", "no_evidence"

    def _judge_registry(self, value: str) -> tuple[str, str, str]:
        if _GENERIC_REGISTRY_TAIL.search(value.rstrip("\\")):
            return "", "", "generic_registry_key"
        positions = self._positions(value, boundary=r"", end_boundary=r"")
        evidence = self._strong_evidence(positions)
        if evidence:
            return evidence, "", ""
        for position in positions:
            sentence = self._sentence(position)
            if self._section(position) != ADVICE and _REGISTRY_CUE.search(sentence) and not _REMEDIATION.search(sentence):
                return "context", "", ""
        return "", "", "no_evidence"

    def _judge_package(self, value: str) -> tuple[str, str, str]:
        name, _, version = value.partition("==")
        needles = [f"{name}=={version}", f"{name}@{version}", f"{name} {version}", name] if version else [name]
        positions = [position for needle in needles for position in self._positions(needle, boundary=r"(?<![\w-])", end_boundary=r"(?![\w-])")]
        evidence = self._strong_evidence(positions)
        if evidence:
            return evidence, "", ""
        for position in positions:
            sentence = self._sentence(position)
            if not _REMEDIATION.search(sentence) and _PACKAGE_CUE.search(sentence):
                return "context", "", ""
        return "", "", "no_evidence"

    def _judge_wallet(self, value: str) -> tuple[str, str, str]:
        if not (_ETH_WALLET.match(value) or _BTC_WALLET.match(value) or _TRON_WALLET.match(value)):
            return "", "", "not_a_wallet_address"
        positions = self._positions(value, boundary=r"(?<![a-z0-9])", end_boundary=r"(?![a-z0-9])")
        evidence = self._strong_evidence(positions)
        if evidence:
            return evidence, "", ""
        if any(_WALLET_CUE.search(self._paragraph(position)) for position in positions):
            return "context", "", ""
        return "", "", "no_evidence"

    # -- evidence ----------------------------------------------------------------------------

    def _strong_evidence(self, positions: list[int]) -> str:
        """Defanged by the author, or a row of an indicator section."""
        for position in positions:
            if self._defanged(position):
                return "defanged"
        for position in positions:
            if self._section(position) == INDICATORS and self._line_is_tabular(position):
                return "indicator_section"
        for position in positions:
            if self._section(position) == ADVICE and _EXPLICIT_INDICATOR.search(self._line(position)):
                return "indicator_section"
        return ""

    def _context_evidence(self, positions: list[int]) -> bool:
        """The text around the value presents it as the attacker's."""
        for position in positions:
            if self._section(position) == ADVICE:
                continue
            left = self.text[max(self._line_start(position), position - 60) : position]
            if _REFERENCE_LEFT.search(left):
                continue
            sentence = self._sentence(position)
            if _STRONG_CUE.search(sentence) or _SENTENCE_CUE.search(sentence) or _STRONG_CUE.search(self._paragraph(position)):
                return True
            if self._line_is_tabular(position) and any(_STRONG_CUE.search(cell) for cell in self._neighbours(position)):
                return True
        return False

    def _next_to_hash(self, position: int) -> bool:
        """The same table row as a hash: its own line, or a short line beside one."""
        index = self._line_index(position)
        if not self._line_is_tabular(position):
            return False
        return any(neighbour in self.hash_lines for neighbour in (index, index - 1, index + 1))

    def _role_at(self, positions: list[int]) -> str:
        """What the value is used for, in the report's own words when it says so."""
        for position in positions:
            # Close to the value: in a long sentence a word further away usually describes something else.
            places = [self.text[max(self._line_start(position), position - _ROLE_WINDOW) : position + _ROLE_WINDOW].split("\n", 1)[0]]
            index = self._line_index(position)
            # In a flattened table row the description is the cell after the value.
            if self._line_is_tabular(position) and index + 1 < len(self.lines) and len(self.lines[index + 1].split()) <= _SHORT_LINE_WORDS:
                places.append(self.lines[index + 1])
            for place in places:
                for label, pattern in _ROLES:
                    if pattern.search(place):
                        return label
        return ""

    # -- text geometry -----------------------------------------------------------------------

    def _positions(self, value: str, *, boundary: str, end_boundary: str) -> list[int]:
        needle = value.lower()
        if not needle:
            return []
        if not boundary and not end_boundary:
            found, start = [], 0
            while (index := self.lower.find(needle, start)) != -1:
                found.append(index)
                start = index + len(needle)
            return found
        return [match.start() for match in re.finditer(boundary + re.escape(needle) + end_boundary, self.lower)]

    def _section(self, position: int) -> str:
        return section_at(self.sections, position)

    def _token_span(self, position: int) -> tuple[int, int]:
        """The whitespace-delimited token that holds a position."""
        start = position
        while start > 0 and not self.text[start - 1].isspace():
            start -= 1
        end = position
        while end < len(self.text) and not self.text[end].isspace():
            end += 1
        return start, end

    def _token(self, position: int) -> str:
        start, end = self._token_span(position)
        return self.text[start:end]

    def _defanged(self, position: int) -> bool:
        """A defang replacement inside the token that holds the value."""
        start, end = self._token_span(position)
        index = bisect_left(self.marks, start)
        return index < len(self.marks) and self.marks[index] <= end

    def _line_index(self, position: int) -> int:
        return bisect_right(self.line_starts, position) - 1

    def _line_start(self, position: int) -> int:
        return self.line_starts[self._line_index(position)]

    def _line(self, position: int) -> str:
        return self.lines[self._line_index(position)]

    def _line_is_tabular(self, position: int) -> bool:
        return len(self._line(position).split()) <= _SHORT_LINE_WORDS

    def _neighbours(self, position: int) -> list[str]:
        """Short lines next to this one, which are the other cells of a flattened table row."""
        index = self._line_index(position)
        cells = []
        for neighbour in (index + 1, index - 1, index + 2, index - 2):
            if 0 <= neighbour < len(self.lines) and 0 < len(self.lines[neighbour].split()) <= _SHORT_LINE_WORDS:
                cells.append(self.lines[neighbour])
        return cells

    def _sentence_spans(self, position: int) -> tuple[list[tuple[int, int]], int]:
        """Sentences of the line holding `position`, as offsets, and the index of the one holding it."""
        start = self._line_start(position)
        line = self._line(position)
        spans: list[tuple[int, int]] = []
        begin = 0
        for match in re.finditer(r"(?<=[.!?])[\"')\]]?\s+(?=[\"'(\[]?[A-Z0-9])", line):
            spans.append((start + begin, start + match.start()))
            begin = match.end()
        spans.append((start + begin, start + len(line)))
        index = next((i for i, (_s, e) in enumerate(spans) if position <= e), len(spans) - 1)
        return spans, index

    def _sentence(self, position: int) -> str:
        spans, index = self._sentence_spans(position)
        return self.text[spans[index][0] : spans[index][1]]

    def _paragraph(self, position: int) -> str:
        """The value's paragraph; two sentences either way when the paragraph is very long."""
        line = self._line(position)
        if len(line.split()) <= _LONG_PARAGRAPH_WORDS:
            return line
        spans, index = self._sentence_spans(position)
        return self.text[spans[max(0, index - 2)][0] : spans[min(len(spans) - 1, index + 2)][1]]


def _looks_like_address(value: str) -> bool:
    try:
        ipaddress.ip_address(value)
    except ValueError:
        return False
    return True

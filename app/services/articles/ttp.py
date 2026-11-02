"""MITRE ATT&CK techniques per article, each with the sentence that proves it.

The local LLM cannot map behaviour to technique IDs (measured 2026-11-02: 63% of its IDs do not match
the name it gives them, over half its answers are the same two techniques, and of 58 proposals with a
verified quote the only one to pass was wrong), so it is not asked. Techniques come from:

    stated      the report itself names the technique ID (vendor reports often have a mapping table)
    described   a sentence of the story describes the behaviour, matched by the rules below

Only what the report shows the attacker doing counts. Advice and hunting sections are skipped, and so
are sentences about what a flaw could allow, what defenders should do, or what did not happen.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable

from app.services.articles.sections import ADVICE, map_sections, section_at

MAX_EVIDENCE_CHARS = 260
_MIN_SENTENCE_WORDS = 6
# These report types discuss threats in general; a generic sentence in them is not an observed attack.
NO_BEHAVIOUR_RULES_FOR = {"product_update", "opinion_editorial"}
TACTIC_ORDER = (
    "Reconnaissance", "Resource Development", "Initial Access", "Execution", "Persistence", "Privilege Escalation", "Stealth", "Defense Impairment",
    "Credential Access", "Discovery", "Lateral Movement", "Collection", "Command and Control", "Exfiltration", "Impact",
)

_EXPLICIT_ID = re.compile(r"(?<![\w.-])T\d{4}(?:\.\d{3})?(?![\w-])")
_ATTACK_CONTEXT = re.compile(r"\b(?:att&ck|mitre|ttps?)\b", re.IGNORECASE)
# Context about other campaigns or the past rather than the attack this report describes.
_BACKGROUND = re.compile(
    r"\b(?:until recently|historically|in the past|previous(?:ly)?|earlier this (?:year|month)|last (?:week|month|year)|is known to|are known to|has been known|also detailed|in a separate|"
    r"separately|related:|since (?:january|february|march|april|may|june|july|august|september|october|november|december|\d{4})|has (?:also )?(?:added|flagged)|have also been (?:abused|used|exploited)|"
    r"has also been (?:used|abused|exploited)|typically|commonly|often used|in general|generally|major (?:risk|concern|threat)|poses? a)\b",
    re.IGNORECASE,
)
# Sentences that are not about something an attacker did.
_NOT_OBSERVED = re.compile(
    r"\b(?:could|might)\b|\bmay (?:allow|enable|lead|result|be|have)\b|\bwould (?:allow|enable|let|lead)\b|\bcan (?:allow|enable|let|lead)\b|\b(?:can|could|may) be (?:exploited|abused|used)\b|\bif exploited\b|"
    r"\b(?:attackers?|hackers?|threat actors?) can\b|\bunclear\b|\bfor demonstration\b|\bwe (?:will|can|then) use\b|"
    r"\bsuccessful(?:ly)? exploit\w*|\ballow(?:s|ing)? (?:an? |the )?(?:\w+[- ]){0,3}(?:attackers?|adversar\w+|actors?)\b|\b(?:enables?|lets?) (?:an? |the )?(?:\w+[- ]){0,3}attackers?\b|"
    r"\b(?:an?|the) (?:\w+[- ]){0,2}attacker (?:can|may)\b|\bno evidence\b|\bnot (?:been )?(?:observed|seen|detected|used|exploited)\b|\b(?:did|does|do) not\b|\bwithout\b|\bhypothetical|\btheoretical|"
    r"\bin theory\b|\bproof[- ]of[- ]concept\b|\bpoc\b|\bpwn2own\b|\bresearchers? (?:demonstrated|showed|found that)\b|\bis a technique\b|\b(?:techniques?|attacks?|methods?|tactics?|threats?) such as\b|"
    r"\bno\b|\bnot all\b|\black(?:s|ing)?\b|\bnever\b",
    re.IGNORECASE,
)
_ADVICE_WORDS = re.compile(
    r"\b(?:should|must|recommend\w*|advis\w+|warn(?:s|ed|ing)? (?:of|about|that|against|customers|users)|best practices?|mitigat\w+|defenders?|organi[sz]ations? (?:can|need|may)|administrators? (?:can|may)|monitor(?:ing)? (?:for|the)|hunt(?:ing)? for|"
    r"look(?:ing)? for|alert(?:s|ing)? on|detect(?:s|ion|ions|ing)?|to (?:protect|prevent|defend|mitigate|detect)|consider (?:disabling|blocking|enabling)|ensure|make sure|how to|we (?:recommend|advise))\b",
    re.IGNORECASE,
)
# A year before last in a sentence marks history ("the SolarWinds compromise in December 2020").
_PAST_YEAR = re.compile(r"\b(?:in|during|since|from|back in)\s+(?:\w+\s+)?(20\d{2})\b", re.IGNORECASE)
_IMPERATIVE_START = re.compile(r"^\W*(?:disable|enable|block|monitor|restrict|review|audit|patch|update|upgrade|rotate|enforce|use|apply|remove|limit|configure|implement|require|deploy|hunt|check|search|look|investigate|identify|isolate|reset|turn off|harden)\b", re.IGNORECASE)
_CODE_LINE = re.compile(r"^\s*(?:\||\{|\}|\"|let\s|//|#!|\$|>|if\(|or\s*\()|=~|~=|\bin~\s*\(|\bwhere\s+\w+\s*(?:==|!=|has|contains)|\b[a-z]+_[a-z]+_[a-z_]+\b")
_CODE_SYMBOLS = re.compile(r"[=(){}|\"~\\<>]")
_MAX_CODE_SYMBOL_SHARE = 0.06
_WORD_GAP = r"(?:[\w'.-]+\s+)"


def _gap(most: int) -> str:
    return f"{_WORD_GAP}{{0,{most}}}"


_EXPLOIT_VERB = r"(?:exploit(?:ed|ing|s)?|actively exploit\w*|exploitation of|weaponi[sz]ed|abus(?:ed|ing)|target(?:ed|ing))"
_FLAW = r"(?:vulnerabilit(?:y|ies)|flaws?|zero[- ]days?|0[- ]?days?|bugs?|cve-\d{4}-\d{4,7}|rce|n-day)"
_EDGE = (
    r"(?:public[- ]facing|internet[- ](?:facing|exposed)|edge devices?|web ?(?:servers?|applications?|apps?)|servers?|appliances?|gateways?|firewalls?|vpns?|routers?|portals?|cms|sd-wan|exchange|sharepoint|"
    r"ivanti|citrix|netscaler|forti\w+|pan-os|globalprotect|cisco|sonicwall|wordpress|drupal|magento|adobe commerce|php2?\w*|confluence|gitlab|oracle|peoplesoft|sap|langflow|apis?)"
)
_THEFT_VERB = r"(?:steal\w*|stole|stolen|harvest\w*|exfiltrat\w*|extract\w*|dump\w*|collect\w*|grab\w*|captur\w*|siphon\w*)"

# (technique ID, behaviour). Patterns are searched per sentence, case-insensitively. Sub-techniques come
# with their parent where the wording supports only the parent; the parent is dropped when a child hits.
_BEHAVIOURS: tuple[tuple[str, str], ...] = (
    # Reconnaissance and resource development
    ("T1583.001", rf"\bregister(?:ed|ing|s)?\s+{_gap(4)}(?:typosquat\w*|look-?alike|fake|malicious|spoofed|new)?\s*domains?\b|\btyposquat\w*\s+domains?\b|\blook-?alike\s+domains?\b"),
    ("T1583.008", rf"\b(?:via|through|using|distributed|delivered|served|spread\w*)\s+{_gap(3)}malvertising\b|\bmalvertising\s+(?:campaigns?|attacks?)\b|\bmalicious\s+(?:ads|advertisements?)\b"),
    ("T1584", rf"\bcompromised\s+{_gap(2)}(?:wordpress\s+)?(?:websites?|sites?|routers?|servers?)\s+{_gap(3)}(?:to host|as (?:c2|proxies|relays?|infrastructure)|to (?:distribute|serve|deliver))"),
    ("T1587.001", rf"\b(?:custom|bespoke|in-house)\s+{_gap(2)}(?:malware|backdoors?|implants?|loaders?|rats?)\b"),
    ("T1588.007", rf"\b(?:attackers?|threat actors?|actors?|hackers?|operators?|adversar\w+)\b[^.]{{0,90}}\b(?:us(?:ed|ing|es?)|leverag\w+|rel(?:y|ied|ying) on)\s+{_gap(3)}(?:ai|llms?|large language models?|generative ai|ai[- ](?:powered|assisted|generated))\b|\b(?:likely|suspected|apparently) (?:generated|written|created) (?:using|with|by) (?:an? )?(?:ai|llm)\b"),
    ("T1608.006", r"\bseo[- ]poison\w*\b"),
    ("T1650", r"\binitial access brokers?\b"),
    # Initial access
    ("T1566.001", rf"\b(?:phishing|spear-?phishing|malicious|weaponi[sz]ed)\s+{_gap(3)}attachments?\b|\be-?mails?\s+with\s+{_gap(3)}attach(?:ed|ments?)\b|\battachments?\s+{_gap(4)}(?:phishing|malicious)\b"),
    ("T1566.002", r"\b(?:phishing|spear-?phishing)\b[^.]{0,80}\b(?:links?|urls?)\b|\bmalicious\s+(?:links?|urls?)\b[^.]{0,60}\b(?:e-?mails?|messages?|phishing)\b"),
    ("T1566.003", r"\b(?:phish\w*|lures?|impersonat\w+|pos\w+ as)\b[^.]{0,70}\b(?:(?:via|through|over|on|in|using) (?:microsoft )?(?:teams|slack|whatsapp|telegram|linkedin|signal|discord))\b"),
    ("T1566.004", r"\bvishing\b|\bvoice phishing\b|\bcallback phishing\b|\bphone calls? (?:from|impersonating|posing)\b"),
    ("T1566", r"\b(?:spear-?)?phishing\s+(?:e-?mails?|campaigns?|attacks?|lures?|messages?|pages?|kits?|sites?|domains?)\b|\bspear-?phish\w*\b"),
    ("T1190", rf"\b{_EXPLOIT_VERB}\b[^.]{{0,90}}\b{_FLAW}\b[^.]{{0,70}}\b{_EDGE}\b|\b{_EXPLOIT_VERB}\b[^.]{{0,60}}\b{_EDGE}\b[^.]{{0,70}}\b{_FLAW}\b|\b{_EDGE}\b[^.]{{0,60}}\b{_FLAW}\b[^.]{{0,40}}\b(?:actively |being |under active )exploit\w*"),
    ("T1133", rf"\b(?:stolen|compromised|valid|leaked)\s+{_gap(2)}(?:vpn|rdp|citrix|remote access)\s+{_gap(1)}(?:credentials?|accounts?|logins?)\b|\b(?:logged|logging|log) in(?:to)?\s+{_gap(3)}(?:vpn|rdp|citrix)\b"),
    ("T1078", rf"\b(?:us(?:ed|ing|es)|with|via|through|leverag\w+|abus(?:ed|ing))\s+{_gap(2)}(?:stolen|compromised|valid|leaked|purchased|legitimate)\s+{_gap(2)}(?:credentials?|accounts?|logins?|passwords?)\b|\baccess\w*\s+{_gap(4)}(?:stolen|compromised|valid)\s+credentials?\b"),
    ("T1189", r"\bdrive-?by\s+(?:downloads?|compromises?|attacks?)\b|\bwatering[- ]hole\s+(?:attacks?|campaigns?|sites?|websites?)\b"),
    ("T1195.001", rf"\b(?:malicious|trojani[sz]ed|compromised|typosquat\w*|poisoned|backdoored)\s+{_gap(2)}(?:npm|pypi|rubygems|maven|nuget|crates?\.io|dependenc(?:y|ies)|packages?)\b|\bdependency confusion\b"),
    ("T1195.002", rf"\bsupply[- ]chain\s+(?:attacks?|compromises?|campaigns?|breach\w*)\b|\btrojani[sz]ed\s+{_gap(2)}(?:versions?|updates?|installers?|extensions?|builds?|software)\b"),
    ("T1199", rf"\btrusted relationship\b|\b(?:compromised|via|through)\s+{_gap(2)}(?:third[- ]party|managed service provider|msp|vendor|supplier)\s+{_gap(2)}(?:access|account|credentials?|tool|platform)\b"),
    ("T1091", r"\b(?:infected|malicious)\s+usb\b|\bspreads?\s+(?:via|through|over)\s+usb\b"),
    # Execution
    ("T1059.001", rf"\b(?:execut\w+|ran|runs?|launch\w*|invok\w*|spawn\w*|download\w*|us(?:ed|ing|es)|via|through|base64-encoded|obfuscated|encoded|malicious)\s+{_gap(2)}powershell\b|\bpowershell\s+(?:scripts?|commands?|payloads?|loaders?|stagers?|downloaders?|one-liners?|cradles?|backdoors?)\b"),
    ("T1059.003", rf"\b(?:execut\w+|ran|runs?|launch\w*|spawn\w*|via|through)\s+{_gap(2)}cmd(?:\.exe)?\b|\bcmd(?:\.exe)?\s+/c\b|\bbatch\s+(?:scripts?|files?)\b"),
    ("T1059.004", r"\b(?:bash|shell)\s+scripts?\b|\bbash -c\b|\b/bin/(?:ba)?sh\b|\breverse shells?\b"),
    ("T1059.005", r"\bvbscript\b|\b\w+\.vbs\b|\b(?:vba|malicious|excel|word|office)\s+macros?\b"),
    ("T1059.006", r"\bpython\s+(?:scripts?|backdoors?|payloads?|loaders?|stealers?|malware|implants?|rats?)\b|\bpython-based\s+(?:\w+\s+)?(?:backdoors?|malware|loaders?|stealers?|rats?|implants?)\b"),
    ("T1059.007", r"\b(?:malicious|obfuscated)\s+(?:javascript|js)\b|\b(?:javascript|js|node\.js)\s+(?:loaders?|payloads?|droppers?|stagers?|backdoors?|skimmers?|malware)\b|\bwscript\b|\bjscript\b"),
    ("T1203", rf"\b{_EXPLOIT_VERB}\b[^.]{{0,70}}\b(?:browser|chrome|safari|firefox|webkit|office|word|excel|pdf reader|adobe reader|outlook)\b[^.]{{0,50}}\b{_FLAW}\b"),
    ("T1204.001", rf"\b(?:trick|lur|convinc|entic|deceiv)\w*\b[^.]{{0,70}}\bclick\w*\b"),
    ("T1204.002", rf"\b(?:trick|lur|convinc|entic|deceiv)\w*\b[^.]{{0,90}}\b(?:open\w*|download\w*|install\w*|run|running|execut\w*)\b|\bfake\s+(?:installers?|updates?)\b"),
    ("T1204.004", r"\bclickfix\b|\bfilefix\b|\bpast(?:e|es|ed|ing)\s+(?:\w+\s+){0,4}(?:commands?|scripts?)\b"),
    ("T1053.005", rf"\bscheduled\s+tasks?\b|\bschtasks\b"),
    ("T1053.003", r"\bcron\s?(?:jobs?|tabs?)\b|\bcrontabs?\b"),
    ("T1047", r"\bwmi\b|\bwmic\b|\bwindows management instrumentation\b"),
    ("T1569.002", r"\bpsexec\b|\bsmbexec\b"),
    ("T1609", r"\bkubectl\s+exec\b|\bdocker\s+exec\b"),
    ("T1610", rf"\bdaemonsets?\b|\bdeploy\w*\s+{_gap(3)}(?:privileged|malicious|rogue)\s+(?:containers?|pods?)\b"),
    ("T1698", r"\bindirect prompt injection\b"),
    ("T1699", r"\bprompt injection\b|\bjailbreak\s+(?:instructions|prompts?)\b"),
    # Persistence
    ("T1547.001", r"\brun keys?\b|\bcurrentversion\\run\b|\bstartup folder\b|\bstart menu\\programs\\startup\b"),
    ("T1543.003", rf"\bwindows services?\b[^.]{{0,40}}\b(?:creat\w*|install\w*|regist\w*|malicious)\b|\b(?:creat\w*|install\w*|regist\w*)\s+{_gap(3)}(?:malicious\s+|new\s+)?(?:windows\s+)?services?\b[^.]{{0,20}}\bpersist\w*|\binstall\w*\s+(?:itself\s+)?as\s+a\s+(?:windows\s+)?service\b"),
    ("T1543.002", r"\bsystemd\s+(?:services?|units?|timers?)\b"),
    ("T1543.001", r"\blaunch\s?agents?\b"),
    ("T1543.004", r"\blaunch\s?daemons?\b"),
    ("T1505.003", r"\bweb\s?shells?\b"),
    ("T1136", rf"\bcreat\w+\s+{_gap(3)}(?:admin\w*|rogue|backdoor|new|local|privileged|hidden)\s+{_gap(1)}accounts?\b"),
    ("T1098.004", r"\bauthorized_keys\b"),
    ("T1546.004", r"\b(?:\.bashrc|\.zshrc|\.bash_profile)\b"),
    ("T1574.001", r"\bdll\s+(?:side-?loading|search[- ]order|hijack\w*)\b|\bside-?load\w*\b"),
    ("T1176.001", rf"\b(?:malicious|fake|rogue|trojani[sz]ed|hijack\w*|impersonat\w*)\s+{_gap(3)}(?:browser|chrome|firefox|edge)\s+{_gap(1)}(?:extensions?|add-?ons?)\b|\b(?:browser|chrome|firefox)\s+{_gap(1)}(?:extensions?|add-?ons?)\s+{_gap(3)}(?:malicious|hijack\w*|steal\w*|impersonat\w*)\b"),
    ("T1176", rf"\b(?:malicious|fake|rogue|trojani[sz]ed)\s+{_gap(3)}(?:vs code|cursor|ide|code)\s+{_gap(2)}extensions?\b"),
    ("T1542", r"\bbootkits?\b|\buefi\s+(?:implants?|rootkits?|malware)\b|\bfirmware\s+implants?\b"),
    ("T1556", rf"\b(?:modif\w+|patch\w+|backdoor\w*|hook\w*)\s+{_gap(3)}(?:authentication|pam module|lsass)\b"),
    ("T1554", rf"\btrojani[sz]ed\s+{_gap(2)}binar(?:y|ies)\b"),
    # Privilege escalation
    ("T1068", rf"\b{_EXPLOIT_VERB}\b[^.]{{0,80}}\b(?:privilege escalation|escalate privileges|local privilege|elevation of privilege)\b|\bbyovd\b|\bbring your own vulnerable driver\b|\bpwnkit\b"),
    ("T1548.002", r"\buac\s+bypass\b|\bbypass\w*\s+(?:the\s+)?uac\b|\bfodhelper\b"),
    ("T1055.012", r"\bprocess hollowing\b"),
    ("T1055", rf"\bprocess injection\b|\binject\w*\s+{_gap(4)}(?:into|in)\s+{_gap(3)}(?:process\w*|memory|explorer|svchost|lsass)\b"),
    ("T1134", r"\btoken\s+(?:impersonation|manipulation)\b|\bimpersonat\w+\s+(?:\w+\s+)?tokens?\b"),
    ("T1484.001", rf"\b(?:modif\w+|abus\w+|creat\w+)\s+{_gap(3)}(?:group policy|gpos?)\b"),
    # Stealth
    ("T1027.002", r"\bpacked\s+with\b|\bpackers?\b|\bupx\b|\bthemida\b|\bvmprotect\b"),
    ("T1027.003", r"\bsteganograph\w*\b"),
    ("T1027", r"\bobfuscat\w+\b"),
    ("T1140", rf"\b(?:decrypt|decod|deobfuscat|unpack)\w*\s+{_gap(3)}(?:payloads?|shellcode|strings?|configuration|config|stage|dll|binary)\b|\bcertutil\b[^.]{{0,50}}\bdecod\w*|\bdecod\w*\b[^.]{{0,50}}\bcertutil\b"),
    ("T1036.005", rf"\bmasquerad\w+\s+as\s+{_gap(3)}(?:legit\w*|svchost|system|windows|microsoft|signed)\b|\b(?:mimic\w*|impersonat\w*)\s+{_gap(2)}(?:legit\w*\s+)?(?:system\s+)?process\w*\b"),
    ("T1036", r"\bmasquerad\w+\b|\bdisguis\w+\s+as\b"),
    ("T1553.002", rf"\b(?:stolen|abus\w+|valid|compromised)\s+{_gap(2)}code[- ]signing\s+certificates?\b|\bsigned\s+with\s+{_gap(3)}(?:stolen|valid|legitimate|compromised|ev)\b"),
    ("T1014", r"\brootkits?\b"),
    ("T1620", r"\breflective(?:ly)?\s+(?:load\w*|dll|injection|invok\w*)\b|\bload\w*\s+(?:\w+\s+){0,3}reflectively\b|\bin-memory\s+(?:execution|payloads?|loaders?)\b|\bfileless\b"),
    ("T1622", r"\banti-debug\w*\b|\bisdebuggerpresent\b|\bdebugger\s+(?:checks?|detect\w*)\b"),
    ("T1497", r"\banti-(?:vm|sandbox|analysis)\b|\bsandbox[- ]evasion\b|\bevad\w+\s+(?:\w+\s+){0,2}sandbox\w*\b|\b(?:virtual machine|vm)\s+(?:detect\w*|checks?)\b"),
    ("T1112", rf"\bmodif\w+\s+{_gap(2)}registry\b|\bregistry\s+(?:keys?|values?)\s+{_gap(3)}(?:modif\w+|creat\w+|add\w*|set\b)\b"),
    ("T1218.011", r"\brundll32\b"),
    ("T1218.010", r"\bregsvr32\b"),
    ("T1218.005", r"\bmshta\b"),
    ("T1218.007", r"\bmsiexec\b"),
    ("T1218.009", r"\bregasm\b|\bregsvcs\b"),
    ("T1127.001", r"\bmsbuild\b"),
    ("T1684.001", rf"\bpos(?:e|es|ed|ing)\s+as\s+{_gap(2)}(?:it\s+support|help\s?desk|tech(?:nical)?\s+support|support\s+staff|recruiters?|employees?|executives?|vendors?)\b|\bimpersonat\w+\s+{_gap(2)}(?:it\s+support|help\s?desk|recruiters?|executives?|employees?|staff)\b"),
    # Defense impairment
    ("T1685", rf"\b(?:disabl\w*|terminat\w*|kill\w*|tamper\w*|uninstall\w*|evad\w*|blind\w*|bypass\w*)\s+{_gap(4)}(?:antivirus|anti-virus|windows defender|microsoft defender|defender|edr|endpoint (?:detection|protection|security)|security (?:tools?|products?|software|services?|protections?))\b|\bedr[- ]killers?\b|\bbyovd\b"),
    ("T1686", rf"\bdisabl\w+\s+{_gap(2)}firewall\b|\bmodif\w+\s+{_gap(2)}firewall rules?\b"),
    ("T1685.005", rf"\bclear\w*\s+{_gap(2)}event logs?\b|\bwevtutil\b"),
    ("T1685.006", rf"\b(?:clear|delet|wip|truncat)\w*\s+{_gap(2)}(?:bash history|syslog|auth\.log|system logs?|linux logs?)\b"),
    ("T1070.004", rf"\bself-delet\w+\b|\bdelet\w+\s+itself\b|\bremov\w+\s+itself\b|\bdelet\w+\s+{_gap(3)}(?:payload|malware|artifacts|traces|evidence|dropper)\b"),
    ("T1070.006", r"\btimestomp\w*\b"),
    # Credential access
    ("T1003.001", rf"\b(?:dump\w*|access\w*|read\w*)\s+{_gap(3)}lsass\b|\blsass\s+{_gap(2)}(?:dump\w*|memory)\b|\bmimikatz\b|\bcomsvcs\b"),
    ("T1003.002", r"\bsam\s+(?:database|hive)\b|\bregistry[- ]hives?\b|\breg(?:\.exe)?\s+save\b"),
    ("T1003.003", r"\bntds(?:\.dit)?\b"),
    ("T1003.006", r"\bdcsync\b"),
    ("T1110.003", r"\bpassword[- ]spray\w*\b"),
    ("T1110.004", r"\bcredential[- ]stuffing\b"),
    ("T1110", r"\bbrute[- ]?forc\w*\b"),
    ("T1555.003", rf"\b{_THEFT_VERB}\s+{_gap(6)}(?:browser|chrome|firefox|edge|chromium)\s+{_gap(2)}(?:passwords?|credentials?|logins?|data)\b|\bbrowser credentials\b|\bcredentials?\s+from\s+{_gap(2)}browsers?\b"),
    ("T1555.001", rf"\b{_THEFT_VERB}\s+{_gap(4)}keychain\b|\bkeychain\s+{_gap(2)}(?:dump\w*|access\w*|credentials?|passwords?)\b"),
    ("T1539", rf"\b{_THEFT_VERB}\s+{_gap(5)}(?:session\s+)?cookies?\b|\bsession\s+hijack\w*\b|\bcookie\s+theft\b"),
    ("T1528", rf"\b{_THEFT_VERB}\s+{_gap(4)}(?:oauth|access|refresh|api|github|npm|session)\s+tokens?\b|\bdevice[- ]code\s+phishing\b"),
    ("T1552.001", rf"\bcredentials?\s+(?:stored\s+)?in\s+{_gap(2)}files?\b|\b(?:passwords?|secrets?|credentials?)\s+in\s+{_gap(2)}files?\b|\b(?:steal\w*|stole|stolen|harvest\w*|read\w*)\s+{_gap(4)}(?:\.env|wp-config)\b"),
    ("T1552.004", rf"\b{_THEFT_VERB}\s+{_gap(4)}(?:ssh|private)\s+keys?\b"),
    ("T1552.005", r"\bimds\b|\binstance metadata\b|\b169\.254\.169\.254\b"),
    ("T1552", rf"\b{_THEFT_VERB}\s+{_gap(4)}(?:api keys?|secrets)\b"),
    ("T1056.001", r"\bkeylog\w*\b|\bkeystroke\s+(?:logging|capture|recording)\b|\bcaptur\w+\s+keystrokes\b"),
    ("T1056.003", r"\b(?:web\s+|payment\s+|javascript\s+)?skimmers?\b|\bmagecart\b|\bwebskim\w*\b"),
    ("T1558.003", r"\bkerberoast\w*\b|\bgetuserspns\b"),
    ("T1558.004", r"\bas-rep\s+roast\w*\b"),
    ("T1558.001", r"\bgolden\s+tickets?\b"),
    ("T1557", r"\badversary-in-the-middle\b|\baitm\b|\breverse[- ]proxy\s+phish\w*\b|\bphishing\s+(?:\w+\s+){0,3}reverse[- ]proxy\b"),
    ("T1621", r"\bmfa\s+(?:fatigue|bombing|prompt\s+bombing)\b|\bpush\s+bombing\b"),
    ("T1649", r"\bad\s?cs\b|\besc[18]\b|\bcertificate\s+templates?\b"),
    ("T1606", r"\bgolden\s+saml\b|\bforg(?:e|ed|ing)\s+(?:\w+\s+){0,2}(?:saml|tokens?|cookies?)\b"),
    # Discovery
    ("T1082", rf"\b{_THEFT_VERB}\s+{_gap(3)}(?:system|host|hardware|device|machine)\s+(?:information|info|details|data|fingerprints?)\b|\bsystem\s+(?:reconnaissance|fingerprint\w*)\b|\bsysteminfo\b"),
    ("T1016", r"\bipconfig\b|\bnetwork\s+configuration\b[^.]{0,30}\b(?:collect\w*|gather\w*|enumerat\w*)\b"),
    ("T1018", r"\bremote\s+system\s+discovery\b|\bnet\s+view\b|\bnltest\b"),
    ("T1046", r"\bport\s+scan\w*\b|\bnetwork\s+scan\w*\b|\bnmap\b|\bmasscan\b|\bfscan\b|\binternal\s+scan\w*\b"),
    ("T1087.002", rf"\benumerat\w+\s+{_gap(3)}(?:domain|active directory|ad)\s+{_gap(1)}(?:users?|accounts?|groups?|admins?)\b|\bnet\s+group\b|\bbloodhound\b|\bsharphound\b|\badfind\b"),
    ("T1482", r"\bdomain\s+trusts?\b"),
    ("T1033", r"\bwhoami\b"),
    ("T1057", r"\btasklist\b|\brunning\s+processes\b[^.]{0,30}\b(?:enumerat\w*|list\w*|check\w*|collect\w*)\b|\b(?:enumerat\w*|list\w*|check\w*)\s+(?:\w+\s+){0,2}running\s+processes\b"),
    ("T1518.001", rf"\b(?:check\w*|enumerat\w*|look\w*\s+for|detect\w*|quer\w*)\s+{_gap(3)}(?:antivirus|installed\s+security|security\s+(?:software|products?)|edr\s+products?)\b"),
    ("T1083", rf"\bsearch\w*\s+{_gap(2)}for\s+{_gap(3)}(?:files|documents|wallets?)\b|\benumerat\w+\s+{_gap(2)}files\b"),
    ("T1614.001", r"\bkeyboard\s+layouts?\b|\bsystem\s+language\b"),
    # Lateral movement
    ("T1021.001", rf"\blateral\w*\b[^.]{{0,60}}\brdp\b|\brdp\b[^.]{{0,60}}\blateral\w*\b|\b(?:over|via|using|through)\s+(?:rdp|remote desktop protocol)\b"),
    ("T1021.002", r"\badmin\$|\bc\$\s|\blateral\w*\b[^.]{0,60}\bsmb\b|\bsmb\b[^.]{0,60}\blateral\w*\b"),
    ("T1021.004", r"\blateral\w*\b[^.]{0,60}\bssh\b|\bssh\b[^.]{0,60}\b(?:lateral\w*|propagat\w*)\b"),
    ("T1021.006", r"\bevil-winrm\b|\bwinrm\b|\bpowershell\s+remoting\b"),
    ("T1210", r"\blateral\w*\b[^.]{0,60}\bexploit\w*\b|\bexploit\w*\b[^.]{0,60}\blateral\w*\b|\beternalblue\b|\bzerologon\b"),
    ("T1534", r"\binternal\s+(?:spear-?)?phishing\b"),
    ("T1550.002", r"\bpass[- ]the[- ]hash\b"),
    ("T1550.003", r"\bpass[- ]the[- ]ticket\b"),
    ("T1550.004", rf"\b(?:us\w+|replay\w*|reus\w+)\s+{_gap(3)}(?:stolen|captured|hijacked)\s+{_gap(1)}(?:session\s+)?cookies?\b"),
    # Collection
    ("T1113", rf"\b(?:tak\w+|captur\w+|grab\w*|collect\w*|steal\w*|stole|send\w*|exfiltrat\w*)\s+{_gap(3)}screenshots?\b|\bscreen\s+capture\s+(?:capabilit\w+|module|functionality)\b|\bscreenshots?\s+of\s+{_gap(2)}(?:infected|victim|compromised)\b"),
    ("T1115", r"\bclipboard\b"),
    ("T1560.001", rf"\b(?:compress\w*|archiv\w*)\s+{_gap(3)}(?:stolen|exfiltrated|collected|harvested|sensitive)\b|\brar\.exe\b|\b7-?zip\b[^.]{{0,40}}\b(?:archive|compress|exfil)\w*"),
    ("T1074", rf"\bstag(?:ed|ing)\s+{_gap(3)}data\b|\bdata\s+staging\b"),
    ("T1114.003", r"\b(?:inbox|mailbox|mail)\s+(?:forwarding\s+)?rules?\b|\bforwarding\s+rules?\b"),
    ("T1114", rf"\b{_THEFT_VERB}\s+{_gap(3)}(?:e-?mails?|mailboxes|mailbox\s+contents?)\b(?!\s+(?:passwords?|credentials?|accounts?|addresses))"),
    ("T1123", rf"\brecord\w*\s+{_gap(2)}(?:audio|microphone)\b"),
    ("T1125", r"\bwebcams?\b"),
    ("T1530", rf"\b{_THEFT_VERB}\s+{_gap(4)}(?:s3 buckets?|cloud storage|storage buckets?)\b"),
    ("T1213", rf"\b(?:access\w*|download\w*|{_THEFT_VERB})\s+{_gap(4)}(?:sharepoint|confluence)\b"),
    # Command and control
    ("T1071.001", rf"\b(?:c2|command[- ]and[- ]control|beacon\w*)\b[^.]{{0,50}}\bover\s+https?\b|\bover\s+https?\b[^.]{{0,50}}\b(?:c2|command[- ]and[- ]control|beacon\w*)\b|\bhttps?\s+(?:post|get)\s+requests?\b[^.]{{0,50}}\b(?:c2|server|exfil\w*)\b"),
    ("T1071.004", r"\bdns\s+tunnel\w*\b|\b(?:c2|command[- ]and[- ]control)\b[^.]{0,30}\bover\s+dns\b|\bdns\s+txt\b"),
    ("T1572", rf"\breverse\s+(?:ssh\s+)?tunnel\w*\b|\bssh\s+tunnel\w*\b|\bchisel\b|\bligolo\b|\bcloudflared\b|\bngrok\b|\btunnel\w*\s+{_gap(2)}(?:traffic|c2)\b"),
    ("T1090.003", r"\btor\s+(?:network|hidden|onion)\b|\bover\s+tor\b"),
    ("T1090", r"\bsocks5?\s+prox\w+\b|\bresidential\s+prox\w+\b|\bprox(?:y|ied|ying)\s+(?:\w+\s+){0,2}(?:traffic|c2)\b"),
    ("T1095", r"\braw\s+tcp\b|\bcustom\s+(?:binary\s+)?(?:tcp\s+)?protocol\b"),
    ("T1102", r"\b(?:github|gitlab|telegram|discord|dropbox|google drive|pastebin|slack|onedrive|notion|dead drop)\b[^.]{0,50}\b(?:c2|command[- ]and[- ]control)\b|\b(?:c2|command[- ]and[- ]control)\b[^.]{0,50}\b(?:github|gitlab|telegram|discord|dropbox|google drive|pastebin|slack|onedrive|notion)\b"),
    ("T1105", rf"\b(?:download|fetch|retriev|pull|drop)\w*\s+{_gap(4)}(?:payloads?|second[- ]stage|next[- ]stage|final[- ]stage|implants?|backdoors?|additional\s+(?:malware|tools?))\b|\bcertutil\b[^.]{{0,40}}\b(?:urlcache|download\w*)\b|\bbitsadmin\b"),
    ("T1219", r"\b(?:anydesk|teamviewer|screenconnect|connectwise|atera|rustdesk|quick\s?assist|meshagent|meshcentral|netsupport|tacticalrmm|splashtop|tightvnc)\b|\brmm\s+(?:tools?|software|agents?)\b|\bremote\s+monitoring\s+and\s+management\b"),
    ("T1568.002", r"\bdomain\s+generation\s+algorithms?\b|\bdga\b"),
    ("T1568", r"\bfast[- ]flux\b|\bdynamic\s+dns\b"),
    ("T1573", r"\bencrypted\s+(?:c2|channels?|communications?)\b|\b(?:aes|rc4|tls)[- ]encrypted\s+(?:c2|traffic|communications?)\b"),
    ("T1008", r"\bfallback\s+(?:c2|channels?|domains?)\b"),
    ("T1205", r"\bport\s+knocking\b|\bmagic\s+packets?\b"),
    # Exfiltration
    ("T1041", rf"\bexfiltrat\w+\s+{_gap(4)}(?:to|over|via)\s+(?:the\s+|its\s+)?(?:c2|command[- ]and[- ]control)\b|\bsen[dt]s?\s+{_gap(3)}(?:stolen|harvested|collected)\s+{_gap(2)}to\s+(?:the\s+|its\s+)?(?:c2|command[- ]and[- ]control)\b"),
    ("T1567.002", r"\brclone\b|\bexfiltrat\w+\b[^.]{0,60}\b(?:mega|dropbox|google drive|onedrive|cloud storage|s3)\b"),
    ("T1567", r"\bexfiltrat\w+\b[^.]{0,60}\b(?:telegram|discord|github|webhooks?)\b"),
    ("T1048", r"\bexfiltrat\w+\b[^.]{0,40}\b(?:ftp|sftp|dns|icmp)\b"),
    # Impact
    ("T1486", rf"\b(?:encrypts?|encrypting)\s+{_gap(3)}(?:files|data|systems|servers|vms|volumes|disks|datastores?)\b[^.]{{0,60}}\b(?:ransom\w*|extort\w*|locker)\b|\b(?:ransom\w*|locker)\b[^.]{{0,60}}\b(?:encrypts?|encrypting|encrypted)\s+{_gap(3)}(?:files|data|systems|servers|vms|volumes|disks|datastores?)\b|\bransomware\s+(?:attacks?|payloads?|was deployed|infections?)\b|\bdeploy\w*\s+{_gap(3)}ransomware\b"),
    ("T1485", rf"\bwipers?\b|\bwip\w+\s+{_gap(3)}(?:data|disks?|systems|servers)\b|\brm\s+-rf\b|\bdestructive\s+payloads?\b"),
    ("T1490", r"\bvssadmin\b|\bshadow\s+cop(?:y|ies)\b|\bbcdedit\b|\bwbadmin\b|\bdelet\w+\s+(?:\w+\s+){0,2}backups?\b"),
    ("T1489", rf"\b(?:stop\w*|terminat\w*|kill\w*)\s+{_gap(3)}(?:database\s+|backup\s+)?services\b"),
    ("T1498", r"\bddos\b|\bdistributed\s+denial[- ]of[- ]service\b"),
    ("T1496", r"\bcrypto-?min\w+\b|\bcryptojack\w*\b|\bxmrig\b|\bmonero\s+min\w+\b|\bhijack\w*\s+(?:\w+\s+){0,2}gpus?\b"),
    ("T1657", rf"\b(?:stole|steal\w*|stolen|drain\w*|theft\s+of|siphon\w*)\s+{_gap(5)}(?:crypto\w*|bitcoin|ethereum|funds|wallets?|\$[\d.,]+\s*(?:million|billion|k)?)\b"),
    ("T1491.002", r"\bdefac(?:e|ed|es|ing|ement)\b"),
)
_RULES: tuple[tuple[str, re.Pattern[str]], ...] = tuple((technique, re.compile(pattern, re.IGNORECASE)) for technique, pattern in _BEHAVIOURS)
# "Chinese Hackers Use AI-Powered ARTEX to Target Over 200 Organizations": a headline, usually of another story.
_HEADLINE_CAPITALS = 0.6

@lru_cache(maxsize=1)
def load_catalog() -> dict[str, dict[str, Any]]:
    """ATT&CK Enterprise techniques by ID, from config/mitre/enterprise_attack_techniques.json."""
    path = Path(__file__).resolve().parents[3] / "config" / "mitre" / "enterprise_attack_techniques.json"
    try:
        rows = json.loads(path.read_text(encoding="utf-8")).get("techniques")
    except (OSError, json.JSONDecodeError):
        return {}
    return {row["id"]: row for row in rows if isinstance(row, dict) and row.get("id")} if isinstance(rows, list) else {}


def current_technique(technique_id: str, catalog: dict[str, dict[str, Any]]) -> str:
    """The ID as it stands today: a retired ID maps to its replacement, an unknown one to ""."""
    row = catalog.get(technique_id)
    if row is None or row.get("retired"):
        return ""
    return str(row.get("replaced_by") or technique_id)


def repeated_lines(texts: Iterable[str], minimum: int = 3) -> set[str]:
    """Lines found in several different articles of a run: sponsor boxes and promos, not reporting."""
    counts: Counter[str] = Counter()
    for text in texts:
        counts.update({" ".join(line.split()) for line in text.split("\n") if len(line.split()) >= _MIN_SENTENCE_WORDS})
    return {line for line, count in counts.items() if count >= minimum}


def extract_techniques(
    text: str,
    *,
    classification: str = "",
    source: str = "",
    catalog: dict[str, dict[str, Any]] | None = None,
    ignore_lines: set[str] | None = None,
) -> list[dict[str, str]]:
    """Techniques one report shows the attacker using, in kill-chain order."""
    catalog = load_catalog() if catalog is None else catalog
    if not text or not catalog:
        return []
    found: dict[str, dict[str, str]] = {}
    spans = map_sections(text)
    _add_stated(found, text, catalog)
    if classification not in NO_BEHAVIOUR_RULES_FOR:
        _add_described(found, text, spans, catalog, ignore_lines or set())
    if source:
        for item in found.values():
            item["source"] = source
    return _finished(found, catalog)


def merge_techniques(base: list[dict[str, str]], cited: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    """Add techniques from a cited report that the article itself does not already show."""
    catalog = load_catalog()
    found = {item["id"]: item for item in base}
    for item in cited:
        found.setdefault(item["id"], item)
    return _finished(found, catalog)


def _add_stated(found: dict[str, dict[str, str]], text: str, catalog: dict[str, dict[str, Any]]) -> None:
    """IDs the report writes itself; a bare token like T1000 counts only where ATT&CK is being discussed."""
    if not _ATTACK_CONTEXT.search(text):
        return
    for match in _EXPLICIT_ID.finditer(text):
        technique = current_technique(match.group(0), catalog)
        if technique:
            found.setdefault(technique, {"id": technique, "basis": "stated", "evidence": _line_around(text, match.start())})


def _add_described(found: dict[str, dict[str, str]], text: str, spans: list[tuple[int, str]], catalog: dict[str, dict[str, Any]], ignore_lines: set[str]) -> None:
    offset = 0
    for line in text.split("\n"):
        if section_at(spans, offset) != ADVICE and not _looks_like_code(line) and " ".join(line.split()) not in ignore_lines:
            for sentence in _sentences(line):
                if _is_headline(sentence) or not _describes_activity(sentence):
                    continue
                for technique, pattern in _RULES:
                    if technique not in found and technique in catalog and pattern.search(sentence):
                        found[technique] = {"id": technique, "basis": "described", "evidence": _trimmed(sentence)}
        offset += len(line) + 1


def _finished(found: dict[str, dict[str, str]], catalog: dict[str, dict[str, Any]]) -> list[dict[str, str]]:
    """Name and tactic come from ATT&CK, parents give way to their sub-techniques, kill-chain order."""
    children = {technique.split(".", 1)[0] for technique in found if "." in technique}
    rows: list[dict[str, str]] = []
    for technique, item in found.items():
        if technique in children and item.get("basis") != "stated":
            continue
        row = catalog.get(technique, {})
        # A technique can serve several tactics (Valid Accounts); the earliest attack stage reads best.
        tactics = sorted(row.get("tactics") or [], key=_tactic_rank)
        rows.append({**item, "name": str(row.get("name") or item.get("name") or ""), "tactic": str(tactics[0]) if tactics else str(item.get("tactic") or "")})
    rows.sort(key=lambda row: (_tactic_rank(row["tactic"]), row["id"]))
    return rows


def _tactic_rank(tactic: str) -> int:
    return TACTIC_ORDER.index(tactic) if tactic in TACTIC_ORDER else len(TACTIC_ORDER)


def _describes_activity(sentence: str) -> bool:
    if len(sentence.split()) < _MIN_SENTENCE_WORDS:
        return False
    if any(int(year) < date.today().year - 1 for year in _PAST_YEAR.findall(sentence)):
        return False
    return not (_NOT_OBSERVED.search(sentence) or _BACKGROUND.search(sentence) or _ADVICE_WORDS.search(sentence) or _IMPERATIVE_START.search(sentence))


def _looks_like_code(line: str) -> bool:
    """Detection queries and config dumps name techniques without describing an attack."""
    return bool(_CODE_LINE.search(line)) or len(_CODE_SYMBOLS.findall(line)) > max(4, _MAX_CODE_SYMBOL_SHARE * len(line))


def _is_headline(line: str) -> bool:
    """A title rather than a sentence: mostly capitalised words and no closing punctuation."""
    if line.rstrip().endswith((".", "!", "?", ":", ";")):
        return False
    words = [word for word in re.findall(r"[A-Za-z][\w'-]*", line) if len(word) > 3]
    return bool(words) and sum(1 for word in words if word[0].isupper()) / len(words) >= _HEADLINE_CAPITALS


def _sentences(line: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])[\"')\]]?\s+(?=[\"'(\[]?[A-Z0-9])", line) if part.strip()]


def _trimmed(sentence: str) -> str:
    clean = " ".join(sentence.split())
    return clean if len(clean) <= MAX_EVIDENCE_CHARS else clean[: MAX_EVIDENCE_CHARS - 1].rsplit(" ", 1)[0] + "…"


def _line_around(text: str, position: int) -> str:
    start = text.rfind("\n", 0, position) + 1
    end = text.find("\n", position)
    return _trimmed(text[start : end if end >= 0 else len(text)])

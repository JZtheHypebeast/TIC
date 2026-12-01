# Threat Intelligence Executive Report

Centrale Bank van Aruba · 27 Oct – 2 Nov 2026 (last 7 days) · generated 2026-11-02 17:04

## At a glance
- Collection runs: **16** (1 failed)
- Threat reports analysed: **212** (174 high or critical priority)
- CVEs affecting monitored vendors: **1308** (126 critical, 17 known exploited)
- Indicators of compromise: **735**
- Geopolitical events: **239** (9 need action)
- Previous 7 days: 7 runs, 34 threat reports, 128 CVEs, 26 indicators

## Executive summary
The threat landscape remains aggressive, with 60% of threat reports indicating vulnerability exploitation. The most referenced threat actor is Volt Typhoon, and 17 known exploited vulnerabilities were tracked. Notable reports include Government Linux Servers Targeted With SysGoRAT and Suspected AI-Generated Scripts and CyberStrikeAI in the wild: the use of AI in real-world attacks on organizations.

This high-risk posture poses a significant threat to our organization's security, and immediate action is required to mitigate this risk.

## Risk posture
High: The high number of vulnerability exploitation reports and known exploited vulnerabilities indicates a significant threat to our organization's security.

## Key findings
- **Most referenced threat actor:** Volt Typhoon (3 reports; vulnerability exploitation, espionage & state-sponsored)
- **Most common attack type:** Vulnerability exploitation (128 reports (60% of threat reporting); top technique T1027 Obfuscated Files or Information)
- **Most observed ATT&CK technique:** T1027 Obfuscated Files or Information (14 reports)
- **Most affected vendor:** Microsoft (837 CVEs, 41 critical)
- **Known exploited vulnerabilities:** 17 KEV-listed (0 newly added to CISA KEV in this period)
- **Geopolitical developments:** 9 need action (of 239 tracked events)

## Most common attack types
| Attack type | Reports | Share | Leading techniques |
|---|---:|---:|---|
| Vulnerability exploitation | 128 | 60% | T1027 Obfuscated Files or Information; T1059.001 PowerShell; T1053.005 Scheduled Task |
| Malware & infostealers | 46 | 22% | T1027 Obfuscated Files or Information; T1059.001 PowerShell; T1204 User Execution |
| Ransomware & extortion | 41 | 19% | T1059.001 PowerShell; T1027 Obfuscated Files or Information; T1204 User Execution |
| Phishing & social engineering | 30 | 14% | T1204 User Execution; T1027 Obfuscated Files or Information; T1059.001 PowerShell |
| Espionage & state-sponsored | 28 | 13% | T1204 User Execution; T1027 Obfuscated Files or Information; T1055 Process Injection |
| DDoS | 19 | 9% | T1204 User Execution; T1027 Obfuscated Files or Information; T1027.002 Software Packing |
| Data breach & leaks | 17 | 8% | T1204 User Execution |
| Credential theft & account takeover | 12 | 6% | T1027 Obfuscated Files or Information; T1053.005 Scheduled Task; T1059.001 PowerShell |
| Supply chain compromise | 5 | 2% | T1055 Process Injection; T1059.001 PowerShell |
| Fraud & financial crime | 4 | 2% | None named |

## Most referenced threat actors
| Actor | Reports | Attack types | Techniques | Last seen |
|---|---:|---|---|---|
| Volt Typhoon | 3 | Vulnerability exploitation, Espionage & state-sponsored, Ransomware & extortion | - | 2026-10-30 |
| Hive | 1 | Ransomware & extortion, Malware & infostealers | - | 2026-10-28 |
| Lazarus | 1 | Vulnerability exploitation, Malware & infostealers, Espionage & state-sponsored | - | 2026-10-27 |
| ShinyHunters | 1 | Vulnerability exploitation | - | 2026-10-28 |

## Top MITRE ATT&CK techniques
- T1027 Obfuscated Files or Information: 14 report(s)
- T1059.001 PowerShell: 14 report(s)
- T1204 User Execution: 10 report(s)
- T1053.005 Scheduled Task: 6 report(s)
- T1055 Process Injection: 4 report(s)
- T1547.001 Registry Run Keys / Startup Folder: 3 report(s)
- T1027.002 Software Packing: 1 report(s)
- T1036.004 Masquerade Task or Service: 1 report(s)
- T1037 Boot or Logon Initialization Scripts: 1 report(s)
- T1055.008 Ptrace System Calls: 1 report(s)

## Notable threat reports
- [Government Linux Servers Targeted With SysGoRAT and Suspected AI-Generated Scripts](https://thehackernews.com/2026/11/government-linux-servers-targeted-with.html) (Critical priority, 2026-11-02): Government Linux servers targeted with SysGoRAT and suspected AI-generated scripts in a cyber espionage campaign tracked as CL-UNK-1211.
- [An insecure neighbor: how a vulnerability chain led to an isolation bypass in cloud infrastructure](https://securelist.com/cloud-infrastructure-isolation-bypass/121609/) (Critical priority, 2026-10-27): A vulnerability chain in cloud infrastructure led to an isolation bypass, allowing attackers to gain full control of the cloud.
- [CyberStrikeAI in the wild: the use of AI in real-world attacks on organizations](https://securelist.com/tr/cyberstrikeai-attacks/121715/) (Critical priority, 2026-11-02): CyberStrikeAI, an open-source framework using AI for automating penetration testing, has been used in real-world attacks on organizations. The attackers used the framework to automate actions from reconnaissance to full domain compromise, including payload execution, persistence, discovery, lateral movement, and data collection and exfiltration.
- [Threat Brief: Critical Vulnerabilities in PHP: CVE-2026-109618, CVE-2026-109619 (Updated October 29)](https://unit42.paloaltonetworks.com/cve-2026-109618-cve-2026-109619/) (Critical priority, 2026-10-29): Two critical vulnerabilities, CVE-2026-109618 and CVE-2026-109619, in PHP allow remote code execution and are being actively exploited. Over 22.6 million exposed instances are potentially vulnerable.
- [Inside KeyDrift: Analyzing historical UAT-11473 activity on Cisco SD-WAN](https://blog.talosintelligence.com/uat-11473-keydrift/) (Critical priority, 2026-10-28): Cisco Talos has identified a highly sophisticated APT actor, UAT-11473, who exploited CVE-2026-20127 to gain unauthorized access to Cisco SD-WAN systems. The actor installed a custom malware framework, KeyDrift, which collects sensitive keying information and provides long-term persistent access.

## Vulnerability exposure
- CVEs tracked: 1308 (43 newly published); severity: Critical 126, High 760, Medium 393, Low 22, Unknown 7
- Known exploited (CISA KEV): 17 (0 newly added)
- Most affected vendors: Microsoft (837), Dell (110), Cisco (98), docker (49), canonical (42), Fortinet (41), VMware (33), Palo Alto Networks (31)

| CVE | Vendor | CVSS | EPSS | KEV | Summary |
|---|---|---|---:|---|---|
| CVE-2026-20182 | Cisco | 10.0 Critical | 92% | Yes | May 2026: This security advisory provides the details and fix information for a vulnerability that was discovered and fixed after the was disclosed in February 2026. This new advi… |
| CVE-2026-20127 | Cisco | 10.0 Critical | 89% | Yes | A vulnerability in the peering authentication in Cisco Catalyst SD-WAN Controller, formerly SD-WAN vSmart, Cisco Catalyst SD-WAN Manager, formerly SD-WAN vManage, and Cisco Cataly… |
| CVE-2026-20079 | Cisco | 10.0 Critical | 89% | Yes | A vulnerability in the web interface of Cisco Secure Firewall Management Center (FMC) Software could allow an unauthenticated, remote attacker to bypass authentication and execute… |
| CVE-2026-109618 | Palo Alto Networks | 9.8 Critical | 100% | Yes | PHP uses longjmp() for out-of-memory (OOM) errors to exit the current context and abort handling of the request. Some contexts may not properly account for this scenario and leave… |
| CVE-2026-39808 | Fortinet | 9.8 Critical | 93% | Yes | A improper neutralization of special elements used in an os command ('os command injection') vulnerability in Fortinet FortiSandbox 4.4.0 through 4.4.8 may allow attacker to execu… |
| CVE-2026-111497 | Microsoft | 9.8 Critical | 83% | Yes | A buffer overflow vulnerability in the Brotli decoder (c/dec/decode.c) in Google Brotli versions 1.0.3 through 1.2.0 on all platforms allows a remote unauthenticated attacker to c… |
| CVE-2026-0300 | Palo Alto Networks | 9.8 Critical | 42% | Yes | A buffer overflow vulnerability in the User-ID™ Authentication Portal (aka Captive Portal) service of Palo Alto Networks PAN-OS software allows an unauthenticated attacker to exec… |
| CVE-2026-104286 | Fortinet | 9.8 Critical | 5% | Yes | An improper limitation of a pathname to a restricted directory ('path traversal') vulnerability in Fortinet FortiMail may allow an unauthenticated attacker to write arbitrary file… |

## Geopolitical developments
- 239 events tracked; 9 need action.
- 89 in the Aruba and Caribbean focus region, 12 with war signals; regional trend stable, posture high.
- Action required: [At least 19 dead in Venezuela army attack on Colombian rebel camp](https://news.google.com/rss/articles/CBMivgFBVV95cUxQSUQtclJsYWx3MVdkRHVXa0RmMlFCWXhURk1La2lvc1kxd0ZNQ2RKRm5YUnZCWmdqVUV3bmtidUxrSFpWMW1jeHlNUnpxWklRS01qQWxlSGtFQTlvSkpCMGVmcE5jNEg1dDZyeGRveFZDeDdkSEtIY0s2MXNxSFRCdzBlbFgtSjRwVTF1aUgzS09icWt3RWp2cVhyRTRYQTFReG1LWlFGT1ZPRTBfX3RqVk85Q3ptRVdYcUVxTVN30gG-AUFVX3lxTFBJRC1yUmxhbHcxV2REdVdrRGYyUUJZeFRGTUtraW9zWTF3Rk1DZEpGblhSdkJaZ2pVRXdua2J1TGtIWlYxbWN4eU1SenFaSVFLTWpBbGVIa0VBOW9KSkIwZWZwTmM0SDV0NnJ4ZG94VkN4N2RIS0hjSzYxc3FIVEJ3MGVsWC1KNHBVMXVpSDNLT2Jxa3dFanZxWHJFNFhBMVF4bUtaUUZPVk9FMF9fdGpWTzlDem1FV1hxRXFNU3c?oc=5) (High, Venezuela, Colombia)
- Action required: [19 Killed in Venezuelan Army Attack on Colombian Rebel Camp](https://news.google.com/rss/articles/CBMingFBVV95cUxOTUd1NkxybFVCdHc0SzBacVctWkt0X0FjZ0VRcGFZMTA2Z1hQaEVIMVVFVjRXdjI0NzlpOUhqVHkxTmxxRG5fc1d1Tm9fZTZKSVF2enVhdGd3enBsU2pkZVgwNGh5VUVJYVJCUVByRnAwYi1qd0x5X1I1MGJtT3RILTVpcnBFbVJXbjFxSnFTU1poTEFRbE9veG1mVVRSQQ?oc=5) (High, Venezuela, Colombia)
- Action required: [Several dead in Venezuelan army attack on Colombian leftist rebel camp](https://news.google.com/rss/articles/CBMivgFBVV95cUxQUnFrcldLQzUxclVZemxaWEdsUVFFY2hBWTlvX21ZT0h4Yzk5RDJFWmRTeExzdzJmUGE4d1Z4VkhYZVkwd3VsR1B5MWJWS0hneE1yQzl3WGlpVWtFV21sTEJxVDRXek1ob2hlLUtGOER2ZjVtRVdrNVo5TTc5NmVGSjA4Y1BLcUhRSkNGYndqbjAtcDBLdklyMHF0SWZvUnVKbno1Y2R1UFp4VG1Eb3NwSHNLNU83RzQ4UTJlcEJ3?oc=5) (High, Venezuela, Colombia)
- Action required: [Attack on rebel camp in Venezuela leaves 19 dead](https://news.google.com/rss/articles/CBMimwFBVV95cUxPdXFmWVVZYWdyQy1yV2xaWUpRUTExSUtxLTRuRlowVWp3WHBMQk9QNGs5ZExoUDlpalZRQzJhRURKaldsdk85ZVJxVnNkSlJZckExTzNnMmVaWW5FLUtnSHBiVGZiSW8zUzFKZXlySmxXZ3U3M0x5NlVhTGVmTnpURzVjR1JDbGF5TTl3TEdvZ3RPelpvb0JLSWhvMA?oc=5) (High, Venezuela)
- Action required: [Bukele's gang offensive goes abroad as El Salvador rushes troops to Haiti](https://news.google.com/rss/articles/CBMiuAFBVV95cUxPSlNKcXRHam1PTFBqaExDOENsTlBKRE5lam9LZXVaVks2QlpENnlYVnZxYlZheUQyVWRLOU5LeGpRMFhxZzFxbndMYkJUWWROdUM5dU5fMzFsS3FNS0FtX2dVV0pWblNrd2pKMW80T1BYSVFUYVlqbTN6b0JHaWU4WmxBMGszUTVrOW81VWRXcDY5VUZYai0zUXhWa2cwUFZCdXlsSk5pYmdEZFZaMkUwLVo1YkRmb0R5?oc=5) (High, El Salvador, Haiti)

## Indicators of compromise
- Domains: 335
- File hashes: 161
- IP addresses: 123
- URLs: 104
- Email addresses: 7
- IP ranges: 5

## Recommended actions
1. Within 48 hours, Vulnerability Management Team: patch or mitigate the 17 known exploited CVEs affecting monitored vendors, starting with CVE-2026-20182, CVE-2026-20127, CVE-2026-20079, and report closure status at the next risk review.
2. Within 7 days, Vulnerability Management Team: assess all 126 critical CVEs, beginning with Microsoft, and record a remediation decision for each.
3. Within 24 hours, SOC Team: load the 735 extracted indicators into blocking and detection controls and hunt for matches in the last 7 days of logs.
4. Within 7 days, SOC Team: confirm detection coverage for vulnerability exploitation techniques T1027, T1059.001, T1053.005 and close any gaps found.
5. Within 7 days, Threat Intelligence Team: brief IT and risk owners on Volt Typhoon tradecraft and confirm whether any related indicators were seen.
6. Within 7 days, Intelligence Lead: fix the cause of the 1 failed collection run so the next report has full coverage.

## Collection coverage
| Pipeline | Runs | Failed | Incomplete | Unique items | Last run |
|---|---:|---:|---:|---:|---|
| Organizational awareness | 8 | 1 | 3 | 1308 | 2026-11-02T16:31 |
| Threat articles | 4 | 0 | 0 | 212 | 2026-11-02T16:22 |
| GeoFeed | 4 | 0 | 0 | 239 | 2026-11-02T16:52 |

# Threat Intelligence Executive Report

Centrale Bank van Aruba · 21–27 Oct 2026 (last 7 days) · generated 2026-10-27 17:23

## At a glance
- Collection runs: **14** (1 failed)
- Threat reports analysed: **80** (67 high or critical priority)
- CVEs affecting monitored vendors: **680** (75 critical, 9 known exploited)
- Indicators of compromise: **295**
- Geopolitical events: **73** (0 need action)

## Executive summary
The threat landscape remains highly active, with 67 out of 80 threat reports rated high or critical priority. The most common attack type is vulnerability exploitation, accounting for 51% of reports, followed by malware and infostealers at 32%. The Lazarus threat actor was mentioned in one report.

This high level of activity poses a significant risk to our organization, particularly given the 75 critical CVEs affecting monitored vendors, including 9 in CISA's Known Exploited Vulnerabilities catalogue.

## Risk posture
High: The high number of critical CVEs and the prevalence of vulnerability exploitation attacks pose a significant risk to our organization.

## Key findings
- **Most referenced threat actor:** Lazarus (1 report; vulnerability exploitation, malware & infostealers)
- **Most common attack type:** Vulnerability exploitation (41 reports (51% of threat reporting); top technique T1027 Obfuscated Files or Information)
- **Most observed ATT&CK technique:** T1027 Obfuscated Files or Information (6 reports)
- **Most affected vendor:** Microsoft (343 CVEs, 25 critical)
- **Known exploited vulnerabilities:** 9 KEV-listed (2 newly added to CISA KEV in this period)
- **Geopolitical developments:** 0 need action (of 73 tracked events)

## Most common attack types
| Attack type | Reports | Share | Leading techniques |
|---|---:|---:|---|
| Vulnerability exploitation | 41 | 51% | T1027 Obfuscated Files or Information; T1059.001 PowerShell; T1204 User Execution |
| Malware & infostealers | 26 | 32% | T1027 Obfuscated Files or Information; T1059.001 PowerShell; T1055 Process Injection |
| Credential theft & account takeover | 11 | 14% | T1027 Obfuscated Files or Information; T1053.005 Scheduled Task; T1059.001 PowerShell |
| Ransomware & extortion | 10 | 12% | T1059.001 PowerShell; T1027 Obfuscated Files or Information; T1204 User Execution |
| Phishing & social engineering | 7 | 9% | T1204 User Execution; T1059.001 PowerShell |
| Data breach & leaks | 5 | 6% | T1204 User Execution |
| Espionage & state-sponsored | 4 | 5% | None named |
| DDoS | 3 | 4% | None named |
| Supply chain compromise | 2 | 2% | None named |

## Most referenced threat actors
| Actor | Reports | Attack types | Techniques | Last seen |
|---|---:|---|---|---|
| Lazarus | 1 | Vulnerability exploitation, Malware & infostealers, Espionage & state-sponsored | - | 2026-10-27 |

## Top MITRE ATT&CK techniques
- T1027 Obfuscated Files or Information: 6 report(s)
- T1059.001 PowerShell: 4 report(s)
- T1204 User Execution: 3 report(s)
- T1055 Process Injection: 2 report(s)
- T1053.005 Scheduled Task: 1 report(s)
- T1485 Data Destruction: 1 report(s)
- T1622 Debugger Evasion: 1 report(s)

## Notable threat reports
- [An insecure neighbor: how a vulnerability chain led to an isolation bypass in cloud infrastructure](https://securelist.com/cloud-infrastructure-isolation-bypass/121609/) (Critical priority, 2026-10-27): A vulnerability chain in cloud infrastructure led to an isolation bypass, allowing attackers to gain full control of the cloud.
- [Hackers Compromise 17 Exposed AI Pentesting Panels to Deploy Malware and Steal Credentials](https://gbhackers.com/ai-pentesting-panels/) (Critical priority, 2026-10-27): Hackers have compromised 17 exposed AI pentesting panels to deploy malware, steal credentials, and establish unauthorized access. The attacks exploit unauthenticated administrative access, and the compromised panels are associated with both legitimate and suspected criminal operations.
- [Hackers Use Google Ads to Push Fake Claude Downloads Hosted on Real Claude.ai Domain](https://gbhackers.com/claude-users-targeted/) (Critical priority, 2026-10-27): Hackers are using Google Ads to promote fake Claude download pages hosted on the legitimate claude.ai domain, exploiting content-sharing features to distribute malware. The malware, identified as Atomic macOS Stealer (AMOS), collects data and can replace legitimate cryptocurrency wallet applications with trojanized versions.
- [PHP2Shell security flaws now sucessfully exploited in the wild](https://www.bleepingcomputer.com/news/security/php2shell-security-flaws-now-sucessfully-exploited-in-the-wild/) (Critical priority, 2026-10-26): PHP2Shell security flaws have been successfully exploited in the wild, allowing attackers to execute remote code and potentially disclose sensitive information.
- [Australia Gets Into Amadey Malware Backend, Cuts Off Access to 180,000 Infected Computers](https://thehackernews.com/2026/10/australia-gets-into-amadey-malware.html) (High priority, 2026-10-27): The Australian Signals Directorate (ASD) has gained access to the backend of the Amadey malware operation and cut off access to 180,000 infected computers worldwide, including some in Australia.

## Vulnerability exposure
- CVEs tracked: 680 (4 newly published); severity: Critical 75, High 349, Medium 233, Low 13, Unknown 10
- Known exploited (CISA KEV): 9 (2 newly added)
- Most affected vendors: Microsoft (343), Cisco (69), Dell (49), Palo Alto Networks (44), docker (41), VMware (33), Fortinet (29), canonical (22)

| CVE | Vendor | CVSS | EPSS | KEV | Summary |
|---|---|---|---:|---|---|
| CVE-2026-109618 | Palo Alto Networks | 9.8 Critical | 100% | Yes, new | PHP uses longjmp() for out-of-memory (OOM) errors to exit the current context and abort handling of the request. Some contexts may not properly account for this scenario and leave… |
| CVE-2026-109619 | Palo Alto Networks | 8.1 High | 100% | Yes, new | PHP has various global state that temporarily points into request memory. In some scenarios, global state may not be correctly reset, or may be repopulated after being reset. The… |
| CVE-2026-20182 | Cisco | 10.0 Critical | 92% | Yes | May 2026: This security advisory provides the details and fix information for a vulnerability that was discovered and fixed after the was disclosed in February 2026. This new advi… |
| CVE-2026-39808 | Fortinet | 9.8 Critical | 93% | Yes | A improper neutralization of special elements used in an os command ('os command injection') vulnerability in Fortinet FortiSandbox 4.4.0 through 4.4.8 may allow attacker to execu… |
| CVE-2026-0300 | Palo Alto Networks | 9.8 Critical | 42% | Yes | A buffer overflow vulnerability in the User-ID™ Authentication Portal (aka Captive Portal) service of Palo Alto Networks PAN-OS software allows an unauthenticated attacker to exec… |
| CVE-2026-0257 | Palo Alto Networks | 9.1 Critical | 95% | Yes | Authentication bypass vulnerabilities in the GlobalProtect portal and gateway of Palo Alto Networks PAN-OS® software allows the attacker to bypass security restrictions and establ… |
| CVE-2026-42897 | Microsoft | 8.1 High | 71% | Yes | Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Exchange Server allows an unauthorized attacker to perform spoofing over a networ… |
| CVE-2026-32201 | Microsoft | 6.5 Medium | 43% | Yes | Improper input validation in Microsoft Office SharePoint allows an unauthorized attacker to perform spoofing over a network. |

## Geopolitical developments
- 73 events tracked; 0 need action.

## Indicators of compromise
- Domains: 103
- File hashes: 77
- URLs: 58
- IP addresses: 52
- Email addresses: 3
- IP ranges: 2

## Recommended actions
1. Within 48 hours, Vulnerability Management Team: patch or mitigate the 9 known exploited CVEs affecting monitored vendors, starting with CVE-2026-109618, CVE-2026-109619, CVE-2026-20182, and report closure status at the next risk review.
2. Within 7 days, Vulnerability Management Team: assess all 75 critical CVEs, beginning with Microsoft, and record a remediation decision for each.
3. Within 24 hours, SOC Team: load the 295 extracted indicators into blocking and detection controls and hunt for matches in the last 7 days of logs.
4. Within 7 days, SOC Team: confirm detection coverage for vulnerability exploitation techniques T1027, T1059.001, T1204 and close any gaps found.
5. Within 7 days, Threat Intelligence Team: brief IT and risk owners on Lazarus tradecraft and confirm whether any related indicators were seen.
6. Within 7 days, Intelligence Lead: fix the cause of the 1 failed collection run so the next report has full coverage.

## Collection coverage
| Pipeline | Runs | Failed | Incomplete | Unique items | Last run |
|---|---:|---:|---:|---:|---|
| Organizational awareness | 10 | 1 | 7 | 680 | 2026-10-27T16:38 |
| Threat articles | 3 | 0 | 2 | 80 | 2026-10-27T16:51 |
| GeoFeed | 1 | 0 | 0 | 73 | 2026-10-27T17:06 |

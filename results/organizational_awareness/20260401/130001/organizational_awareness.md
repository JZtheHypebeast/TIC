# Structured CVE Intelligence Report

**Generated:** 2026-04-01 11:00 UTC  
**Window:** Last 48 hours
**New CVEs:** 7
**Top Vendor by Count:** Microsoft (26)
**Modified CVEs:** 47

---

## Vendor: Cisco (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-20079](https://nvd.nist.gov/vuln/detail/CVE-2026-20079) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-03-04T18:16:24.230000+00:00
- **Last Modified:** 2026-03-05T19:39:11.967000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web interface of Cisco Secure Firewall Management Center (FMC) Software could allow an unauthenticated, remote attacker to bypass authentication and execute script files on an affected device to obtain root access to the underlying operating system. An attacker could exploit this vulnerability by sending crafted HTTP requests to an affected device.
- **Affected:** Cisco Secure Firewall Management Center (FMC) Software


[[PAGE_BREAK]]

## Vendor: Dell (Total 1 | New 1 | Modified 0 | Unscored 0)

### [CVE-2026-27101](https://nvd.nist.gov/vuln/detail/CVE-2026-27101)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-04-01T08:16:05.270000+00:00
- **Last Modified:** 2026-04-01T08:16:05.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) contains an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability.
- **Affected:** Secure Connect Gateway (SCG) version 5.0
- **Affected:** Secure Connect Gateway (SCG) version 5.28.00.xx to 5.32.00.xx


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-21643](https://nvd.nist.gov/vuln/detail/CVE-2026-21643) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-02-06T09:15:49.330000+00:00
- **Last Modified:** 2026-03-30T13:16:22.063000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An improper neutralization of special elements used in an sql command ('sql injection') vulnerability in Fortinet FortiClientEMS may allow an unauthenticated attacker to execute unauthorized code or commands via specifically crafted HTTP requests.
- **PoC References:**
  - [https://github.com/0xBlackash/CVE-2026-21643/blob/main/cve-2026-21643.py](https://github.com/0xBlackash/CVE-2026-21643/blob/main/cve-2026-21643.py)
- **Affected:** FortiClientEMS version 7.4.4

### [CVE-2026-24018](https://nvd.nist.gov/vuln/detail/CVE-2026-24018) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:17.560000+00:00
- **Last Modified:** 2026-03-13T19:04:40.047000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A UNIX symbolic link (Symlink) following vulnerability in Fortinet FortiClientLinux allows a local and unprivileged user to escalate their privileges to root.
- **Affected:** FortiClientLinux version 7.4.0 through 7.4.4
- **Affected:** FortiClientLinux version 7.2.2 through 7.2.12


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 26 | New 0 | Modified 26 | Unscored 0)

### [CVE-2026-21513](https://nvd.nist.gov/vuln/detail/CVE-2026-21513) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-02-10T18:16:33.643000+00:00
- **Last Modified:** 2026-03-30T13:28:07.120000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Protection mechanism failure in MSHTML Framework allows an unauthorized attacker to bypass a security feature over a network.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21513](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21513)
- **Affected:** MSHTML Framework

### [CVE-2026-20963](https://nvd.nist.gov/vuln/detail/CVE-2026-20963) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:24.260000+00:00
- **Last Modified:** 2026-03-19T13:09:24.293000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20963](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20963)
- **Affected:** Office SharePoint

### [CVE-2026-20947](https://nvd.nist.gov/vuln/detail/CVE-2026-20947) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:22.167000+00:00
- **Last Modified:** 2026-01-16T16:17:12.343000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in an SQL command, allowing an authorized attacker to execute code over a network.
- **Affected:** Office SharePoint

### [CVE-2026-20944](https://nvd.nist.gov/vuln/detail/CVE-2026-20944) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:21.850000+00:00
- **Last Modified:** 2026-01-16T16:15:25.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Office Word allows an unauthorized attacker to execute code locally.
- **Affected:** Office Word

### [CVE-2026-20953](https://nvd.nist.gov/vuln/detail/CVE-2026-20953) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:23.150000+00:00
- **Last Modified:** 2026-01-14T19:56:25.570000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an unauthorized attacker to execute code locally.
- **Affected:** Office

### [CVE-2026-20952](https://nvd.nist.gov/vuln/detail/CVE-2026-20952) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:22.990000+00:00
- **Last Modified:** 2026-01-14T19:55:31.127000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an unauthorized attacker to execute code locally.
- **Affected:** Office

### [CVE-2026-21533](https://nvd.nist.gov/vuln/detail/CVE-2026-21533) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-02-10T18:16:35.790000+00:00
- **Last Modified:** 2026-03-30T13:27:43.870000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper privilege management in Windows Remote Desktop allows an authorized attacker to elevate privileges locally.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21533](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21533)
- **Affected:** Windows Remote Desktop

### [CVE-2026-26107](https://nvd.nist.gov/vuln/detail/CVE-2026-26107) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:38.820000+00:00
- **Last Modified:** 2026-03-13T16:01:56.920000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** Office Excel

### [CVE-2026-26131](https://nvd.nist.gov/vuln/detail/CVE-2026-26131) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:42.393000+00:00
- **Last Modified:** 2026-03-11T13:53:20.707000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect default permissions in .NET allows an authorized attacker to elevate privileges locally.
- **Affected:** .NET

### [CVE-2026-20948](https://nvd.nist.gov/vuln/detail/CVE-2026-20948) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:22.327000+00:00
- **Last Modified:** 2026-01-16T16:19:15.393000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Microsoft Office Word allows an unauthorized attacker to execute code locally.
- **Affected:** Office Word

### [CVE-2026-20946](https://nvd.nist.gov/vuln/detail/CVE-2026-20946) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:22.007000+00:00
- **Last Modified:** 2026-01-16T16:16:28.527000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** Office Excel

### [CVE-2026-20950](https://nvd.nist.gov/vuln/detail/CVE-2026-20950) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:22.653000+00:00
- **Last Modified:** 2026-01-14T19:50:35.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** Office Excel

### [CVE-2026-20955](https://nvd.nist.gov/vuln/detail/CVE-2026-20955) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:23.307000+00:00
- **Last Modified:** 2026-01-14T19:49:54.657000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** Office Excel

### [CVE-2026-20957](https://nvd.nist.gov/vuln/detail/CVE-2026-20957) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:23.627000+00:00
- **Last Modified:** 2026-01-14T19:47:43.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An integer underflow vulnerability in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** Office Excel

### [CVE-2026-20951](https://nvd.nist.gov/vuln/detail/CVE-2026-20951) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:22.833000+00:00
- **Last Modified:** 2026-01-14T19:22:17.313000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Microsoft Office SharePoint allows an unauthorized attacker to execute code locally.
- **Affected:** Office SharePoint

### [CVE-2026-25181](https://nvd.nist.gov/vuln/detail/CVE-2026-25181) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:34.430000+00:00
- **Last Modified:** 2026-03-13T17:37:15.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows GDI+ allows an unauthorized attacker to disclose information over a network.
- **Affected:** Windows GDI+

### [CVE-2026-26127](https://nvd.nist.gov/vuln/detail/CVE-2026-26127) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:41.713000+00:00
- **Last Modified:** 2026-03-11T13:53:20.707000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in .NET allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-26130](https://nvd.nist.gov/vuln/detail/CVE-2026-26130) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:42.223000+00:00
- **Last Modified:** 2026-03-11T13:53:20.707000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Allocation of resources without limits or throttling in ASP.NET Core allows an unauthorized attacker to deny service over a network.
- **Affected:** ASP.NET Core

### [CVE-2026-21235](https://nvd.nist.gov/vuln/detail/CVE-2026-21235) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **Published:** 2026-02-10T18:16:24.090000+00:00
- **Last Modified:** 2026-02-11T21:09:06.693000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Microsoft Graphics Component, allowing a local attacker to elevate privileges.
- **Affected:** Microsoft Graphics Component

### [CVE-2026-20943](https://nvd.nist.gov/vuln/detail/CVE-2026-20943) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:21.687000+00:00
- **Last Modified:** 2026-01-16T16:14:34.970000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted search path in Microsoft Office allows an unauthorized attacker to execute code locally.
- **Affected:** Office

### [CVE-2026-21525](https://nvd.nist.gov/vuln/detail/CVE-2026-21525) (Modified)
- **CVSS Base Score:** 6.2
- **Severity:** MEDIUM
- **Published:** 2026-02-10T18:16:34.930000+00:00
- **Last Modified:** 2026-03-30T13:28:00.137000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A null pointer dereference vulnerability exists in the Windows Remote Access Connection Manager, allowing a local denial of service.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21525](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21525)
- **Affected:** Windows Remote Access Connection Manager

### [CVE-2026-20958](https://nvd.nist.gov/vuln/detail/CVE-2026-20958) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2026-01-13T18:16:23.790000+00:00
- **Last Modified:** 2026-01-14T19:21:51.797000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Server-side request forgery (ssrf) in Microsoft Office SharePoint allows an authorized attacker to disclose information over a network.
- **Affected:** Office SharePoint

### [CVE-2026-20959](https://nvd.nist.gov/vuln/detail/CVE-2026-20959) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **Published:** 2026-01-13T18:16:23.937000+00:00
- **Last Modified:** 2026-01-14T19:19:39.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Office SharePoint allows an authorized attacker to perform spoofing over a network.
- **Affected:** Office SharePoint

### [CVE-2026-34509](https://nvd.nist.gov/vuln/detail/CVE-2026-34509) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-03-31T12:16:30.840000+00:00
- **Last Modified:** 2026-03-31T18:16:57.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** OpenClaw before 2026.3.8 contains a sender allowlist bypass vulnerability in its Microsoft Teams plugin that allows unauthorized senders to bypass intended authorization checks.
- **PoC References:**
  - [https://github.com/openclaw/openclaw/commit/88aee9161e0e6d32e810a25711e32a808a1777b2](https://github.com/openclaw/openclaw/commit/88aee9161e0e6d32e810a25711e32a808a1777b2)
  - [https://github.com/openclaw/openclaw/security/advisories/GHSA-g7cr-9h7q-4qxq](https://github.com/openclaw/openclaw/security/advisories/GHSA-g7cr-9h7q-4qxq)
- **Affected:** OpenClaw version <=2026.3.8

### [CVE-2026-34506](https://nvd.nist.gov/vuln/detail/CVE-2026-34506) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-03-31T12:16:30.440000+00:00
- **Last Modified:** 2026-03-31T18:16:56.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** OpenClaw before 2026.3.8 contains a sender allowlist bypass vulnerability in its Microsoft Teams plugin that allows unauthorized senders to bypass intended authorization checks.
- **PoC References:**
  - [https://github.com/openclaw/openclaw/commit/88aee9161e0e6d32e810a25711e32a808a1777b2](https://github.com/openclaw/openclaw/commit/88aee9161e0e6d32e810a25711e32a808a1777b2)
  - [https://github.com/openclaw/openclaw/security/advisories/GHSA-g7cr-9h7q-4qxq](https://github.com/openclaw/openclaw/security/advisories/GHSA-g7cr-9h7q-4qxq)
- **Affected:** OpenClaw version <=2026.3.8

### [CVE-2026-32187](https://nvd.nist.gov/vuln/detail/CVE-2026-32187) (Modified)
- **CVSS Base Score:** 4.2
- **Severity:** MEDIUM
- **Published:** 2026-03-27T21:17:22.950000+00:00
- **Last Modified:** 2026-03-31T19:03:03.577000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Microsoft Edge (Chromium-based) Defense in Depth Vulnerability
- **Affected:** Edge


[[PAGE_BREAK]]

## Vendor: Palo Alto Networks (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2025-4615](https://nvd.nist.gov/vuln/detail/CVE-2025-4615) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **Published:** 2025-10-09T19:15:43.490000+00:00
- **Last Modified:** 2026-04-01T01:16:39.550000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper input neutralization vulnerability in the management web interface of the Palo Alto Networks PAN-OS software enables an authenticated administrator to bypass system restrictions and execute arbitrary commands.
- **Affected:** PAN-OS


[[PAGE_BREAK]]

## Vendor: VMware (Total 4 | New 0 | Modified 4 | Unscored 0)

### [CVE-2026-22738](https://nvd.nist.gov/vuln/detail/CVE-2026-22738) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-03-27T06:16:37.663000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A SpEL injection vulnerability exists in SimpleVectorStore when a user-supplied value is used as a filter expression key, allowing arbitrary code execution.
- **Affected:** Spring AI version 1.0.0 before 1.0.5
- **Affected:** Spring AI version 1.1.0 before 1.1.4

### [CVE-2026-22742](https://nvd.nist.gov/vuln/detail/CVE-2026-22742) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-03-27T06:16:37.833000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A Server-Side Request Forgery (SSRF) vulnerability in BedrockProxyChatModel when processing multimodal messages that include user-supplied media URLs.
- **Affected:** spring-ai-bedrock-converse version 1.0.0 before 1.0.5
- **Affected:** spring-ai-bedrock-converse version 1.1.0 before 1.1.4

### [CVE-2026-22743](https://nvd.nist.gov/vuln/detail/CVE-2026-22743) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-27T06:16:37.977000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A Cypher injection vulnerability exists in Neo4jVectorFilterExpressionConverter of spring-ai-neo4j-store, allowing an attacker to embed malicious Cypher code.
- **Affected:** spring-ai-neo4j-store version 1.0.0 before 1.0.5
- **Affected:** spring-ai-neo4j-store version 1.1.0 before 1.1.4

### [CVE-2026-22744](https://nvd.nist.gov/vuln/detail/CVE-2026-22744) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-27T06:16:38.120000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In RedisFilterExpressionConverter of spring-ai-redis-store, when a user-controlled string is passed as a filter value for a TAG field, stringValue() inserts the value directly into the @field:{VALUE} RediSearch TAG block without escaping characters.
- **Affected:** Spring AI version 1.0.0 before 1.0.5
- **Affected:** Spring AI version 1.1.0 before 1.1.4


[[PAGE_BREAK]]

## Vendor: Zoom (Total 2 | New 1 | Modified 1 | Unscored 0)

### [CVE-2026-3777](https://nvd.nist.gov/vuln/detail/CVE-2026-3777)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-04-01T02:16:02.737000+00:00
- **Last Modified:** 2026-04-01T02:16:02.737000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The application does not properly validate the lifetime and validity of internal view cache pointers after JavaScript changes the document zoom and page state. When a script modifies the zoom property and then triggers a page change, the original view object may be destroyed while stale pointers are still kept and later dereferenced, which under crafted JavaScript and document structures can lead to a use-after-free condition and potentially allow arbitrary code execution.
- **Affected:** N/A

### [CVE-2026-3109](https://nvd.nist.gov/vuln/detail/CVE-2026-3109) (Modified)
- **CVSS Base Score:** 2.2
- **Severity:** LOW
- **Published:** 2026-03-26T17:16:41.967000+00:00
- **Last Modified:** 2026-03-30T13:26:50.827000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Mattermost Plugins versions <=11.4 10.11.11.0 fail to validate webhook request timestamps which allows an attacker to corrupt Zoom meeting state in Mattermost via replayed webhook requests.
- **Affected:** Mattermost Plugins version <=11.4, 10.11.11.0


[[PAGE_BREAK]]

## Vendor: canonical (Total 4 | New 0 | Modified 4 | Unscored 3)

### [CVE-2026-33895](https://nvd.nist.gov/vuln/detail/CVE-2026-33895) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-27T21:17:26.157000+00:00
- **Last Modified:** 2026-03-31T20:16:27.597000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to version 1.4.0, Ed25519 signature verification accepts forged non-canonical signatures where the scalar S is not reduced modulo the group order.
- **PoC References:**
  - [https://github.com/digitalbazaar/forge/commit/bdecf11571c9f1a487cc0fe72fe78ff6dfa96b85](https://github.com/digitalbazaar/forge/commit/bdecf11571c9f1a487cc0fe72fe78ff6dfa96b85)
  - [https://github.com/digitalbazaar/forge/security/advisories/GHSA-q67f-28xg-22rw](https://github.com/digitalbazaar/forge/security/advisories/GHSA-q67f-28xg-22rw)
- **Affected:** Forge (node-forge) version <=1.4.0

### [CVE-2026-23396](https://nvd.nist.gov/vuln/detail/CVE-2026-23396) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-03-26T11:16:18.750000+00:00
- **Last Modified:** 2026-03-30T13:26:50.827000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel's wifi module allows an adjacent attacker to crash the kernel by sending a crafted CSA action frame.
- **Affected:** Linux kernel

### [CVE-2026-23398](https://nvd.nist.gov/vuln/detail/CVE-2026-23398) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-03-26T11:16:19.910000+00:00
- **Last Modified:** 2026-03-30T13:26:50.827000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A Linux kernel vulnerability has been resolved in icmp: fix NULL pointer dereference in icmp_tag_validation().
- **Affected:** Linux kernel

### [CVE-2026-33433](https://nvd.nist.gov/vuln/detail/CVE-2026-33433) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-03-27T15:16:54.980000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Traefik is vulnerable to a header injection attack when `headerField` is configured with a non-canonical HTTP header name, allowing an authenticated attacker to impersonate any identity.
- **PoC References:**
  - [https://github.com/traefik/traefik/releases/tag/v2.11.42](https://github.com/traefik/traefik/releases/tag/v2.11.42)
  - [https://github.com/traefik/traefik/releases/tag/v3.6.11](https://github.com/traefik/traefik/releases/tag/v3.6.11)
  - [https://github.com/traefik/traefik/releases/tag/v3.7.0-ea.3](https://github.com/traefik/traefik/releases/tag/v3.7.0-ea.3)
  - [https://github.com/traefik/traefik/security/advisories/GHSA-qr99-7898-vr7c](https://github.com/traefik/traefik/security/advisories/GHSA-qr99-7898-vr7c)
- **Affected:** Traefik version <=2.11.42
- **Affected:** Traefik version <=3.6.11
- **Affected:** Traefik version =3.7.0-ea.3


[[PAGE_BREAK]]

## Vendor: docker (Total 10 | New 5 | Modified 5 | Unscored 2)

### [CVE-2026-34042](https://nvd.nist.gov/vuln/detail/CVE-2026-34042)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **Published:** 2026-03-31T03:15:58.220000+00:00
- **Last Modified:** 2026-03-31T03:15:58.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** act's built-in actions/cache server allows anyone to create caches with arbitrary keys and retrieve all existing caches, potentially leading to remote code execution.
- **PoC References:**
  - [https://github.com/nektos/act/commit/c28c27e141e8b54f9853de82f421ee09846751f7](https://github.com/nektos/act/commit/c28c27e141e8b54f9853de82f421ee09846751f7)
  - [https://github.com/nektos/act/releases/tag/v0.2.86](https://github.com/nektos/act/releases/tag/v0.2.86)
  - [https://github.com/nektos/act/security/advisories/GHSA-x34h-54cw-9825](https://github.com/nektos/act/security/advisories/GHSA-x34h-54cw-9825)
- **Affected:** act version <=0.2.85

### [CVE-2026-34381](https://nvd.nist.gov/vuln/detail/CVE-2026-34381)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-31T21:16:30.013000+00:00
- **Last Modified:** 2026-03-31T21:16:30.013000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Admidio relies on .htaccess to deny direct HTTP access to uploaded documents, but Docker image ships with Apache configuration that ignores all .htaccess files.
- **PoC References:**
  - [https://github.com/Admidio/admidio/commit/5f770c1ca81a4f6b02136280cd63316a35aabaaf](https://github.com/Admidio/admidio/commit/5f770c1ca81a4f6b02136280cd63316a35aabaaf)
  - [https://github.com/Admidio/admidio/security/advisories/GHSA-7fh7-8xqm-3g88](https://github.com/Admidio/admidio/security/advisories/GHSA-7fh7-8xqm-3g88)
- **Affected:** Admidio version 5.0.0
- **Affected:** Admidio version before 5.0.8

### [CVE-2026-33997](https://nvd.nist.gov/vuln/detail/CVE-2026-33997)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-03-31T03:15:57.523000+00:00
- **Last Modified:** 2026-03-31T03:15:57.523000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A security vulnerability allows plugins privilege validation to be bypassed during docker plugin install due to an error in the daemon's privilege comparison logic.
- **PoC References:**
  - [https://github.com/moby/moby/releases/tag/docker-v29.3.1](https://github.com/moby/moby/releases/tag/docker-v29.3.1)
  - [https://github.com/moby/moby/security/advisories/GHSA-pxq6-2prw-chj9](https://github.com/moby/moby/security/advisories/GHSA-pxq6-2prw-chj9)
- **Affected:** Moby version <=29.3.1

### [CVE-2026-34450](https://nvd.nist.gov/vuln/detail/CVE-2026-34450)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-03-31T22:16:19.987000+00:00
- **Last Modified:** 2026-03-31T22:16:19.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The Claude SDK for Python provides access to the Claude API from Python applications. From version 0.86.0 to before version 0.87.0, the local filesystem memory tool in the Anthropic Python SDK created memory files with mode 0o666, leaving them world-readable on systems with a standard umask and world-writable in environments with a permissive umask such as many Docker base images.
- **PoC References:**
  - [https://github.com/anthropics/anthropic-sdk-python/commit/715030ceb4d6dd8d3546e999c680e29532bf1255](https://github.com/anthropics/anthropic-sdk-python/commit/715030ceb4d6dd8d3546e999c680e29532bf1255)
  - [https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.87.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.87.0)
  - [https://github.com/anthropics/anthropic-sdk-python/security/advisories/GHSA-q5f5-3gjm-7mfm](https://github.com/anthropics/anthropic-sdk-python/security/advisories/GHSA-q5f5-3gjm-7mfm)
- **Affected:** Anthropic Python SDK version 0.86.0 - 0.87.0

### [CVE-2026-2287](https://nvd.nist.gov/vuln/detail/CVE-2026-2287)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-03-30T16:16:04.877000+00:00
- **Last Modified:** 2026-03-30T16:16:04.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** CrewAI does not properly check that Docker is still running during runtime, and will fall back to a sandbox setting that allows for RCE exploitation.
- **Affected:** Docker

### [CVE-2026-2275](https://nvd.nist.gov/vuln/detail/CVE-2026-2275) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **Published:** 2026-03-30T16:16:04.557000+00:00
- **Last Modified:** 2026-03-31T18:16:46.573000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The CrewAI CodeInterpreter tool falls back to SandboxPython when it cannot reach Docker, enabling RCE.
- **Affected:** SandboxPython

### [CVE-2026-34205](https://nvd.nist.gov/vuln/detail/CVE-2026-34205) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **Published:** 2026-03-27T20:16:35.360000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Home Assistant apps configured with host network mode expose unauthenticated endpoints bound to the internal Docker bridge interface to the local network, allowing any device on the same network to reach these endpoints without authentication.
- **PoC References:**
  - [https://github.com/home-assistant/core/security/advisories/GHSA-gh5m-4m97-c95h](https://github.com/home-assistant/core/security/advisories/GHSA-gh5m-4m97-c95h)
- **Affected:** Home Assistant Supervisor version 2026.03.02

### [CVE-2026-33747](https://nvd.nist.gov/vuln/detail/CVE-2026-33747) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-03-27T01:16:21.330000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to version 0.28.1, BuildKit can write files outside its state directory when using an untrusted custom frontend.
- **PoC References:**
  - [https://github.com/moby/buildkit/releases/tag/v0.28.1](https://github.com/moby/buildkit/releases/tag/v0.28.1)
  - [https://github.com/moby/buildkit/security/advisories/GHSA-4c29-8rgm-jvjj](https://github.com/moby/buildkit/security/advisories/GHSA-4c29-8rgm-jvjj)
- **Affected:** BuildKit version <=0.28.1

### [CVE-2026-33744](https://nvd.nist.gov/vuln/detail/CVE-2026-33744) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-03-27T01:16:21.007000+00:00
- **Last Modified:** 2026-03-30T13:26:29.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** BentoML is vulnerable to a Dockerfile injection vulnerability due to unsanitized input in bentofile.yaml.
- **PoC References:**
  - [https://github.com/bentoml/BentoML/security/advisories/GHSA-jfjg-vc52-wqvf](https://github.com/bentoml/BentoML/security/advisories/GHSA-jfjg-vc52-wqvf)
- **Affected:** BentoML version <=1.4.36

### [CVE-2025-14740](https://nvd.nist.gov/vuln/detail/CVE-2025-14740) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-02-04T14:16:08.533000+00:00
- **Last Modified:** 2026-02-04T16:33:44.537000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Docker Desktop for Windows contains multiple incorrect permission assignment vulnerabilities in the installer's handling of the C:\ProgramData\DockerDesktop directory.
- **Affected:** Docker Desktop


[[PAGE_BREAK]]

## Vendor: facebook (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-32491](https://nvd.nist.gov/vuln/detail/CVE-2026-32491) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-03-25T17:17:00.693000+00:00
- **Last Modified:** 2026-03-30T13:27:12.923000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in jgwhite33 WP Review Slider wp-facebook-reviews allows Stored XSS.
- **Affected:** WP Review Slider version <=13.9


[[PAGE_BREAK]]

## Vendor: qnap (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2025-62848](https://nvd.nist.gov/vuln/detail/CVE-2025-62848) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2025-12-16T03:15:58.350000+00:00
- **Last Modified:** 2025-12-17T13:55:47.843000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A NULL pointer dereference vulnerability has been reported to affect several QNAP operating system versions, allowing remote attackers to launch a denial-of-service (DoS) attack.
- **Affected:** QTS version 5.2.7.3297 build 20251024
- **Affected:** QuTS hero h5 version 2.7.3297 build 20251024
- **Affected:** QuTS hero h5 version 3.1.3292 build 20251024


[[PAGE_BREAK]]

## Vendor: veeam (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-21671](https://nvd.nist.gov/vuln/detail/CVE-2026-21671) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-03-12T15:16:13.630000+00:00
- **Last Modified:** 2026-03-31T13:17:32.803000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability allowing an authenticated user with the Backup Administrator role to perform remote code execution (RCE) in high availability (HA) deployments of Veeam Backup & Replication.
- **Affected:** Veeam Backup & Replication


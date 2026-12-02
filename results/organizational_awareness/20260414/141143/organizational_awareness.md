# Structured CVE Intelligence Report

**Generated:** 2026-04-14 12:11 UTC  
**Window:** Last 24 hours
**New CVEs:** 2
**Top Vendor by Count:** Microsoft (32)
**Modified CVEs:** 64

---

## Vendor: Atlassian (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-27826](https://nvd.nist.gov/vuln/detail/CVE-2026-27826) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **Published:** 2026-03-10T19:17:20.670000+00:00
- **Last Modified:** 2026-04-13T15:01:48.520000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An unauthenticated attacker can force the server process to make outbound HTTP requests by supplying two custom HTTP headers without an `Authorization` header, allowing theft of IAM role credentials or internal network reconnaissance.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/5cd697dfce9116ef330b8dc7a91291640e0528d9](https://github.com/sooperset/mcp-atlassian/commit/5cd697dfce9116ef330b8dc7a91291640e0528d9)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-7r34-79r5-rcc9](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-7r34-79r5-rcc9)
- **Affected:** MCP Atlassian version <=0.17.0


[[PAGE_BREAK]]

## Vendor: Cisco (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-20131](https://nvd.nist.gov/vuln/detail/CVE-2026-20131) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-03-04T18:16:27.153000+00:00
- **Last Modified:** 2026-03-25T17:39:46.247000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Secure Firewall Management Center (FMC) Software could allow an unauthenticated, remote attacker to execute arbitrary Java code as root on an affected device. This is due to insecure deserialization of a user-supplied Java byte stream.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20131](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20131)
- **Affected:** Cisco Secure Firewall Management Center (FMC) Software


[[PAGE_BREAK]]

## Vendor: Dell (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-28261](https://nvd.nist.gov/vuln/detail/CVE-2026-28261) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-04-08T13:16:41.533000+00:00
- **Last Modified:** 2026-04-13T18:20:21.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Elastic Cloud Storage and Dell ObjectScale contain an Insertion of Sensitive Information into Log File vulnerability. A low privileged attacker can exploit this, leading to secret exposure.
- **Affected:** Elastic Cloud Storage version 3.8.1.7
- **Affected:** ObjectScale version prior to 4.1.0.3
- **Affected:** ObjectScale version 4.2.0.0


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-21643](https://nvd.nist.gov/vuln/detail/CVE-2026-21643) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-02-06T09:15:49.330000+00:00
- **Last Modified:** 2026-04-13T19:00:02.583000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An improper neutralization of special elements used in an sql command ('sql injection') vulnerability in Fortinet FortiClientEMS may allow an unauthenticated attacker to execute unauthorized code or commands via specifically crafted HTTP requests.
- **PoC References:**
  - [https://github.com/0xBlackash/CVE-2026-21643/blob/main/cve-2026-21643.py](https://github.com/0xBlackash/CVE-2026-21643/blob/main/cve-2026-21643.py)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21643](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21643)
- **Affected:** FortiClientEMS version 7.4.4

### [CVE-2026-35616](https://nvd.nist.gov/vuln/detail/CVE-2026-35616) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-04-04T01:16:39.720000+00:00
- **Last Modified:** 2026-04-06T18:12:57.863000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A improper access control vulnerability in Fortinet FortiClientEMS 7.4.5 through 7.4.6 may allow an unauthenticated attacker to execute unauthorized code or commands via crafted requests.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-35616](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-35616)
- **Affected:** FortiClientEMS version 7.4.5
- **Affected:** FortiClientEMS version 7.4.6


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 32 | New 1 | Modified 31 | Unscored 1)

### [CVE-2026-39424](https://nvd.nist.gov/vuln/detail/CVE-2026-39424)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-04-14T01:16:05.153000+00:00
- **Last Modified:** 2026-04-14T01:16:05.153000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MaxKB is an open-source AI assistant for enterprise. In versions 2.7.1 and below, the chat export feature is vulnerable to Improper Neutralization of Formula Elements in a CSV File.
- **PoC References:**
  - [https://github.com/1Panel-dev/MaxKB/commit/24cd68acae5f726eed828e2ac801827a2a70536f](https://github.com/1Panel-dev/MaxKB/commit/24cd68acae5f726eed828e2ac801827a2a70536f)
  - [https://github.com/1Panel-dev/MaxKB/releases/tag/v2.8.0](https://github.com/1Panel-dev/MaxKB/releases/tag/v2.8.0)
  - [https://github.com/1Panel-dev/MaxKB/security/advisories/GHSA-rr4r-7cj2-29vp](https://github.com/1Panel-dev/MaxKB/security/advisories/GHSA-rr4r-7cj2-29vp)
- **Affected:** MaxKB version 2.8.0
- **Affected:** MaxKB version 2.7.1

### [CVE-2026-32186](https://nvd.nist.gov/vuln/detail/CVE-2026-32186) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-04-03T18:16:24.993000+00:00
- **Last Modified:** 2026-04-13T18:32:38.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Server-side request forgery (ssrf) in Microsoft Bing allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** Bing

### [CVE-2023-21529](https://nvd.nist.gov/vuln/detail/CVE-2023-21529) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2023-02-14T20:15:11.743000+00:00
- **Last Modified:** 2026-04-13T19:00:02.583000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft Exchange Server Remote Code Execution Vulnerability
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2023-21529](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2023-21529)
- **Affected:** Exchange Server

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

### [CVE-2023-36424](https://nvd.nist.gov/vuln/detail/CVE-2023-36424) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2023-11-14T18:15:45.990000+00:00
- **Last Modified:** 2026-04-13T19:00:02.583000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Windows Common Log File System Driver Elevation of Privilege Vulnerability
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2023-36424](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2023-36424)
- **Affected:** Windows Common Log File System Driver

### [CVE-2025-60710](https://nvd.nist.gov/vuln/detail/CVE-2025-60710) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2025-11-11T18:15:39.073000+00:00
- **Last Modified:** 2026-04-13T19:00:02.583000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Host Process for Windows Tasks allows an authorized attacker to elevate privileges locally.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-60710](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-60710)
- **Affected:** Host Process for Windows Tasks

### [CVE-2012-1854](https://nvd.nist.gov/vuln/detail/CVE-2012-1854) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2012-07-10T21:55:05.587000+00:00
- **Last Modified:** 2026-04-13T18:16:24.067000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Untrusted search path vulnerability in VBE6.dll allows local users to gain privileges via a Trojan horse DLL.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2012-1854](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2012-1854)
- **Affected:** Office 2003 SP3
- **Affected:** Office 2007 SP2 and SP3
- **Affected:** Office 2010 Gold and SP1
- **Affected:** Visual Basic for Applications (VBA)
- **Affected:** Summit Microsoft Visual Basic for Applications SDK

### [CVE-2026-20949](https://nvd.nist.gov/vuln/detail/CVE-2026-20949) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:22.487000+00:00
- **Last Modified:** 2026-01-16T16:20:58.787000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Microsoft Office Excel allows an unauthorized attacker to bypass a security feature locally.
- **Affected:** Office Excel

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

### [CVE-2026-20924](https://nvd.nist.gov/vuln/detail/CVE-2026-20924) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:19.027000+00:00
- **Last Modified:** 2026-01-16T14:37:34.167000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Management Services, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Management Services

### [CVE-2026-20870](https://nvd.nist.gov/vuln/detail/CVE-2026-20870) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:16.650000+00:00
- **Last Modified:** 2026-01-15T15:47:31.830000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Win32K component, specifically in the ICOMP function, which can be exploited by an authorized attacker to elevate privileges locally.
- **Affected:** Windows Win32K

### [CVE-2026-20865](https://nvd.nist.gov/vuln/detail/CVE-2026-20865) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:15.797000+00:00
- **Last Modified:** 2026-01-15T15:40:06.970000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Management Services, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Management Services

### [CVE-2026-20864](https://nvd.nist.gov/vuln/detail/CVE-2026-20864) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:15.633000+00:00
- **Last Modified:** 2026-01-15T15:38:40.233000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Connected Devices Platform Service (Cdpsvc) allows an authorized attacker to elevate privileges locally.
- **Affected:** Connected Devices Platform Service (Cdpsvc)

### [CVE-2026-20858](https://nvd.nist.gov/vuln/detail/CVE-2026-20858) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:14.647000+00:00
- **Last Modified:** 2026-01-15T15:25:31.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Management Services, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Management Services

### [CVE-2026-20840](https://nvd.nist.gov/vuln/detail/CVE-2026-20840) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:12.490000+00:00
- **Last Modified:** 2026-01-15T14:19:14.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an authorized attacker to execute code locally.
- **Affected:** Windows NTFS

### [CVE-2026-20809](https://nvd.nist.gov/vuln/detail/CVE-2026-20809) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:07.360000+00:00
- **Last Modified:** 2026-01-14T20:11:46.040000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Kernel Memory allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Kernel Memory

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

### [CVE-2026-20921](https://nvd.nist.gov/vuln/detail/CVE-2026-20921) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:18.463000+00:00
- **Last Modified:** 2026-01-15T21:15:37.230000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition in the Windows SMB Server allows an authorized attacker to elevate privileges.
- **Affected:** Windows SMB Server

### [CVE-2026-0386](https://nvd.nist.gov/vuln/detail/CVE-2026-0386) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:06.440000+00:00
- **Last Modified:** 2026-01-14T20:01:53.500000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows Deployment Services allows an unauthorized attacker to execute code over an adjacent network.
- **Affected:** Windows Deployment Services

### [CVE-2026-20844](https://nvd.nist.gov/vuln/detail/CVE-2026-20844) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:12.977000+00:00
- **Last Modified:** 2026-01-15T14:07:56.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Clipboard Server, allowing an unauthorized attacker to elevate privileges locally.
- **Affected:** Windows Clipboard Server

### [CVE-2026-20853](https://nvd.nist.gov/vuln/detail/CVE-2026-20853) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:13.990000+00:00
- **Last Modified:** 2026-01-15T13:28:14.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition in the Windows WalletService allows an unauthorized attacker to elevate privileges locally.
- **Affected:** Windows WalletService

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

### [CVE-2026-24285](https://nvd.nist.gov/vuln/detail/CVE-2026-24285) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:18.370000+00:00
- **Last Modified:** 2026-03-13T19:25:11.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Win32K component, which could allow an attacker to elevate privileges locally.
- **Affected:** Windows Win32K

### [CVE-2026-20869](https://nvd.nist.gov/vuln/detail/CVE-2026-20869) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:16.480000+00:00
- **Last Modified:** 2026-01-15T15:47:01.603000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition in the Windows Local Session Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Local Session Manager (LSM)

### [CVE-2026-20815](https://nvd.nist.gov/vuln/detail/CVE-2026-20815) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-01-13T18:16:08.273000+00:00
- **Last Modified:** 2026-01-14T20:27:14.820000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition in the Capability Access Management Service (camsvc) allows an authorized attacker to elevate privileges locally.
- **Affected:** Capability Access Management Service (camsvc)

### [CVE-2026-20876](https://nvd.nist.gov/vuln/detail/CVE-2026-20876) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-01-13T18:16:17.650000+00:00
- **Last Modified:** 2026-01-15T21:28:22.290000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Virtualization-Based Security (VBS) Enclave allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Virtualization-Based Security (VBS) Enclave

### [CVE-2026-20862](https://nvd.nist.gov/vuln/detail/CVE-2026-20862) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-01-13T18:16:15.300000+00:00
- **Last Modified:** 2026-01-15T15:33:07.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Windows Management Services allows an authorized attacker to disclose information locally.
- **Affected:** Windows Management Services

### [CVE-2026-33119](https://nvd.nist.gov/vuln/detail/CVE-2026-33119) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2026-04-10T22:16:21.287000+00:00
- **Last Modified:** 2026-04-14T11:57:14.647000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** User interface (ui) misrepresentation of critical information in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** Microsoft Edge version (Chromium-based)

### [CVE-2026-35654](https://nvd.nist.gov/vuln/detail/CVE-2026-35654) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-04-10T17:17:06.370000+00:00
- **Last Modified:** 2026-04-13T21:06:55.790000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** OpenClaw before 2026.3.25 contains an authorization bypass vulnerability in Microsoft Teams feedback invokes that allows unauthorized senders to record session feedback.
- **PoC References:**
  - [https://github.com/openclaw/openclaw/commit/c5415a474bb085404c20f8b312e436997977b1ea](https://github.com/openclaw/openclaw/commit/c5415a474bb085404c20f8b312e436997977b1ea)
  - [https://github.com/openclaw/openclaw/security/advisories/GHSA-rf6h-5gpw-qrgq](https://github.com/openclaw/openclaw/security/advisories/GHSA-rf6h-5gpw-qrgq)
- **Affected:** OpenClaw version <=2026.3.25

### [CVE-2026-20825](https://nvd.nist.gov/vuln/detail/CVE-2026-20825) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **Published:** 2026-01-13T18:16:09.990000+00:00
- **Last Modified:** 2026-01-15T13:18:07.167000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows Hyper-V allows an authorized attacker to disclose information locally.
- **Affected:** Windows Hyper-V

### [CVE-2026-33118](https://nvd.nist.gov/vuln/detail/CVE-2026-33118) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-04-10T22:16:21.123000+00:00
- **Last Modified:** 2026-04-13T15:02:06.187000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spoofing vulnerability in Microsoft Edge (Chromium-based)
- **Affected:** Edge version (Chromium-based)


[[PAGE_BREAK]]

## Vendor: Palo Alto Networks (Total 3 | New 0 | Modified 3 | Unscored 3)

### [CVE-2026-0232](https://nvd.nist.gov/vuln/detail/CVE-2026-0232) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-04-13T08:16:20.900000+00:00
- **Last Modified:** 2026-04-13T15:01:43.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A problem with a protection mechanism in the Palo Alto Networks Cortex XDR agent on Windows allows a local Windows administrator to disable the agent. This issue may be leveraged by malware to perform malicious activity without detection.
- **Affected:** Cortex XDR agent

### [CVE-2026-0233](https://nvd.nist.gov/vuln/detail/CVE-2026-0233) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-04-13T08:16:22.150000+00:00
- **Last Modified:** 2026-04-13T15:01:43.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A certificate validation vulnerability in Palo Alto Networks Autonomous Digital Experience Manager on Windows allows an unauthenticated attacker with adjacent network access to execute arbitrary code with NT AUTHORITY\SYSTEM privileges.
- **Affected:** Autonomous Digital Experience Manager

### [CVE-2026-0234](https://nvd.nist.gov/vuln/detail/CVE-2026-0234) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-04-13T08:16:22.367000+00:00
- **Last Modified:** 2026-04-13T15:01:43.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper verification of cryptographic signature vulnerability exists in Cortex XSOAR and Cortex XSIAM platforms during integration of Microsoft Teams that enables an unauthenticated user to access and modify protected resources.
- **Affected:** Cortex XSOAR
- **Affected:** Cortex XSIAM


[[PAGE_BREAK]]

## Vendor: Swift (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-28815](https://nvd.nist.gov/vuln/detail/CVE-2026-28815) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-04-03T03:16:18.093000+00:00
- **Last Modified:** 2026-04-13T17:50:58.550000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A remote attacker can supply a short X-Wing HPKE encapsulated key and trigger an out-of-bounds read in the C decapsulation path, potentially causing a crash or memory disclosure depending on runtime protections.
- **PoC References:**
  - [https://github.com/apple/swift-crypto/security/advisories/GHSA-9m44-rr2w-ppp7](https://github.com/apple/swift-crypto/security/advisories/GHSA-9m44-rr2w-ppp7)
- **Affected:** swift-crypto version 4.3.1


[[PAGE_BREAK]]

## Vendor: VMware (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2025-41236](https://nvd.nist.gov/vuln/detail/CVE-2025-41236) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **Published:** 2025-07-15T19:15:21.303000+00:00
- **Last Modified:** 2025-07-15T20:07:28.023000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware ESXi, Workstation, and Fusion contain an integer-overflow vulnerability in the VMXNET3 virtual network adapter. A malicious actor with local administrative privileges on a virtual machine with VMXNET3 virtual network adapter may exploit this issue to execute code on the host.
- **Affected:** VMXNET3

### [CVE-2026-22750](https://nvd.nist.gov/vuln/detail/CVE-2026-22750) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-04-10T08:16:24.787000+00:00
- **Last Modified:** 2026-04-13T15:02:06.187000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When configuring SSL bundles in Spring Cloud Gateway by using the configuration property spring.ssl.bundle, the configuration was silently ignored and the default SSL configuration was used instead. Note: The 4.2.x branch is no longer under open source support.
- **Affected:** Spring Cloud Gateway version 4.2.0
- **Affected:** Spring Cloud Gateway version 5.0.2
- **Affected:** Spring Cloud Gateway version 5.1.1


[[PAGE_BREAK]]

## Vendor: Zoom (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-39653](https://nvd.nist.gov/vuln/detail/CVE-2026-39653) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-04-08T09:16:36.457000+00:00
- **Last Modified:** 2026-04-13T19:16:47.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing Authorization vulnerability in Deepen Bajracharya Video Conferencing with Zoom video-conferencing-with-zoom-api allows Exploiting Incorrectly Configured Access Control Security Levels.
- **Affected:** Video Conferencing with Zoom version <=4.6.6


[[PAGE_BREAK]]

## Vendor: canonical (Total 9 | New 0 | Modified 9 | Unscored 2)

### [CVE-2026-34177](https://nvd.nist.gov/vuln/detail/CVE-2026-34177) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-04-09T10:16:21.653000+00:00
- **Last Modified:** 2026-04-13T15:02:47.353000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD versions 4.12 through 6.7 contain an incomplete denylist in isVMLowLevelOptionForbidden (lxd/project/limits/permissions.go), which omits raw.apparmor and raw.qemu.conf from the set of keys blocked under the restricted.virtual-machines.lowlevel=block project restriction.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17909](https://github.com/canonical/lxd/pull/17909)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-fm2x-c5qw-4h6f](https://github.com/canonical/lxd/security/advisories/GHSA-fm2x-c5qw-4h6f)
- **Affected:** LXD version 4.12 through 6.7

### [CVE-2026-34178](https://nvd.nist.gov/vuln/detail/CVE-2026-34178) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-04-09T10:16:21.820000+00:00
- **Last Modified:** 2026-04-13T15:02:47.353000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD before 6.8 allows an authenticated remote attacker to craft a backup archive with restricted settings, bypassing project restrictions.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17921](https://github.com/canonical/lxd/pull/17921)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-q96j-3fmm-7fv4](https://github.com/canonical/lxd/security/advisories/GHSA-q96j-3fmm-7fv4)
- **Affected:** LXD version before 6.8

### [CVE-2026-34179](https://nvd.nist.gov/vuln/detail/CVE-2026-34179) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-04-09T10:16:21.963000+00:00
- **Last Modified:** 2026-04-13T15:02:47.353000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD versions 4.12 through 6.7 do not validate the Type field when handling PUT/PATCH requests to /1.0/certificates/{fingerprint} for restricted TLS certificate users, allowing a remote authenticated attacker to escalate privileges to cluster admin.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17936](https://github.com/canonical/lxd/pull/17936)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-c3h3-89qf-jqm5](https://github.com/canonical/lxd/security/advisories/GHSA-c3h3-89qf-jqm5)
- **Affected:** LXD version 4.12
- **Affected:** LXD version 6.7

### [CVE-2026-22665](https://nvd.nist.gov/vuln/detail/CVE-2026-22665) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-04-03T21:17:09.693000+00:00
- **Last Modified:** 2026-04-13T18:10:46.217000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** prompts.chat prior to commit 1464475 contains an identity confusion vulnerability due to inconsistent case-sensitive and case-insensitive handling of usernames across write and read paths, allowing attackers to create case-variant usernames that bypass uniqueness checks.
- **PoC References:**
  - [https://github.com/f/prompts.chat/commit/1464475df2698fb7ccd0cdbc382b0750466f891d](https://github.com/f/prompts.chat/commit/1464475df2698fb7ccd0cdbc382b0750466f891d)
  - [https://github.com/f/prompts.chat/pull/1098](https://github.com/f/prompts.chat/pull/1098)
- **Affected:** prompts.chat version <= 1464474

### [CVE-2026-33895](https://nvd.nist.gov/vuln/detail/CVE-2026-33895) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-03-27T21:17:26.157000+00:00
- **Last Modified:** 2026-04-14T01:14:42.487000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to version 1.4.0, Ed25519 signature verification accepts forged non-canonical signatures where the scalar S is not reduced modulo the group order.
- **PoC References:**
  - [https://github.com/digitalbazaar/forge/commit/bdecf11571c9f1a487cc0fe72fe78ff6dfa96b85](https://github.com/digitalbazaar/forge/commit/bdecf11571c9f1a487cc0fe72fe78ff6dfa96b85)
  - [https://github.com/digitalbazaar/forge/security/advisories/GHSA-q67f-28xg-22rw](https://github.com/digitalbazaar/forge/security/advisories/GHSA-q67f-28xg-22rw)
- **Affected:** Forge (node-forge) version <=1.4.0

### [CVE-2026-35636](https://nvd.nist.gov/vuln/detail/CVE-2026-35636) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-04-09T22:16:32.750000+00:00
- **Last Modified:** 2026-04-13T15:02:27.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** OpenClaw versions 2026.3.11 through 2026.3.24 contain a session isolation bypass vulnerability where session_status resolves sessionId to canonical session keys before enforcing visibility checks.
- **PoC References:**
  - [https://github.com/openclaw/openclaw/commit/d9810811b6c3c9266d7580f00574e5e02f7663de](https://github.com/openclaw/openclaw/commit/d9810811b6c3c9266d7580f00574e5e02f7663de)
  - [https://github.com/openclaw/openclaw/security/advisories/GHSA-q2qc-744p-66r2](https://github.com/openclaw/openclaw/security/advisories/GHSA-q2qc-744p-66r2)
- **Affected:** OpenClaw version 2026.3.11
- **Affected:** OpenClaw version 2026.3.24

### [CVE-2026-34061](https://nvd.nist.gov/vuln/detail/CVE-2026-34061) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **Published:** 2026-04-03T23:17:03.940000+00:00
- **Last Modified:** 2026-04-13T17:41:37.357000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to version 1.3.0, an elected validator proposer can send a malformed election macro block that is accepted by honest validators but later rejected.
- **PoC References:**
  - [https://github.com/nimiq/core-rs-albatross/commit/9d7d17c9163384e79f61cdbbfe9853ae57bb8bf7](https://github.com/nimiq/core-rs-albatross/commit/9d7d17c9163384e79f61cdbbfe9853ae57bb8bf7)
  - [https://github.com/nimiq/core-rs-albatross/pull/3668](https://github.com/nimiq/core-rs-albatross/pull/3668)
  - [https://github.com/nimiq/core-rs-albatross/releases/tag/v1.3.0](https://github.com/nimiq/core-rs-albatross/releases/tag/v1.3.0)
  - [https://github.com/nimiq/core-rs-albatross/security/advisories/GHSA-gr83-j5f8-p2r5](https://github.com/nimiq/core-rs-albatross/security/advisories/GHSA-gr83-j5f8-p2r5)
- **Affected:** nimiq/core-rs-albatross version <=1.3.0

### [CVE-2026-5774](https://nvd.nist.gov/vuln/detail/CVE-2026-5774) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-04-10T13:16:46.070000+00:00
- **Last Modified:** 2026-04-13T15:02:06.187000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper synchronization of the userTokens map in the API server may allow an authenticated user to possibly cause a denial of service on the server or possibly reuse a single-use discharge token.
- **PoC References:**
  - [https://github.com/juju/juju/pull/22205](https://github.com/juju/juju/pull/22205)
  - [https://github.com/juju/juju/pull/22206](https://github.com/juju/juju/pull/22206)
  - [https://github.com/juju/juju/security/advisories/GHSA-7m55-2hr4-pw78](https://github.com/juju/juju/security/advisories/GHSA-7m55-2hr4-pw78)
- **Affected:** Canonical Juju version 4.0.5
- **Affected:** Canonical Juju version 3.6.20
- **Affected:** Canonical Juju version 2.9.56

### [CVE-2026-31424](https://nvd.nist.gov/vuln/detail/CVE-2026-31424) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-04-13T14:16:12.240000+00:00
- **Last Modified:** 2026-04-13T15:01:43.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel's netfilter module allows a NULL pointer dereference when using arptables. This is fixed by restricting arptables to NFPROTO_ARP extensions only.
- **Affected:** Linux kernel


[[PAGE_BREAK]]

## Vendor: cloudflare (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-28798](https://nvd.nist.gov/vuln/detail/CVE-2026-28798) (Modified)
- **CVSS Base Score:** 9.0
- **Severity:** CRITICAL
- **Published:** 2026-04-03T20:16:02.433000+00:00
- **Last Modified:** 2026-04-13T18:27:54.580000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to version 1.5.3, ZimaOS's web interface exposes a proxy endpoint that can be abused through a Cloudflare Tunnel for unauthenticated access to internal-only endpoints and sensitive local services.
- **PoC References:**
  - [https://github.com/IceWhaleTech/ZimaOS/releases/tag/1.5.3](https://github.com/IceWhaleTech/ZimaOS/releases/tag/1.5.3)
  - [https://github.com/IceWhaleTech/ZimaOS/security/advisories/GHSA-vqqj-f979-8c8m](https://github.com/IceWhaleTech/ZimaOS/security/advisories/GHSA-vqqj-f979-8c8m)
- **Affected:** ZimaOS version <=1.5.2


[[PAGE_BREAK]]

## Vendor: docker (Total 8 | New 1 | Modified 7 | Unscored 0)

### [CVE-2026-40313](https://nvd.nist.gov/vuln/detail/CVE-2026-40313)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-04-14T04:17:13.890000+00:00
- **Last Modified:** 2026-04-14T04:17:13.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** PraisonAI is a multi-agent teams system vulnerable to credential leakage due to actions/checkout without persist-credentials: false, allowing attackers to push malicious code and steal repository secrets.
- **PoC References:**
  - [https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-3959-6v5q-45q2](https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-3959-6v5q-45q2)
- **Affected:** PraisonAI version 4.5.139
- **Affected:** PraisonAI version below 4.5.140

### [CVE-2026-34612](https://nvd.nist.gov/vuln/detail/CVE-2026-34612) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **Published:** 2026-04-03T23:17:04.587000+00:00
- **Last Modified:** 2026-04-13T17:36:59.393000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Kestra contains a SQL Injection vulnerability that leads to Remote Code Execution (RCE) prior to version 1.3.7.
- **PoC References:**
  - [https://github.com/kestra-io/kestra/commit/3926762795df8ad3e03924b370c51832ed3a21d3](https://github.com/kestra-io/kestra/commit/3926762795df8ad3e03924b370c51832ed3a21d3)
  - [https://github.com/kestra-io/kestra/releases/tag/v1.3.7](https://github.com/kestra-io/kestra/releases/tag/v1.3.7)
  - [https://github.com/kestra-io/kestra/security/advisories/GHSA-365w-2m69-mp9x](https://github.com/kestra-io/kestra/security/advisories/GHSA-365w-2m69-mp9x)
- **Affected:** Kestra version <=1.3.6

### [CVE-2026-40089](https://nvd.nist.gov/vuln/detail/CVE-2026-40089) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **Published:** 2026-04-09T20:16:27.743000+00:00
- **Last Modified:** 2026-04-13T15:02:27.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Sonicverse Radio Audio Streaming Stack dashboard contains a Server-Side Request Forgery (SSRF) vulnerability in its API client.
- **PoC References:**
  - [https://github.com/sonicverse-eu/audiostreaming-stack/security/advisories/GHSA-8vvj-7f7r-7v48](https://github.com/sonicverse-eu/audiostreaming-stack/security/advisories/GHSA-8vvj-7f7r-7v48)
- **Affected:** Sonicverse

### [CVE-2024-41110](https://nvd.nist.gov/vuln/detail/CVE-2024-41110) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **Published:** 2024-07-24T17:15:11.053000+00:00
- **Last Modified:** 2024-11-21T09:32:15.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A security vulnerability has been detected in certain versions of Docker Engine, which could allow an attacker to bypass authorization plugins (AuthZ) under specific circumstances.
- **PoC References:**
  - [https://github.com/moby/moby/commit/411e817ddf710ff8e08fa193da80cb78af708191](https://github.com/moby/moby/commit/411e817ddf710ff8e08fa193da80cb78af708191)
  - [https://github.com/moby/moby/commit/42f40b1d6dd7562342f832b9cd2adf9e668eeb76](https://github.com/moby/moby/commit/42f40b1d6dd7562342f832b9cd2adf9e668eeb76)
  - [https://github.com/moby/moby/commit/65cc597cea28cdc25bea3b8a86384b4251872919](https://github.com/moby/moby/commit/65cc597cea28cdc25bea3b8a86384b4251872919)
  - [https://github.com/moby/moby/commit/852759a7df454cbf88db4e954c919becd48faa9b](https://github.com/moby/moby/commit/852759a7df454cbf88db4e954c919becd48faa9b)
  - [https://github.com/moby/moby/commit/a31260625655cff9ae226b51757915e275e304b0](https://github.com/moby/moby/commit/a31260625655cff9ae226b51757915e275e304b0)
- **Affected:** Docker Engine version v18.09.1
- **Affected:** docker-ce version v27.1.1

### [CVE-2026-40242](https://nvd.nist.gov/vuln/detail/CVE-2026-40242) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **Published:** 2026-04-10T21:16:27.747000+00:00
- **Last Modified:** 2026-04-13T21:16:30.657000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Arcane interface has an unauthenticated SSRF vulnerability prior to version 1.17.3.
- **PoC References:**
  - [https://github.com/getarcaneapp/arcane/releases/tag/v1.17.3](https://github.com/getarcaneapp/arcane/releases/tag/v1.17.3)
  - [https://github.com/getarcaneapp/arcane/security/advisories/GHSA-ff24-4prj-gpmj](https://github.com/getarcaneapp/arcane/security/advisories/GHSA-ff24-4prj-gpmj)
- **Affected:** Arcane version <=1.17.2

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

### [CVE-2026-39848](https://nvd.nist.gov/vuln/detail/CVE-2026-39848) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-04-09T22:16:34.407000+00:00
- **Last Modified:** 2026-04-13T15:02:27.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A remote attacker can cause a logged-in administrator's browser to request /apps/action.php?action=stop&name=<container> or /apps/action.php?action=start&name=<container>, which starts or stops the target container.
- **PoC References:**
  - [https://github.com/10ij/dockyard/security/advisories/GHSA-jrf6-3j4j-q36g](https://github.com/10ij/dockyard/security/advisories/GHSA-jrf6-3j4j-q36g)
- **Affected:** Docker version <1.1.0

### [CVE-2026-34450](https://nvd.nist.gov/vuln/detail/CVE-2026-34450) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **Published:** 2026-03-31T22:16:19.987000+00:00
- **Last Modified:** 2026-04-13T15:10:50.597000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The Claude SDK for Python provides access to the Claude API from Python applications. From version 0.86.0 to before version 0.87.0, the local filesystem memory tool in the Anthropic Python SDK created memory files with mode 0o666, leaving them world-readable on systems with a standard umask and world-writable in environments with a permissive umask such as many Docker base images.
- **PoC References:**
  - [https://github.com/anthropics/anthropic-sdk-python/commit/715030ceb4d6dd8d3546e999c680e29532bf1255](https://github.com/anthropics/anthropic-sdk-python/commit/715030ceb4d6dd8d3546e999c680e29532bf1255)
  - [https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.87.0](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v0.87.0)
  - [https://github.com/anthropics/anthropic-sdk-python/security/advisories/GHSA-q5f5-3gjm-7mfm](https://github.com/anthropics/anthropic-sdk-python/security/advisories/GHSA-q5f5-3gjm-7mfm)
- **Affected:** Anthropic Python SDK version 0.86.0
- **Affected:** Anthropic Python SDK version before 0.87.0


[[PAGE_BREAK]]

## Vendor: elastic (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-4498](https://nvd.nist.gov/vuln/detail/CVE-2026-4498) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-04-08T17:21:24.300000+00:00
- **Last Modified:** 2026-04-13T18:22:55.253000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Execution with Unnecessary Privileges in Kibana’s Fleet plugin debug route handlers can lead reading index data beyond their direct Elasticsearch RBAC scope via Privilege Abuse.
- **Affected:** Kibana

### [CVE-2026-33459](https://nvd.nist.gov/vuln/detail/CVE-2026-33459) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-04-08T18:26:00.407000+00:00
- **Last Modified:** 2026-04-13T18:21:25.010000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Kibana can lead to denial of service via Excessive Allocation (CAPEC-130). An authenticated user with access to the automatic import feature can submit specially crafted requests with excessively large input values.
- **Affected:** Kibana


[[PAGE_BREAK]]

## Vendor: qnap (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2025-62849](https://nvd.nist.gov/vuln/detail/CVE-2025-62849) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2025-12-16T03:15:58.490000+00:00
- **Last Modified:** 2025-12-17T13:49:10.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An SQL injection vulnerability has been reported to affect several QNAP operating system versions.
- **Affected:** QTS version 5.2.7.3297 build 20251024
- **Affected:** QuTS hero h5 version 2.7.3297 build 20251024
- **Affected:** QuTS hero h5 version 3.1.3292 build 20251024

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


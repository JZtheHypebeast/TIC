# Structured CVE Intelligence Report

**Generated:** 2026-09-24 18:49 UTC  
**Window:** Last 3 hours
**New CVEs:** 4
**Top Vendor by Count:** Microsoft (17)
**Modified CVEs:** 21

---

## Vendor: Atlassian (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-77248](https://nvd.nist.gov/vuln/detail/CVE-2026-77248) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:49.027000+00:00
- **Last Modified:** 2026-09-24T16:17:10.810000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the streamable HTTP transport accepts requests without a user identity and falls back to operator credentials, allowing an unauthenticated network caller to read files and upload them to an attacker-selected Jira issue or Confluence page.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cc5h-2pwp-pvcc](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cc5h-2pwp-pvcc)
- **Affected:** MCP Atlassian version prior to 0.22.0

### [CVE-2026-77246](https://nvd.nist.gov/vuln/detail/CVE-2026-77246) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:48.730000+00:00
- **Last Modified:** 2026-09-24T16:17:10.677000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, an HTTP transport deployment with READ_ONLY_MODE=false accepts a request without an Authorization identity and permits attacker-controlled Atlassian service headers, including X-Atlassian-Confluence-Url, to select a public attacker hostname or one allowed by MCP_ALLOWED_URL_DOMAINS.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wv8v-v4c5-v75j](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wv8v-v4c5-v75j)
- **Affected:** MCP Atlassian version prior to 0.22.0


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 2 | New 2 | Modified 0 | Unscored 2)

### [CVE-2026-93784](https://nvd.nist.gov/vuln/detail/CVE-2026-93784)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-24T17:17:11.017000+00:00
- **Last Modified:** 2026-09-24T17:17:11.017000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel allows an out-of-bounds read and integer underflow, leading to a fortify panic.
- **Affected:** Linux kernel

### [CVE-2026-93266](https://nvd.nist.gov/vuln/detail/CVE-2026-93266)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-24T16:17:23.453000+00:00
- **Last Modified:** 2026-09-24T16:17:23.453000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel has been resolved, specifically in the arm64: RSI code. The issue was caused by a field-spanning write warning in the attestation token init.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 17 | New 0 | Modified 17 | Unscored 0)

### [CVE-2026-78510](https://nvd.nist.gov/vuln/detail/CVE-2026-78510) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:46.200000+00:00
- **Last Modified:** 2026-09-24T18:18:49.903000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A remote code execution vulnerability exists when Microsoft Office improperly validates input before loading dynamic link library (DLL) files.
- **Affected:** Office

### [CVE-2026-78512](https://nvd.nist.gov/vuln/detail/CVE-2026-78512) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:46.453000+00:00
- **Last Modified:** 2026-09-24T18:18:50.147000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Numeric truncation error in Microsoft Office Word allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Office Word

### [CVE-2026-69732](https://nvd.nist.gov/vuln/detail/CVE-2026-69732) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:45.477000+00:00
- **Last Modified:** 2026-09-24T18:18:12.367000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Link Layer Topology Discovery Protocol allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Link Layer Topology Discovery Protocol

### [CVE-2026-69301](https://nvd.nist.gov/vuln/detail/CVE-2026-69301) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:45.897000+00:00
- **Last Modified:** 2026-09-24T17:56:08.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Win32K

### [CVE-2026-69283](https://nvd.nist.gov/vuln/detail/CVE-2026-69283) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:42.823000+00:00
- **Last Modified:** 2026-09-24T18:27:49.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows CD-ROM Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows CD-ROM Driver

### [CVE-2026-69289](https://nvd.nist.gov/vuln/detail/CVE-2026-69289) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:43.887000+00:00
- **Last Modified:** 2026-09-24T18:26:55.653000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access in Windows Setup Files Cleanup allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Setup Files Cleanup

### [CVE-2026-69290](https://nvd.nist.gov/vuln/detail/CVE-2026-69290) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:44.070000+00:00
- **Last Modified:** 2026-09-24T18:25:52.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Storage Spaces Controller allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Storage Spaces Controller

### [CVE-2026-69538](https://nvd.nist.gov/vuln/detail/CVE-2026-69538) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:21.923000+00:00
- **Last Modified:** 2026-09-24T18:13:28.487000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Spaceport.sys allows an authorized attacker to execute code locally.
- **Affected:** Windows version Spaceport.sys

### [CVE-2026-69535](https://nvd.nist.gov/vuln/detail/CVE-2026-69535) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:21.650000+00:00
- **Last Modified:** 2026-09-24T18:12:23.390000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Numeric truncation error in Windows Spaceport.sys allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows version Spaceport.sys

### [CVE-2026-69534](https://nvd.nist.gov/vuln/detail/CVE-2026-69534) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:21.483000+00:00
- **Last Modified:** 2026-09-24T18:10:56.400000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in Windows Program Compatibility Assistant Service allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Program Compatibility Assistant Service

### [CVE-2026-69305](https://nvd.nist.gov/vuln/detail/CVE-2026-69305) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:46.527000+00:00
- **Last Modified:** 2026-09-24T17:55:14.493000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Search Component

### [CVE-2026-69280](https://nvd.nist.gov/vuln/detail/CVE-2026-69280) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:42.383000+00:00
- **Last Modified:** 2026-09-24T18:44:04.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Push Notifications

### [CVE-2026-69300](https://nvd.nist.gov/vuln/detail/CVE-2026-69300) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:45.720000+00:00
- **Last Modified:** 2026-09-24T17:56:46.200000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Push Notifications

### [CVE-2026-69309](https://nvd.nist.gov/vuln/detail/CVE-2026-69309) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:47.277000+00:00
- **Last Modified:** 2026-09-24T17:54:08.557000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Print Spooler Components

### [CVE-2026-69383](https://nvd.nist.gov/vuln/detail/CVE-2026-69383) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:59.243000+00:00
- **Last Modified:** 2026-09-24T17:53:07.113000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External control of file name or path in Windows Shell allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Shell

### [CVE-2026-69531](https://nvd.nist.gov/vuln/detail/CVE-2026-69531) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:21.090000+00:00
- **Last Modified:** 2026-09-24T18:09:48.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Unintended proxy or intermediary ('confused deputy') in Microsoft Windows Speech allows an authorized attacker to perform tampering locally.
- **Affected:** Windows Speech

### [CVE-2024-29992](https://nvd.nist.gov/vuln/detail/CVE-2024-29992) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2024-04-09T17:16:02.437000+00:00
- **Last Modified:** 2026-09-24T17:20:35.413000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Azure Identity Library for .NET Information Disclosure Vulnerability
- **Affected:** Azure Identity Library for .NET


[[PAGE_BREAK]]

## Vendor: Swift (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-49017](https://nvd.nist.gov/vuln/detail/CVE-2026-49017) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-05-27T02:16:34.327000+00:00
- **Last Modified:** 2026-09-24T17:25:35.187000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In OpenStack Swift before 2.36.2 and 2.37.2, s3api middleware enters an infinite loop when processing a truncated aws-chunked PUT request body. An authenticated attacker can systematically exhaust all proxy-server workers, resulting in denial of service.
- **Affected:** OpenStack Swift version before 2.36.2 and 2.37.2


[[PAGE_BREAK]]

## Vendor: cloudflare (Total 2 | New 2 | Modified 0 | Unscored 0)

### [CVE-2026-79766](https://nvd.nist.gov/vuln/detail/CVE-2026-79766)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-09-24T17:17:06.650000+00:00
- **Last Modified:** 2026-09-24T17:17:06.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Termix is vulnerable to a shell injection attack, allowing an authenticated administrator to execute arbitrary operating-system commands as the Termix backend process.
- **PoC References:**
  - [https://github.com/Termix-SSH/Termix/commit/c7a9063a72071153723e668787548766c971f029](https://github.com/Termix-SSH/Termix/commit/c7a9063a72071153723e668787548766c971f029)
  - [https://github.com/Termix-SSH/Termix/commit/ddbdd5c437c2296607dfaa4265d6f63fbc1ca92e](https://github.com/Termix-SSH/Termix/commit/ddbdd5c437c2296607dfaa4265d6f63fbc1ca92e)
  - [https://github.com/Termix-SSH/Termix/pull/1067](https://github.com/Termix-SSH/Termix/pull/1067)
  - [https://github.com/Termix-SSH/Termix/releases/tag/release-2.5.1-tag](https://github.com/Termix-SSH/Termix/releases/tag/release-2.5.1-tag)
  - [https://github.com/Termix-SSH/Termix/security/advisories/GHSA-pr55-25gf-5f9v](https://github.com/Termix-SSH/Termix/security/advisories/GHSA-pr55-25gf-5f9v)
- **Affected:** Termix version 2.4.1
- **Affected:** Termix version 2.5.1

### [CVE-2026-77581](https://nvd.nist.gov/vuln/detail/CVE-2026-77581)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-24T16:17:10.943000+00:00
- **Last Modified:** 2026-09-24T16:17:10.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** BentoPDF is vulnerable to a certificate and timestamp CORS proxy issue in versions 2.8.6 and earlier.
- **PoC References:**
  - [https://github.com/alam00000/bentopdf/commit/45496fcd2ed6e02dcdde0d3839cc5024c091760c](https://github.com/alam00000/bentopdf/commit/45496fcd2ed6e02dcdde0d3839cc5024c091760c)
  - [https://github.com/alam00000/bentopdf/commit/58cd1a8893bfe06e4a59a72adc2e7db00a8b9266](https://github.com/alam00000/bentopdf/commit/58cd1a8893bfe06e4a59a72adc2e7db00a8b9266)
  - [https://github.com/alam00000/bentopdf/releases/tag/v2.8.7](https://github.com/alam00000/bentopdf/releases/tag/v2.8.7)
  - [https://github.com/alam00000/bentopdf/security/advisories/GHSA-5xjf-rr5x-pcfj](https://github.com/alam00000/bentopdf/security/advisories/GHSA-5xjf-rr5x-pcfj)
- **Affected:** BentoPDF version 2.8.6
- **Affected:** BentoPDF version earlier


[[PAGE_BREAK]]

## Vendor: docker (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-93425](https://nvd.nist.gov/vuln/detail/CVE-2026-93425) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **Published:** 2026-09-24T16:17:25.990000+00:00
- **Last Modified:** 2026-09-24T18:19:07.280000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Dokploy is a free, self-hostable Platform as a Service (PaaS) that allows authenticated organization members to inject shell metacharacters into repoPath and execute arbitrary commands through child_process.exec as root in the Dokploy container.
- **PoC References:**
  - [https://github.com/Dokploy/dokploy/commit/16b5b7293f9883327a89c69fcb6e5718767b064a](https://github.com/Dokploy/dokploy/commit/16b5b7293f9883327a89c69fcb6e5718767b064a)
  - [https://github.com/Dokploy/dokploy/releases/tag/v0.29.13](https://github.com/Dokploy/dokploy/releases/tag/v0.29.13)
  - [https://github.com/Dokploy/dokploy/security/advisories/GHSA-56g6-wjr4-5q7p](https://github.com/Dokploy/dokploy/security/advisories/GHSA-56g6-wjr4-5q7p)
- **Affected:** Dokploy version prior to 0.29.13


# Structured CVE Intelligence Report

**Generated:** 2026-10-13 08:29 UTC  
**Window:** Last 24 hours
**New CVEs:** 3
**Top Vendor by Count:** canonical (8)
**Modified CVEs:** 25

---

## Vendor: Atlassian (Total 1 | New 0 | Modified 1 | Unscored 1)

### [CVE-2026-21589](https://nvd.nist.gov/vuln/detail/CVE-2026-21589) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-10-05T22:16:58.423000+00:00
- **Last Modified:** 2026-10-07T13:17:22.273000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** This is a vulnerability in Bitbucket Data Center, Confluence Data Center, Jira Service Management Data Center, Jira Software Data Center, Bamboo Data Center, Crowd Data Center, Crucible and Fisheye. This Arbitrary File Access vulnerability allows an unauthenticated attacker to access specific files within the web application root directory in affected versions.
- **PoC References:**
  - [https://github.com/watchtowrlabs/watchTowr-vs-Atlassian-CVE-2026-21589](https://github.com/watchtowrlabs/watchTowr-vs-Atlassian-CVE-2026-21589)
- **Affected:** Bitbucket Data Center version >= 4.6.0
- **Affected:** Confluence Data Center version >= 5.10.0
- **Affected:** Crowd Data Center version >= 2.11.0
- **Affected:** Jira Software Data Center version >= 7.1.0
- **Affected:** Jira Service Management Data Center version >= 3.1.0
- **Affected:** Bamboo Data Center version >= 7.0.1
- **Affected:** Crucible version 4.9.15
- **Affected:** Fisheye version 4.9.15


[[PAGE_BREAK]]

## Vendor: Cisco (Total 3 | New 1 | Modified 2 | Unscored 0)

### [CVE-2026-109266](https://nvd.nist.gov/vuln/detail/CVE-2026-109266)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-10-12T17:17:18.630000+00:00
- **Last Modified:** 2026-10-12T17:17:18.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** ImageMagick contains an XML injection vulnerability in the CIP encoder, which does not properly escape input-derived data when writing Cisco IP Phone XML output.
- **PoC References:**
  - [https://github.com/ImageMagick/ImageMagick/commit/45bb7328b36c163234f5ccb7f1d494b7c4c8c775](https://github.com/ImageMagick/ImageMagick/commit/45bb7328b36c163234f5ccb7f1d494b7c4c8c775)
  - [https://github.com/ImageMagick/ImageMagick/security/advisories/GHSA-3429-f84m-8qhw](https://github.com/ImageMagick/ImageMagick/security/advisories/GHSA-3429-f84m-8qhw)
  - [https://github.com/ImageMagick/ImageMagick6/commit/30499e67801ee8a0e70817d28b861b8616d72555](https://github.com/ImageMagick/ImageMagick6/commit/30499e67801ee8a0e70817d28b861b8616d72555)
- **Affected:** ImageMagick version before 6.9.13-57
- **Affected:** ImageMagick version before 7.1.2-32

### [CVE-2025-20357](https://nvd.nist.gov/vuln/detail/CVE-2025-20357) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2025-10-01T17:15:39.140000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Cyber Vision Center could allow an authenticated, remote attacker to conduct cross-site scripting (XSS) attacks against a user of the interface.
- **Affected:** Cisco Cyber Vision Center

### [CVE-2025-20361](https://nvd.nist.gov/vuln/detail/CVE-2025-20361) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **Published:** 2025-10-01T17:15:39.320000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Unified Communications Manager (Unified CM) and Cisco Unified Communications Manager Session Management Edition (Unified CM SME) could allow an authenticated, remote attacker to conduct a cross-site scripting (XSS) attack against a user of the interface.
- **Affected:** Cisco Unified Communications Manager
- **Affected:** Cisco Unified Communications Manager Session Management Edition


[[PAGE_BREAK]]

## Vendor: Citrix (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2025-66391](https://nvd.nist.gov/vuln/detail/CVE-2025-66391) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-06-17T14:17:31.467000+00:00
- **Last Modified:** 2026-10-12T22:10:00.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An account with read-only access can trigger the beginning of a workflow for write operations, e.g., the system will send a one-time password to an attacker-controlled email address when the attacker attempts to reset the password of a user account.
- **PoC References:**
  - [https://github.com/mandeepsohal/CVE-2025-66391/blob/main/Exploit.md](https://github.com/mandeepsohal/CVE-2025-66391/blob/main/Exploit.md)
- **Affected:** Citrix Cloud version through 2025-11-10


[[PAGE_BREAK]]

## Vendor: Dell (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-61419](https://nvd.nist.gov/vuln/detail/CVE-2026-61419) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-08-24T20:16:51.990000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell ThinOS 10 contains an Improper Access Control vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** Dell ThinOS 10 version prior to 2605_10.2518

### [CVE-2026-63693](https://nvd.nist.gov/vuln/detail/CVE-2026-63693) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **Published:** 2026-08-24T20:16:55.677000+00:00
- **Last Modified:** 2026-10-12T21:10:00.227000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Client BIOS contains an Improper Link Resolution Before File Access ('Link Following') vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Arbitrary Write
- **Affected:** Client BIOS


[[PAGE_BREAK]]

## Vendor: HP (Total 4 | New 0 | Modified 4 | Unscored 3)

### [CVE-2025-10578](https://nvd.nist.gov/vuln/detail/CVE-2025-10578) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2025-10-01T19:15:34.440000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A potential security vulnerability has been identified in the HP Support Assistant for versions prior to 9.47.41.0. The vulnerability could potentially allow a local attacker to escalate privileges via an arbitrary file write.
- **Affected:** HP Support Assistant version prior to 9.47.41.0

### [CVE-2026-12554](https://nvd.nist.gov/vuln/detail/CVE-2026-12554) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-08-24T16:16:54.967000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Potential security vulnerabilities have been identified in HP Easy Start for macOS, versions prior to 2.16.7.260722. These potential vulnerabilities may lead to escalation of privilege.
- **Affected:** HP Easy Start for macOS version prior to 2.16.7.260722

### [CVE-2026-12555](https://nvd.nist.gov/vuln/detail/CVE-2026-12555) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-08-24T16:16:55.130000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Potential security vulnerabilities have been identified in HP Easy Start for macOS, versions prior to 2.16.7.260722. These potential vulnerabilities may lead to escalation of privilege.
- **Affected:** HP Easy Start for macOS version prior to 2.16.7.260722

### [CVE-2026-12556](https://nvd.nist.gov/vuln/detail/CVE-2026-12556) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-08-24T16:16:55.263000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Potential security vulnerabilities have been identified in HP Easy Start for macOS, versions prior to 2.16.7.260722. These potential vulnerabilities may lead to escalation of privilege.
- **Affected:** HP Easy Start for macOS version prior to 2.16.7.260722


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 3 | New 0 | Modified 3 | Unscored 0)

### [CVE-2025-66390](https://nvd.nist.gov/vuln/detail/CVE-2025-66390) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-07-21T14:16:32.797000+00:00
- **Last Modified:** 2026-10-12T19:10:00.217000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An attacker can reuse the registration flow by changing the hostname or tenant identifier, even when signup is disabled at the UI level.
- **PoC References:**
  - [https://github.com/bountyyfi/Azure-APIM-Cross-Tenant-Signup-Bypass](https://github.com/bountyyfi/Azure-APIM-Cross-Tenant-Signup-Bypass)
  - [https://github.com/bountyyfi/Azure-APIM-Cross-Tenant-Signup-Bypass/security/advisories/GHSA-vcwf-73jp-r7mv](https://github.com/bountyyfi/Azure-APIM-Cross-Tenant-Signup-Bypass/security/advisories/GHSA-vcwf-73jp-r7mv)
- **Affected:** Azure API Management version through 2025-10-17

### [CVE-2025-62821](https://nvd.nist.gov/vuln/detail/CVE-2025-62821) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-06-19T14:16:21.570000+00:00
- **Last Modified:** 2026-10-12T22:10:00.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft HEIF Image Extensions 1.2.22.0 has an out-of-bounds read because CHEIFItemInfoEntry_GetDataSize can return success while leaving the reported data size as 0. This causes a caller to make a 1-byte allocation. Later, CopyPixels computes copy_size = stride * abs(roi_height) but does not check the source buffer length before a memmove call.
- **PoC References:**
  - [https://github.com/hyunjungg/CVE-2025-62821](https://github.com/hyunjungg/CVE-2025-62821)
- **Affected:** HEIF Image Extensions version 1.2.22.0

### [CVE-2026-62316](https://nvd.nist.gov/vuln/detail/CVE-2026-62316) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-08-21T21:17:01.350000+00:00
- **Last Modified:** 2026-10-12T16:10:00.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 3.0.8, the ufo/client/mcp/http_servers/linux_mcp_server.py binds a FastMCP streamable HTTP server to localhost:8010 but does not validate the Host, Origin, or Sec-Fetch-Site headers, allowing an attacker to enumerate tool schemas and invoke execute_command.
- **PoC References:**
  - [https://github.com/microsoft/UFO/commit/3851c5d4e17c2865c56a94a6530692bf6e7a9b02](https://github.com/microsoft/UFO/commit/3851c5d4e17c2865c56a94a6530692bf6e7a9b02)
  - [https://github.com/microsoft/UFO/releases/tag/v3.0.8](https://github.com/microsoft/UFO/releases/tag/v3.0.8)
  - [https://github.com/microsoft/UFO/security/advisories/GHSA-vf4c-mf32-gf2h](https://github.com/microsoft/UFO/security/advisories/GHSA-vf4c-mf32-gf2h)
- **Affected:** ufo version prior to 3.0.8


[[PAGE_BREAK]]

## Vendor: NetApp (Total 1 | New 0 | Modified 1 | Unscored 1)

### [CVE-2026-22061](https://nvd.nist.gov/vuln/detail/CVE-2026-22061) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-10-09T23:16:54.157000+00:00
- **Last Modified:** 2026-10-12T23:17:37.367000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Trident versions v25.02.1 through v26.06.1 are susceptible to a vulnerability that could allow an authenticated attacker with access to debug logs to view LUKS passphrases or SMB Active Directory credentials.
- **Affected:** Trident version v25.02.1
- **Affected:** Trident version v26.06.1


[[PAGE_BREAK]]

## Vendor: VMware (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-59295](https://nvd.nist.gov/vuln/detail/CVE-2026-59295) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-08-24T11:16:39.780000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** It is possible for outbound HTTP requests using a Micrometer-instrumented client to cause a denial-of-service (DoS) condition due to an unbounded memory leak.
- **Affected:** Micrometer version 1.17.0
- **Affected:** Micrometer version 1.16.0 - 1.16.6
- **Affected:** Micrometer version 1.15.0 - 1.15.12
- **Affected:** Micrometer version 1.14.0 - 1.14.16
- **Affected:** Micrometer version 1.9.18 and earlier


[[PAGE_BREAK]]

## Vendor: canonical (Total 8 | New 0 | Modified 8 | Unscored 0)

### [CVE-2025-54286](https://nvd.nist.gov/vuln/detail/CVE-2025-54286) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2025-10-02T10:15:38.427000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Cross-Site Request Forgery (CSRF) in LXD-UI in Canonical LXD versions >= 5.0 on Linux allows an attacker to create and start container instances without user consent via crafted HTML form submissions exploiting client certificate authentication.
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-p8hw-rfjg-689h](https://github.com/canonical/lxd/security/advisories/GHSA-p8hw-rfjg-689h)
- **Affected:** LXD version >= 5.0

### [CVE-2025-54289](https://nvd.nist.gov/vuln/detail/CVE-2025-54289) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2025-10-02T10:15:39.053000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Privilege Escalation in operations API in Canonical LXD <6.5 on multiple platforms allows attacker with read permissions to hijack terminal or console sessions and execute arbitrary commands via WebSocket connection hijacking format
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-3g72-chj4-2228](https://github.com/canonical/lxd/security/advisories/GHSA-3g72-chj4-2228)
- **Affected:** LXD version <6.5

### [CVE-2025-54288](https://nvd.nist.gov/vuln/detail/CVE-2025-54288) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2025-10-02T10:15:38.887000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Information Spoofing in devLXD Server in Canonical LXD versions 4.0 and above on Linux container platforms allows attackers with root privileges within any container to impersonate other containers and obtain their metadata, configuration, and device information via spoofed process names in the command line.
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-7232-97c6-j525](https://github.com/canonical/lxd/security/advisories/GHSA-7232-97c6-j525)
- **Affected:** LXD version 4.0 and above

### [CVE-2025-54287](https://nvd.nist.gov/vuln/detail/CVE-2025-54287) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2025-10-02T10:15:38.707000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Template Injection in instance snapshot creation component in Canonical LXD allows an attacker to read arbitrary files on the host system via specially crafted snapshot pattern templates.
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-w2hg-2v4p-vmh6](https://github.com/canonical/lxd/security/advisories/GHSA-w2hg-2v4p-vmh6)
- **Affected:** LXD version >= 4.0

### [CVE-2025-54293](https://nvd.nist.gov/vuln/detail/CVE-2025-54293) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2025-10-02T11:15:30.540000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD 5.0 LTS on Linux allows authenticated remote attackers to read arbitrary files on the host system via crafted log file names or symbolic links.
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-472f-vmf2-pr3h](https://github.com/canonical/lxd/security/advisories/GHSA-472f-vmf2-pr3h)
- **Affected:** LXD version 5.0 LTS

### [CVE-2025-54290](https://nvd.nist.gov/vuln/detail/CVE-2025-54290) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2025-10-02T10:15:39.227000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Information disclosure in image export API in Canonical LXD before 6.5 and 5.21.4 on Linux allows network attackers to determine project existence without authentication via crafted requests using wildcard fingerprints.
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-p3x5-mvmp-5f35](https://github.com/canonical/lxd/security/advisories/GHSA-p3x5-mvmp-5f35)
- **Affected:** LXD version before 6.5
- **Affected:** LXD version 5.21.4

### [CVE-2025-54291](https://nvd.nist.gov/vuln/detail/CVE-2025-54291) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2025-10-02T10:15:39.387000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Information disclosure in images API in Canonical LXD before 6.5 and 5.21.4 on all platforms allows unauthenticated remote attackers to determine project existence via differing HTTP status code responses.
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-xch9-h8qw-85c7](https://github.com/canonical/lxd/security/advisories/GHSA-xch9-h8qw-85c7)
- **Affected:** LXD version before 6.5
- **Affected:** LXD version 5.21.4

### [CVE-2025-54292](https://nvd.nist.gov/vuln/detail/CVE-2025-54292) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **Published:** 2025-10-02T10:15:39.567000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Path traversal in Canonical LXD LXD-UI versions before 6.5 and 5.21.4 on all platforms allows remote authenticated attackers to access or modify unintended resources via crafted resource names embedded in URL paths.
- **PoC References:**
  - [https://github.com/canonical/lxd/security/advisories/GHSA-7425-4qpj-v4w3](https://github.com/canonical/lxd/security/advisories/GHSA-7425-4qpj-v4w3)
- **Affected:** LXD-UI version before 6.5
- **Affected:** LXD-UI version 5.21.4


[[PAGE_BREAK]]

## Vendor: docker (Total 4 | New 2 | Modified 2 | Unscored 0)

### [CVE-2026-84317](https://nvd.nist.gov/vuln/detail/CVE-2026-84317)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-10-12T21:17:22.213000+00:00
- **Last Modified:** 2026-10-12T21:17:22.213000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An authenticated MCP caller can inject directives leading to nginx code execution on deployments where the njs/perl module is available.
- **PoC References:**
  - [https://github.com/0xJacky/nginx-ui/commit/23d1934099b05b2a01589b48129dc3d3159d91c2](https://github.com/0xJacky/nginx-ui/commit/23d1934099b05b2a01589b48129dc3d3159d91c2)
  - [https://github.com/0xJacky/nginx-ui/releases/tag/v2.4.1](https://github.com/0xJacky/nginx-ui/releases/tag/v2.4.1)
  - [https://github.com/0xJacky/nginx-ui/security/advisories/GHSA-76pm-mq2q-9gcr](https://github.com/0xJacky/nginx-ui/security/advisories/GHSA-76pm-mq2q-9gcr)
- **Affected:** Nginx UI version prior to 2.4.1

### [CVE-2026-109239](https://nvd.nist.gov/vuln/detail/CVE-2026-109239)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-10-12T17:17:14.570000+00:00
- **Last Modified:** 2026-10-12T17:17:14.570000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Crawl4AI before 0.9.4 contains a blind server-side request forgery vulnerability in RobotsParser.can_fetch that lets unauthenticated attackers bypass Docker server egress controls.
- **PoC References:**
  - [https://github.com/unclecode/crawl4ai/security/advisories/GHSA-f77g-77vp-r96v](https://github.com/unclecode/crawl4ai/security/advisories/GHSA-f77g-77vp-r96v)
- **Affected:** Crawl4AI version before 0.9.4

### [CVE-2025-59951](https://nvd.nist.gov/vuln/detail/CVE-2025-59951) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2025-10-01T22:15:31.683000+00:00
- **Last Modified:** 2026-10-12T15:10:00.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Termix is a web-based server management platform with SSH terminal, tunneling, and file editing capabilities. The official Docker image for Termix versions 1.5.0 and below causes the backend to retrieve the proxy's IP instead of the client's IP when using the req.ip method, resulting in an extremely high security risk.
- **PoC References:**
  - [https://github.com/LukeGus/Termix/pull/221](https://github.com/LukeGus/Termix/pull/221)
  - [https://github.com/LukeGus/Termix/security/advisories/GHSA-92cw-877q-6r94](https://github.com/LukeGus/Termix/security/advisories/GHSA-92cw-877q-6r94)
- **Affected:** Termix version 1.5.0
- **Affected:** Termix version below 1.6.0

### [CVE-2026-78122](https://nvd.nist.gov/vuln/detail/CVE-2026-78122) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-08-22T23:16:22.923000+00:00
- **Last Modified:** 2026-10-12T16:10:00.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** docker-socket-proxy fails to properly gate read endpoints in the /containers Docker API namespace when the CONTAINERS environment variable is set. Attackers can use GET requests to /containers/{id}/archive, /containers/{id}/export, /containers/{id}/logs, and /containers/{id}/top to read arbitrary files and download entire container filesystems as tar archives.
- **PoC References:**
  - [https://gist.github.com/nedlir/e4f52f88a757f02c67db1fd5dd70d732](https://gist.github.com/nedlir/e4f52f88a757f02c67db1fd5dd70d732)
  - [https://github.com/Tecnativa/docker-socket-proxy](https://github.com/Tecnativa/docker-socket-proxy)
  - [https://github.com/Tecnativa/docker-socket-proxy/blob/v0.5.0/haproxy.cfg#L49-L61](https://github.com/Tecnativa/docker-socket-proxy/blob/v0.5.0/haproxy.cfg#L49-L61)
  - [https://github.com/Tecnativa/docker-socket-proxy/issues/182](https://github.com/Tecnativa/docker-socket-proxy/issues/182)
  - [https://github.com/Tecnativa/docker-socket-proxy/pull/183](https://github.com/Tecnativa/docker-socket-proxy/pull/183)
- **Affected:** docker-socket-proxy


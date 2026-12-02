# Structured CVE Intelligence Report

**Generated:** 2026-04-10 08:56 UTC  
**Window:** Last 24 hours
**New CVEs:** 4
**Top Vendor by Count:** canonical (4)
**Modified CVEs:** 11

---

## Vendor: Fortinet (Total 4 | New 0 | Modified 4 | Unscored 0)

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

### [CVE-2026-22627](https://nvd.nist.gov/vuln/detail/CVE-2026-22627) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-03-10T18:18:12.570000+00:00
- **Last Modified:** 2026-04-09T20:54:45.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A buffer copy without checking size of input ('classic buffer overflow') vulnerability in Fortinet FortiSwitchAXFixed may allow an unauthenticated attacker to execute unauthorized code or commands on the device.
- **Affected:** FortiSwitchAXFixed version 1.0.0
- **Affected:** FortiSwitchAXFixed version 1.0.1

### [CVE-2025-54659](https://nvd.nist.gov/vuln/detail/CVE-2025-54659) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **Published:** 2026-03-10T18:17:58.200000+00:00
- **Last Modified:** 2026-04-09T20:56:21.100000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability in Fortinet FortiSOAR Agent Communication Bridge may allow an unauthenticated attacker to read files accessible to the fortisoar user.
- **Affected:** FortiSOAR Agent Communication Bridge version 1.1.0
- **Affected:** FortiSOAR Agent Communication Bridge version all versions

### [CVE-2026-22628](https://nvd.nist.gov/vuln/detail/CVE-2026-22628) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-03-10T18:18:12.720000+00:00
- **Last Modified:** 2026-04-09T20:53:56.180000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper access control vulnerability in Fortinet FortiSwitchAXFixed may allow an authenticated admin to execute system commands.
- **Affected:** FortiSwitchAXFixed version 1.0.0
- **Affected:** FortiSwitchAXFixed version 1.0.1


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-26133](https://nvd.nist.gov/vuln/detail/CVE-2026-26133) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-03-16T14:18:26.337000+00:00
- **Last Modified:** 2026-04-09T18:16:57.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** AI command injection in M365 Copilot allows an unauthorized attacker to disclose information over a network.
- **Affected:** M365 Copilot

### [CVE-2026-21249](https://nvd.nist.gov/vuln/detail/CVE-2026-21249) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **Published:** 2026-02-10T18:16:26.500000+00:00
- **Last Modified:** 2026-02-11T19:53:01.787000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An attacker can perform spoofing locally by controlling a file name or path in Windows NTLM.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: VMware (Total 1 | New 1 | Modified 0 | Unscored 0)

### [CVE-2026-22750](https://nvd.nist.gov/vuln/detail/CVE-2026-22750)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-04-10T08:16:24.787000+00:00
- **Last Modified:** 2026-04-10T08:16:24.787000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When configuring SSL bundles in Spring Cloud Gateway by using the configuration property spring.ssl.bundle, the configuration was silently ignored and the default SSL configuration was used instead. Note: The 4.2.x branch is no longer under open source support.
- **Affected:** Spring Cloud Gateway version 4.2.0
- **Affected:** Spring Cloud Gateway version 5.0.2
- **Affected:** Spring Cloud Gateway version 5.1.1


[[PAGE_BREAK]]

## Vendor: canonical (Total 4 | New 1 | Modified 3 | Unscored 0)

### [CVE-2026-35636](https://nvd.nist.gov/vuln/detail/CVE-2026-35636)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-04-09T22:16:32.750000+00:00
- **Last Modified:** 2026-04-09T22:16:32.750000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** OpenClaw versions 2026.3.11 through 2026.3.24 contain a session isolation bypass vulnerability where session_status resolves sessionId to canonical session keys before enforcing visibility checks.
- **PoC References:**
  - [https://github.com/openclaw/openclaw/commit/d9810811b6c3c9266d7580f00574e5e02f7663de](https://github.com/openclaw/openclaw/commit/d9810811b6c3c9266d7580f00574e5e02f7663de)
  - [https://github.com/openclaw/openclaw/security/advisories/GHSA-q2qc-744p-66r2](https://github.com/openclaw/openclaw/security/advisories/GHSA-q2qc-744p-66r2)
- **Affected:** OpenClaw version 2026.3.11
- **Affected:** OpenClaw version 2026.3.24

### [CVE-2026-34177](https://nvd.nist.gov/vuln/detail/CVE-2026-34177) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-04-09T10:16:21.653000+00:00
- **Last Modified:** 2026-04-09T13:16:43.840000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD versions 4.12 through 6.7 contain an incomplete denylist in isVMLowLevelOptionForbidden (lxd/project/limits/permissions.go), which omits raw.apparmor and raw.qemu.conf from the set of keys blocked under the restricted.virtual-machines.lowlevel=block project restriction.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17909](https://github.com/canonical/lxd/pull/17909)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-fm2x-c5qw-4h6f](https://github.com/canonical/lxd/security/advisories/GHSA-fm2x-c5qw-4h6f)
- **Affected:** LXD version 4.12 through 6.7

### [CVE-2026-34179](https://nvd.nist.gov/vuln/detail/CVE-2026-34179) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-04-09T10:16:21.963000+00:00
- **Last Modified:** 2026-04-09T12:16:18.557000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD versions 4.12 through 6.7 do not validate the Type field when handling PUT/PATCH requests to /1.0/certificates/{fingerprint} for restricted TLS certificate users, allowing a remote authenticated attacker to escalate privileges to cluster admin.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17936](https://github.com/canonical/lxd/pull/17936)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-c3h3-89qf-jqm5](https://github.com/canonical/lxd/security/advisories/GHSA-c3h3-89qf-jqm5)
- **Affected:** LXD version 4.12
- **Affected:** LXD version 6.7

### [CVE-2026-34178](https://nvd.nist.gov/vuln/detail/CVE-2026-34178) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-04-09T10:16:21.820000+00:00
- **Last Modified:** 2026-04-09T12:16:18.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD before 6.8 allows an authenticated remote attacker to craft a backup archive with restricted settings, bypassing project restrictions.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17921](https://github.com/canonical/lxd/pull/17921)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-q96j-3fmm-7fv4](https://github.com/canonical/lxd/security/advisories/GHSA-q96j-3fmm-7fv4)
- **Affected:** LXD version before 6.8


[[PAGE_BREAK]]

## Vendor: docker (Total 3 | New 2 | Modified 1 | Unscored 0)

### [CVE-2026-40089](https://nvd.nist.gov/vuln/detail/CVE-2026-40089)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **Published:** 2026-04-09T20:16:27.743000+00:00
- **Last Modified:** 2026-04-09T20:16:27.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Sonicverse Radio Audio Streaming Stack dashboard contains a Server-Side Request Forgery (SSRF) vulnerability in its API client.
- **PoC References:**
  - [https://github.com/sonicverse-eu/audiostreaming-stack/security/advisories/GHSA-8vvj-7f7r-7v48](https://github.com/sonicverse-eu/audiostreaming-stack/security/advisories/GHSA-8vvj-7f7r-7v48)
- **Affected:** Sonicverse

### [CVE-2026-39848](https://nvd.nist.gov/vuln/detail/CVE-2026-39848)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-04-09T22:16:34.407000+00:00
- **Last Modified:** 2026-04-09T22:16:34.407000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A remote attacker can cause a logged-in administrator's browser to request /apps/action.php?action=stop&name=<container> or /apps/action.php?action=start&name=<container>, which starts or stops the target container.
- **PoC References:**
  - [https://github.com/10ij/dockyard/security/advisories/GHSA-jrf6-3j4j-q36g](https://github.com/10ij/dockyard/security/advisories/GHSA-jrf6-3j4j-q36g)
- **Affected:** Docker version <1.1.0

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


[[PAGE_BREAK]]

## Vendor: facebook (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-35534](https://nvd.nist.gov/vuln/detail/CVE-2026-35534) (Modified)
- **CVSS Base Score:** 7.6
- **Severity:** HIGH
- **Published:** 2026-04-07T16:16:29.213000+00:00
- **Last Modified:** 2026-04-09T17:16:25.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A stored cross-site scripting vulnerability exists in PersonView.php due to incorrect use of sanitizeText() as an output sanitizer for HTML attribute context.
- **PoC References:**
  - [https://github.com/ChurchCRM/CRM/security/advisories/GHSA-pqp6-54p2-m66f](https://github.com/ChurchCRM/CRM/security/advisories/GHSA-pqp6-54p2-m66f)
- **Affected:** ChurchCRM version <=7.1.0


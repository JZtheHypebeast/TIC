# Structured CVE Intelligence Report

**Generated:** 2026-09-25 09:45 UTC  
**Window:** Last 24 hours
**New CVEs:** 9
**Top Vendor by Count:** Microsoft (468)
**Modified CVEs:** 500

---

## Vendor: Atlassian (Total 3 | New 0 | Modified 3 | Unscored 1)

### [CVE-2026-77248](https://nvd.nist.gov/vuln/detail/CVE-2026-77248) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:49.027000+00:00
- **Last Modified:** 2026-09-24T16:17:10.810000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, the streamable HTTP transport accepts requests without a user identity and falls back to operator credentials, while upload_attachment accepts an unrestricted file_path. An unauthenticated network caller can read files available to the MCP process, upload them to an attacker-selected Jira issue or Confluence page, and retrieve the contents. The advisory traces the vulnerable input and processing flow through streamable-http, UserTokenMiddleware, upload_attachment, file_path, and _get_fetcher, which identify the affected entry points, controls, and code paths. This issue is fixed in version 0.22.0.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cc5h-2pwp-pvcc](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cc5h-2pwp-pvcc)
- **Affected:** N/A

### [CVE-2026-77246](https://nvd.nist.gov/vuln/detail/CVE-2026-77246) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:48.730000+00:00
- **Last Modified:** 2026-09-24T16:17:10.677000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, an HTTP transport deployment with READ_ONLY_MODE=false accepts a request without an Authorization identity and permits attacker-controlled Atlassian service headers, including X-Atlassian-Confluence-Url, to select a public attacker hostname or one allowed by MCP_ALLOWED_URL_DOMAINS. A caller can then invoke confluence_upload_attachment or the Jira attachment variant in src/mcp_atlassian/jira/attachments.py with a server-local file_path and cause the MCP process to send the file to the selected attachment endpoint. This issue is fixed in version 0.22.0.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wv8v-v4c5-v75j](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wv8v-v4c5-v75j)
- **Affected:** N/A

### [CVE-2026-77271](https://nvd.nist.gov/vuln/detail/CVE-2026-77271) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T18:17:19.107000+00:00
- **Last Modified:** 2026-09-24T15:17:37.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, validate_safe_path defaults its base directory to os.getcwd(), and affected Confluence attachment call sites omit base_dir, allowing attacker-selected writes within the working directory. This Python module overwrite can provide code execution when the application later imports the modified module, bypassing the remediation tracked as CVE-2026-27825. This issue is fixed in version 0.22.0.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6vmq-24h2-pj7j](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6vmq-24h2-pj7j)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Cisco (Total 2 | New 1 | Modified 1 | Unscored 1)

### [CVE-2026-97863](https://nvd.nist.gov/vuln/detail/CVE-2026-97863)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-25T09:17:08.003000+00:00
- **Last Modified:** 2026-09-25T09:17:08.003000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The cisco_firesight_manager_ACL_rule_export module in misp-modules generates a shell script (.sh) that authenticates to and calls the Cisco fireSIGHT Manager API. The module interpolates configuration values (IP address, login, password, domain ID, policy ID) and MISP attribute values (destination IPs, URLs, event info comments) directly into single-quoted shell string assignments without any escaping or sanitization. A security analyst who subsequently executes the generated .sh file unmodified would run the injected commands with their own privileges, potentially exposing fireSIGHT Manager credentials, modifying ACL rules, or compromising the analyst workstation.
- **PoC References:**
  - [https://github.com/elhoim/misp-modules/commit/625b54908efbd6acc8343aa3370d401dd370e748](https://github.com/elhoim/misp-modules/commit/625b54908efbd6acc8343aa3370d401dd370e748)
- **Affected:** cisco_firesight_manager_ACL_rule_export

### [CVE-2008-4128](https://nvd.nist.gov/vuln/detail/CVE-2008-4128) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2008-09-18T20:00:00.530000+00:00
- **Last Modified:** 2026-09-24T12:52:19.010000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Multiple cross-site request forgery (CSRF) vulnerabilities in the HTTP Administration component in Cisco IOS 12.4 on the 871 Integrated Services Router allow remote attackers to execute arbitrary commands via (1) a certain "show privilege" command to the /level/15/exec/- URI, and (2) a certain "alias exec" command to the /level/15/exec/-/configure/http URI.
- **PoC References:**
  - [http://www.securityfocus.com/bid/31218](http://www.securityfocus.com/bid/31218)
  - [https://www.exploit-db.com/exploits/6476](https://www.exploit-db.com/exploits/6476)
  - [https://www.exploit-db.com/exploits/6477](https://www.exploit-db.com/exploits/6477)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2008-4128](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2008-4128)
- **Affected:** Cisco IOS version 12.4


[[PAGE_BREAK]]

## Vendor: Dell (Total 7 | New 1 | Modified 6 | Unscored 0)

### [CVE-2026-82164](https://nvd.nist.gov/vuln/detail/CVE-2026-82164)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-24T20:17:32.103000+00:00
- **Last Modified:** 2026-09-24T20:17:32.103000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Trusted Device Client contains an Incorrect Permission Assignment for Critical Resource vulnerability.
- **Affected:** Dell Trusted Device Client version prior to 8.1.359.0

### [CVE-2026-81455](https://nvd.nist.gov/vuln/detail/CVE-2026-81455) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-24T19:17:17.463000+00:00
- **Last Modified:** 2026-09-24T19:37:47.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell ThinOS 10 contains a Missing Authentication for Critical Function vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** Dell ThinOS 10 version prior to SecurityAddon_2605.10.2766_T10

### [CVE-2026-82157](https://nvd.nist.gov/vuln/detail/CVE-2026-82157) (Modified)
- **CVSS Base Score:** 8.3
- **Severity:** HIGH
- **Published:** 2026-09-24T19:17:17.917000+00:00
- **Last Modified:** 2026-09-25T04:17:48.060000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell ThinOS 10 contains an Improper Certificate Validation vulnerability. An unauthenticated attacker with adjacent network access could potentially exploit this vulnerability, leading to Protection mechanism bypass and Unauthorized access.
- **Affected:** Dell ThinOS 10 version prior to SecurityAddon_2605.10.2766_T10

### [CVE-2026-81473](https://nvd.nist.gov/vuln/detail/CVE-2026-81473) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-24T19:17:17.607000+00:00
- **Last Modified:** 2026-09-24T19:37:47.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Rugged Control Center (RCC) contains an Improper Authorization vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Elevation of Privileges.
- **Affected:** Dell Rugged Control Center (RCC) version prior to 5.2.206

### [CVE-2026-81469](https://nvd.nist.gov/vuln/detail/CVE-2026-81469) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-21T20:17:33.130000+00:00
- **Last Modified:** 2026-09-24T23:19:13.643000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Inventory Collector Client, versions prior to 15.0.0, contain an Unquoted Search Path or Element vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Code execution and Elevation of Privileges
- **Affected:** N/A

### [CVE-2026-73589](https://nvd.nist.gov/vuln/detail/CVE-2026-73589) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **Published:** 2026-09-23T15:17:17.973000+00:00
- **Last Modified:** 2026-09-24T14:18:15.777000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager, versions prior to 5.34.00.16, Versions prior to 5.36, contains a Weak Encoding for Password vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Information disclosure, Information tampering, Protection mechanism bypass, and Unauthorized access.
- **Affected:** N/A

### [CVE-2026-56792](https://nvd.nist.gov/vuln/detail/CVE-2026-56792) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **Published:** 2026-09-24T19:17:14.290000+00:00
- **Last Modified:** 2026-09-24T19:37:47.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Rugged Control Center (RCC) contains an Improper Authorization vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Elevation of Privileges.
- **Affected:** Dell Rugged Control Center (RCC) version prior to 5.2.206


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

## Vendor: Microsoft (Total 468 | New 0 | Modified 468 | Unscored 3)

### [CVE-2026-78445](https://nvd.nist.gov/vuln/detail/CVE-2026-78445) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:42.263000+00:00
- **Last Modified:** 2026-09-24T23:19:05.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Services for NFS ONCRPC XDR Driver allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-77493](https://nvd.nist.gov/vuln/detail/CVE-2026-77493) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:35.187000+00:00
- **Last Modified:** 2026-09-24T23:18:59.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Microsoft Graphics Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-73025](https://nvd.nist.gov/vuln/detail/CVE-2026-73025) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:32.490000+00:00
- **Last Modified:** 2026-09-24T23:18:57.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Weak authentication in Windows iSCSI allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-73009](https://nvd.nist.gov/vuln/detail/CVE-2026-73009) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:29.810000+00:00
- **Last Modified:** 2026-09-24T23:18:55.503000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Secure Socket Tunneling Protocol (SSTP) allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72983](https://nvd.nist.gov/vuln/detail/CVE-2026-72983) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:25.073000+00:00
- **Last Modified:** 2026-09-24T23:18:52.783000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Internet Connection Sharing (ICS) allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72982](https://nvd.nist.gov/vuln/detail/CVE-2026-72982) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:24.863000+00:00
- **Last Modified:** 2026-09-24T23:18:52.597000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Netlogon allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72979](https://nvd.nist.gov/vuln/detail/CVE-2026-72979) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:24.310000+00:00
- **Last Modified:** 2026-09-24T23:18:52.143000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DHCP Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-70296](https://nvd.nist.gov/vuln/detail/CVE-2026-70296) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:04.910000+00:00
- **Last Modified:** 2026-09-24T23:18:39.077000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Windows Imaging Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69845](https://nvd.nist.gov/vuln/detail/CVE-2026-69845) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:56.003000+00:00
- **Last Modified:** 2026-09-24T23:18:33.123000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows DHCP Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69829](https://nvd.nist.gov/vuln/detail/CVE-2026-69829) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:54.707000+00:00
- **Last Modified:** 2026-09-24T23:18:31.780000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Shell allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69824](https://nvd.nist.gov/vuln/detail/CVE-2026-69824) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:54.190000+00:00
- **Last Modified:** 2026-09-24T23:18:31.327000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Microsoft Standard XPS allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69819](https://nvd.nist.gov/vuln/detail/CVE-2026-69819) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:53.570000+00:00
- **Last Modified:** 2026-09-24T23:18:30.830000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in RPC Runtime allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69769](https://nvd.nist.gov/vuln/detail/CVE-2026-69769) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:48.147000+00:00
- **Last Modified:** 2026-09-24T23:18:25.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows HTTP Print Provider allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69768](https://nvd.nist.gov/vuln/detail/CVE-2026-69768) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:47.970000+00:00
- **Last Modified:** 2026-09-24T23:18:25.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows RNDIS allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69730](https://nvd.nist.gov/vuln/detail/CVE-2026-69730) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:45.140000+00:00
- **Last Modified:** 2026-09-24T23:18:23.210000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DNS allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69715](https://nvd.nist.gov/vuln/detail/CVE-2026-69715) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:43.520000+00:00
- **Last Modified:** 2026-09-24T23:18:22.063000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Direct Show allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69595](https://nvd.nist.gov/vuln/detail/CVE-2026-69595) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:30.093000+00:00
- **Last Modified:** 2026-09-24T23:18:10.727000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Services for NFS ONCRPC XDR Driver allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69590](https://nvd.nist.gov/vuln/detail/CVE-2026-69590) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:29.310000+00:00
- **Last Modified:** 2026-09-24T23:18:10.087000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Remote Code Execution in Windows Routing and Remote Access Service (RRAS) allows attacker to gain an unauthorized access to victim's machine
- **Affected:** N/A

### [CVE-2026-69579](https://nvd.nist.gov/vuln/detail/CVE-2026-69579) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:27.440000+00:00
- **Last Modified:** 2026-09-24T23:18:08.560000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Message Queuing allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69525](https://nvd.nist.gov/vuln/detail/CVE-2026-69525) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:20.030000+00:00
- **Last Modified:** 2026-09-24T23:18:02.473000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Remote Desktop Services allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69496](https://nvd.nist.gov/vuln/detail/CVE-2026-69496) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:16.260000+00:00
- **Last Modified:** 2026-09-24T23:17:59.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Compressed Folder allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69493](https://nvd.nist.gov/vuln/detail/CVE-2026-69493) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:15.720000+00:00
- **Last Modified:** 2026-09-24T23:17:58.490000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Event Logging Service allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69491](https://nvd.nist.gov/vuln/detail/CVE-2026-69491) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:15.357000+00:00
- **Last Modified:** 2026-09-24T23:17:58.077000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Microsoft DirectMusic allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69463](https://nvd.nist.gov/vuln/detail/CVE-2026-69463) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:11.387000+00:00
- **Last Modified:** 2026-09-24T23:17:54.623000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69431](https://nvd.nist.gov/vuln/detail/CVE-2026-69431) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:06.903000+00:00
- **Last Modified:** 2026-09-24T23:17:50.380000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Telnet Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69408](https://nvd.nist.gov/vuln/detail/CVE-2026-69408) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:03.540000+00:00
- **Last Modified:** 2026-09-24T23:17:47.470000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69276](https://nvd.nist.gov/vuln/detail/CVE-2026-69276) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:18:41.153000+00:00
- **Last Modified:** 2026-09-24T23:17:30.073000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Microsoft UxTheme Library (uxtheme.dll) allows an unauthorized attacker to execute code over a network.
- **Affected:** UxTheme Library version uxtheme.dll

### [CVE-2026-68839](https://nvd.nist.gov/vuln/detail/CVE-2026-68839) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:18:31.623000+00:00
- **Last Modified:** 2026-09-24T23:17:22.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows USB Mass Storage Class Driver allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows USB Mass Storage Class Driver

### [CVE-2024-58385](https://nvd.nist.gov/vuln/detail/CVE-2024-58385) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-15T17:17:09.697000+00:00
- **Last Modified:** 2026-09-24T21:08:55.030000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Yonyou U8 CRM contains an unauthenticated SQL injection vulnerability in the fillbacksettingedit.php configuration endpoint where the DontCheckLogin=1 parameter bypasses authentication and the id parameter is incorporated into SQL queries without sanitization. Attackers can exploit this flaw to execute arbitrary SQL commands and, on Microsoft SQL Server deployments with xp_cmdshell enabled, write backdoor files and execute arbitrary operating system commands. Exploitation evidence was first observed by the Shadowserver Foundation on 2025-02-13.
- **Affected:** N/A

### [CVE-2026-78510](https://nvd.nist.gov/vuln/detail/CVE-2026-78510) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:20:46.200000+00:00
- **Last Modified:** 2026-09-24T18:18:49.903000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A remote code execution vulnerability exists when Microsoft Office improperly validates input before loading dynamic link library (DLL) files. An attacker who successfully exploited this vulnerability could take control of an affected system. An attacker could then install programs; view, change, or delete data; or create new accounts with full user rights. Users whose accounts are configured to have fewer user rights on the system could be less impacted than users who operate with administrative user rights.
To exploit the vulnerability, an attacker must first convince a user to open a specially crafted Office document.
The updates address the vulnerability by correcting how Office validates input before loading DLL files.
- **Affected:** N/A

### [CVE-2026-70125](https://nvd.nist.gov/vuln/detail/CVE-2026-70125) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-23T23:18:12.510000+00:00
- **Last Modified:** 2026-09-25T04:17:40.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Microsoft Office Outlook Remote Code Execution Vulnerability
- **Affected:** N/A

### [CVE-2026-65660](https://nvd.nist.gov/vuln/detail/CVE-2026-65660) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-08-11T17:18:54.080000+00:00
- **Last Modified:** 2026-09-25T04:17:38.433000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** Office SharePoint

### [CVE-2026-83996](https://nvd.nist.gov/vuln/detail/CVE-2026-83996) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:10.350000+00:00
- **Last Modified:** 2026-09-24T23:19:19.373000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Error Reporting allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83992](https://nvd.nist.gov/vuln/detail/CVE-2026-83992) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:09.980000+00:00
- **Last Modified:** 2026-09-24T23:19:18.967000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-81955](https://nvd.nist.gov/vuln/detail/CVE-2026-81955) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:59.120000+00:00
- **Last Modified:** 2026-09-24T23:19:14.357000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Graphics Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-80096](https://nvd.nist.gov/vuln/detail/CVE-2026-80096) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:51.960000+00:00
- **Last Modified:** 2026-09-24T23:19:11.027000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Remote Desktop Services allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-77504](https://nvd.nist.gov/vuln/detail/CVE-2026-77504) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:37.740000+00:00
- **Last Modified:** 2026-09-24T23:19:01.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Microsoft Office Word allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-77495](https://nvd.nist.gov/vuln/detail/CVE-2026-77495) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:35.803000+00:00
- **Last Modified:** 2026-09-24T23:19:00.200000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-73023](https://nvd.nist.gov/vuln/detail/CVE-2026-73023) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:32.133000+00:00
- **Last Modified:** 2026-09-24T23:18:57.570000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-73018](https://nvd.nist.gov/vuln/detail/CVE-2026-73018) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:31.297000+00:00
- **Last Modified:** 2026-09-24T23:18:56.873000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Graphic Fonts allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-73016](https://nvd.nist.gov/vuln/detail/CVE-2026-73016) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:30.967000+00:00
- **Last Modified:** 2026-09-24T23:18:56.587000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Graphics Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-73013](https://nvd.nist.gov/vuln/detail/CVE-2026-73013) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:30.473000+00:00
- **Last Modified:** 2026-09-24T23:18:56.187000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-73012](https://nvd.nist.gov/vuln/detail/CVE-2026-73012) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:30.277000+00:00
- **Last Modified:** 2026-09-24T23:18:55.990000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Management Services allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-72986](https://nvd.nist.gov/vuln/detail/CVE-2026-72986) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:25.500000+00:00
- **Last Modified:** 2026-09-24T23:18:53.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Graphic Fonts allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72959](https://nvd.nist.gov/vuln/detail/CVE-2026-72959) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:21.563000+00:00
- **Last Modified:** 2026-09-24T23:18:50.277000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Remote Code Execution in Windows Routing and Remote Access Service (RRAS) allows attacker to gain an unauthorized access to victim's machine
- **Affected:** N/A

### [CVE-2026-72950](https://nvd.nist.gov/vuln/detail/CVE-2026-72950) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:20.520000+00:00
- **Last Modified:** 2026-09-24T23:18:49.423000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Remote Code Execution in Windows Routing and Remote Access Service (RRAS) allows attacker to gain an unauthorized access to victim's machine
- **Affected:** N/A

### [CVE-2026-72933](https://nvd.nist.gov/vuln/detail/CVE-2026-72933) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:17.983000+00:00
- **Last Modified:** 2026-09-24T23:18:47.307000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft WDAC OLE DB provider for SQL allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-71352](https://nvd.nist.gov/vuln/detail/CVE-2026-71352) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:15.690000+00:00
- **Last Modified:** 2026-09-24T23:18:45.933000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Windows Remote Access Connection Manager allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-71336](https://nvd.nist.gov/vuln/detail/CVE-2026-71336) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:13.287000+00:00
- **Last Modified:** 2026-09-24T23:18:43.623000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows Work Folder Service allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-70586](https://nvd.nist.gov/vuln/detail/CVE-2026-70586) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:11.797000+00:00
- **Last Modified:** 2026-09-24T23:18:42.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Paint allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-70203](https://nvd.nist.gov/vuln/detail/CVE-2026-70203) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:04.157000+00:00
- **Last Modified:** 2026-09-24T23:18:38.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Media Player allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69860](https://nvd.nist.gov/vuln/detail/CVE-2026-69860) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:57.457000+00:00
- **Last Modified:** 2026-09-24T23:18:34.323000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Imaging Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69772](https://nvd.nist.gov/vuln/detail/CVE-2026-69772) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:48.623000+00:00
- **Last Modified:** 2026-09-24T23:18:25.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Network File System allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69712](https://nvd.nist.gov/vuln/detail/CVE-2026-69712) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:43.030000+00:00
- **Last Modified:** 2026-09-24T23:18:21.533000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Key Distribution Center allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69676](https://nvd.nist.gov/vuln/detail/CVE-2026-69676) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:39.143000+00:00
- **Last Modified:** 2026-09-24T23:18:18.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authentication bypass by capture-replay in Windows Kerberos allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69669](https://nvd.nist.gov/vuln/detail/CVE-2026-69669) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:38.537000+00:00
- **Last Modified:** 2026-09-24T23:18:17.717000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kernel allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69628](https://nvd.nist.gov/vuln/detail/CVE-2026-69628) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:35.113000+00:00
- **Last Modified:** 2026-09-24T23:18:15.683000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows iSCSI allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69603](https://nvd.nist.gov/vuln/detail/CVE-2026-69603) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:31.163000+00:00
- **Last Modified:** 2026-09-24T23:18:11.673000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Hyper-V allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-69601](https://nvd.nist.gov/vuln/detail/CVE-2026-69601) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:30.837000+00:00
- **Last Modified:** 2026-09-24T23:18:11.390000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69598](https://nvd.nist.gov/vuln/detail/CVE-2026-69598) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:30.363000+00:00
- **Last Modified:** 2026-09-24T23:18:10.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect calculation of buffer size in Windows iSCSI allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69551](https://nvd.nist.gov/vuln/detail/CVE-2026-69551) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:23.677000+00:00
- **Last Modified:** 2026-09-24T23:18:05.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DNS allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69547](https://nvd.nist.gov/vuln/detail/CVE-2026-69547) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:23.107000+00:00
- **Last Modified:** 2026-09-24T23:18:04.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows DHCP Server allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69518](https://nvd.nist.gov/vuln/detail/CVE-2026-69518) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:19.460000+00:00
- **Last Modified:** 2026-09-24T23:18:02+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Remote Desktop allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69511](https://nvd.nist.gov/vuln/detail/CVE-2026-69511) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:18.450000+00:00
- **Last Modified:** 2026-09-24T23:18:01.197000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69499](https://nvd.nist.gov/vuln/detail/CVE-2026-69499) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:16.760000+00:00
- **Last Modified:** 2026-09-24T23:17:59.623000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows Imaging Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69495](https://nvd.nist.gov/vuln/detail/CVE-2026-69495) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:16.083000+00:00
- **Last Modified:** 2026-09-24T23:17:58.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Event Logging Service allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69494](https://nvd.nist.gov/vuln/detail/CVE-2026-69494) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:15.900000+00:00
- **Last Modified:** 2026-09-24T23:17:58.723000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Event Logging Service allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69461](https://nvd.nist.gov/vuln/detail/CVE-2026-69461) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:11.027000+00:00
- **Last Modified:** 2026-09-24T23:17:54.210000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69434](https://nvd.nist.gov/vuln/detail/CVE-2026-69434) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:07.440000+00:00
- **Last Modified:** 2026-09-24T23:17:50.847000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows URL Moniker allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69360](https://nvd.nist.gov/vuln/detail/CVE-2026-69360) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:55.790000+00:00
- **Last Modified:** 2026-09-24T23:17:41.490000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Office Word

### [CVE-2026-69334](https://nvd.nist.gov/vuln/detail/CVE-2026-69334) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:51.287000+00:00
- **Last Modified:** 2026-09-24T23:17:37.757000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Volume Manager Extension Driver allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Volume Manager Extension Driver

### [CVE-2026-69291](https://nvd.nist.gov/vuln/detail/CVE-2026-69291) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:44.247000+00:00
- **Last Modified:** 2026-09-24T23:17:32.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Volume Manager Extension Driver allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Volume Manager Extension Driver

### [CVE-2026-69266](https://nvd.nist.gov/vuln/detail/CVE-2026-69266) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:38.777000+00:00
- **Last Modified:** 2026-09-24T23:17:28.560000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows DHCP Server allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows DHCP Server

### [CVE-2026-68828](https://nvd.nist.gov/vuln/detail/CVE-2026-68828) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:29.640000+00:00
- **Last Modified:** 2026-09-24T23:17:20.500000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-62706](https://nvd.nist.gov/vuln/detail/CVE-2026-62706) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:17:53.350000+00:00
- **Last Modified:** 2026-09-24T23:17:14.453000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Media Foundation

### [CVE-2026-78512](https://nvd.nist.gov/vuln/detail/CVE-2026-78512) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:46.453000+00:00
- **Last Modified:** 2026-09-24T18:18:50.147000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Numeric truncation error in Microsoft Office Word allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69386](https://nvd.nist.gov/vuln/detail/CVE-2026-69386) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:59.720000+00:00
- **Last Modified:** 2026-09-24T15:27:20.660000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-59113](https://nvd.nist.gov/vuln/detail/CVE-2026-59113) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-08-11T17:18:05.690000+00:00
- **Last Modified:** 2026-09-24T14:17:35.197000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Visual Studio Code allows an unauthorized attacker to execute code over a network.
- **Affected:** Visual Studio Code

### [CVE-2026-80097](https://nvd.nist.gov/vuln/detail/CVE-2026-80097) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:52.137000+00:00
- **Last Modified:** 2026-09-24T12:59:50.470000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authentication in Microsoft Authenticator allows an unauthorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-77503](https://nvd.nist.gov/vuln/detail/CVE-2026-77503) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:37.563000+00:00
- **Last Modified:** 2026-09-24T23:19:01.103000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an unauthorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69638](https://nvd.nist.gov/vuln/detail/CVE-2026-69638) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:36.133000+00:00
- **Last Modified:** 2026-09-24T23:18:16.580000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-69479](https://nvd.nist.gov/vuln/detail/CVE-2026-69479) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:13.810000+00:00
- **Last Modified:** 2026-09-24T23:17:56.577000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-78449](https://nvd.nist.gov/vuln/detail/CVE-2026-78449) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:42.973000+00:00
- **Last Modified:** 2026-09-24T23:19:05.827000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Reliable Multicast Transport Driver (RMCAST) allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-77505](https://nvd.nist.gov/vuln/detail/CVE-2026-77505) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:37.920000+00:00
- **Last Modified:** 2026-09-24T23:19:01.513000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in DNS Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72987](https://nvd.nist.gov/vuln/detail/CVE-2026-72987) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:25.697000+00:00
- **Last Modified:** 2026-09-24T23:18:53.350000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DNS allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72981](https://nvd.nist.gov/vuln/detail/CVE-2026-72981) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:24.670000+00:00
- **Last Modified:** 2026-09-24T23:18:52.413000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in IP Helper allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-70563](https://nvd.nist.gov/vuln/detail/CVE-2026-70563) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:08.763000+00:00
- **Last Modified:** 2026-09-24T23:18:39.863000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Windows Shell allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-70342](https://nvd.nist.gov/vuln/detail/CVE-2026-70342) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:07.543000+00:00
- **Last Modified:** 2026-09-24T23:18:39.327000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Ancillary Function Driver for WinSock allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69989](https://nvd.nist.gov/vuln/detail/CVE-2026-69989) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:03.047000+00:00
- **Last Modified:** 2026-09-24T23:18:37.107000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in DNS Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69827](https://nvd.nist.gov/vuln/detail/CVE-2026-69827) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:54.553000+00:00
- **Last Modified:** 2026-09-24T23:18:31.617000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in DNS Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69813](https://nvd.nist.gov/vuln/detail/CVE-2026-69813) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:52.823000+00:00
- **Last Modified:** 2026-09-24T23:18:30.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DNS allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69786](https://nvd.nist.gov/vuln/detail/CVE-2026-69786) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:50.150000+00:00
- **Last Modified:** 2026-09-24T23:18:28.363000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Text Shaping allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69782](https://nvd.nist.gov/vuln/detail/CVE-2026-69782) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:49.687000+00:00
- **Last Modified:** 2026-09-24T23:18:26.633000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in DNS Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69680](https://nvd.nist.gov/vuln/detail/CVE-2026-69680) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:39.613000+00:00
- **Last Modified:** 2026-09-24T23:18:18.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Origin validation error in Windows DNS allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-69620](https://nvd.nist.gov/vuln/detail/CVE-2026-69620) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:33.957000+00:00
- **Last Modified:** 2026-09-24T23:18:14.487000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows DHCP Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69546](https://nvd.nist.gov/vuln/detail/CVE-2026-69546) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:22.927000+00:00
- **Last Modified:** 2026-09-24T23:18:04.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Active Directory Domain Services allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69524](https://nvd.nist.gov/vuln/detail/CVE-2026-69524) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:19.853000+00:00
- **Last Modified:** 2026-09-24T23:18:02.290000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Active Directory Domain Services allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69510](https://nvd.nist.gov/vuln/detail/CVE-2026-69510) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:18.297000+00:00
- **Last Modified:** 2026-09-24T23:18:01.030000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows DHCP Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69438](https://nvd.nist.gov/vuln/detail/CVE-2026-69438) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:07.777000+00:00
- **Last Modified:** 2026-09-24T23:17:51.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect conversion between numeric types in Microsoft JScript allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69325](https://nvd.nist.gov/vuln/detail/CVE-2026-69325) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:50.243000+00:00
- **Last Modified:** 2026-09-24T23:17:36.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft JScript allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft JScript

### [CVE-2026-88097](https://nvd.nist.gov/vuln/detail/CVE-2026-88097) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-18T21:18:45.913000+00:00
- **Last Modified:** 2026-09-24T20:48:00.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69732](https://nvd.nist.gov/vuln/detail/CVE-2026-69732) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:45.477000+00:00
- **Last Modified:** 2026-09-24T18:18:12.367000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Link Layer Topology Discovery Protocol allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69876](https://nvd.nist.gov/vuln/detail/CVE-2026-69876) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:58.950000+00:00
- **Last Modified:** 2026-09-24T23:18:35.010000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DHCP Server allows an authorized attacker to execute code over an adjacent network.
- **Affected:** N/A

### [CVE-2026-69847](https://nvd.nist.gov/vuln/detail/CVE-2026-69847) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:56.320000+00:00
- **Last Modified:** 2026-09-24T23:18:33.380000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows DHCP Server allows an authorized attacker to execute code over an adjacent network.
- **Affected:** N/A

### [CVE-2026-69807](https://nvd.nist.gov/vuln/detail/CVE-2026-69807) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:52.320000+00:00
- **Last Modified:** 2026-09-24T23:18:29.810000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper limitation of a pathname to a restricted directory ('path traversal') in Windows PowerShell allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69717](https://nvd.nist.gov/vuln/detail/CVE-2026-69717) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:43.823000+00:00
- **Last Modified:** 2026-09-24T23:18:22.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Group Policy allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69714](https://nvd.nist.gov/vuln/detail/CVE-2026-69714) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:43.340000+00:00
- **Last Modified:** 2026-09-24T23:18:21.870000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Device Association Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69681](https://nvd.nist.gov/vuln/detail/CVE-2026-69681) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:39.763000+00:00
- **Last Modified:** 2026-09-24T23:18:18.800000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Virtual Hard Disk (VHD) Miniport Driver allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69643](https://nvd.nist.gov/vuln/detail/CVE-2026-69643) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:36.437000+00:00
- **Last Modified:** 2026-09-24T23:18:16.910000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69623](https://nvd.nist.gov/vuln/detail/CVE-2026-69623) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:34.320000+00:00
- **Last Modified:** 2026-09-24T23:18:14.970000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows HTTP Print Provider allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69619](https://nvd.nist.gov/vuln/detail/CVE-2026-69619) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:33.773000+00:00
- **Last Modified:** 2026-09-24T23:18:14.283000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows exFAT File System allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69505](https://nvd.nist.gov/vuln/detail/CVE-2026-69505) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:17.673000+00:00
- **Last Modified:** 2026-09-24T23:18:00.477000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69481](https://nvd.nist.gov/vuln/detail/CVE-2026-69481) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:14.137000+00:00
- **Last Modified:** 2026-09-24T23:17:56.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Enterprise App Management allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69462](https://nvd.nist.gov/vuln/detail/CVE-2026-69462) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:11.200000+00:00
- **Last Modified:** 2026-09-24T23:17:54.397000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Error Reporting allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69458](https://nvd.nist.gov/vuln/detail/CVE-2026-69458) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:10.513000+00:00
- **Last Modified:** 2026-09-24T23:17:53.713000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows BitLocker allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69427](https://nvd.nist.gov/vuln/detail/CVE-2026-69427) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:06.227000+00:00
- **Last Modified:** 2026-09-24T23:17:49.817000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows VOLSNAP.SYS allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69423](https://nvd.nist.gov/vuln/detail/CVE-2026-69423) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:05.563000+00:00
- **Last Modified:** 2026-09-24T23:17:49.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows USB Video Driver allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69418](https://nvd.nist.gov/vuln/detail/CVE-2026-69418) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:04.827000+00:00
- **Last Modified:** 2026-09-24T23:17:48.587000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Volume Manager Driver allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69412](https://nvd.nist.gov/vuln/detail/CVE-2026-69412) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:03.993000+00:00
- **Last Modified:** 2026-09-24T23:17:47.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows DHCP Server allows an authorized attacker to execute code over an adjacent network.
- **Affected:** N/A

### [CVE-2026-69371](https://nvd.nist.gov/vuln/detail/CVE-2026-69371) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:57.403000+00:00
- **Last Modified:** 2026-09-24T23:17:42.910000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Overlay Filter allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69346](https://nvd.nist.gov/vuln/detail/CVE-2026-69346) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:53.470000+00:00
- **Last Modified:** 2026-09-24T23:17:39.687000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Print Spooler Components allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Print Spooler Components

### [CVE-2026-69332](https://nvd.nist.gov/vuln/detail/CVE-2026-69332) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:50.987000+00:00
- **Last Modified:** 2026-09-24T23:17:37.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows NTFS

### [CVE-2026-69301](https://nvd.nist.gov/vuln/detail/CVE-2026-69301) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:45.897000+00:00
- **Last Modified:** 2026-09-24T23:17:33.593000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Win32K

### [CVE-2026-69271](https://nvd.nist.gov/vuln/detail/CVE-2026-69271) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:39.620000+00:00
- **Last Modified:** 2026-09-24T23:17:29.277000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68894](https://nvd.nist.gov/vuln/detail/CVE-2026-68894) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:37.670000+00:00
- **Last Modified:** 2026-09-24T23:17:27.543000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Error Reporting allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Error Reporting

### [CVE-2026-68880](https://nvd.nist.gov/vuln/detail/CVE-2026-68880) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:35.257000+00:00
- **Last Modified:** 2026-09-24T23:17:25.377000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Win32K

### [CVE-2026-68878](https://nvd.nist.gov/vuln/detail/CVE-2026-68878) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:35.080000+00:00
- **Last Modified:** 2026-09-24T23:17:25.187000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Fast FAT Driver allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Fast FAT Driver

### [CVE-2026-68876](https://nvd.nist.gov/vuln/detail/CVE-2026-68876) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:34.733000+00:00
- **Last Modified:** 2026-09-24T23:17:24.893000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Program Compatibility Assistant Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Program Compatibility Assistant Service

### [CVE-2026-68838](https://nvd.nist.gov/vuln/detail/CVE-2026-68838) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:31.413000+00:00
- **Last Modified:** 2026-09-24T23:17:21.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows NTFS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows NTFS

### [CVE-2026-68834](https://nvd.nist.gov/vuln/detail/CVE-2026-68834) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:30.803000+00:00
- **Last Modified:** 2026-09-24T23:17:21.467000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows NTFS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows NTFS

### [CVE-2026-68827](https://nvd.nist.gov/vuln/detail/CVE-2026-68827) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:29.453000+00:00
- **Last Modified:** 2026-09-24T23:17:20.300000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Windows GDI+ allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows GDI+

### [CVE-2026-69322](https://nvd.nist.gov/vuln/detail/CVE-2026-69322) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:49.757000+00:00
- **Last Modified:** 2026-09-24T15:12:19.550000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Search Component

### [CVE-2026-85880](https://nvd.nist.gov/vuln/detail/CVE-2026-85880) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:14.087000+00:00
- **Last Modified:** 2026-09-24T23:19:20.773000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows ALPC allows an authorized attacker to elevate privileges locally.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-85880](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-85880)
- **Affected:** N/A

### [CVE-2026-84000](https://nvd.nist.gov/vuln/detail/CVE-2026-84000) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:10.990000+00:00
- **Last Modified:** 2026-09-24T23:19:19.833000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83995](https://nvd.nist.gov/vuln/detail/CVE-2026-83995) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:10.157000+00:00
- **Last Modified:** 2026-09-24T23:19:19.167000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-80075](https://nvd.nist.gov/vuln/detail/CVE-2026-80075) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:49.443000+00:00
- **Last Modified:** 2026-09-24T23:19:09.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Work Folders allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-77904](https://nvd.nist.gov/vuln/detail/CVE-2026-77904) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:40.387000+00:00
- **Last Modified:** 2026-09-24T23:19:04.320000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Volume Manager Extension Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-73024](https://nvd.nist.gov/vuln/detail/CVE-2026-73024) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:32.310000+00:00
- **Last Modified:** 2026-09-24T23:18:57.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Services for NFS ONCRPC XDR Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-72967](https://nvd.nist.gov/vuln/detail/CVE-2026-72967) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:22.950000+00:00
- **Last Modified:** 2026-09-24T23:18:51.357000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Network Connection Broker allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-72965](https://nvd.nist.gov/vuln/detail/CVE-2026-72965) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:22.577000+00:00
- **Last Modified:** 2026-09-24T23:18:50.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows WebClient Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-72957](https://nvd.nist.gov/vuln/detail/CVE-2026-72957) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:21.280000+00:00
- **Last Modified:** 2026-09-24T23:18:50.043000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Deployment Services allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-72944](https://nvd.nist.gov/vuln/detail/CVE-2026-72944) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:19.573000+00:00
- **Last Modified:** 2026-09-24T23:18:48.750000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Fax Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-71345](https://nvd.nist.gov/vuln/detail/CVE-2026-71345) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:14.583000+00:00
- **Last Modified:** 2026-09-24T23:18:44.873000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Windows Spaceport.sys allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-71343](https://nvd.nist.gov/vuln/detail/CVE-2026-71343) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:14.397000+00:00
- **Last Modified:** 2026-09-24T23:18:44.680000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Remote Access Connection Manager allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-71334](https://nvd.nist.gov/vuln/detail/CVE-2026-71334) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:13.110000+00:00
- **Last Modified:** 2026-09-24T23:18:43.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NFS Portmapper allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70574](https://nvd.nist.gov/vuln/detail/CVE-2026-70574) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:10.257000+00:00
- **Last Modified:** 2026-09-24T23:18:41.123000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Virtual Hard Disk (VHD) Miniport Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70564](https://nvd.nist.gov/vuln/detail/CVE-2026-70564) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:08.937000+00:00
- **Last Modified:** 2026-09-24T23:18:40.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70289](https://nvd.nist.gov/vuln/detail/CVE-2026-70289) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:04.520000+00:00
- **Last Modified:** 2026-09-24T23:18:38.703000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Win32 Kernel Subsystem allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69844](https://nvd.nist.gov/vuln/detail/CVE-2026-69844) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:55.823000+00:00
- **Last Modified:** 2026-09-24T23:18:32.937000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69841](https://nvd.nist.gov/vuln/detail/CVE-2026-69841) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:55.650000+00:00
- **Last Modified:** 2026-09-24T23:18:32.683000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69821](https://nvd.nist.gov/vuln/detail/CVE-2026-69821) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:53.883000+00:00
- **Last Modified:** 2026-09-24T23:18:31.080000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper encoding or escaping of output in Active Directory Certificate Services (AD CS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69785](https://nvd.nist.gov/vuln/detail/CVE-2026-69785) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:49.967000+00:00
- **Last Modified:** 2026-09-24T23:18:26.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted search path in Windows Smart Card allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69758](https://nvd.nist.gov/vuln/detail/CVE-2026-69758) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:46.917000+00:00
- **Last Modified:** 2026-09-24T23:18:24.380000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69731](https://nvd.nist.gov/vuln/detail/CVE-2026-69731) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:45.293000+00:00
- **Last Modified:** 2026-09-24T23:18:23.363000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in HID class driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69709](https://nvd.nist.gov/vuln/detail/CVE-2026-69709) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:42.550000+00:00
- **Last Modified:** 2026-09-24T23:18:21.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-69707](https://nvd.nist.gov/vuln/detail/CVE-2026-69707) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:42.217000+00:00
- **Last Modified:** 2026-09-24T23:18:20.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69691](https://nvd.nist.gov/vuln/detail/CVE-2026-69691) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:41.320000+00:00
- **Last Modified:** 2026-09-24T23:18:20.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69687](https://nvd.nist.gov/vuln/detail/CVE-2026-69687) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:40.697000+00:00
- **Last Modified:** 2026-09-24T23:18:19.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69685](https://nvd.nist.gov/vuln/detail/CVE-2026-69685) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:40.387000+00:00
- **Last Modified:** 2026-09-24T23:18:19.333000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kerberos allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69612](https://nvd.nist.gov/vuln/detail/CVE-2026-69612) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:32.683000+00:00
- **Last Modified:** 2026-09-24T23:18:13.097000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Absolute path traversal in Windows Error Reporting allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69608](https://nvd.nist.gov/vuln/detail/CVE-2026-69608) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:31.983000+00:00
- **Last Modified:** 2026-09-24T23:18:12.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69604](https://nvd.nist.gov/vuln/detail/CVE-2026-69604) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:31.350000+00:00
- **Last Modified:** 2026-09-24T23:18:11.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69592](https://nvd.nist.gov/vuln/detail/CVE-2026-69592) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:29.633000+00:00
- **Last Modified:** 2026-09-24T23:18:10.370000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69585](https://nvd.nist.gov/vuln/detail/CVE-2026-69585) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:28.490000+00:00
- **Last Modified:** 2026-09-24T23:18:09.520000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect type conversion or cast in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69584](https://nvd.nist.gov/vuln/detail/CVE-2026-69584) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:28.307000+00:00
- **Last Modified:** 2026-09-24T23:18:09.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows USB Video Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69582](https://nvd.nist.gov/vuln/detail/CVE-2026-69582) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:27.960000+00:00
- **Last Modified:** 2026-09-24T23:18:09.030000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Volume Manager Extension Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69576](https://nvd.nist.gov/vuln/detail/CVE-2026-69576) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:27.073000+00:00
- **Last Modified:** 2026-09-24T23:18:08.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Graphic Fonts allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69571](https://nvd.nist.gov/vuln/detail/CVE-2026-69571) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:26.227000+00:00
- **Last Modified:** 2026-09-24T23:18:07.407000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69561](https://nvd.nist.gov/vuln/detail/CVE-2026-69561) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:24.890000+00:00
- **Last Modified:** 2026-09-24T23:18:06.110000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows CD-ROM Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69541](https://nvd.nist.gov/vuln/detail/CVE-2026-69541) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:22.437000+00:00
- **Last Modified:** 2026-09-24T23:18:04.127000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Virtual Hard Disk (VHD) Miniport Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69538](https://nvd.nist.gov/vuln/detail/CVE-2026-69538) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:21.923000+00:00
- **Last Modified:** 2026-09-24T23:18:03.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Spaceport.sys allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-69532](https://nvd.nist.gov/vuln/detail/CVE-2026-69532) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:21.303000+00:00
- **Last Modified:** 2026-09-24T23:18:03.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69509](https://nvd.nist.gov/vuln/detail/CVE-2026-69509) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:18.120000+00:00
- **Last Modified:** 2026-09-24T23:18:00.833000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Fax Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69475](https://nvd.nist.gov/vuln/detail/CVE-2026-69475) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:13.140000+00:00
- **Last Modified:** 2026-09-24T23:17:56.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Remote Desktop Services allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69455](https://nvd.nist.gov/vuln/detail/CVE-2026-69455) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:10+00:00
- **Last Modified:** 2026-09-24T23:17:53.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Remote Access Connection Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69450](https://nvd.nist.gov/vuln/detail/CVE-2026-69450) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:09.457000+00:00
- **Last Modified:** 2026-09-24T23:17:52.567000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Error Reporting allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69445](https://nvd.nist.gov/vuln/detail/CVE-2026-69445) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:08.830000+00:00
- **Last Modified:** 2026-09-24T23:17:51.953000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper limitation of a pathname to a restricted directory ('path traversal') in Windows Compressed Folder allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69432](https://nvd.nist.gov/vuln/detail/CVE-2026-69432) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:07.090000+00:00
- **Last Modified:** 2026-09-24T23:17:50.563000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Volume Manager Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69426](https://nvd.nist.gov/vuln/detail/CVE-2026-69426) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:06.050000+00:00
- **Last Modified:** 2026-09-24T23:17:49.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows VOLSNAP.SYS allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-69424](https://nvd.nist.gov/vuln/detail/CVE-2026-69424) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:05.743000+00:00
- **Last Modified:** 2026-09-24T23:17:49.380000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Distributed File System (DFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69421](https://nvd.nist.gov/vuln/detail/CVE-2026-69421) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:05.250000+00:00
- **Last Modified:** 2026-09-24T23:17:48.940000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Windows Kernel Mode Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69420](https://nvd.nist.gov/vuln/detail/CVE-2026-69420) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:05.070000+00:00
- **Last Modified:** 2026-09-24T23:17:48.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows VOLSNAP.SYS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69407](https://nvd.nist.gov/vuln/detail/CVE-2026-69407) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:03.367000+00:00
- **Last Modified:** 2026-09-24T23:17:47.287000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Volume Manager Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69389](https://nvd.nist.gov/vuln/detail/CVE-2026-69389) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:00.060000+00:00
- **Last Modified:** 2026-09-24T23:17:45.030000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Storage Management Provider allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69368](https://nvd.nist.gov/vuln/detail/CVE-2026-69368) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:57.077000+00:00
- **Last Modified:** 2026-09-24T23:17:42.577000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Overlay Filter allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69324](https://nvd.nist.gov/vuln/detail/CVE-2026-69324) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:50.057000+00:00
- **Last Modified:** 2026-09-24T23:17:36.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows Performance Monitor allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Performance Monitor

### [CVE-2026-69312](https://nvd.nist.gov/vuln/detail/CVE-2026-69312) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:47.847000+00:00
- **Last Modified:** 2026-09-24T23:17:35.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows NTFS

### [CVE-2026-69307](https://nvd.nist.gov/vuln/detail/CVE-2026-69307) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:46.840000+00:00
- **Last Modified:** 2026-09-24T23:17:34.150000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows USB Audio Class driver version usbaudio.sys

### [CVE-2026-69295](https://nvd.nist.gov/vuln/detail/CVE-2026-69295) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:44.897000+00:00
- **Last Modified:** 2026-09-24T23:17:32.693000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows USB Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows USB Driver

### [CVE-2026-69290](https://nvd.nist.gov/vuln/detail/CVE-2026-69290) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:44.070000+00:00
- **Last Modified:** 2026-09-24T23:17:31.977000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Storage Spaces Controller allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Storage Spaces Controller

### [CVE-2026-69289](https://nvd.nist.gov/vuln/detail/CVE-2026-69289) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:43.887000+00:00
- **Last Modified:** 2026-09-24T23:17:31.790000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access in Windows Setup Files Cleanup allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Setup Files Cleanup

### [CVE-2026-69284](https://nvd.nist.gov/vuln/detail/CVE-2026-69284) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:43.023000+00:00
- **Last Modified:** 2026-09-24T23:17:30.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows DCOM Server allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows DCOM Server

### [CVE-2026-69283](https://nvd.nist.gov/vuln/detail/CVE-2026-69283) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:42.823000+00:00
- **Last Modified:** 2026-09-24T23:17:30.770000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows CD-ROM Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows CD-ROM Driver

### [CVE-2026-69277](https://nvd.nist.gov/vuln/detail/CVE-2026-69277) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:41.513000+00:00
- **Last Modified:** 2026-09-24T23:17:30.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Microsoft Local Security Authority Server (lsasrv) allows an authorized attacker to elevate privileges locally.
- **Affected:** lsasrv

### [CVE-2026-69270](https://nvd.nist.gov/vuln/detail/CVE-2026-69270) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:39.397000+00:00
- **Last Modified:** 2026-09-24T23:17:29.080000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows USB Audio Class driver version usbaudio.sys

### [CVE-2026-69269](https://nvd.nist.gov/vuln/detail/CVE-2026-69269) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:39.210000+00:00
- **Last Modified:** 2026-09-24T23:17:28.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-69265](https://nvd.nist.gov/vuln/detail/CVE-2026-69265) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:38.597000+00:00
- **Last Modified:** 2026-09-24T23:17:28.363000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows NTFS

### [CVE-2026-68892](https://nvd.nist.gov/vuln/detail/CVE-2026-68892) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:37.313000+00:00
- **Last Modified:** 2026-09-24T23:17:27.197000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68890](https://nvd.nist.gov/vuln/detail/CVE-2026-68890) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:36.923000+00:00
- **Last Modified:** 2026-09-24T23:17:26.833000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68888](https://nvd.nist.gov/vuln/detail/CVE-2026-68888) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:36.333000+00:00
- **Last Modified:** 2026-09-24T23:17:26.323000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68885](https://nvd.nist.gov/vuln/detail/CVE-2026-68885) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:35.780000+00:00
- **Last Modified:** 2026-09-24T23:17:25.847000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68875](https://nvd.nist.gov/vuln/detail/CVE-2026-68875) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:34.550000+00:00
- **Last Modified:** 2026-09-24T23:17:24.713000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows NTFS allows an authorized attacker to execute code locally.
- **Affected:** Windows NTFS

### [CVE-2026-68848](https://nvd.nist.gov/vuln/detail/CVE-2026-68848) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:33.417000+00:00
- **Last Modified:** 2026-09-24T23:17:23.717000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Print Spooler Components

### [CVE-2026-68845](https://nvd.nist.gov/vuln/detail/CVE-2026-68845) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:32.630000+00:00
- **Last Modified:** 2026-09-24T23:17:23.250000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Program Compatibility Assistant Service allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Program Compatibility Assistant Service

### [CVE-2026-68841](https://nvd.nist.gov/vuln/detail/CVE-2026-68841) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:31.983000+00:00
- **Last Modified:** 2026-09-24T23:17:22.543000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows NTFS

### [CVE-2026-68832](https://nvd.nist.gov/vuln/detail/CVE-2026-68832) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:30.230000+00:00
- **Last Modified:** 2026-09-24T23:17:21.063000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows NTFS

### [CVE-2026-62810](https://nvd.nist.gov/vuln/detail/CVE-2026-62810) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:03.337000+00:00
- **Last Modified:** 2026-09-24T23:17:15.343000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Active Directory Certificate Services (AD CS) allows an authorized attacker to elevate privileges locally.
- **Affected:** Active Directory Certificate Services (AD CS)

### [CVE-2026-69801](https://nvd.nist.gov/vuln/detail/CVE-2026-69801) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:51.583000+00:00
- **Last Modified:** 2026-09-24T19:10:24.747000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69799](https://nvd.nist.gov/vuln/detail/CVE-2026-69799) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:51.450000+00:00
- **Last Modified:** 2026-09-24T19:09:37.227000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Hello allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69544](https://nvd.nist.gov/vuln/detail/CVE-2026-69544) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:22.800000+00:00
- **Last Modified:** 2026-09-24T19:00:44.567000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows SMB Client allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69542](https://nvd.nist.gov/vuln/detail/CVE-2026-69542) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:22.617000+00:00
- **Last Modified:** 2026-09-24T18:59:09.833000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Camera Frame Server Monitor allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-68844](https://nvd.nist.gov/vuln/detail/CVE-2026-68844) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:32.467000+00:00
- **Last Modified:** 2026-09-24T18:54:59.757000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Storage Spaces Controller allows an authorized attacker to execute code locally.
- **Affected:** Windows Storage Spaces Controller

### [CVE-2026-68877](https://nvd.nist.gov/vuln/detail/CVE-2026-68877) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:34.910000+00:00
- **Last Modified:** 2026-09-24T18:52:53.063000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Storage Spaces Controller allows an authorized attacker to execute code locally.
- **Affected:** Windows Storage Spaces Controller

### [CVE-2026-68896](https://nvd.nist.gov/vuln/detail/CVE-2026-68896) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:38.037000+00:00
- **Last Modified:** 2026-09-24T18:52:01.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Absolute path traversal in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Search Component

### [CVE-2026-69535](https://nvd.nist.gov/vuln/detail/CVE-2026-69535) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:21.650000+00:00
- **Last Modified:** 2026-09-24T18:12:23.390000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Numeric truncation error in Windows Spaceport.sys allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69534](https://nvd.nist.gov/vuln/detail/CVE-2026-69534) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:21.483000+00:00
- **Last Modified:** 2026-09-24T18:10:56.400000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in Windows Program Compatibility Assistant Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69328](https://nvd.nist.gov/vuln/detail/CVE-2026-69328) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:50.447000+00:00
- **Last Modified:** 2026-09-24T15:10:30.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted search path in Windows Storage allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Storage

### [CVE-2026-69377](https://nvd.nist.gov/vuln/detail/CVE-2026-69377) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:58.383000+00:00
- **Last Modified:** 2026-09-24T14:47:56.427000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Windows Modern Device Management (MDM) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2025-21335](https://nvd.nist.gov/vuln/detail/CVE-2025-21335) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2025-01-14T18:15:58.960000+00:00
- **Last Modified:** 2026-09-24T13:10:00.320000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Windows Hyper-V NT Kernel Integration VSP Elevation of Privilege Vulnerability
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-21335](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-21335)
- **Affected:** Windows Hyper-V NT Kernel Integration VSP

### [CVE-2025-24993](https://nvd.nist.gov/vuln/detail/CVE-2025-24993) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2025-03-11T17:16:35.797000+00:00
- **Last Modified:** 2026-09-24T13:10:00.320000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code locally.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-24993](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-24993)
- **Affected:** Windows NTFS

### [CVE-2026-84001](https://nvd.nist.gov/vuln/detail/CVE-2026-84001) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:11.173000+00:00
- **Last Modified:** 2026-09-24T23:19:20.033000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Key Distribution Center allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-83989](https://nvd.nist.gov/vuln/detail/CVE-2026-83989) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:09.507000+00:00
- **Last Modified:** 2026-09-24T23:19:18.607000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Services for NFS ONCRPC XDR Driver allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-81355](https://nvd.nist.gov/vuln/detail/CVE-2026-81355) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:53.360000+00:00
- **Last Modified:** 2026-09-24T23:19:11.603000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Virtual Hard Disk (VHD) Miniport Driver allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-77895](https://nvd.nist.gov/vuln/detail/CVE-2026-77895) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:39.540000+00:00
- **Last Modified:** 2026-09-24T23:19:03.707000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77893](https://nvd.nist.gov/vuln/detail/CVE-2026-77893) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:39.213000+00:00
- **Last Modified:** 2026-09-24T23:19:03.350000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77890](https://nvd.nist.gov/vuln/detail/CVE-2026-77890) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:38.737000+00:00
- **Last Modified:** 2026-09-24T23:19:02.820000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77889](https://nvd.nist.gov/vuln/detail/CVE-2026-77889) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:38.587000+00:00
- **Last Modified:** 2026-09-24T23:19:02.657000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77888](https://nvd.nist.gov/vuln/detail/CVE-2026-77888) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:38.430000+00:00
- **Last Modified:** 2026-09-24T23:19:02.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77886](https://nvd.nist.gov/vuln/detail/CVE-2026-77886) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:38.090000+00:00
- **Last Modified:** 2026-09-24T23:19:02.183000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77502](https://nvd.nist.gov/vuln/detail/CVE-2026-77502) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:37.413000+00:00
- **Last Modified:** 2026-09-24T23:19:00.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77501](https://nvd.nist.gov/vuln/detail/CVE-2026-77501) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:37.050000+00:00
- **Last Modified:** 2026-09-24T23:19:00.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77499](https://nvd.nist.gov/vuln/detail/CVE-2026-77499) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:36.437000+00:00
- **Last Modified:** 2026-09-24T23:19:00.543000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77498](https://nvd.nist.gov/vuln/detail/CVE-2026-77498) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:36.100000+00:00
- **Last Modified:** 2026-09-24T23:19:00.383000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-77494](https://nvd.nist.gov/vuln/detail/CVE-2026-77494) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:35.447000+00:00
- **Last Modified:** 2026-09-24T23:19:00.040000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-72954](https://nvd.nist.gov/vuln/detail/CVE-2026-72954) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:20.990000+00:00
- **Last Modified:** 2026-09-24T23:18:49.813000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Deployment Services allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72943](https://nvd.nist.gov/vuln/detail/CVE-2026-72943) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:19.427000+00:00
- **Last Modified:** 2026-09-24T23:18:48.587000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Deployment Services allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72932](https://nvd.nist.gov/vuln/detail/CVE-2026-72932) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:17.803000+00:00
- **Last Modified:** 2026-09-24T23:18:47.120000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Message Queuing Queue Manager allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-71330](https://nvd.nist.gov/vuln/detail/CVE-2026-71330) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:12.500000+00:00
- **Last Modified:** 2026-09-24T23:18:42.937000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Services for NFS ONCRPC XDR Driver allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-70587](https://nvd.nist.gov/vuln/detail/CVE-2026-70587) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:11.980000+00:00
- **Last Modified:** 2026-09-24T23:18:42.480000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper null termination in Windows Remote Desktop Protocol allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-70570](https://nvd.nist.gov/vuln/detail/CVE-2026-70570) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:09.740000+00:00
- **Last Modified:** 2026-09-24T23:18:40.733000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Remote Code Execution in Windows Routing and Remote Access Service (RRAS) allows attacker to gain an unauthorized access to victim's machine
- **Affected:** N/A

### [CVE-2026-70065](https://nvd.nist.gov/vuln/detail/CVE-2026-70065) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:03.337000+00:00
- **Last Modified:** 2026-09-24T23:18:37.403000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing release of memory after effective lifetime in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69852](https://nvd.nist.gov/vuln/detail/CVE-2026-69852) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:56.550000+00:00
- **Last Modified:** 2026-09-24T23:18:33.563000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Remote Code Execution in Windows Routing and Remote Access Service (RRAS) allows attacker to gain an unauthorized access to victim's machine
- **Affected:** N/A

### [CVE-2026-69793](https://nvd.nist.gov/vuln/detail/CVE-2026-69793) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:50.973000+00:00
- **Last Modified:** 2026-09-24T23:18:28.933000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper validation of consistency within input in Windows TCP/IP allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-69631](https://nvd.nist.gov/vuln/detail/CVE-2026-69631) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:35.593000+00:00
- **Last Modified:** 2026-09-24T23:18:16.123000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows DNS allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69607](https://nvd.nist.gov/vuln/detail/CVE-2026-69607) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:31.837000+00:00
- **Last Modified:** 2026-09-24T23:18:12.237000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Deployment Services allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69539](https://nvd.nist.gov/vuln/detail/CVE-2026-69539) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:22.103000+00:00
- **Last Modified:** 2026-09-24T23:18:03.837000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Remote Desktop Services allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69514](https://nvd.nist.gov/vuln/detail/CVE-2026-69514) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:18.973000+00:00
- **Last Modified:** 2026-09-24T23:18:01.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Remote Desktop Services allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69428](https://nvd.nist.gov/vuln/detail/CVE-2026-69428) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:06.407000+00:00
- **Last Modified:** 2026-09-24T23:17:50+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows LDAP - Lightweight Directory Access Protocol allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69342](https://nvd.nist.gov/vuln/detail/CVE-2026-69342) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:52.813000+00:00
- **Last Modified:** 2026-09-24T23:17:39.077000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** Windows DHCP Server

### [CVE-2026-69329](https://nvd.nist.gov/vuln/detail/CVE-2026-69329) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:50.623000+00:00
- **Last Modified:** 2026-09-24T23:17:37.137000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in BranchCache allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-68887](https://nvd.nist.gov/vuln/detail/CVE-2026-68887) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:36.130000+00:00
- **Last Modified:** 2026-09-24T23:17:26.133000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Message Queuing Queue Manager allows an unauthorized attacker to deny service over a network.
- **Affected:** Windows Message Queuing Queue Manager

### [CVE-2026-62813](https://nvd.nist.gov/vuln/detail/CVE-2026-62813) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:03.667000+00:00
- **Last Modified:** 2026-09-24T23:17:15.523000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Active Directory Domain Services allows an authorized attacker to execute code over a network.
- **Affected:** Active Directory Domain Services

### [CVE-2026-62759](https://nvd.nist.gov/vuln/detail/CVE-2026-62759) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:17:58.917000+00:00
- **Last Modified:** 2026-09-24T23:17:14.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authentication bypass by spoofing in Windows Netlogon allows an unauthorized attacker to perform spoofing over an adjacent network.
- **Affected:** Windows Netlogon

### [CVE-2026-70579](https://nvd.nist.gov/vuln/detail/CVE-2026-70579) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:10.850000+00:00
- **Last Modified:** 2026-09-24T19:53:19.883000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Mobile Broadband allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69397](https://nvd.nist.gov/vuln/detail/CVE-2026-69397) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:02.047000+00:00
- **Last Modified:** 2026-09-24T19:25:32.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in OpenSSH for Windows allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69429](https://nvd.nist.gov/vuln/detail/CVE-2026-69429) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:06.587000+00:00
- **Last Modified:** 2026-09-24T19:16:03.897000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows IKE Extension allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69809](https://nvd.nist.gov/vuln/detail/CVE-2026-69809) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:52.687000+00:00
- **Last Modified:** 2026-09-24T19:12:06.440000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing release of memory after effective lifetime in Active Directory Domain Services allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69347](https://nvd.nist.gov/vuln/detail/CVE-2026-69347) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:53.647000+00:00
- **Last Modified:** 2026-09-24T23:17:39.870000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Fast FAT Driver allows an unauthorized attacker to execute code locally.
- **Affected:** Windows Fast FAT Driver

### [CVE-2026-69761](https://nvd.nist.gov/vuln/detail/CVE-2026-69761) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:47.390000+00:00
- **Last Modified:** 2026-09-24T23:18:24.753000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows TCP/IP allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69706](https://nvd.nist.gov/vuln/detail/CVE-2026-69706) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:42.037000+00:00
- **Last Modified:** 2026-09-24T23:18:20.707000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69688](https://nvd.nist.gov/vuln/detail/CVE-2026-69688) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:40.870000+00:00
- **Last Modified:** 2026-09-24T23:18:19.787000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69451](https://nvd.nist.gov/vuln/detail/CVE-2026-69451) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:09.640000+00:00
- **Last Modified:** 2026-09-24T23:17:52.757000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Management Instrumentation allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69396](https://nvd.nist.gov/vuln/detail/CVE-2026-69396) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:01.867000+00:00
- **Last Modified:** 2026-09-24T23:17:46.013000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows NDIS allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69366](https://nvd.nist.gov/vuln/detail/CVE-2026-69366) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:56.717000+00:00
- **Last Modified:** 2026-09-24T23:17:42.210000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69364](https://nvd.nist.gov/vuln/detail/CVE-2026-69364) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:56.377000+00:00
- **Last Modified:** 2026-09-24T23:17:41.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Print Spooler Components allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69357](https://nvd.nist.gov/vuln/detail/CVE-2026-69357) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:55.213000+00:00
- **Last Modified:** 2026-09-24T23:17:41.110000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows NDIS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows NDIS

### [CVE-2026-69340](https://nvd.nist.gov/vuln/detail/CVE-2026-69340) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:52.457000+00:00
- **Last Modified:** 2026-09-24T23:17:38.703000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows NTFS

### [CVE-2026-69338](https://nvd.nist.gov/vuln/detail/CVE-2026-69338) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:52.180000+00:00
- **Last Modified:** 2026-09-24T23:17:38.490000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Remote Desktop Gateway Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69337](https://nvd.nist.gov/vuln/detail/CVE-2026-69337) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:52.003000+00:00
- **Last Modified:** 2026-09-24T23:17:38.307000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Registry allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Registry

### [CVE-2026-69336](https://nvd.nist.gov/vuln/detail/CVE-2026-69336) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:51.817000+00:00
- **Last Modified:** 2026-09-24T23:17:38.133000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-69313](https://nvd.nist.gov/vuln/detail/CVE-2026-69313) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:48.050000+00:00
- **Last Modified:** 2026-09-24T23:17:35.240000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-69305](https://nvd.nist.gov/vuln/detail/CVE-2026-69305) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:46.527000+00:00
- **Last Modified:** 2026-09-24T23:17:33.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Search Component

### [CVE-2026-69296](https://nvd.nist.gov/vuln/detail/CVE-2026-69296) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:45.067000+00:00
- **Last Modified:** 2026-09-24T23:17:32.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Device Association Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Device Association Service

### [CVE-2026-69274](https://nvd.nist.gov/vuln/detail/CVE-2026-69274) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:40.563000+00:00
- **Last Modified:** 2026-09-24T23:17:29.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Win32K

### [CVE-2026-69272](https://nvd.nist.gov/vuln/detail/CVE-2026-69272) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:39.860000+00:00
- **Last Modified:** 2026-09-24T23:17:29.470000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68893](https://nvd.nist.gov/vuln/detail/CVE-2026-68893) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:37.517000+00:00
- **Last Modified:** 2026-09-24T23:17:27.373000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Remote Desktop Licensing Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Remote Desktop Licensing Service

### [CVE-2026-68889](https://nvd.nist.gov/vuln/detail/CVE-2026-68889) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:36.713000+00:00
- **Last Modified:** 2026-09-24T23:17:26.523000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68846](https://nvd.nist.gov/vuln/detail/CVE-2026-68846) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:32.847000+00:00
- **Last Modified:** 2026-09-24T23:17:23.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Kernel

### [CVE-2026-68835](https://nvd.nist.gov/vuln/detail/CVE-2026-68835) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:31.060000+00:00
- **Last Modified:** 2026-09-24T23:17:21.667000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Print Spooler Components allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Print Spooler Components

### [CVE-2026-69553](https://nvd.nist.gov/vuln/detail/CVE-2026-69553) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:24.020000+00:00
- **Last Modified:** 2026-09-24T19:04:12.787000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Windows Hyper-V allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-65675](https://nvd.nist.gov/vuln/detail/CVE-2026-65675) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-08-11T17:18:55.427000+00:00
- **Last Modified:** 2026-09-24T14:18:01.407000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** No CWE for this issue in Visual Studio Code CoPilot Chat Extension allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** Visual Studio Code CoPilot Chat Extension

### [CVE-2025-21391](https://nvd.nist.gov/vuln/detail/CVE-2025-21391) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2025-02-11T18:15:37.723000+00:00
- **Last Modified:** 2026-09-24T13:10:00.320000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Windows Storage Elevation of Privilege Vulnerability
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-21391](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-21391)
- **Affected:** N/A

### [CVE-2026-85360](https://nvd.nist.gov/vuln/detail/CVE-2026-85360) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:21:12.363000+00:00
- **Last Modified:** 2026-09-24T23:19:20.290000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-77905](https://nvd.nist.gov/vuln/detail/CVE-2026-77905) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:40.560000+00:00
- **Last Modified:** 2026-09-24T23:19:04.507000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Management Instrumentation allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-77894](https://nvd.nist.gov/vuln/detail/CVE-2026-77894) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:39.367000+00:00
- **Last Modified:** 2026-09-24T23:19:03.510000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-72930](https://nvd.nist.gov/vuln/detail/CVE-2026-72930) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:17.423000+00:00
- **Last Modified:** 2026-09-24T23:18:46.733000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Secure Socket Tunneling Protocol (SSTP) allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-71353](https://nvd.nist.gov/vuln/detail/CVE-2026-71353) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:16.093000+00:00
- **Last Modified:** 2026-09-24T23:18:46.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Routing and Remote Access Service (RRAS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-71351](https://nvd.nist.gov/vuln/detail/CVE-2026-71351) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:15.477000+00:00
- **Last Modified:** 2026-09-24T23:18:45.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Routing and Remote Access Service (RRAS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-71342](https://nvd.nist.gov/vuln/detail/CVE-2026-71342) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:14.230000+00:00
- **Last Modified:** 2026-09-24T23:18:44.493000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Remote Access Connection Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-71333](https://nvd.nist.gov/vuln/detail/CVE-2026-71333) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:12.920000+00:00
- **Last Modified:** 2026-09-24T23:18:43.243000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Remote Access Connection Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70585](https://nvd.nist.gov/vuln/detail/CVE-2026-70585) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:11.657000+00:00
- **Last Modified:** 2026-09-24T23:18:42.150000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Services for NFS ONCRPC XDR Driver allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-70568](https://nvd.nist.gov/vuln/detail/CVE-2026-70568) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:09.413000+00:00
- **Last Modified:** 2026-09-24T23:18:40.480000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Defender Firewall Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70565](https://nvd.nist.gov/vuln/detail/CVE-2026-70565) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:09.113000+00:00
- **Last Modified:** 2026-09-24T23:18:40.230000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows AF_UNIX Socket Provider allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70562](https://nvd.nist.gov/vuln/detail/CVE-2026-70562) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:08.583000+00:00
- **Last Modified:** 2026-09-24T23:18:39.647000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70283](https://nvd.nist.gov/vuln/detail/CVE-2026-70283) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:04.333000+00:00
- **Last Modified:** 2026-09-24T23:18:38.517000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69911](https://nvd.nist.gov/vuln/detail/CVE-2026-69911) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:02.413000+00:00
- **Last Modified:** 2026-09-24T23:18:36.523000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69859](https://nvd.nist.gov/vuln/detail/CVE-2026-69859) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:57.273000+00:00
- **Last Modified:** 2026-09-24T23:18:34.127000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69838](https://nvd.nist.gov/vuln/detail/CVE-2026-69838) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:55.330000+00:00
- **Last Modified:** 2026-09-24T23:18:32.350000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69834](https://nvd.nist.gov/vuln/detail/CVE-2026-69834) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:55.070000+00:00
- **Last Modified:** 2026-09-24T23:18:32.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows ALPC allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69817](https://nvd.nist.gov/vuln/detail/CVE-2026-69817) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:53.263000+00:00
- **Last Modified:** 2026-09-24T23:18:30.577000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Bluetooth Port Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69779](https://nvd.nist.gov/vuln/detail/CVE-2026-69779) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:49.377000+00:00
- **Last Modified:** 2026-09-24T23:18:26.380000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69692](https://nvd.nist.gov/vuln/detail/CVE-2026-69692) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:41.490000+00:00
- **Last Modified:** 2026-09-24T23:18:20.317000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69645](https://nvd.nist.gov/vuln/detail/CVE-2026-69645) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:36.620000+00:00
- **Last Modified:** 2026-09-24T23:18:17.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Message Queuing allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69630](https://nvd.nist.gov/vuln/detail/CVE-2026-69630) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:35.423000+00:00
- **Last Modified:** 2026-09-24T23:18:15.937000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69621](https://nvd.nist.gov/vuln/detail/CVE-2026-69621) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:34.140000+00:00
- **Last Modified:** 2026-09-24T23:18:14.777000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Fax Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69613](https://nvd.nist.gov/vuln/detail/CVE-2026-69613) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:32.867000+00:00
- **Last Modified:** 2026-09-24T23:18:13.297000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Image Acquisition allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69610](https://nvd.nist.gov/vuln/detail/CVE-2026-69610) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:32.343000+00:00
- **Last Modified:** 2026-09-24T23:18:12.803000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69600](https://nvd.nist.gov/vuln/detail/CVE-2026-69600) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:30.663000+00:00
- **Last Modified:** 2026-09-24T23:18:11.210000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69581](https://nvd.nist.gov/vuln/detail/CVE-2026-69581) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:27.790000+00:00
- **Last Modified:** 2026-09-24T23:18:08.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Device Association Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69578](https://nvd.nist.gov/vuln/detail/CVE-2026-69578) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:27.257000+00:00
- **Last Modified:** 2026-09-24T23:18:08.363000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Numeric truncation error in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69573](https://nvd.nist.gov/vuln/detail/CVE-2026-69573) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:26.583000+00:00
- **Last Modified:** 2026-09-24T23:18:07.780000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69567](https://nvd.nist.gov/vuln/detail/CVE-2026-69567) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:25.687000+00:00
- **Last Modified:** 2026-09-24T23:18:06.830000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69564](https://nvd.nist.gov/vuln/detail/CVE-2026-69564) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:25.360000+00:00
- **Last Modified:** 2026-09-24T23:18:06.480000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Online Certificate Status Protocol (OCSP) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69560](https://nvd.nist.gov/vuln/detail/CVE-2026-69560) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:24.720000+00:00
- **Last Modified:** 2026-09-24T23:18:05.937000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Work Folder Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69500](https://nvd.nist.gov/vuln/detail/CVE-2026-69500) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:16.937000+00:00
- **Last Modified:** 2026-09-24T23:17:59.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Image Acquisition allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69492](https://nvd.nist.gov/vuln/detail/CVE-2026-69492) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:15.540000+00:00
- **Last Modified:** 2026-09-24T23:17:58.260000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Partition Management Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69488](https://nvd.nist.gov/vuln/detail/CVE-2026-69488) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:14.830000+00:00
- **Last Modified:** 2026-09-24T23:17:57.557000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Device Association Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69473](https://nvd.nist.gov/vuln/detail/CVE-2026-69473) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:12.777000+00:00
- **Last Modified:** 2026-09-24T23:17:55.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69468](https://nvd.nist.gov/vuln/detail/CVE-2026-69468) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:12.123000+00:00
- **Last Modified:** 2026-09-24T23:17:55.203000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Volume Manager Extension Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69466](https://nvd.nist.gov/vuln/detail/CVE-2026-69466) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:11.817000+00:00
- **Last Modified:** 2026-09-24T23:17:54.940000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69441](https://nvd.nist.gov/vuln/detail/CVE-2026-69441) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:08.213000+00:00
- **Last Modified:** 2026-09-24T23:17:51.467000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69413](https://nvd.nist.gov/vuln/detail/CVE-2026-69413) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:04.143000+00:00
- **Last Modified:** 2026-09-24T23:17:48.023000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69410](https://nvd.nist.gov/vuln/detail/CVE-2026-69410) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:03.860000+00:00
- **Last Modified:** 2026-09-24T23:17:47.717000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69404](https://nvd.nist.gov/vuln/detail/CVE-2026-69404) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:02.827000+00:00
- **Last Modified:** 2026-09-24T23:17:46.723000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows TCP/IP allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69394](https://nvd.nist.gov/vuln/detail/CVE-2026-69394) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:01.510000+00:00
- **Last Modified:** 2026-09-24T23:17:45.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69385](https://nvd.nist.gov/vuln/detail/CVE-2026-69385) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:59.540000+00:00
- **Last Modified:** 2026-09-24T23:17:44.660000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows TCP/IP allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69362](https://nvd.nist.gov/vuln/detail/CVE-2026-69362) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:56.160000+00:00
- **Last Modified:** 2026-09-24T23:17:41.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Error Reporting allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Error Reporting

### [CVE-2026-69341](https://nvd.nist.gov/vuln/detail/CVE-2026-69341) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:52.637000+00:00
- **Last Modified:** 2026-09-24T23:17:38.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Image Acquisition allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Image Acquisition

### [CVE-2026-69335](https://nvd.nist.gov/vuln/detail/CVE-2026-69335) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:51.487000+00:00
- **Last Modified:** 2026-09-24T23:17:37.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Win32K

### [CVE-2026-69331](https://nvd.nist.gov/vuln/detail/CVE-2026-69331) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:50.800000+00:00
- **Last Modified:** 2026-09-24T23:17:37.320000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Remote Access Connection Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Remote Access Connection Manager

### [CVE-2026-69319](https://nvd.nist.gov/vuln/detail/CVE-2026-69319) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:49.330000+00:00
- **Last Modified:** 2026-09-24T23:17:36.080000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows USB Video Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows USB Video Driver

### [CVE-2026-69311](https://nvd.nist.gov/vuln/detail/CVE-2026-69311) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:47.680000+00:00
- **Last Modified:** 2026-09-24T23:17:34.873000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Audio Service

### [CVE-2026-69310](https://nvd.nist.gov/vuln/detail/CVE-2026-69310) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:47.500000+00:00
- **Last Modified:** 2026-09-24T23:17:34.697000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DNS allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows DNS

### [CVE-2026-69309](https://nvd.nist.gov/vuln/detail/CVE-2026-69309) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:47.277000+00:00
- **Last Modified:** 2026-09-24T23:17:34.517000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Print Spooler Components allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Print Spooler Components

### [CVE-2026-69292](https://nvd.nist.gov/vuln/detail/CVE-2026-69292) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:44.423000+00:00
- **Last Modified:** 2026-09-24T23:17:32.347000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Remote Desktop Gateway Service allows an authorized attacker to elevate privileges locally.
- **Affected:** Remote Desktop Gateway Service

### [CVE-2026-69287](https://nvd.nist.gov/vuln/detail/CVE-2026-69287) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:43.520000+00:00
- **Last Modified:** 2026-09-24T23:17:31.400000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Remote Desktop Services allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Remote Desktop Services

### [CVE-2026-69275](https://nvd.nist.gov/vuln/detail/CVE-2026-69275) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:40.847000+00:00
- **Last Modified:** 2026-09-24T23:17:29.907000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Kernel Streaming WOW Thunk Service Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Kernel Streaming WOW Thunk Service Driver

### [CVE-2026-68897](https://nvd.nist.gov/vuln/detail/CVE-2026-68897) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:38.170000+00:00
- **Last Modified:** 2026-09-24T23:17:27.997000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68840](https://nvd.nist.gov/vuln/detail/CVE-2026-68840) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:31.810000+00:00
- **Last Modified:** 2026-09-24T23:17:22.360000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows USB Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows USB Driver

### [CVE-2026-62694](https://nvd.nist.gov/vuln/detail/CVE-2026-62694) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:17:52.170000+00:00
- **Last Modified:** 2026-09-24T23:17:14.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Installer

### [CVE-2026-50349](https://nvd.nist.gov/vuln/detail/CVE-2026-50349) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:17:38.537000+00:00
- **Last Modified:** 2026-09-24T23:17:10.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Ancillary Function Driver for WinSock

### [CVE-2026-70578](https://nvd.nist.gov/vuln/detail/CVE-2026-70578) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:10.720000+00:00
- **Last Modified:** 2026-09-24T19:51:15.783000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Credential Guard allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70577](https://nvd.nist.gov/vuln/detail/CVE-2026-70577) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:10.567000+00:00
- **Last Modified:** 2026-09-24T19:49:43.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Modern Device Management (MDM) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69398](https://nvd.nist.gov/vuln/detail/CVE-2026-69398) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:02.200000+00:00
- **Last Modified:** 2026-09-24T19:23:51.880000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Bluetooth Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69430](https://nvd.nist.gov/vuln/detail/CVE-2026-69430) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:06.750000+00:00
- **Last Modified:** 2026-09-24T19:15:08.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Embedded Mode Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69563](https://nvd.nist.gov/vuln/detail/CVE-2026-69563) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:25.200000+00:00
- **Last Modified:** 2026-09-24T19:06:55.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Program Compatibility Assistant Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69540](https://nvd.nist.gov/vuln/detail/CVE-2026-69540) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:22.283000+00:00
- **Last Modified:** 2026-09-24T18:55:58.967000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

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

### [CVE-2026-69383](https://nvd.nist.gov/vuln/detail/CVE-2026-69383) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:59.243000+00:00
- **Last Modified:** 2026-09-24T17:53:07.113000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External control of file name or path in Windows Shell allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69388](https://nvd.nist.gov/vuln/detail/CVE-2026-69388) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:59.880000+00:00
- **Last Modified:** 2026-09-24T15:25:59.733000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Bluetooth Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69279](https://nvd.nist.gov/vuln/detail/CVE-2026-69279) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:42.033000+00:00
- **Last Modified:** 2026-09-24T13:31:59.257000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Cloud Files Mini Filter Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Cloud Files Mini Filter Driver

### [CVE-2026-69281](https://nvd.nist.gov/vuln/detail/CVE-2026-69281) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:42.547000+00:00
- **Last Modified:** 2026-09-24T13:29:02.103000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows License Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows License Manager

### [CVE-2025-26633](https://nvd.nist.gov/vuln/detail/CVE-2025-26633) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2025-03-11T17:16:43.390000+00:00
- **Last Modified:** 2026-09-24T13:10:00.320000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper neutralization in Microsoft Management Console allows an unauthorized attacker to bypass a security feature locally.
- **PoC References:**
  - [https://www.vicarius.io/vsociety/posts/cve-2025-26633-security-feature-bypass-in-microsoft-management-console-detection-script](https://www.vicarius.io/vsociety/posts/cve-2025-26633-security-feature-bypass-in-microsoft-management-console-detection-script)
  - [https://www.vicarius.io/vsociety/posts/cve-2025-26633-security-feature-bypass-in-microsoft-management-console-mitigation-script](https://www.vicarius.io/vsociety/posts/cve-2025-26633-security-feature-bypass-in-microsoft-management-console-mitigation-script)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-26633](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2025-26633)
- **Affected:** Microsoft Management Console

### [CVE-2026-69299](https://nvd.nist.gov/vuln/detail/CVE-2026-69299) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:45.547000+00:00
- **Last Modified:** 2026-09-24T12:54:45.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft COM for Windows allows an authorized attacker to elevate privileges locally.
- **Affected:** COM for Windows

### [CVE-2026-77892](https://nvd.nist.gov/vuln/detail/CVE-2026-77892) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:39.030000+00:00
- **Last Modified:** 2026-09-24T23:19:03.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** No cwe for this issue in Windows Boot Manager allows an unauthorized attacker to elevate privileges with a physical attack.
- **Affected:** N/A

### [CVE-2026-72985](https://nvd.nist.gov/vuln/detail/CVE-2026-72985) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:25.290000+00:00
- **Last Modified:** 2026-09-24T23:18:52.970000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Volume Shadow Copy allows an unauthorized attacker to elevate privileges with a physical attack.
- **Affected:** N/A

### [CVE-2026-71350](https://nvd.nist.gov/vuln/detail/CVE-2026-71350) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:15.180000+00:00
- **Last Modified:** 2026-09-24T23:18:45.443000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** N/A

### [CVE-2026-71349](https://nvd.nist.gov/vuln/detail/CVE-2026-71349) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:14.977000+00:00
- **Last Modified:** 2026-09-24T23:18:45.243000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** N/A

### [CVE-2026-71348](https://nvd.nist.gov/vuln/detail/CVE-2026-71348) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:14.780000+00:00
- **Last Modified:** 2026-09-24T23:18:45.057000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** N/A

### [CVE-2026-71329](https://nvd.nist.gov/vuln/detail/CVE-2026-71329) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:12.307000+00:00
- **Last Modified:** 2026-09-24T23:18:42.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** N/A

### [CVE-2026-69566](https://nvd.nist.gov/vuln/detail/CVE-2026-69566) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:25.510000+00:00
- **Last Modified:** 2026-09-24T23:18:06.643000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** N/A

### [CVE-2026-69490](https://nvd.nist.gov/vuln/detail/CVE-2026-69490) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:15.177000+00:00
- **Last Modified:** 2026-09-24T23:17:57.887000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows USB Mass Storage Class Driver allows an unauthorized attacker to elevate privileges with a physical attack.
- **Affected:** N/A

### [CVE-2026-69415](https://nvd.nist.gov/vuln/detail/CVE-2026-69415) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:04.393000+00:00
- **Last Modified:** 2026-09-24T23:17:48.210000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows DHCP Server allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-68833](https://nvd.nist.gov/vuln/detail/CVE-2026-68833) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:30.530000+00:00
- **Last Modified:** 2026-09-24T23:17:21.263000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** Windows NTFS

### [CVE-2026-72948](https://nvd.nist.gov/vuln/detail/CVE-2026-72948) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:20.190000+00:00
- **Last Modified:** 2026-09-24T23:18:49.180000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Relative path traversal in Windows DNS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-72935](https://nvd.nist.gov/vuln/detail/CVE-2026-72935) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:18.167000+00:00
- **Last Modified:** 2026-09-24T23:18:47.493000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-72927](https://nvd.nist.gov/vuln/detail/CVE-2026-72927) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:16.913000+00:00
- **Last Modified:** 2026-09-24T23:18:46.407000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Winsock allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-71339](https://nvd.nist.gov/vuln/detail/CVE-2026-71339) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:13.720000+00:00
- **Last Modified:** 2026-09-24T23:18:44.017000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69449](https://nvd.nist.gov/vuln/detail/CVE-2026-69449) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:09.280000+00:00
- **Last Modified:** 2026-09-24T23:17:52.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows BitLocker allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-69373](https://nvd.nist.gov/vuln/detail/CVE-2026-69373) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:57.730000+00:00
- **Last Modified:** 2026-09-24T23:17:43.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows Overlay Filter allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69350](https://nvd.nist.gov/vuln/detail/CVE-2026-69350) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:54.137000+00:00
- **Last Modified:** 2026-09-24T23:17:40.320000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Overlay Filter allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Overlay Filter

### [CVE-2026-78453](https://nvd.nist.gov/vuln/detail/CVE-2026-78453) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:43.793000+00:00
- **Last Modified:** 2026-09-24T23:19:06.407000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Microsoft Windows SCSI Class System File allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-72942](https://nvd.nist.gov/vuln/detail/CVE-2026-72942) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:19.253000+00:00
- **Last Modified:** 2026-09-24T23:18:48.403000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Spaceport.sys allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-72939](https://nvd.nist.gov/vuln/detail/CVE-2026-72939) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:18.780000+00:00
- **Last Modified:** 2026-09-24T23:18:48.017000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Routing and Remote Access Service (RRAS) allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69839](https://nvd.nist.gov/vuln/detail/CVE-2026-69839) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:55.497000+00:00
- **Last Modified:** 2026-09-24T23:18:32.527000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncaught exception in Windows iSCSI Target Service allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69624](https://nvd.nist.gov/vuln/detail/CVE-2026-69624) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:34.500000+00:00
- **Last Modified:** 2026-09-24T23:18:15.167000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incomplete list of disallowed inputs in Active Directory Certificate Services (AD CS) allows an authorized attacker to perform tampering over a network.
- **Affected:** N/A

### [CVE-2026-69497](https://nvd.nist.gov/vuln/detail/CVE-2026-69497) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:16.443000+00:00
- **Last Modified:** 2026-09-24T23:17:59.363000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing release of memory after effective lifetime in Windows DHCP Server allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69395](https://nvd.nist.gov/vuln/detail/CVE-2026-69395) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:01.710000+00:00
- **Last Modified:** 2026-09-24T23:17:45.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of externally-controlled format string in Active Directory Certificate Services (AD CS) allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69297](https://nvd.nist.gov/vuln/detail/CVE-2026-69297) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:45.250000+00:00
- **Last Modified:** 2026-09-24T23:17:33.060000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Storing passwords in a recoverable format in Windows DHCP Server allows an authorized attacker to disclose information over a network.
- **Affected:** Windows DHCP Server

### [CVE-2026-68898](https://nvd.nist.gov/vuln/detail/CVE-2026-68898) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:38.350000+00:00
- **Last Modified:** 2026-09-24T23:17:28.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows iSCSI allows an unauthorized attacker to deny service over a network.
- **Affected:** Windows iSCSI

### [CVE-2026-62801](https://nvd.nist.gov/vuln/detail/CVE-2026-62801) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:02.860000+00:00
- **Last Modified:** 2026-09-24T23:17:15.083000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper limitation of a pathname to a restricted directory ('path traversal') in Windows PowerShell allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** Windows PowerShell

### [CVE-2026-62762](https://nvd.nist.gov/vuln/detail/CVE-2026-62762) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:17:59.347000+00:00
- **Last Modified:** 2026-09-24T23:17:14.903000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Active Directory Domain Services allows an authorized attacker to deny service over a network.
- **Affected:** Active Directory Domain Services

### [CVE-2026-77891](https://nvd.nist.gov/vuln/detail/CVE-2026-77891) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:38.887000+00:00
- **Last Modified:** 2026-09-24T23:19:02.993000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-77887](https://nvd.nist.gov/vuln/detail/CVE-2026-77887) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:38.273000+00:00
- **Last Modified:** 2026-09-24T23:19:02.343000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-71338](https://nvd.nist.gov/vuln/detail/CVE-2026-71338) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:13.573000+00:00
- **Last Modified:** 2026-09-24T23:18:43.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Failover Cluster allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70582](https://nvd.nist.gov/vuln/detail/CVE-2026-70582) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:11.140000+00:00
- **Last Modified:** 2026-09-24T23:18:41.713000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Management Instrumentation allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69878](https://nvd.nist.gov/vuln/detail/CVE-2026-69878) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:59.340000+00:00
- **Last Modified:** 2026-09-24T23:18:35.217000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows DHCP Server allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-78523](https://nvd.nist.gov/vuln/detail/CVE-2026-78523) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:47.950000+00:00
- **Last Modified:** 2026-09-24T23:19:09+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DNS allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-72978](https://nvd.nist.gov/vuln/detail/CVE-2026-72978) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:24.130000+00:00
- **Last Modified:** 2026-09-24T23:18:51.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Allocation of resources without limits or throttling in Active Directory Federation Services (AD FS) allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-70124](https://nvd.nist.gov/vuln/detail/CVE-2026-70124) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:03.717000+00:00
- **Last Modified:** 2026-09-24T23:18:37.727000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-70091](https://nvd.nist.gov/vuln/detail/CVE-2026-70091) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:03.493000+00:00
- **Last Modified:** 2026-09-24T23:18:37.567000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows DNS allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69930](https://nvd.nist.gov/vuln/detail/CVE-2026-69930) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:02.880000+00:00
- **Last Modified:** 2026-09-24T23:18:36.947000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69929](https://nvd.nist.gov/vuln/detail/CVE-2026-69929) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:02.727000+00:00
- **Last Modified:** 2026-09-24T23:18:36.787000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69803](https://nvd.nist.gov/vuln/detail/CVE-2026-69803) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:51.743000+00:00
- **Last Modified:** 2026-09-24T23:18:29.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69723](https://nvd.nist.gov/vuln/detail/CVE-2026-69723) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:44.413000+00:00
- **Last Modified:** 2026-09-24T23:18:22.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Kernel allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69679](https://nvd.nist.gov/vuln/detail/CVE-2026-69679) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:39.460000+00:00
- **Last Modified:** 2026-09-24T23:18:18.477000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an authorized attacker to deny service over an adjacent network.
- **Affected:** N/A

### [CVE-2026-69637](https://nvd.nist.gov/vuln/detail/CVE-2026-69637) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:35.980000+00:00
- **Last Modified:** 2026-09-24T23:18:16.420000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DHCP Server allows an authorized attacker to deny service over an adjacent network.
- **Affected:** N/A

### [CVE-2026-69572](https://nvd.nist.gov/vuln/detail/CVE-2026-69572) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:26.403000+00:00
- **Last Modified:** 2026-09-24T23:18:07.593000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows SMB Client allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69569](https://nvd.nist.gov/vuln/detail/CVE-2026-69569) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:26.040000+00:00
- **Last Modified:** 2026-09-24T23:18:07.210000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Print Spooler Components allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69552](https://nvd.nist.gov/vuln/detail/CVE-2026-69552) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:23.840000+00:00
- **Last Modified:** 2026-09-24T23:18:05.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Generation of error message containing sensitive information in Windows Print Spooler Components allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-69416](https://nvd.nist.gov/vuln/detail/CVE-2026-69416) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:04.547000+00:00
- **Last Modified:** 2026-09-24T23:17:48.367000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows DHCP Server allows an authorized attacker to deny service over an adjacent network.
- **Affected:** N/A

### [CVE-2026-69405](https://nvd.nist.gov/vuln/detail/CVE-2026-69405) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:03.007000+00:00
- **Last Modified:** 2026-09-24T23:17:46.917000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing release of memory after effective lifetime in Windows DHCP Server allows an authorized attacker to deny service over an adjacent network.
- **Affected:** N/A

### [CVE-2026-69372](https://nvd.nist.gov/vuln/detail/CVE-2026-69372) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:57.580000+00:00
- **Last Modified:** 2026-09-24T23:17:43.087000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Network File System allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69349](https://nvd.nist.gov/vuln/detail/CVE-2026-69349) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:53.950000+00:00
- **Last Modified:** 2026-09-24T23:17:40.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Management Instrumentation allows an authorized attacker to disclose information over a network.
- **Affected:** Windows Management Instrumentation

### [CVE-2026-69317](https://nvd.nist.gov/vuln/detail/CVE-2026-69317) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:48.953000+00:00
- **Last Modified:** 2026-09-24T23:17:35.720000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Remote Desktop Client allows an authorized attacker to disclose information over a network.
- **Affected:** Remote Desktop Client

### [CVE-2026-68874](https://nvd.nist.gov/vuln/detail/CVE-2026-68874) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:34.367000+00:00
- **Last Modified:** 2026-09-24T23:17:24.520000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Program Compatibility Assistant Service allows an authorized attacker to disclose information over a network.
- **Affected:** Windows Program Compatibility Assistant Service

### [CVE-2026-69832](https://nvd.nist.gov/vuln/detail/CVE-2026-69832) (Modified)
- **CVSS Base Score:** 5.6
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:54.887000+00:00
- **Last Modified:** 2026-09-24T23:18:31.977000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Win32K allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-77492](https://nvd.nist.gov/vuln/detail/CVE-2026-77492) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:35.010000+00:00
- **Last Modified:** 2026-09-24T23:18:59.623000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Storage Port Driver allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-77491](https://nvd.nist.gov/vuln/detail/CVE-2026-77491) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:34.830000+00:00
- **Last Modified:** 2026-09-24T23:18:59.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows GDI allows an unauthorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-72966](https://nvd.nist.gov/vuln/detail/CVE-2026-72966) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:22.780000+00:00
- **Last Modified:** 2026-09-24T23:18:51.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Windows Remote Access Connection Manager allows an authorized attacker to perform tampering locally.
- **Affected:** N/A

### [CVE-2026-72937](https://nvd.nist.gov/vuln/detail/CVE-2026-72937) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:18.477000+00:00
- **Last Modified:** 2026-09-24T23:18:47.757000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Storage Port Driver allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-71341](https://nvd.nist.gov/vuln/detail/CVE-2026-71341) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:14.057000+00:00
- **Last Modified:** 2026-09-24T23:18:44.297000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Partition Management Driver allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-70290](https://nvd.nist.gov/vuln/detail/CVE-2026-70290) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:04.720000+00:00
- **Last Modified:** 2026-09-24T23:18:38.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Win32 Kernel Subsystem allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-70145](https://nvd.nist.gov/vuln/detail/CVE-2026-70145) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:03.923000+00:00
- **Last Modified:** 2026-09-24T23:18:38.013000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Windows Search Component allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69808](https://nvd.nist.gov/vuln/detail/CVE-2026-69808) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:52.503000+00:00
- **Last Modified:** 2026-09-24T23:18:29.993000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Win32K allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69770](https://nvd.nist.gov/vuln/detail/CVE-2026-69770) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:48.327000+00:00
- **Last Modified:** 2026-09-24T23:18:25.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Spaceport.sys allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69684](https://nvd.nist.gov/vuln/detail/CVE-2026-69684) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:40.217000+00:00
- **Last Modified:** 2026-09-24T23:18:19.150000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Generation of error message containing sensitive information in Windows Error Reporting allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69672](https://nvd.nist.gov/vuln/detail/CVE-2026-69672) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:38.843000+00:00
- **Last Modified:** 2026-09-24T23:18:17.973000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows DNS allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69627](https://nvd.nist.gov/vuln/detail/CVE-2026-69627) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:34.933000+00:00
- **Last Modified:** 2026-09-24T23:18:15.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Remote Desktop Licensing Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69618](https://nvd.nist.gov/vuln/detail/CVE-2026-69618) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:33.597000+00:00
- **Last Modified:** 2026-09-24T23:18:14.087000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows SMB Client allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69616](https://nvd.nist.gov/vuln/detail/CVE-2026-69616) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:33.297000+00:00
- **Last Modified:** 2026-09-24T23:18:13.800000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Remote Desktop Services allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69609](https://nvd.nist.gov/vuln/detail/CVE-2026-69609) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:32.167000+00:00
- **Last Modified:** 2026-09-24T23:18:12.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Win32K allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69568](https://nvd.nist.gov/vuln/detail/CVE-2026-69568) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:25.867000+00:00
- **Last Modified:** 2026-09-24T23:18:07.017000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Storage Spaces Controller allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69554](https://nvd.nist.gov/vuln/detail/CVE-2026-69554) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:24.170000+00:00
- **Last Modified:** 2026-09-24T23:18:05.610000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Microsoft Windows Search Component allows an authorized attacker to perform tampering locally.
- **Affected:** N/A

### [CVE-2026-69527](https://nvd.nist.gov/vuln/detail/CVE-2026-69527) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:20.250000+00:00
- **Last Modified:** 2026-09-24T23:18:02.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows USB Mass Storage Class Driver allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69504](https://nvd.nist.gov/vuln/detail/CVE-2026-69504) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:17.493000+00:00
- **Last Modified:** 2026-09-24T23:18:00.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69457](https://nvd.nist.gov/vuln/detail/CVE-2026-69457) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:10.340000+00:00
- **Last Modified:** 2026-09-24T23:17:53.530000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows USB Driver allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69453](https://nvd.nist.gov/vuln/detail/CVE-2026-69453) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:09.820000+00:00
- **Last Modified:** 2026-09-24T23:17:52.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Microsoft Windows Search Component allows an authorized attacker to perform tampering locally.
- **Affected:** N/A

### [CVE-2026-69406](https://nvd.nist.gov/vuln/detail/CVE-2026-69406) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:03.167000+00:00
- **Last Modified:** 2026-09-24T23:17:47.100000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Kernel allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69376](https://nvd.nist.gov/vuln/detail/CVE-2026-69376) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:58.203000+00:00
- **Last Modified:** 2026-09-24T23:17:43.677000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69369](https://nvd.nist.gov/vuln/detail/CVE-2026-69369) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:57.247000+00:00
- **Last Modified:** 2026-09-24T23:17:42.753000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DNS allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69367](https://nvd.nist.gov/vuln/detail/CVE-2026-69367) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:56.893000+00:00
- **Last Modified:** 2026-09-24T23:17:42.400000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69353](https://nvd.nist.gov/vuln/detail/CVE-2026-69353) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:54.700000+00:00
- **Last Modified:** 2026-09-24T23:17:40.793000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Text Shaping allows an authorized attacker to disclose information locally.
- **Affected:** Windows Text Shaping

### [CVE-2026-69351](https://nvd.nist.gov/vuln/detail/CVE-2026-69351) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:54.317000+00:00
- **Last Modified:** 2026-09-24T23:17:40.500000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of private personal information to an unauthorized actor in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to disclose information locally.
- **Affected:** Windows Universal Plug and Play (UPnP) Device Host

### [CVE-2026-69345](https://nvd.nist.gov/vuln/detail/CVE-2026-69345) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:53.293000+00:00
- **Last Modified:** 2026-09-24T23:17:39.510000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-69343](https://nvd.nist.gov/vuln/detail/CVE-2026-69343) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:52.963000+00:00
- **Last Modified:** 2026-09-24T23:17:39.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Overlay Filter allows an authorized attacker to disclose information locally.
- **Affected:** Windows Overlay Filter

### [CVE-2026-69321](https://nvd.nist.gov/vuln/detail/CVE-2026-69321) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:49.573000+00:00
- **Last Modified:** 2026-09-24T23:17:36.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Power Dependency Coordinator allows an authorized attacker to perform tampering locally.
- **Affected:** Windows Power Dependency Coordinator

### [CVE-2026-69318](https://nvd.nist.gov/vuln/detail/CVE-2026-69318) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:49.143000+00:00
- **Last Modified:** 2026-09-24T23:17:35.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Imaging Component allows an authorized attacker to disclose information locally.
- **Affected:** Windows Imaging Component

### [CVE-2026-69308](https://nvd.nist.gov/vuln/detail/CVE-2026-69308) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:47.060000+00:00
- **Last Modified:** 2026-09-24T23:17:34.333000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-69288](https://nvd.nist.gov/vuln/detail/CVE-2026-69288) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:43.700000+00:00
- **Last Modified:** 2026-09-24T23:17:31.603000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows GDI+ allows an authorized attacker to disclose information locally.
- **Affected:** Windows GDI+

### [CVE-2026-69286](https://nvd.nist.gov/vuln/detail/CVE-2026-69286) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:43.330000+00:00
- **Last Modified:** 2026-09-24T23:17:31.210000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows USB Audio Class driver (usbaudio.sys) allows an authorized attacker to disclose information locally.
- **Affected:** Windows USB Audio Class driver version usbaudio.sys

### [CVE-2026-68895](https://nvd.nist.gov/vuln/detail/CVE-2026-68895) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:37.853000+00:00
- **Last Modified:** 2026-09-24T23:17:27.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Numeric truncation error in Internet Storage Name Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-68881](https://nvd.nist.gov/vuln/detail/CVE-2026-68881) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:35.440000+00:00
- **Last Modified:** 2026-09-24T23:17:25.563000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68852](https://nvd.nist.gov/vuln/detail/CVE-2026-68852) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:34.053000+00:00
- **Last Modified:** 2026-09-24T23:17:24.257000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Microsoft Account allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Account

### [CVE-2026-68851](https://nvd.nist.gov/vuln/detail/CVE-2026-68851) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:33.873000+00:00
- **Last Modified:** 2026-09-24T23:17:24.060000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows NTFS allows an authorized attacker to disclose information locally.
- **Affected:** Windows NTFS

### [CVE-2026-68843](https://nvd.nist.gov/vuln/detail/CVE-2026-68843) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:32.287000+00:00
- **Last Modified:** 2026-09-24T23:17:22.800000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Word allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Office Word

### [CVE-2026-68831](https://nvd.nist.gov/vuln/detail/CVE-2026-68831) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:30.040000+00:00
- **Last Modified:** 2026-09-24T23:17:20.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Files or directories accessible to external parties in Windows Defender Firewall Service allows an authorized attacker to disclose information locally.
- **Affected:** Windows Defender Firewall Service

### [CVE-2026-68830](https://nvd.nist.gov/vuln/detail/CVE-2026-68830) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:29.853000+00:00
- **Last Modified:** 2026-09-24T23:17:20.677000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to disclose information locally.
- **Affected:** Windows Universal Plug and Play (UPnP) Device Host

### [CVE-2026-69531](https://nvd.nist.gov/vuln/detail/CVE-2026-69531) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:21.090000+00:00
- **Last Modified:** 2026-09-24T18:09:48.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Unintended proxy or intermediary ('confused deputy') in Microsoft Windows Speech allows an authorized attacker to perform tampering locally.
- **Affected:** N/A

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

### [CVE-2026-78446](https://nvd.nist.gov/vuln/detail/CVE-2026-78446) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:42.417000+00:00
- **Last Modified:** 2026-09-24T23:19:05.417000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Distributed File System (DFS) allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-70575](https://nvd.nist.gov/vuln/detail/CVE-2026-70575) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:10.433000+00:00
- **Last Modified:** 2026-09-24T19:46:23.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Schannel allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69474](https://nvd.nist.gov/vuln/detail/CVE-2026-69474) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:12.960000+00:00
- **Last Modified:** 2026-09-24T23:17:55.933000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Overlay Filter allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-72931](https://nvd.nist.gov/vuln/detail/CVE-2026-72931) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:17.613000+00:00
- **Last Modified:** 2026-09-24T23:18:46.920000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing release of resource after effective lifetime in Windows Secure Socket Tunneling Protocol (SSTP) allows an authorized attacker to deny service locally.
- **Affected:** N/A

### [CVE-2026-69895](https://nvd.nist.gov/vuln/detail/CVE-2026-69895) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:00.310000+00:00
- **Last Modified:** 2026-09-24T23:18:35.823000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Spaceport.sys allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69853](https://nvd.nist.gov/vuln/detail/CVE-2026-69853) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:56.733000+00:00
- **Last Modified:** 2026-09-24T23:18:33.753000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Win32K allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69483](https://nvd.nist.gov/vuln/detail/CVE-2026-69483) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:14.487000+00:00
- **Last Modified:** 2026-09-24T23:17:57.197000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Image Acquisition allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-68891](https://nvd.nist.gov/vuln/detail/CVE-2026-68891) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:37.113000+00:00
- **Last Modified:** 2026-09-24T23:17:27.013000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-78508](https://nvd.nist.gov/vuln/detail/CVE-2026-78508) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:45.873000+00:00
- **Last Modified:** 2026-09-24T23:19:07.687000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows CD-ROM Driver allows an unauthorized attacker to disclose information with a physical attack.
- **Affected:** N/A

### [CVE-2026-69548](https://nvd.nist.gov/vuln/detail/CVE-2026-69548) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:23.260000+00:00
- **Last Modified:** 2026-09-24T23:18:04.887000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows RNDIS allows an unauthorized attacker to disclose information with a physical attack.
- **Affected:** N/A

### [CVE-2026-69381](https://nvd.nist.gov/vuln/detail/CVE-2026-69381) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:58.930000+00:00
- **Last Modified:** 2026-09-24T23:17:44.193000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Storage Port Driver allows an unauthorized attacker to disclose information with a physical attack.
- **Affected:** N/A

### [CVE-2026-69713](https://nvd.nist.gov/vuln/detail/CVE-2026-69713) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:43.170000+00:00
- **Last Modified:** 2026-09-24T23:18:21.683000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dependency on vulnerable third-party component in Windows Secure Boot allows an authorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-78516](https://nvd.nist.gov/vuln/detail/CVE-2026-78516) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:46.980000+00:00
- **Last Modified:** 2026-09-24T23:19:08.390000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Storage allows an unauthorized attacker to disclose information with a physical attack.
- **Affected:** N/A

### [CVE-2026-73019](https://nvd.nist.gov/vuln/detail/CVE-2026-73019) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:31.470000+00:00
- **Last Modified:** 2026-09-24T23:18:57.073000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper resolution of path equivalence in Windows URL Moniker allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-6093](https://nvd.nist.gov/vuln/detail/CVE-2026-6093) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-05-11T16:17:36.800000+00:00
- **Last Modified:** 2026-09-24T22:17:01.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Corteza contains a SQL injection vulnerability in its Microsoft SQL Server (MSSQL) backend when filtering Compose records by the meta field.
- **PoC References:**
  - [https://github.com/cortezaproject/corteza](https://github.com/cortezaproject/corteza)
  - [https://github.com/cortezaproject/corteza/commit/64b58b9d7324e77248bacd183fb994ff338091ec](https://github.com/cortezaproject/corteza/commit/64b58b9d7324e77248bacd183fb994ff338091ec)
- **Affected:** corteza version 2024.9.8

### [CVE-2026-54893](https://nvd.nist.gov/vuln/detail/CVE-2026-54893) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-07-06T15:16:39.683000+00:00
- **Last Modified:** 2026-09-24T22:17:00.200000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** URL path injection in the Microsoft Graph adapter of Swoosh allows an attacker to redirect requests to other Graph endpoints.
- **PoC References:**
  - [https://github.com/swoosh/swoosh/commit/23bfcdab71aee4613858ba6d116bb3311b72aa58](https://github.com/swoosh/swoosh/commit/23bfcdab71aee4613858ba6d116bb3311b72aa58)
  - [https://github.com/swoosh/swoosh/commit/e38235453e81d1727bfc8d91e69ec4cb211ccf61](https://github.com/swoosh/swoosh/commit/e38235453e81d1727bfc8d91e69ec4cb211ccf61)
  - [https://github.com/swoosh/swoosh/security/advisories/GHSA-754j-98wh-57rf](https://github.com/swoosh/swoosh/security/advisories/GHSA-754j-98wh-57rf)
- **Affected:** swoosh version 1.12.0 before 1.26.3

### [CVE-2026-75511](https://nvd.nist.gov/vuln/detail/CVE-2026-75511) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T16:17:54.110000+00:00
- **Last Modified:** 2026-09-24T21:25:27.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Novu provides an API for sending notifications through multiple channels. Prior to 3.18.0, Novu accepts chat webhook URLs from subscriber credentials.webhookUrl, channel endpoint endpoint.url, event payload.webhookUrl, and event overrides.webhookUrl, then passes the selected endpoint.url through send-message-chat.usecase.ts to raw HTTP requests in the Slack, Discord, Mattermost, Microsoft Teams, Grafana On-Call, Ryver, Rocket.Chat, GetStream, and Zulip providers. An authenticated user can supply an internal or otherwise restricted destination because these paths do not apply normalizeOutboundHttpUrl, assertSafeOutboundUrl, or the DNS-pinned safeOutboundJsonRequest protection used by the generic webhook providers. The Novu worker can consequently issue attacker-directed POST requests to internal network services and cause interactions or actions supported by those services. This issue is fixed in version 3.18.0.
- **PoC References:**
  - [https://github.com/novuhq/novu/commit/dabfd66457c0b98ad46a8186e69f74f570a990c2](https://github.com/novuhq/novu/commit/dabfd66457c0b98ad46a8186e69f74f570a990c2)
  - [https://github.com/novuhq/novu/pull/11455](https://github.com/novuhq/novu/pull/11455)
  - [https://github.com/novuhq/novu/releases/tag/v3.18.0](https://github.com/novuhq/novu/releases/tag/v3.18.0)
  - [https://github.com/novuhq/novu/security/advisories/GHSA-pg9q-8v57-hqph](https://github.com/novuhq/novu/security/advisories/GHSA-pg9q-8v57-hqph)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Palo Alto Networks (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2025-0108](https://nvd.nist.gov/vuln/detail/CVE-2025-0108) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2025-02-12T21:15:16.290000+00:00
- **Last Modified:** 2026-09-24T13:10:00.320000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An authentication bypass in the Palo Alto Networks PAN-OS software enables an unauthenticated attacker with network access to the management web interface to bypass the authentication otherwise required by the PAN-OS management web interface and invoke certain PHP scripts.
- **PoC References:**
  - [https://security.paloaltonetworks.com/CVE-2025-0108](https://security.paloaltonetworks.com/CVE-2025-0108)
  - [https://github.com/iSee857/CVE-2025-0108-PoC](https://github.com/iSee857/CVE-2025-0108-PoC)
  - [https://slcyber.io/blog/nginx-apache-path-confusion-to-auth-bypass-in-pan-os/](https://slcyber.io/blog/nginx-apache-path-confusion-to-auth-bypass-in-pan-os/)
  - [https://www.bleepingcomputer.com/news/security/palo-alto-networks-tags-new-firewall-bug-as-exploited-in-attacks/](https://www.bleepingcomputer.com/news/security/palo-alto-networks-tags-new-firewall-bug-as-exploited-in-attacks/)
  - [https://www.darkreading.com/remote-workforce/patch-now-cisa-researchers-warn-palo-alto-flaw-exploited-wild](https://www.darkreading.com/remote-workforce/patch-now-cisa-researchers-warn-palo-alto-flaw-exploited-wild)
- **Affected:** PAN-OS


[[PAGE_BREAK]]

## Vendor: Swift (Total 3 | New 0 | Modified 3 | Unscored 1)

### [CVE-2026-18718](https://nvd.nist.gov/vuln/detail/CVE-2026-18718) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-08-03T17:16:36.447000+00:00
- **Last Modified:** 2026-09-24T20:44:42.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Ghidra contains an arbitrary code execution vulnerability in the Swift demangler analyzer that allows an attacker to execute arbitrary binaries by supplying a malicious Ghidra project with a crafted Swift tool directory path.
- **PoC References:**
  - [https://github.com/NationalSecurityAgency/ghidra](https://github.com/NationalSecurityAgency/ghidra)
  - [https://github.com/NationalSecurityAgency/ghidra/commit/c03a70d](https://github.com/NationalSecurityAgency/ghidra/commit/c03a70d)
  - [https://github.com/NationalSecurityAgency/ghidra/security/advisories/GHSA-pcfh-853f-q3gh](https://github.com/NationalSecurityAgency/ghidra/security/advisories/GHSA-pcfh-853f-q3gh)
  - [https://github.com/sn0x-sharma/CVE-2026-18718](https://github.com/sn0x-sharma/CVE-2026-18718)
- **Affected:** Ghidra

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

### [CVE-2026-97149](https://nvd.nist.gov/vuln/detail/CVE-2026-97149) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-24T03:16:59.133000+00:00
- **Last Modified:** 2026-09-24T21:08:22.573000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In OpenStack Swift before 2.38.2, the tempurl middleware does not reject the X-Copy-From header on PUT requests. A TempURL signature only covers the method, expiry, and path, and thus the list of disallowed headers is the only defense against a signed PUT request changing what the request does. An attacker holding a PUT TempURL for a single object can add an X-Copy-From header naming any object in the same account; the copy middleware copies that object to the destination, and the attacker then reads the victim's data back with a GET TempURL for the destination object. Copies across account boundaries are rejected. Only deployments using the shipped default proxy pipeline (tempurl and copy middleware) with account-level TempURL keys are affected.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: VMware (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-41707](https://nvd.nist.gov/vuln/detail/CVE-2026-41707) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-08-25T23:16:59.933000+00:00
- **Last Modified:** 2026-09-24T14:27:30.947000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authentication Bypass by Capture-replay vulnerability in Spring Spring Security allows Spring Security's DPoPProofJwtDecoderFactory contains a cache-based replay attack vulnerability.
- **Affected:** Spring Security version 7.1.0
- **Affected:** Spring Security version 7.0.0
- **Affected:** Spring Security version 7.0.6
- **Affected:** Spring Security version 6.5.0
- **Affected:** Spring Security version 6.5.11


[[PAGE_BREAK]]

## Vendor: canonical (Total 6 | New 2 | Modified 4 | Unscored 1)

### [CVE-2026-97731](https://nvd.nist.gov/vuln/detail/CVE-2026-97731)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-25T03:16:59.697000+00:00
- **Last Modified:** 2026-09-25T03:16:59.697000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MinIO through 7aac2a2 does not verify that every x-amz-* header present on a request also appears in the client-supplied X-Amz-SignedHeaders list.
- **PoC References:**
  - [https://github.com/pgsty/silo/commit/1233254309b15571f101b2b26d531951ceaeef1e](https://github.com/pgsty/silo/commit/1233254309b15571f101b2b26d531951ceaeef1e)
- **Affected:** MinIO version 7aac2a2
- **Affected:** pgsty/silo version 1233254

### [CVE-2026-87720](https://nvd.nist.gov/vuln/detail/CVE-2026-87720)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-24T22:17:02.170000+00:00
- **Last Modified:** 2026-09-24T22:17:02.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect Authorization (CWE-863) in Gerrit Code Review allows an authenticated user to cause unauthorized disclosure of private repository content and durable restoration of revoked project-owner administrative privileges via crafted requests.
- **Affected:** Gerrit Code Review version 2.16.0 through 3.12.9
- **Affected:** Gerrit Code Review version 3.13.0 through 3.13.8
- **Affected:** Gerrit Code Review version 3.14.0 through 3.14.2
- **Affected:** Gerrit Code Review version 3.12.10
- **Affected:** Gerrit Code Review version 3.13.9
- **Affected:** Gerrit Code Review version 3.14.3

### [CVE-2026-48595](https://nvd.nist.gov/vuln/detail/CVE-2026-48595) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-06-02T20:16:38.390000+00:00
- **Last Modified:** 2026-09-24T21:17:13.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper Handling of Case Sensitivity vulnerability in elixir-tesla tesla allows credential leakage to a third-party origin on cross-origin redirects.
- **PoC References:**
  - [https://github.com/elixir-tesla/tesla/commit/2d937d5813d7cda5cd726f41824985fb655c920f](https://github.com/elixir-tesla/tesla/commit/2d937d5813d7cda5cd726f41824985fb655c920f)
  - [https://github.com/elixir-tesla/tesla/commit/db963dba67651b9abd1fc420a1d9679cf6efe182](https://github.com/elixir-tesla/tesla/commit/db963dba67651b9abd1fc420a1d9679cf6efe182)
  - [https://github.com/elixir-tesla/tesla/security/advisories/GHSA-9m9w-gxf7-rh8m](https://github.com/elixir-tesla/tesla/security/advisories/GHSA-9m9w-gxf7-rh8m)
- **Affected:** tesla version from 1.4.0 before 1.18.3

### [CVE-2026-93353](https://nvd.nist.gov/vuln/detail/CVE-2026-93353) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-09-24T21:18:58.310000+00:00
- **Last Modified:** 2026-09-24T21:18:58.437000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** copyparty contains a volume restriction bypass vulnerability in its SFTP front end that allows authenticated SFTP users to create, remove, and truncate arbitrary paths outside permitted volume boundaries.
- **Affected:** N/A

### [CVE-2026-84448](https://nvd.nist.gov/vuln/detail/CVE-2026-84448) (Modified)
- **CVSS Base Score:** 4.0
- **Severity:** MEDIUM
- **Published:** 2026-09-18T16:17:12.840000+00:00
- **Last Modified:** 2026-09-24T21:18:55.407000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** libheif is a HEIF and AVIF file format decoder and encoder. Prior to 1.23.2, the public heif_region_item_add_region_inline_mask_data() function in libheif/api/libheif/heif_regions.cc accepts mask_data_len without verifying that it equals the byte count required by width and height. A later heif_region_get_mask_image() call derives the read length from the region geometry, so an undersized stored buffer causes heif_region_get_inline_mask_image() to read beyond the heap allocation and copy adjacent bytes into the returned monochrome mask image. This can disclose heap data or crash an application that constructs region metadata through the writer API, while the file-parsing path is not affected because it validates the canonical mask size. This issue is fixed in version 1.23.2.
- **PoC References:**
  - [https://github.com/strukturag/libheif/commit/646d85fbf5bd18fc3cdc516e915e59072de2d510](https://github.com/strukturag/libheif/commit/646d85fbf5bd18fc3cdc516e915e59072de2d510)
  - [https://github.com/strukturag/libheif/releases/tag/v1.23.2](https://github.com/strukturag/libheif/releases/tag/v1.23.2)
  - [https://github.com/strukturag/libheif/security/advisories/GHSA-p58j-h3vm-3fp5](https://github.com/strukturag/libheif/security/advisories/GHSA-p58j-h3vm-3fp5)
- **Affected:** N/A

### [CVE-2026-86071](https://nvd.nist.gov/vuln/detail/CVE-2026-86071) (Modified)
- **CVSS Base Score:** 3.7
- **Severity:** LOW
- **Published:** 2026-09-16T19:17:58.623000+00:00
- **Last Modified:** 2026-09-24T21:25:27.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Junrar is an open source Java RAR archive library. Prior to version 7.6.1, LocalFolderExtractor in src/main/java/com/github/junrar/LocalFolderExtractor.java can create directories outside the intended extraction root when processing a crafted archive entry. LocalFolderExtractor.createFile() validates only the final canonical file path, while LocalFolderExtractor.makeFile() creates intermediate path segments with unchecked mkdir() calls. An entry can therefore make the final path resolve inside the destination while causing intermediate directory creation outside it, enabling filesystem pollution or file-versus-directory squatting that can make later security-sensitive writes fail. The demonstrated impact is directory creation, not unconditional arbitrary file-content write. This issue is fixed in version 7.6.1.
- **PoC References:**
  - [https://github.com/junrar/junrar/commit/e6e333b195a1e3ad271a18fd79d8ac1eb5289343](https://github.com/junrar/junrar/commit/e6e333b195a1e3ad271a18fd79d8ac1eb5289343)
  - [https://github.com/junrar/junrar/releases/tag/v7.6.1](https://github.com/junrar/junrar/releases/tag/v7.6.1)
  - [https://github.com/junrar/junrar/security/advisories/GHSA-89m4-43j5-vhhx](https://github.com/junrar/junrar/security/advisories/GHSA-89m4-43j5-vhhx)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: cloudflare (Total 4 | New 2 | Modified 2 | Unscored 2)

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

### [CVE-2026-54649](https://nvd.nist.gov/vuln/detail/CVE-2026-54649) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-17T19:16:51.163000+00:00
- **Last Modified:** 2026-09-24T21:17:17.103000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** punchin-email is a Cloudflare Email Worker that provides two-way role aliases while relaying mail to a private inbox. Prior to 1.5.0, handleInbound delivers inbound alias mail with message.forward(), which silently drops the added Reply-To header intended to route responses through the relay. When a correspondent sends mail to an alias and the operator replies, the mail client can send directly to the correspondent from the private FORWARD_TO inbox address, exposing that address. The disclosure is limited to the operator's own email address and does not expose third-party data or provide code execution or authentication bypass. This issue is fixed in version 1.5.0.
- **PoC References:**
  - [https://github.com/PunchIn-App/punchin-email/commit/593685ffc0b8eb3949a4838e7bfe1e97b953d084](https://github.com/PunchIn-App/punchin-email/commit/593685ffc0b8eb3949a4838e7bfe1e97b953d084)
  - [https://github.com/PunchIn-App/punchin-email/pull/66](https://github.com/PunchIn-App/punchin-email/pull/66)
  - [https://github.com/PunchIn-App/punchin-email/releases/tag/v1.5.0](https://github.com/PunchIn-App/punchin-email/releases/tag/v1.5.0)
  - [https://github.com/PunchIn-App/punchin-email/security/advisories/GHSA-2ph7-69xm-hmwv](https://github.com/PunchIn-App/punchin-email/security/advisories/GHSA-2ph7-69xm-hmwv)
- **Affected:** N/A

### [CVE-2026-91187](https://nvd.nist.gov/vuln/detail/CVE-2026-91187) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-24T14:18:18.667000+00:00
- **Last Modified:** 2026-09-24T19:39:45.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper Verification of Cryptographic Signature vulnerability in dashbit nimble_zta allows an unauthenticated remote attacker to authenticate as an arbitrary Cloudflare service token.
- **PoC References:**
  - [https://github.com/dashbitco/nimble_zta/commit/6458fd18a5ba41166d4973214c519e98fe05b72d](https://github.com/dashbitco/nimble_zta/commit/6458fd18a5ba41166d4973214c519e98fe05b72d)
  - [https://github.com/dashbitco/nimble_zta/commit/bc004b70985ae5763901baab3a4e204047899768](https://github.com/dashbitco/nimble_zta/commit/bc004b70985ae5763901baab3a4e204047899768)
  - [https://github.com/dashbitco/nimble_zta/security/advisories/GHSA-rj24-g8cc-g7g2](https://github.com/dashbitco/nimble_zta/security/advisories/GHSA-rj24-g8cc-g7g2)
- **Affected:** nimble_zta version from 0.1.2 before 0.1.3


[[PAGE_BREAK]]

## Vendor: docker (Total 10 | New 1 | Modified 9 | Unscored 0)

### [CVE-2026-62286](https://nvd.nist.gov/vuln/detail/CVE-2026-62286)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-09-24T19:17:15.657000+00:00
- **Last Modified:** 2026-09-24T19:17:15.657000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 10.6.7, streamEvents in internal/web/events.go applies a restricted user's label filter to container lists but not to the container-stat and container-event channels returned by GET /api/events/stream.
- **PoC References:**
  - [https://github.com/amir20/dozzle/commit/19c01e0fb491c170796edba3da2692562c204e77](https://github.com/amir20/dozzle/commit/19c01e0fb491c170796edba3da2692562c204e77)
  - [https://github.com/amir20/dozzle/pull/4803](https://github.com/amir20/dozzle/pull/4803)
  - [https://github.com/amir20/dozzle/releases/tag/v10.6.7](https://github.com/amir20/dozzle/releases/tag/v10.6.7)
  - [https://github.com/amir20/dozzle/security/advisories/GHSA-xcw9-qmmf-vqxj](https://github.com/amir20/dozzle/security/advisories/GHSA-xcw9-qmmf-vqxj)
- **Affected:** docker version 10.6.7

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

### [CVE-2026-85751](https://nvd.nist.gov/vuln/detail/CVE-2026-85751) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-21T16:17:25.070000+00:00
- **Last Modified:** 2026-09-24T21:25:27.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Mailu is a mail server distributed as a set of Docker images. From Mailu 2.0 until 2024.06.55 and prior to Mailu helm-charts 2.7.3, deployments with PROXY_AUTH_WHITELIST configured but REAL_IP_HEADER unset trusted a client-controlled X-Forwarded-By header for header-based proxy authentication. The proxy_hide_header directive in the nginx template at core/nginx/conf/proxy.conf hid the header from upstream responses but did not overwrite the incoming request value in this configuration. An unauthenticated remote attacker could therefore spoof the trusted proxy identity and bypass authentication. This issue is fixed in Mailu 2024.06.55 and Mailu helm-charts 2.7.3.
- **PoC References:**
  - [https://github.com/Mailu/Mailu/commit/dffa97cbd889ab208246372ce9c86e99abb27ae9](https://github.com/Mailu/Mailu/commit/dffa97cbd889ab208246372ce9c86e99abb27ae9)
  - [https://github.com/Mailu/Mailu/commit/ff4003d045753013470945336448dbd790cac778](https://github.com/Mailu/Mailu/commit/ff4003d045753013470945336448dbd790cac778)
  - [https://github.com/Mailu/Mailu/pull/4070](https://github.com/Mailu/Mailu/pull/4070)
  - [https://github.com/Mailu/Mailu/pull/4071](https://github.com/Mailu/Mailu/pull/4071)
  - [https://github.com/Mailu/Mailu/releases/tag/2024.06.55](https://github.com/Mailu/Mailu/releases/tag/2024.06.55)
- **Affected:** N/A

### [CVE-2026-73519](https://nvd.nist.gov/vuln/detail/CVE-2026-73519) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-08-12T22:17:17.600000+00:00
- **Last Modified:** 2026-09-24T20:32:12.967000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** WolfStack before 25.9.2 contains a hard-coded cluster-authentication secret compiled into every build and published as a constant in src/auth/mod.rs, allowing remote unauthenticated attackers to bypass authentication by supplying this value in the X-WolfStack-Secret header to the require_auth() gate without any session, API key, or user account.
- **PoC References:**
  - [https://github.com/wolfsoftwaresystemsltd/WolfStack/releases?page=7#release-v25.9.2](https://github.com/wolfsoftwaresystemsltd/WolfStack/releases?page=7#release-v25.9.2)
  - [https://github.com/wolfsoftwaresystemsltd/WolfStack/security/advisories/GHSA-r3mw-2wmq-j6jg](https://github.com/wolfsoftwaresystemsltd/WolfStack/security/advisories/GHSA-r3mw-2wmq-j6jg)
- **Affected:** WolfStack version before 25.9.2

### [CVE-2026-58197](https://nvd.nist.gov/vuln/detail/CVE-2026-58197) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-18T17:16:57.880000+00:00
- **Last Modified:** 2026-09-24T21:25:27.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** ToolHive is a utility designed to simplify the deployment and management of Model Context Protocol servers. Prior to ToolHive CLI 0.30.1 and ToolHive Studio 0.38.0, locally run MCP server containers use the default network permission profile without network isolation, permitting access to host.docker.internal while ToolHive API and MCP proxy endpoints are reachable without authentication. A malicious or compromised MCP server can use the Docker gateway to contact host-local services, other ToolHive-managed MCP proxies, or the ToolHive control plane without escaping the container. This access can expose data and logs, invoke sibling MCP tools, alter process or workload state, and disrupt services. ToolHive Studio additionally sends network_isolation as false and overrides the backend's secure isolation default. This issue is fixed in ToolHive CLI 0.30.1 and ToolHive Studio 0.38.0.
- **PoC References:**
  - [https://github.com/stacklok/toolhive-studio/commit/968182d7f3ee1e55123369e66ad88f82128119b0](https://github.com/stacklok/toolhive-studio/commit/968182d7f3ee1e55123369e66ad88f82128119b0)
  - [https://github.com/stacklok/toolhive-studio/pull/2469](https://github.com/stacklok/toolhive-studio/pull/2469)
  - [https://github.com/stacklok/toolhive-studio/releases/tag/v0.38.0](https://github.com/stacklok/toolhive-studio/releases/tag/v0.38.0)
  - [https://github.com/stacklok/toolhive/commit/d8f40cb1599b8bf66657f2dfff15bfbfc236e712](https://github.com/stacklok/toolhive/commit/d8f40cb1599b8bf66657f2dfff15bfbfc236e712)
  - [https://github.com/stacklok/toolhive/pull/5583](https://github.com/stacklok/toolhive/pull/5583)
- **Affected:** N/A

### [CVE-2026-92762](https://nvd.nist.gov/vuln/detail/CVE-2026-92762) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-16T21:17:24.930000+00:00
- **Last Modified:** 2026-09-24T21:08:55.030000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Pelican Panel versions before 1.0.0-beta35 enforce startup write permissions only through disabled form controls rather than server-side authorization checks. Attackers with startup.read permission can craft Livewire state updates to invoke afterStateUpdated callbacks and modify startup commands, docker images, and variables to execute arbitrary commands in the container.
- **PoC References:**
  - [https://github.com/pelican/panel](https://github.com/pelican/panel)
  - [https://github.com/pelican/panel/blob/fab5da496f7d837574b404e34dc42764a1d6b2c3/app/Filament/Server/Pages/Startup.php#L52-L77](https://github.com/pelican/panel/blob/fab5da496f7d837574b404e34dc42764a1d6b2c3/app/Filament/Server/Pages/Startup.php#L52-L77)
  - [https://github.com/pelican/panel/security/advisories/GHSA-4x28-f89q-2276](https://github.com/pelican/panel/security/advisories/GHSA-4x28-f89q-2276)
- **Affected:** N/A

### [CVE-2026-77560](https://nvd.nist.gov/vuln/detail/CVE-2026-77560) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-21T17:18:52.770000+00:00
- **Last Modified:** 2026-09-24T21:25:27.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Tinyauth is an authentication and authorization server. Prior to 5.1.2, Tinyauth compares forwarded hostnames case-sensitively while reverse proxies route equivalent hostnames case-insensitively, allowing an authenticated low-privilege user to bypass per-app access controls with a differently cased hostname. The lookup in internal/service/access_controls_service.go through lookupStaticACLs and GetAccessControls, and the Docker-label fallback in internal/service/docker_service.go through GetLabels, can miss the configured app and return an empty access-control object. internal/controller/proxy_controller.go proxyHandler then treats the empty user, group, OAuth, LDAP, and IP restrictions as permissive and returns an authenticated result for an app that should exclude the user. Unauthenticated users remain subject to login, and global login-time allowlists are not bypassed. This issue is fixed in version 5.1.2.
- **PoC References:**
  - [https://github.com/tinyauthapp/tinyauth/commit/80bc87188ec3aabc5104c249eaa7b997973b9275](https://github.com/tinyauthapp/tinyauth/commit/80bc87188ec3aabc5104c249eaa7b997973b9275)
  - [https://github.com/tinyauthapp/tinyauth/commit/e75605b2c534ec83525a33603e16d76baca13399](https://github.com/tinyauthapp/tinyauth/commit/e75605b2c534ec83525a33603e16d76baca13399)
  - [https://github.com/tinyauthapp/tinyauth/pull/1000](https://github.com/tinyauthapp/tinyauth/pull/1000)
  - [https://github.com/tinyauthapp/tinyauth/pull/1028](https://github.com/tinyauthapp/tinyauth/pull/1028)
  - [https://github.com/tinyauthapp/tinyauth/releases/tag/v5.1.2](https://github.com/tinyauthapp/tinyauth/releases/tag/v5.1.2)
- **Affected:** N/A

### [CVE-2026-72713](https://nvd.nist.gov/vuln/detail/CVE-2026-72713) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-08-11T18:18:23.717000+00:00
- **Last Modified:** 2026-09-24T20:43:32.537000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** XAgent contains a path traversal vulnerability in the workspace file endpoint that allows self-registered or default-credential users to read arbitrary files on the host by supplying parent-directory segments in the `file_name` form field with no path containment check.
- **PoC References:**
  - [https://github.com/OpenBMB/XAgent](https://github.com/OpenBMB/XAgent)
  - [https://github.com/OpenBMB/XAgent/commit/26f2b6edc75127af524f027c022b382967178e3a](https://github.com/OpenBMB/XAgent/commit/26f2b6edc75127af524f027c022b382967178e3a)
  - [https://github.com/OpenBMB/XAgent/issues/429](https://github.com/OpenBMB/XAgent/issues/429)
  - [https://github.com/OpenBMB/XAgent/pull/432](https://github.com/OpenBMB/XAgent/pull/432)
- **Affected:** XAgent

### [CVE-2026-78122](https://nvd.nist.gov/vuln/detail/CVE-2026-78122) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-08-22T23:16:22.923000+00:00
- **Last Modified:** 2026-09-24T20:43:32.537000+00:00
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

### [CVE-2026-92750](https://nvd.nist.gov/vuln/detail/CVE-2026-92750) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-16T21:17:23.720000+00:00
- **Last Modified:** 2026-09-24T21:04:40.340000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Harness through 3.3.0 omits access control validation in the infrastructure provider read endpoint, allowing authenticated users to retrieve provider configurations from spaces they do not belong to. Attackers can query the GET /api/v1/infraproviders endpoint with arbitrary space identifiers to expose sensitive provider metadata including Docker endpoints, TLS certificate paths, and cloud project identifiers.
- **PoC References:**
  - [https://github.com/harness/harness](https://github.com/harness/harness)
  - [https://github.com/harness/harness/blob/v3.3.0/app/api/controller/infraprovider/find.go#L25-L41](https://github.com/harness/harness/blob/v3.3.0/app/api/controller/infraprovider/find.go#L25-L41)
  - [https://github.com/harness/harness/blob/v3.3.0/app/api/controller/infraprovider/list.go#L37](https://github.com/harness/harness/blob/v3.3.0/app/api/controller/infraprovider/list.go#L37)
  - [https://github.com/harness/harness/issues/3697](https://github.com/harness/harness/issues/3697)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: facebook (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-73683](https://nvd.nist.gov/vuln/detail/CVE-2026-73683) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-08-14T22:17:11.550000+00:00
- **Last Modified:** 2026-09-24T20:06:30.133000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Laravel Socialite's Facebook provider contains an authentication bypass vulnerability that allows unauthenticated attackers to replay captured OIDC id_tokens.
- **PoC References:**
  - [https://github.com/laravel/socialite](https://github.com/laravel/socialite)
  - [https://github.com/laravel/socialite/commit/caf714f55d51ab0d914b40033d8b0f489d6219cc](https://github.com/laravel/socialite/commit/caf714f55d51ab0d914b40033d8b0f489d6219cc)
  - [https://github.com/laravel/socialite/pull/789](https://github.com/laravel/socialite/pull/789)
- **Affected:** Laravel Socialite


[[PAGE_BREAK]]

## Vendor: instagram (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-16302](https://nvd.nist.gov/vuln/detail/CVE-2026-16302) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-09-24T12:17:11.637000+00:00
- **Last Modified:** 2026-09-24T14:40:36.103000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The Spectra Legacy – Gutenberg Blocks plugin for WordPress is vulnerable to Sensitive Information Exposure in all versions up to, and including, 2.20.0.
- **Affected:** Spectra Legacy – Gutenberg Blocks plugin for WordPress version all versions up to, and including, 2.20.0


# Structured CVE Intelligence Report

**Generated:** 2026-09-23 07:22 UTC  
**Window:** Last 24 hours
**New CVEs:** 22
**Top Vendor by Count:** Microsoft (87)
**Modified CVEs:** 111

---

## Vendor: Atlassian (Total 29 | New 21 | Modified 8 | Unscored 8)

### [CVE-2026-77244](https://nvd.nist.gov/vuln/detail/CVE-2026-77244)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-09-22T18:17:17.560000+00:00
- **Last Modified:** 2026-09-22T18:17:17.560000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). A network client that can reach the MCP endpoint can invoke Atlassian tools as the operator, including read and write operations available to that account.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wrhw-j3f9-8vc6](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wrhw-j3f9-8vc6)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77254](https://nvd.nist.gov/vuln/detail/CVE-2026-77254)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-09-22T19:16:49.693000+00:00
- **Last Modified:** 2026-09-22T19:16:49.693000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, requests to the HTTP MCP endpoint without a per-user identity are allowed to reach tool handlers, which then use globally configured Jira or Confluence credentials.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-vc8m-84rp-53hx](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-vc8m-84rp-53hx)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77262](https://nvd.nist.gov/vuln/detail/CVE-2026-77262)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:50.480000+00:00
- **Last Modified:** 2026-09-22T19:16:50.480000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, confluence_upload_attachment accepts an attacker-controlled file_path and does not apply the path restriction added for the earlier download vulnerability.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-p6hp-93wp-fh6p](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-p6hp-93wp-fh6p)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77255](https://nvd.nist.gov/vuln/detail/CVE-2026-77255)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:49.850000+00:00
- **Last Modified:** 2026-09-22T19:16:49.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the Jira update_issue attachments argument is converted into local paths and routed to the attachment upload implementation without workspace validation.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-2xj6-xx86-cwwc](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-2xj6-xx86-cwwc)
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77248](https://nvd.nist.gov/vuln/detail/CVE-2026-77248)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:49.027000+00:00
- **Last Modified:** 2026-09-22T19:16:49.027000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). An unauthenticated network caller can read files available to the MCP process, upload them to an attacker-selected Jira issue or Confluence page, and retrieve the contents.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cc5h-2pwp-pvcc](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-cc5h-2pwp-pvcc)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77259](https://nvd.nist.gov/vuln/detail/CVE-2026-77259)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:50.327000+00:00
- **Last Modified:** 2026-09-22T19:16:50.327000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, confluence_upload_attachment opens a caller-selected server-local file without checking that the resolved path remains in the workspace.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6cr4-ccf3-x7h4](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6cr4-ccf3-x7h4)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77258](https://nvd.nist.gov/vuln/detail/CVE-2026-77258)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:18.193000+00:00
- **Last Modified:** 2026-09-22T18:17:18.193000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, MCP Atlassian's upload_attachment function accepts a caller-controlled file_path and opens the selected server-local file without restriction, allowing disclosure of data readable by the server process.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-93xw-j965-9mx3](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-93xw-j965-9mx3)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77246](https://nvd.nist.gov/vuln/detail/CVE-2026-77246)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:48.730000+00:00
- **Last Modified:** 2026-09-22T19:16:48.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, an HTTP transport deployment with READ_ONLY_MODE=false accepts a request without an Authorization identity and permits attacker-controlled Atlassian service headers.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wv8v-v4c5-v75j](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wv8v-v4c5-v75j)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77253](https://nvd.nist.gov/vuln/detail/CVE-2026-77253)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:49.540000+00:00
- **Last Modified:** 2026-09-22T19:16:49.540000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, Jira and Confluence attachment upload tools accept arbitrary local filesystem paths and send the selected bytes to Atlassian.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-vc25-24vv-fxxm](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-vc25-24vv-fxxm)
- **Affected:** Jira version <=0.22.0
- **Affected:** Confluence version <=0.22.0

### [CVE-2026-77261](https://nvd.nist.gov/vuln/detail/CVE-2026-77261)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:18.497000+00:00
- **Last Modified:** 2026-09-22T18:17:18.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, _make_ssrf_safe_hook is omitted from JiraFetcher and ConfluenceFetcher sessions created through the basic-auth and oauth_pat branches.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6529-c226-h328](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6529-c226-h328)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77269](https://nvd.nist.gov/vuln/detail/CVE-2026-77269)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:50.920000+00:00
- **Last Modified:** 2026-09-22T19:16:50.920000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, MCP Atlassian does not constrain source paths used by attachment uploads.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-h7wj-5v37-59r2](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-h7wj-5v37-59r2)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77252](https://nvd.nist.gov/vuln/detail/CVE-2026-77252)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:18.047000+00:00
- **Last Modified:** 2026-09-22T18:17:18.047000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, caller-supplied projects_filter and spaces_filter arguments can replace administrator-configured allowlists, allowing a caller to search projects or spaces outside the intended boundary.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-rqwg-9346-fjjv](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-rqwg-9346-fjjv)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77265](https://nvd.nist.gov/vuln/detail/CVE-2026-77265)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:18.647000+00:00
- **Last Modified:** 2026-09-22T18:17:18.647000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). An unauthenticated caller can use a DNS-rebinding hostname that returns a public address during validation and an internal address during connection, causing requests to internal or metadata services.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-49xv-9743-pw8w](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-49xv-9743-pw8w)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77268](https://nvd.nist.gov/vuln/detail/CVE-2026-77268)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:50.773000+00:00
- **Last Modified:** 2026-09-22T19:16:50.773000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the OAuth fallback token directory and JSON file are created without explicit owner-only modes, allowing local users or processes with access to read access and refresh tokens and reuse the associated Atlassian session.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-4596-2p6p-28cv](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-4596-2p6p-28cv)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77272](https://nvd.nist.gov/vuln/detail/CVE-2026-77272)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:51.177000+00:00
- **Last Modified:** 2026-09-22T19:16:51.177000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A crafted authorization callback can inject markup or script that executes in the browser of a user completing the OAuth flow.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-g2r2-3j32-j27x](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-g2r2-3j32-j27x)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77257](https://nvd.nist.gov/vuln/detail/CVE-2026-77257)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T19:16:50.163000+00:00
- **Last Modified:** 2026-09-22T19:16:50.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, HTTP-exposed Jira and Confluence upload tools pass a caller-provided file_path to local file operations without restricting it to the workspace.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-mrq8-fv7v-hhjg](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-mrq8-fv7v-hhjg)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77247](https://nvd.nist.gov/vuln/detail/CVE-2026-77247)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T19:16:48.877000+00:00
- **Last Modified:** 2026-09-22T19:16:48.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, Jira and Confluence upload tools interpret caller-controlled path arguments on the MCP server and open those files before sending them as attachments.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f6pj-qv47-g96w](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f6pj-qv47-g96w)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77271](https://nvd.nist.gov/vuln/detail/CVE-2026-77271)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T18:17:19.107000+00:00
- **Last Modified:** 2026-09-22T18:17:19.107000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, validate_safe_path defaults its base directory to os.getcwd(), and affected Confluence attachment call sites omit base_dir, allowing attacker-selected writes within the working directory.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6vmq-24h2-pj7j](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6vmq-24h2-pj7j)
- **Affected:** Confluence version <=0.22.0

### [CVE-2026-77267](https://nvd.nist.gov/vuln/detail/CVE-2026-77267)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T18:17:18.803000+00:00
- **Last Modified:** 2026-09-22T18:17:18.803000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, MCP Atlassian server processes X-Atlassian-Jira-Url and X-Atlassian-Confluence-Url headers without validation, allowing SSRF.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5wf4-jqxh-8gm3](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5wf4-jqxh-8gm3)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77260](https://nvd.nist.gov/vuln/detail/CVE-2026-77260)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T18:17:18.347000+00:00
- **Last Modified:** 2026-09-22T18:17:18.347000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, MCP Atlassian's Confluence and Jira upload_attachment implementations accept an unconstrained file_path, allowing a permitted MCP caller to upload sensitive host files.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f4p7-qx46-wc5j](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f4p7-qx46-wc5j)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77251](https://nvd.nist.gov/vuln/detail/CVE-2026-77251)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T18:17:17.883000+00:00
- **Last Modified:** 2026-09-22T18:17:17.883000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, Jira search accepts a forbidden project clause because it checks only for the presence of project syntax, Confluence search uses an incomplete case-sensitive space check, and Jira board APIs omit project-filter enforcement.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-w66g-j6c4-hcfc](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-w66g-j6c4-hcfc)
- **Affected:** Jira version <=0.22.0
- **Affected:** Confluence version <=0.22.0

### [CVE-2026-77243](https://nvd.nist.gov/vuln/detail/CVE-2026-77243) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:17.410000+00:00
- **Last Modified:** 2026-09-22T19:16:48.617000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, a client can directly invoke excluded read, write, or delete tools despite the operator's configured least-privilege restrictions.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-3r68-hf9h-887v](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-3r68-hf9h-887v)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77242](https://nvd.nist.gov/vuln/detail/CVE-2026-77242) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:16.430000+00:00
- **Last Modified:** 2026-09-22T19:16:48.503000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability exists in MCP Atlassian prior to 0.22.0 that allows unauthenticated access to internal or metadata endpoints.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-72fm-whvq-jghf](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-72fm-whvq-jghf)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77266](https://nvd.nist.gov/vuln/detail/CVE-2026-77266) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:50.627000+00:00
- **Last Modified:** 2026-09-22T20:17:08.080000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, upload_attachment accepts absolute paths and traversal sequences without constraining the resolved path to the server workspace.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-mfv2-4wvm-9pgp](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-mfv2-4wvm-9pgp)
- **Affected:** Confluence version <=0.22.0
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77270](https://nvd.nist.gov/vuln/detail/CVE-2026-77270) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:18.947000+00:00
- **Last Modified:** 2026-09-22T19:16:51.067000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, MCP Atlassian treats caller-controlled file_path values as trusted server-local paths, allowing an MCP caller with upload access to disclose any file readable by the server process.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f26r-j276-ggg4](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f26r-j276-ggg4)
- **Affected:** Confluence
- **Affected:** Jira

### [CVE-2026-77250](https://nvd.nist.gov/vuln/detail/CVE-2026-77250) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:17.720000+00:00
- **Last Modified:** 2026-09-22T19:16:49.427000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, OAuthConfig writes a plaintext fallback file containing access and refresh tokens under the user's .mcp-atlassian directory using process-default permissions.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-g5xv-mhgm-v5f6](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-g5xv-mhgm-v5f6)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77249](https://nvd.nist.gov/vuln/detail/CVE-2026-77249) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:49.183000+00:00
- **Last Modified:** 2026-09-22T20:17:07.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, JiraUserMixin._lookup_user_by_permissions uses the module-level requests.get function instead of the fetcher's protected session.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-v9m3-wfh8-5646](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-v9m3-wfh8-5646)
- **Affected:** Jira version <=0.22.0

### [CVE-2026-77256](https://nvd.nist.gov/vuln/detail/CVE-2026-77256) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T19:16:50.007000+00:00
- **Last Modified:** 2026-09-22T20:17:07.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the plaintext OAuth fallback file containing refresh and access tokens is written with permissions inherited from the process umask.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-76pr-5669-3xf5](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-76pr-5669-3xf5)
- **Affected:** MCP Atlassian version <=0.22.0

### [CVE-2026-77274](https://nvd.nist.gov/vuln/detail/CVE-2026-77274) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T18:17:19.253000+00:00
- **Last Modified:** 2026-09-22T19:16:51.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, validate_url_for_ssrf has a backslash authority confusion because it interprets the authority differently from the Requests connection layer in the header-based Jira and Confluence URL authentication flow.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-hgcf-4mq8-5266](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-hgcf-4mq8-5266)
- **Affected:** MCP Atlassian version <=0.22.0


[[PAGE_BREAK]]

## Vendor: Cisco (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-20282](https://nvd.nist.gov/vuln/detail/CVE-2026-20282) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **Published:** 2026-09-16T21:17:08.837000+00:00
- **Last Modified:** 2026-09-22T21:17:30.440000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco ISE could allow an authenticated, remote attacker to obtain write access on the underlying operating system of an affected device. This is due to insufficient validation of user-supplied input.
- **Affected:** ISE

### [CVE-2026-20235](https://nvd.nist.gov/vuln/detail/CVE-2026-20235) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **Published:** 2026-09-16T21:17:08.060000+00:00
- **Last Modified:** 2026-09-22T21:17:30.283000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the API of Cisco Identity Services Engine (ISE) allows an authenticated, remote attacker to view sensitive information on an affected device.
- **Affected:** Identity Services Engine (ISE)


[[PAGE_BREAK]]

## Vendor: Dell (Total 5 | New 0 | Modified 5 | Unscored 0)

### [CVE-2026-49811](https://nvd.nist.gov/vuln/detail/CVE-2026-49811) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-09-21T20:17:25.660000+00:00
- **Last Modified:** 2026-09-22T19:08:49.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Command | Monitor (DCM), versions prior to 10.13.2, contain an Incorrect Permission Assignment for Critical Resource vulnerability.
- **Affected:** Dell Command | Monitor (DCM) version prior to 10.13.2

### [CVE-2026-49810](https://nvd.nist.gov/vuln/detail/CVE-2026-49810) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-21T19:17:06.523000+00:00
- **Last Modified:** 2026-09-22T19:08:49.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Command Powershell Provider (DCPP), versions prior to 2.10.2 contain an Insertion of Sensitive Information into Log File vulnerability.
- **Affected:** Dell Command Powershell Provider (DCPP) version prior to 2.10.2

### [CVE-2026-81469](https://nvd.nist.gov/vuln/detail/CVE-2026-81469) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-21T20:17:33.130000+00:00
- **Last Modified:** 2026-09-22T19:08:49.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Inventory Collector Client contains an Unquoted Search Path or Element vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Code execution and Elevation of Privileges.
- **Affected:** Dell Inventory Collector Client version <15.0.0

### [CVE-2026-82163](https://nvd.nist.gov/vuln/detail/CVE-2026-82163) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-21T19:17:11.580000+00:00
- **Last Modified:** 2026-09-22T19:08:49.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Command | Intel vPro Out of Band contains an Incorrect Default Permissions vulnerability.
- **Affected:** Dell Command | Intel vPro Out of Band version prior to 4.7.2

### [CVE-2026-82165](https://nvd.nist.gov/vuln/detail/CVE-2026-82165) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-21T19:17:12.617000+00:00
- **Last Modified:** 2026-09-22T19:08:49.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Command | Integration Suite for System Center contains an Incorrect Default Permissions vulnerability.
- **Affected:** Dell Command | Integration Suite for System Center version prior to 6.7.2


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-84388](https://nvd.nist.gov/vuln/detail/CVE-2026-84388) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **Published:** 2026-09-22T15:17:18.950000+00:00
- **Last Modified:** 2026-09-22T19:09:58.680000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Fortinet's FortiPAM Chrome Extension allows attackers to disclose information via a remote, unauthenticated attack.
- **Affected:** FortiPAM Chrome Extension version 8.0 all versions
- **Affected:** FortiPAM Chrome Extension version 7.4 all versions


[[PAGE_BREAK]]

## Vendor: HP (Total 1 | New 0 | Modified 1 | Unscored 1)

### [CVE-2026-19915](https://nvd.nist.gov/vuln/detail/CVE-2026-19915) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T15:17:09.750000+00:00
- **Last Modified:** 2026-09-23T04:17:42.047000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A potential security vulnerability has been identified in the HP Support Assistant for versions prior to 9.55.10.0.
- **Affected:** HP Support Assistant version prior to 9.55.10.0


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 87 | New 1 | Modified 86 | Unscored 3)

### [CVE-2026-75511](https://nvd.nist.gov/vuln/detail/CVE-2026-75511)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T16:17:54.110000+00:00
- **Last Modified:** 2026-09-22T16:17:54.110000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Novu accepts chat webhook URLs from subscriber credentials.webhookUrl, channel endpoint endpoint.url, event payload.webhookUrl, and event overrides.webhookUrl without proper validation, allowing an authenticated user to supply an internal or otherwise restricted destination.
- **PoC References:**
  - [https://github.com/novuhq/novu/commit/dabfd66457c0b98ad46a8186e69f74f570a990c2](https://github.com/novuhq/novu/commit/dabfd66457c0b98ad46a8186e69f74f570a990c2)
  - [https://github.com/novuhq/novu/pull/11455](https://github.com/novuhq/novu/pull/11455)
  - [https://github.com/novuhq/novu/releases/tag/v3.18.0](https://github.com/novuhq/novu/releases/tag/v3.18.0)
  - [https://github.com/novuhq/novu/security/advisories/GHSA-pg9q-8v57-hqph](https://github.com/novuhq/novu/security/advisories/GHSA-pg9q-8v57-hqph)
- **Affected:** Novu version <=3.18.0

### [CVE-2026-69768](https://nvd.nist.gov/vuln/detail/CVE-2026-69768) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:47.970000+00:00
- **Last Modified:** 2026-09-22T19:58:59.153000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows RNDIS allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows RNDIS

### [CVE-2026-69769](https://nvd.nist.gov/vuln/detail/CVE-2026-69769) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:48.147000+00:00
- **Last Modified:** 2026-09-22T19:54:49.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows HTTP Print Provider allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows HTTP Print Provider

### [CVE-2026-69715](https://nvd.nist.gov/vuln/detail/CVE-2026-69715) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:43.520000+00:00
- **Last Modified:** 2026-09-22T18:55:56.863000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An out-of-bounds read vulnerability in Windows Direct Show allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Direct Show

### [CVE-2026-69730](https://nvd.nist.gov/vuln/detail/CVE-2026-69730) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:45.140000+00:00
- **Last Modified:** 2026-09-22T17:18:49.767000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DNS allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows DNS

### [CVE-2026-69641](https://nvd.nist.gov/vuln/detail/CVE-2026-69641) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:36.313000+00:00
- **Last Modified:** 2026-09-22T12:23:27.440000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Microsoft Exchange Server allows an authorized attacker to elevate privileges over a network.
- **Affected:** Exchange Server

### [CVE-2026-69729](https://nvd.nist.gov/vuln/detail/CVE-2026-69729) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:45.010000+00:00
- **Last Modified:** 2026-09-22T20:05:59.300000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Credential Providers allows an authorized attacker to execute code over a network.
- **Affected:** Windows Credential Providers

### [CVE-2026-69740](https://nvd.nist.gov/vuln/detail/CVE-2026-69740) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:46.243000+00:00
- **Last Modified:** 2026-09-22T20:03:29.917000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability in Windows Hello allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Hello

### [CVE-2026-69772](https://nvd.nist.gov/vuln/detail/CVE-2026-69772) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:48.623000+00:00
- **Last Modified:** 2026-09-22T19:53:46.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Network File System allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Network File System

### [CVE-2026-69784](https://nvd.nist.gov/vuln/detail/CVE-2026-69784) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:49.840000+00:00
- **Last Modified:** 2026-09-22T19:51:24.007000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability in Windows Hello allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Hello

### [CVE-2026-69649](https://nvd.nist.gov/vuln/detail/CVE-2026-69649) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:38.087000+00:00
- **Last Modified:** 2026-09-22T19:19:01.567000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Raw Image Extension allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Raw Image Extension

### [CVE-2026-69712](https://nvd.nist.gov/vuln/detail/CVE-2026-69712) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:43.030000+00:00
- **Last Modified:** 2026-09-22T19:07:09.183000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Key Distribution Center allows an authorized attacker to execute code over a network.
- **Affected:** Windows Key Distribution Center

### [CVE-2026-69676](https://nvd.nist.gov/vuln/detail/CVE-2026-69676) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:39.143000+00:00
- **Last Modified:** 2026-09-22T17:57:39.510000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authentication bypass by capture-replay in Windows Kerberos allows an authorized attacker to execute code over a network.
- **Affected:** Windows Kerberos

### [CVE-2026-71352](https://nvd.nist.gov/vuln/detail/CVE-2026-71352) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:15.690000+00:00
- **Last Modified:** 2026-09-22T16:56:22.027000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An integer underflow vulnerability in the Windows Remote Access Connection Manager allows an authorized attacker to execute code over a network.
- **Affected:** Windows Remote Access Connection Manager

### [CVE-2026-78463](https://nvd.nist.gov/vuln/detail/CVE-2026-78463) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:44.800000+00:00
- **Last Modified:** 2026-09-22T13:29:42.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** Remote Desktop Client

### [CVE-2026-80074](https://nvd.nist.gov/vuln/detail/CVE-2026-80074) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:49.313000+00:00
- **Last Modified:** 2026-09-22T13:29:06.113000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-80077](https://nvd.nist.gov/vuln/detail/CVE-2026-80077) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:49.860000+00:00
- **Last Modified:** 2026-09-22T13:20:12.967000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-72940](https://nvd.nist.gov/vuln/detail/CVE-2026-72940) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:18.960000+00:00
- **Last Modified:** 2026-09-22T11:49:47.797000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Schannel allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Schannel

### [CVE-2026-65660](https://nvd.nist.gov/vuln/detail/CVE-2026-65660) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-08-11T17:18:54.080000+00:00
- **Last Modified:** 2026-08-27T20:18:23.033000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** Office SharePoint

### [CVE-2026-69732](https://nvd.nist.gov/vuln/detail/CVE-2026-69732) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:45.477000+00:00
- **Last Modified:** 2026-09-22T20:05:11.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Link Layer Topology Discovery Protocol allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Link Layer Topology Discovery Protocol

### [CVE-2026-69782](https://nvd.nist.gov/vuln/detail/CVE-2026-69782) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:49.687000+00:00
- **Last Modified:** 2026-09-22T19:52:02.400000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition in the DNS Server allows an unauthorized attacker to execute code over a network.
- **Affected:** DNS Server

### [CVE-2026-69786](https://nvd.nist.gov/vuln/detail/CVE-2026-69786) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:50.150000+00:00
- **Last Modified:** 2026-09-22T19:48:57.387000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Text Shaping allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows Text Shaping

### [CVE-2026-88097](https://nvd.nist.gov/vuln/detail/CVE-2026-88097) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-18T21:18:45.913000+00:00
- **Last Modified:** 2026-09-22T19:32:25.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges locally.
- **Affected:** Edge version (Chromium-based)

### [CVE-2026-69680](https://nvd.nist.gov/vuln/detail/CVE-2026-69680) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:39.613000+00:00
- **Last Modified:** 2026-09-22T17:17:09.770000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Origin validation error in Windows DNS allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** Windows DNS

### [CVE-2026-72981](https://nvd.nist.gov/vuln/detail/CVE-2026-72981) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:24.670000+00:00
- **Last Modified:** 2026-09-22T13:54:58.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in IP Helper allows an unauthorized attacker to execute code over a network.
- **Affected:** IP Helper

### [CVE-2026-78449](https://nvd.nist.gov/vuln/detail/CVE-2026-78449) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:42.973000+00:00
- **Last Modified:** 2026-09-22T13:47:07.810000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Reliable Multicast Transport Driver (RMCAST) allows an unauthorized attacker to execute code over a network.
- **Affected:** Reliable Multicast Transport Driver (RMCAST)

### [CVE-2026-72936](https://nvd.nist.gov/vuln/detail/CVE-2026-72936) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:18.347000+00:00
- **Last Modified:** 2026-09-22T13:02:51.360000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows SMB Client allows an unauthorized attacker to execute code over a network.
- **Affected:** Windows SMB Client

### [CVE-2026-69762](https://nvd.nist.gov/vuln/detail/CVE-2026-69762) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:47.570000+00:00
- **Last Modified:** 2026-09-22T20:01:48.733000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Win32K

### [CVE-2026-69681](https://nvd.nist.gov/vuln/detail/CVE-2026-69681) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:39.763000+00:00
- **Last Modified:** 2026-09-22T19:12:54.530000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Virtual Hard Disk (VHD) Miniport Driver allows an authorized attacker to elevate privileges over a network.
- **Affected:** Virtual Hard Disk (VHD) Miniport Driver

### [CVE-2026-69714](https://nvd.nist.gov/vuln/detail/CVE-2026-69714) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:43.340000+00:00
- **Last Modified:** 2026-09-22T18:57:06.767000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Device Association Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Device Association Service

### [CVE-2026-69717](https://nvd.nist.gov/vuln/detail/CVE-2026-69717) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:43.823000+00:00
- **Last Modified:** 2026-09-22T17:01:56.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Group Policy allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69689](https://nvd.nist.gov/vuln/detail/CVE-2026-69689) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:41.050000+00:00
- **Last Modified:** 2026-09-22T15:34:18.543000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Win32K

### [CVE-2026-69725](https://nvd.nist.gov/vuln/detail/CVE-2026-69725) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:44.720000+00:00
- **Last Modified:** 2026-09-22T20:06:47.237000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A double free vulnerability exists in Windows Hello, allowing a local attacker to elevate privileges.
- **Affected:** Windows Hello

### [CVE-2026-69731](https://nvd.nist.gov/vuln/detail/CVE-2026-69731) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:45.293000+00:00
- **Last Modified:** 2026-09-22T20:05:24.907000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in HID class driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69758](https://nvd.nist.gov/vuln/detail/CVE-2026-69758) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:46.917000+00:00
- **Last Modified:** 2026-09-22T20:02:26.443000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Universal Disk Format File System Driver (UDFS)

### [CVE-2026-69785](https://nvd.nist.gov/vuln/detail/CVE-2026-69785) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:49.967000+00:00
- **Last Modified:** 2026-09-22T19:50:54.587000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted search path in Windows Smart Card allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Smart Card

### [CVE-2026-69790](https://nvd.nist.gov/vuln/detail/CVE-2026-69790) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:50.493000+00:00
- **Last Modified:** 2026-09-22T19:48:05.433000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Credential Providers allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Credential Providers

### [CVE-2026-83598](https://nvd.nist.gov/vuln/detail/CVE-2026-83598) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-22T17:17:25.807000+00:00
- **Last Modified:** 2026-09-22T18:17:22.333000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Netdata's Windows Agent MSI repair allows commands to run with SYSTEM privileges due to a PowerShell profile loading issue.
- **PoC References:**
  - [https://github.com/netdata/netdata/commit/d762782697623a98b51b4e41f7fe2d12404f0662](https://github.com/netdata/netdata/commit/d762782697623a98b51b4e41f7fe2d12404f0662)
  - [https://github.com/netdata/netdata/pull/22751](https://github.com/netdata/netdata/pull/22751)
  - [https://github.com/netdata/netdata/releases/tag/v2.10.4](https://github.com/netdata/netdata/releases/tag/v2.10.4)
  - [https://github.com/netdata/netdata/security/advisories/GHSA-8hxv-2mg6-ggw5](https://github.com/netdata/netdata/security/advisories/GHSA-8hxv-2mg6-ggw5)
- **Affected:** Netdata version 2.0.0
- **Affected:** Netdata version 2.10.4

### [CVE-2026-71345](https://nvd.nist.gov/vuln/detail/CVE-2026-71345) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:14.583000+00:00
- **Last Modified:** 2026-09-22T17:15:06.957000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An out-of-bounds write vulnerability exists in Windows Spaceport.sys, allowing an authorized attacker to execute code locally.
- **Affected:** Windows Spaceport.sys

### [CVE-2026-69720](https://nvd.nist.gov/vuln/detail/CVE-2026-69720) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:44.137000+00:00
- **Last Modified:** 2026-09-22T16:53:15.520000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows MIDI Service Module allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows MIDI Service Module

### [CVE-2026-69685](https://nvd.nist.gov/vuln/detail/CVE-2026-69685) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:40.387000+00:00
- **Last Modified:** 2026-09-22T15:39:02.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kerberos allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Kerberos

### [CVE-2026-69691](https://nvd.nist.gov/vuln/detail/CVE-2026-69691) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:41.320000+00:00
- **Last Modified:** 2026-09-22T15:24:03.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Spaceport.sys

### [CVE-2026-72929](https://nvd.nist.gov/vuln/detail/CVE-2026-72929) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:17.257000+00:00
- **Last Modified:** 2026-09-22T15:08:49.880000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper validation of integrity check value in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Installer

### [CVE-2026-72946](https://nvd.nist.gov/vuln/detail/CVE-2026-72946) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:19.893000+00:00
- **Last Modified:** 2026-09-22T13:56:23.913000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Storage Port Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69793](https://nvd.nist.gov/vuln/detail/CVE-2026-69793) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:50.973000+00:00
- **Last Modified:** 2026-09-22T19:45:40.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper validation of consistency within input in Windows TCP/IP allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** Windows TCP/IP

### [CVE-2026-69710](https://nvd.nist.gov/vuln/detail/CVE-2026-69710) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:42.730000+00:00
- **Last Modified:** 2026-09-22T19:10:21.507000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition in Windows Hello allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Hello

### [CVE-2026-69760](https://nvd.nist.gov/vuln/detail/CVE-2026-69760) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:47.227000+00:00
- **Last Modified:** 2026-09-22T17:56:18.677000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Kerberos allows an unauthorized attacker to deny service over a network.
- **Affected:** Windows Kerberos

### [CVE-2026-69744](https://nvd.nist.gov/vuln/detail/CVE-2026-69744) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:46.630000+00:00
- **Last Modified:** 2026-09-22T17:34:42.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Kerberos allows an unauthorized attacker to deny service over a network.
- **Affected:** Windows Kerberos

### [CVE-2026-69631](https://nvd.nist.gov/vuln/detail/CVE-2026-69631) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:35.593000+00:00
- **Last Modified:** 2026-09-22T17:16:28.977000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows DNS allows an unauthorized attacker to deny service over a network.
- **Affected:** Windows DNS

### [CVE-2026-72932](https://nvd.nist.gov/vuln/detail/CVE-2026-72932) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:17.803000+00:00
- **Last Modified:** 2026-09-22T13:54:35.887000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Message Queuing Queue Manager allows an unauthorized attacker to disclose information over a network.
- **Affected:** Windows Message Queuing Queue Manager

### [CVE-2026-69757](https://nvd.nist.gov/vuln/detail/CVE-2026-69757) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:46.760000+00:00
- **Last Modified:** 2026-09-22T20:03:02.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows TCP/IP stack, allowing an authenticated attacker to gain elevated privileges.
- **Affected:** Windows TCP/IP

### [CVE-2026-69761](https://nvd.nist.gov/vuln/detail/CVE-2026-69761) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:47.390000+00:00
- **Last Modified:** 2026-09-22T20:02:07.343000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows TCP/IP allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows TCP/IP

### [CVE-2026-69775](https://nvd.nist.gov/vuln/detail/CVE-2026-69775) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:48.980000+00:00
- **Last Modified:** 2026-09-22T19:53:05.127000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows DWM Core Library, allowing an authorized attacker to elevate privileges over a network.
- **Affected:** Windows DWM Core Library

### [CVE-2026-69706](https://nvd.nist.gov/vuln/detail/CVE-2026-69706) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:42.037000+00:00
- **Last Modified:** 2026-09-22T19:12:00.773000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Win32K

### [CVE-2026-69688](https://nvd.nist.gov/vuln/detail/CVE-2026-69688) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:40.870000+00:00
- **Last Modified:** 2026-09-22T15:37:46.420000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges over a network.
- **Affected:** Windows Encrypting File System (EFS)

### [CVE-2026-69735](https://nvd.nist.gov/vuln/detail/CVE-2026-69735) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:45.790000+00:00
- **Last Modified:** 2026-09-22T20:04:03.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Broadcast DVR User Service, allowing a local attacker to elevate privileges.
- **Affected:** N/A

### [CVE-2026-69779](https://nvd.nist.gov/vuln/detail/CVE-2026-69779) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:49.377000+00:00
- **Last Modified:** 2026-09-22T19:52:32.653000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Win32K

### [CVE-2026-69791](https://nvd.nist.gov/vuln/detail/CVE-2026-69791) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:50.647000+00:00
- **Last Modified:** 2026-09-22T19:47:25.673000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Device Association Service, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Device Association Service

### [CVE-2026-69652](https://nvd.nist.gov/vuln/detail/CVE-2026-69652) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:38.213000+00:00
- **Last Modified:** 2026-09-22T19:15:42.937000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Win32K component, which could allow an attacker to elevate privileges locally.
- **Affected:** Windows Win32K

### [CVE-2026-69654](https://nvd.nist.gov/vuln/detail/CVE-2026-69654) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:38.380000+00:00
- **Last Modified:** 2026-09-22T19:14:41.023000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Accounts Control, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Accounts Control

### [CVE-2026-69708](https://nvd.nist.gov/vuln/detail/CVE-2026-69708) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:42.400000+00:00
- **Last Modified:** 2026-09-22T19:11:11.530000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability in the Windows Web Platform Storage allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Web Platform Storage

### [CVE-2026-69711](https://nvd.nist.gov/vuln/detail/CVE-2026-69711) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:42.860000+00:00
- **Last Modified:** 2026-09-22T19:08:24.260000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Device Association Service, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Device Association Service

### [CVE-2026-71351](https://nvd.nist.gov/vuln/detail/CVE-2026-71351) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:15.477000+00:00
- **Last Modified:** 2026-09-22T17:02:52.893000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A double free vulnerability exists in the Windows Routing and Remote Access Service, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Routing and Remote Access Service (RRAS)

### [CVE-2026-71353](https://nvd.nist.gov/vuln/detail/CVE-2026-71353) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:16.093000+00:00
- **Last Modified:** 2026-09-22T16:49:23.683000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A double free vulnerability exists in the Windows Routing and Remote Access Service, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Routing and Remote Access Service (RRAS)

### [CVE-2026-72926](https://nvd.nist.gov/vuln/detail/CVE-2026-72926) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:16.640000+00:00
- **Last Modified:** 2026-09-22T16:41:12.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Internet Connection Sharing (ICS) component, allowing a local attacker to elevate privileges.
- **Affected:** Windows Internet Connection Sharing (ICS)

### [CVE-2026-69682](https://nvd.nist.gov/vuln/detail/CVE-2026-69682) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:39.947000+00:00
- **Last Modified:** 2026-09-22T15:39:50.970000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Host Guardian Service, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Host Guardian Service

### [CVE-2026-69692](https://nvd.nist.gov/vuln/detail/CVE-2026-69692) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:41.490000+00:00
- **Last Modified:** 2026-09-22T15:14:18.777000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Audio Service, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Audio Service

### [CVE-2026-69693](https://nvd.nist.gov/vuln/detail/CVE-2026-69693) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:41.697000+00:00
- **Last Modified:** 2026-09-22T15:11:38.127000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability exists in the Windows Device Association Broker service, allowing an authorized attacker to elevate privileges locally.
- **Affected:** Windows Device Association Broker service

### [CVE-2026-72930](https://nvd.nist.gov/vuln/detail/CVE-2026-72930) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:17.423000+00:00
- **Last Modified:** 2026-09-22T14:30:06.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Secure Socket Tunneling Protocol (SSTP) allows an authorized attacker to execute code locally.
- **Affected:** Windows Secure Socket Tunneling Protocol (SSTP)

### [CVE-2026-69694](https://nvd.nist.gov/vuln/detail/CVE-2026-69694) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:41.870000+00:00
- **Last Modified:** 2026-09-22T14:02:37.070000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Windows IP Address Management (IPAM) Service allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows IP Address Management (IPAM) Service

### [CVE-2026-71349](https://nvd.nist.gov/vuln/detail/CVE-2026-71349) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:14.977000+00:00
- **Last Modified:** 2026-09-22T17:14:24.983000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** Windows Spaceport.sys

### [CVE-2026-71350](https://nvd.nist.gov/vuln/detail/CVE-2026-71350) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:15.180000+00:00
- **Last Modified:** 2026-09-22T17:13:32.037000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an unauthorized attacker to execute code with a physical attack.
- **Affected:** Windows Spaceport.sys

### [CVE-2026-72935](https://nvd.nist.gov/vuln/detail/CVE-2026-72935) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:18.167000+00:00
- **Last Modified:** 2026-09-22T13:35:24.187000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An out-of-bounds read vulnerability in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows NTFS

### [CVE-2026-72939](https://nvd.nist.gov/vuln/detail/CVE-2026-72939) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:18.780000+00:00
- **Last Modified:** 2026-09-22T12:29:22.893000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A null pointer dereference vulnerability exists in the Windows Routing and Remote Access Service, allowing an authorized attacker to deny service over a network.
- **Affected:** Windows Routing and Remote Access Service

### [CVE-2026-72978](https://nvd.nist.gov/vuln/detail/CVE-2026-72978) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:24.130000+00:00
- **Last Modified:** 2026-09-22T13:55:49.667000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An attacker can deny service over a network by allocating resources without limits or throttling in AD FS.
- **Affected:** Active Directory Federation Services (AD FS)

### [CVE-2026-69794](https://nvd.nist.gov/vuln/detail/CVE-2026-69794) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:51.153000+00:00
- **Last Modified:** 2026-09-22T19:44:33.557000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A buffer over-read vulnerability in the Windows Encrypting File System (EFS) allows an authorized attacker to disclose information locally.
- **Affected:** Windows Encrypting File System (EFS)

### [CVE-2026-69674](https://nvd.nist.gov/vuln/detail/CVE-2026-69674) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:38.990000+00:00
- **Last Modified:** 2026-09-22T19:13:50.700000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Modern Device Management (MDM) allows an authorized attacker to bypass a security feature locally.
- **Affected:** Windows MDM

### [CVE-2026-69770](https://nvd.nist.gov/vuln/detail/CVE-2026-69770) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:48.327000+00:00
- **Last Modified:** 2026-09-22T17:57:06.103000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Spaceport.sys allows an authorized attacker to disclose information locally.
- **Affected:** Windows

### [CVE-2026-69741](https://nvd.nist.gov/vuln/detail/CVE-2026-69741) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:46.367000+00:00
- **Last Modified:** 2026-09-22T17:34:20.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An out-of-bounds read vulnerability exists in Windows Spaceport.sys, allowing an authorized attacker to disclose information locally.
- **Affected:** Windows Spaceport.sys

### [CVE-2026-69684](https://nvd.nist.gov/vuln/detail/CVE-2026-69684) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:40.217000+00:00
- **Last Modified:** 2026-09-22T17:22:35.223000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Generation of error message containing sensitive information in Windows Error Reporting allows an authorized attacker to disclose information locally.
- **Affected:** Windows Error Reporting

### [CVE-2026-69672](https://nvd.nist.gov/vuln/detail/CVE-2026-69672) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:38.843000+00:00
- **Last Modified:** 2026-09-22T17:15:40.077000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows DNS allows an authorized attacker to disclose information locally.
- **Affected:** Windows DNS

### [CVE-2026-69771](https://nvd.nist.gov/vuln/detail/CVE-2026-69771) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:48.497000+00:00
- **Last Modified:** 2026-09-22T19:54:20.060000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access in Windows Container Manager Service allows an authorized attacker to bypass a security feature locally.
- **Affected:** Windows Container Manager Service

### [CVE-2026-69792](https://nvd.nist.gov/vuln/detail/CVE-2026-69792) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:50.807000+00:00
- **Last Modified:** 2026-09-22T19:46:23.917000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition in Windows Win32K allows an authorized attacker to bypass a security feature locally.
- **Affected:** Windows Win32K

### [CVE-2026-72931](https://nvd.nist.gov/vuln/detail/CVE-2026-72931) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:20:17.613000+00:00
- **Last Modified:** 2026-09-22T14:14:41.280000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing release of resource after effective lifetime in Windows Secure Socket Tunneling Protocol (SSTP) allows an authorized attacker to deny service locally.
- **Affected:** Windows Secure Socket Tunneling Protocol (SSTP)

### [CVE-2026-69713](https://nvd.nist.gov/vuln/detail/CVE-2026-69713) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:43.170000+00:00
- **Last Modified:** 2026-09-22T19:05:22.827000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An authorized attacker can bypass a security feature in Windows Secure Boot due to a dependency on a vulnerable third-party component.
- **Affected:** N/A

### [CVE-2026-32996](https://nvd.nist.gov/vuln/detail/CVE-2026-32996) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-05-28T05:16:35.637000+00:00
- **Last Modified:** 2026-09-23T04:17:43.927000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** This vulnerability in Veeam Agent for Microsoft Windows allows for Local Privilege Escalation.
- **Affected:** Veeam Agent for Microsoft Windows

### [CVE-2026-92254](https://nvd.nist.gov/vuln/detail/CVE-2026-92254) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-20T13:17:46.390000+00:00
- **Last Modified:** 2026-09-22T19:41:38.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing Authorization in the IOCTL handlers of the wsd kd.sys kernel drivers allows local attackers to delete arbitrary files with SYSTEM privileges.
- **Affected:** wsdkd.sys version 1.3.0.0
- **Affected:** wsdkd.sys version earlier


[[PAGE_BREAK]]

## Vendor: Swift (Total 3 | New 0 | Modified 3 | Unscored 0)

### [CVE-2026-14504](https://nvd.nist.gov/vuln/detail/CVE-2026-14504) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-07-14T16:16:45.423000+00:00
- **Last Modified:** 2026-09-22T17:28:36.823000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An authorization bypass in Nexus Repository 3's component upload API allowed a user with only read/browse privileges on a Swift, Terraform, or Conda hosted repository to upload arbitrary artifacts, bypassing the intended write-permission check.
- **Affected:** Nexus Repository 3

### [CVE-2025-36147](https://nvd.nist.gov/vuln/detail/CVE-2025-36147) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **Published:** 2026-09-18T16:17:03.060000+00:00
- **Last Modified:** 2026-09-22T17:17:22.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** IBM Financial Transaction Manager for SWIFT Services for Multiplatforms is vulnerable to cross-site scripting, allowing an unauthenticated attacker to embed arbitrary JavaScript code in the Web UI.
- **Affected:** Financial Transaction Manager for SWIFT Services for Multiplatforms version 3.2.4.0 through 3.2.4.16

### [CVE-2026-81881](https://nvd.nist.gov/vuln/detail/CVE-2026-81881) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **Published:** 2026-09-22T16:18:02.910000+00:00
- **Last Modified:** 2026-09-22T18:17:20.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** radare2's Mach-O Swift field-metadata parser was vulnerable to a relative Swift field pointer that could be lower than the field-metadata section base, allowing incorrect metadata processing or process termination.
- **PoC References:**
  - [https://github.com/radareorg/radare2/commit/1da6e782df220edf56138ef5fe4f33745b04db74](https://github.com/radareorg/radare2/commit/1da6e782df220edf56138ef5fe4f33745b04db74)
  - [https://github.com/radareorg/radare2/issues/26229](https://github.com/radareorg/radare2/issues/26229)
  - [https://github.com/radareorg/radare2/releases/tag/6.2.0](https://github.com/radareorg/radare2/releases/tag/6.2.0)
  - [https://github.com/radareorg/radare2/security/advisories/GHSA-q4w7-225g-64j9](https://github.com/radareorg/radare2/security/advisories/GHSA-q4w7-225g-64j9)
- **Affected:** radare2 version <=6.2.0


[[PAGE_BREAK]]

## Vendor: VMware (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-41862](https://nvd.nist.gov/vuln/detail/CVE-2026-41862) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-06-23T21:16:57.820000+00:00
- **Last Modified:** 2026-09-22T15:23:28.377000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spring Statemachine's Kryo-based persistence backends deserialise persisted state-machine contexts without enforcing a class allowlist, leading to remote code execution.
- **Affected:** Spring Statemachine version 4.0.0 through 4.0.1
- **Affected:** Spring Statemachine version 3.2.0 through 3.2.4


[[PAGE_BREAK]]

## Vendor: docker (Total 4 | New 0 | Modified 4 | Unscored 0)

### [CVE-2026-75608](https://nvd.nist.gov/vuln/detail/CVE-2026-75608) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-09-22T16:17:54.607000+00:00
- **Last Modified:** 2026-09-22T16:17:54.727000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Frigate prior to 0.18.0 exposes the proxied go2rtc API to viewer users, allowing an authenticated viewer to obtain internal addresses and configuration paths.
- **PoC References:**
  - [https://github.com/blakeblackshear/frigate/commit/520d9eeb7f0fe46021f29fb8169741dd1d429271](https://github.com/blakeblackshear/frigate/commit/520d9eeb7f0fe46021f29fb8169741dd1d429271)
  - [https://github.com/blakeblackshear/frigate/pull/22735](https://github.com/blakeblackshear/frigate/pull/22735)
  - [https://github.com/blakeblackshear/frigate/releases/tag/v0.18.0](https://github.com/blakeblackshear/frigate/releases/tag/v0.18.0)
  - [https://github.com/blakeblackshear/frigate/security/advisories/GHSA-mgh5-cr9h-g6hr](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-mgh5-cr9h-g6hr)
- **Affected:** frigate version <=0.18.0

### [CVE-2026-11403](https://nvd.nist.gov/vuln/detail/CVE-2026-11403) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-07-14T16:16:44.217000+00:00
- **Last Modified:** 2026-09-22T17:29:26.530000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Sonatype Nexus Repository Manager's format-specific API key generation may allow a remote attacker to gain unauthorized access to repository operations as a targeted user.
- **Affected:** N/A

### [CVE-2026-85220](https://nvd.nist.gov/vuln/detail/CVE-2026-85220) (Modified)
- **CVSS Base Score:** 3.7
- **Severity:** LOW
- **Published:** 2026-09-21T14:17:22.007000+00:00
- **Last Modified:** 2026-09-22T19:41:38.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Thinkst Canary honeypot Redis service allows an unauthenticated remote attacker to execute a Denial-of-Service attack against the honeypot. The vulnerability is accessible when the Redis service is enabled only.
- **Affected:** Canary

### [CVE-2026-93987](https://nvd.nist.gov/vuln/detail/CVE-2026-93987) (Modified)
- **CVSS Base Score:** 3.4
- **Severity:** LOW
- **Published:** 2026-09-19T12:16:42.187000+00:00
- **Last Modified:** 2026-09-22T20:25:55.870000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** rclone versions 1.56.0 through 1.75.0 contain a path traversal vulnerability in the `rclone serve docker` volume plugin.
- **PoC References:**
  - [https://github.com/rclone/rclone/security/advisories/GHSA-p6vx-hf7p-98j6](https://github.com/rclone/rclone/security/advisories/GHSA-p6vx-hf7p-98j6)
- **Affected:** rclone version 1.56.0
- **Affected:** rclone version 1.75.0


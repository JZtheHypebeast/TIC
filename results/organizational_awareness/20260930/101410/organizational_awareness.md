# Structured CVE Intelligence Report

**Generated:** 2026-09-30 08:14 UTC  
**Window:** Last 24 hours
**New CVEs:** 4
**Top Vendor by Count:** Microsoft (53)
**Modified CVEs:** 117

---

## Vendor: Atlassian (Total 16 | New 0 | Modified 16 | Unscored 0)

### [CVE-2026-77244](https://nvd.nist.gov/vuln/detail/CVE-2026-77244) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-09-22T18:17:17.560000+00:00
- **Last Modified:** 2026-09-29T15:17:49.490000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). A network client that can reach the MCP endpoint can invoke Atlassian tools as the operator, including read and write operations available to that account.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wrhw-j3f9-8vc6](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-wrhw-j3f9-8vc6)
- **Affected:** Confluence version prior to 0.22.0
- **Affected:** Jira version prior to 0.22.0

### [CVE-2026-77243](https://nvd.nist.gov/vuln/detail/CVE-2026-77243) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:17.410000+00:00
- **Last Modified:** 2026-09-29T15:32:58.357000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, a client can directly invoke excluded read, write, or delete tools despite the operator's configured least-privilege restrictions.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-3r68-hf9h-887v](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-3r68-hf9h-887v)
- **Affected:** MCP Atlassian version prior to 0.22.0

### [CVE-2026-77262](https://nvd.nist.gov/vuln/detail/CVE-2026-77262) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:50.480000+00:00
- **Last Modified:** 2026-09-29T18:59:33.223000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, confluence_upload_attachment accepts an attacker-controlled file_path and does not apply the path restriction added for the earlier download vulnerability. A caller can traverse outside the workspace and upload arbitrary server-readable files to Confluence.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-p6hp-93wp-fh6p](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-p6hp-93wp-fh6p)
- **Affected:** Confluence version prior to 0.22.0

### [CVE-2026-77255](https://nvd.nist.gov/vuln/detail/CVE-2026-77255) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:49.850000+00:00
- **Last Modified:** 2026-09-29T13:41:25.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the Jira update_issue attachments argument is converted into local paths and routed to the attachment upload implementation without workspace validation, allowing a caller to read arbitrary local files and attach them to a Jira issue.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-2xj6-xx86-cwwc](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-2xj6-xx86-cwwc)
- **Affected:** Jira version prior to 0.22.0

### [CVE-2026-77258](https://nvd.nist.gov/vuln/detail/CVE-2026-77258) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:18.193000+00:00
- **Last Modified:** 2026-09-29T14:01:18.607000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, upload_attachment in src/mcp_atlassian/confluence/attachments.py accepts a caller-controlled file_path and opens the selected server-local file without restricting it to the workspace.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-93xw-j965-9mx3](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-93xw-j965-9mx3)
- **Affected:** Confluence version 0.22.0
- **Affected:** Jira version 0.22.0

### [CVE-2026-77259](https://nvd.nist.gov/vuln/detail/CVE-2026-77259) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-09-22T19:16:50.327000+00:00
- **Last Modified:** 2026-09-29T13:03:37.970000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, confluence_upload_attachment opens a caller-selected server-local file without checking that the resolved path remains in the workspace. A caller can upload environment files, credentials, or other readable host data to a Confluence page and retrieve it through Atlassian.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6cr4-ccf3-x7h4](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-6cr4-ccf3-x7h4)
- **Affected:** Confluence version 0.22.0
- **Affected:** Jira version 0.22.0

### [CVE-2026-77242](https://nvd.nist.gov/vuln/detail/CVE-2026-77242) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:16.430000+00:00
- **Last Modified:** 2026-09-29T15:41:42.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in MCP Atlassian allows an attacker to preserve unauthenticated access to internal or metadata endpoints. This issue is fixed in version 0.22.0.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-72fm-whvq-jghf](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-72fm-whvq-jghf)
- **Affected:** MCP Atlassian version prior to 0.22.0

### [CVE-2026-77260](https://nvd.nist.gov/vuln/detail/CVE-2026-77260) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-22T18:17:18.347000+00:00
- **Last Modified:** 2026-09-29T13:56:16.277000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, the Confluence and Jira upload_attachment implementations accept an unconstrained file_path and open the referenced server-local file.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f4p7-qx46-wc5j](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-f4p7-qx46-wc5j)
- **Affected:** Confluence version prior to 0.22.0
- **Affected:** Jira version prior to 0.22.0

### [CVE-2026-77267](https://nvd.nist.gov/vuln/detail/CVE-2026-77267) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:18.803000+00:00
- **Last Modified:** 2026-09-29T18:59:56.113000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the X-Atlassian-Jira-Url and X-Atlassian-Confluence-Url headers are processed by _process_authentication_headers and used to construct Atlassian fetchers without calling validate_url_for_ssrf. A caller who can set these headers can supply an internal or metadata-service URL and cause the server to send requests to that destination, bypassing the incomplete CVE-2026-27826 remediation.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5wf4-jqxh-8gm3](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-5wf4-jqxh-8gm3)
- **Affected:** MCP Atlassian version prior to 0.22.0

### [CVE-2026-77257](https://nvd.nist.gov/vuln/detail/CVE-2026-77257) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:50.163000+00:00
- **Last Modified:** 2026-09-29T18:59:42.847000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, HTTP-exposed Jira and Confluence upload tools pass a caller-provided file_path to local file operations without restricting it to the workspace. A remote MCP caller with tool access can cause the server to read sensitive local files and upload them as Atlassian attachments.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-mrq8-fv7v-hhjg](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-mrq8-fv7v-hhjg)
- **Affected:** Confluence version prior to 0.22.0
- **Affected:** Jira version prior to 0.22.0

### [CVE-2026-77251](https://nvd.nist.gov/vuln/detail/CVE-2026-77251) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:17.883000+00:00
- **Last Modified:** 2026-09-29T14:21:29.180000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). Prior to 0.22.0, Jira search accepts a forbidden project clause because it checks only for the presence of project syntax, Confluence search uses an incomplete case-sensitive space check, and Jira board APIs omit project-filter enforcement.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-w66g-j6c4-hcfc](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-w66g-j6c4-hcfc)
- **Affected:** Jira version prior to 0.22.0
- **Affected:** Confluence version prior to 0.22.0

### [CVE-2026-77269](https://nvd.nist.gov/vuln/detail/CVE-2026-77269) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:50.920000+00:00
- **Last Modified:** 2026-09-29T12:53:55.777000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the remediation for CVE-2026-27825 protects download destinations but does not constrain source paths used by attachment uploads. A caller can provide an absolute or traversal file_path and cause the server to upload the selected local file.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-h7wj-5v37-59r2](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-h7wj-5v37-59r2)
- **Affected:** MCP Atlassian version prior to 0.22.0

### [CVE-2026-77250](https://nvd.nist.gov/vuln/detail/CVE-2026-77250) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:17.720000+00:00
- **Last Modified:** 2026-09-29T14:22:55.913000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, OAuthConfig writes a plaintext fallback file containing access and refresh tokens, allowing other local users and processes to read and reuse the associated Atlassian access.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-g5xv-mhgm-v5f6](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-g5xv-mhgm-v5f6)
- **Affected:** MCP Atlassian version prior to 0.22.0

### [CVE-2026-77265](https://nvd.nist.gov/vuln/detail/CVE-2026-77265) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-22T18:17:18.647000+00:00
- **Last Modified:** 2026-09-29T19:00:07.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MCP Atlassian is a Model Context Protocol (MCP) server for Atlassian products (Confluence and Jira). An unauthenticated caller can use a DNS-rebinding hostname that returns a public address during validation and an internal address during connection, causing requests to internal or metadata services.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-49xv-9743-pw8w](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-49xv-9743-pw8w)
- **Affected:** Confluence version prior to 0.22.0
- **Affected:** Jira version prior to 0.22.0

### [CVE-2026-77268](https://nvd.nist.gov/vuln/detail/CVE-2026-77268) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:50.773000+00:00
- **Last Modified:** 2026-09-29T18:59:26.260000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, the OAuth fallback token directory and JSON file are created without explicit owner-only modes, allowing local users or processes to read access and refresh tokens and reuse the associated Atlassian session.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-4596-2p6p-28cv](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-4596-2p6p-28cv)
- **Affected:** MCP Atlassian version prior to 0.22.0

### [CVE-2026-77249](https://nvd.nist.gov/vuln/detail/CVE-2026-77249) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **Published:** 2026-09-22T19:16:49.183000+00:00
- **Last Modified:** 2026-09-29T18:59:49.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 0.22.0, JiraUserMixin._lookup_user_by_permissions uses the module-level requests.get function instead of the fetcher's protected session. A caller-controlled public Jira URL can redirect that unhooked request to an internal address, bypassing the redirect checks added for CVE-2026-27826.
- **PoC References:**
  - [https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460](https://github.com/sooperset/mcp-atlassian/commit/b041733473f95119dd539542a43c280737a8e460)
  - [https://github.com/sooperset/mcp-atlassian/pull/1448](https://github.com/sooperset/mcp-atlassian/pull/1448)
  - [https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0](https://github.com/sooperset/mcp-atlassian/releases/tag/v0.22.0)
  - [https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-v9m3-wfh8-5646](https://github.com/sooperset/mcp-atlassian/security/advisories/GHSA-v9m3-wfh8-5646)
- **Affected:** Jira version prior to 0.22.0


[[PAGE_BREAK]]

## Vendor: Cisco (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-20192](https://nvd.nist.gov/vuln/detail/CVE-2026-20192) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-09-16T20:17:21.900000+00:00
- **Last Modified:** 2026-09-28T13:02:06.703000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control issues in Cisco ISE and ISE-PIC.
- **Affected:** Cisco ISE
- **Affected:** Cisco ISE Passive Identity Connector (ISE-PIC)


[[PAGE_BREAK]]

## Vendor: Citrix (Total 8 | New 0 | Modified 8 | Unscored 0)

### [CVE-2026-88773](https://nvd.nist.gov/vuln/detail/CVE-2026-88773) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-09-27T17:16:56.507000+00:00
- **Last Modified:** 2026-09-29T16:17:13.370000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Inconsistent interpretation of HTTP requests ('HTTP Request/Response smuggling') vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway.
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1-37.279 and NDcPP
- **Affected:** Gateway version before 14.1-73.37 FIPS
- **Affected:** Gateway version before 13.1-64.23

### [CVE-2026-88777](https://nvd.nist.gov/vuln/detail/CVE-2026-88777) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-27T17:16:56.990000+00:00
- **Last Modified:** 2026-09-29T22:19:03.363000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Memory overflow vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway.
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1.37.279 FIPS and NDcPP
- **Affected:** Gateway version before 14.1-73.37
- **Affected:** Gateway version before 13.1-64.23

### [CVE-2026-88776](https://nvd.nist.gov/vuln/detail/CVE-2026-88776) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-27T17:16:56.870000+00:00
- **Last Modified:** 2026-09-29T17:17:11.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Memory overflow vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway.
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1.37.279 FIPS and NDcPP
- **Affected:** Gateway version before 14.1-73.37
- **Affected:** Gateway version before 13.1-64.23

### [CVE-2026-88775](https://nvd.nist.gov/vuln/detail/CVE-2026-88775) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-27T17:16:56.750000+00:00
- **Last Modified:** 2026-09-29T16:17:13.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Memory overflow vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway.
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1.37.279 FIPS and NDcPP
- **Affected:** Gateway version before 14.1-73.37
- **Affected:** Gateway version before 13.1-64.23

### [CVE-2026-88771](https://nvd.nist.gov/vuln/detail/CVE-2026-88771) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-27T17:16:56.260000+00:00
- **Last Modified:** 2026-09-29T04:18:01.603000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper input validation vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-88771](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-88771)
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1.37.279 FIPS and NDcPP
- **Affected:** Gateway version before 14.1-73.37
- **Affected:** Gateway version before 13.1-64.23

### [CVE-2026-88772](https://nvd.nist.gov/vuln/detail/CVE-2026-88772) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-27T17:16:56.390000+00:00
- **Last Modified:** 2026-09-28T12:26:47.670000+00:00
- **Known Exploited (KEV):** Yes
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway. This issue affects ADC: before 14.1-73.37, before 13.1-64.23, before 14.1-73.37 FIPS, and before 13.1.37.279 FIPS and NDcPP; Gateway: before 14.1-73.37 and before 13.1-64.23 leading to Remote Code Execution or Denial of Service
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-88772](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-88772)
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1.37.279 FIPS and NDcPP
- **Affected:** Gateway version before 14.1-73.37
- **Affected:** Gateway version before 13.1-64.23

### [CVE-2026-88778](https://nvd.nist.gov/vuln/detail/CVE-2026-88778) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-27T17:16:57.110000+00:00
- **Last Modified:** 2026-09-29T17:17:12.020000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Predictable exact value from previous values vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway.
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1.37.279 FIPS and NDcPP
- **Affected:** Gateway version before 14.1-73.37
- **Affected:** Gateway version before 13.1-64.23

### [CVE-2026-88774](https://nvd.nist.gov/vuln/detail/CVE-2026-88774) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **Published:** 2026-09-27T17:16:56.633000+00:00
- **Last Modified:** 2026-09-29T16:17:13.517000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in Citrix NetScaler ADC and Citrix NetScaler Gateway leading to a feature policy bypass due to improper HTTP URL based expression usage.
- **Affected:** ADC version before 14.1-73.37
- **Affected:** ADC version before 13.1-64.23
- **Affected:** ADC version before 14.1-73.37 FIPS
- **Affected:** ADC version before 13.1.37.279 FIPS and NDcPP
- **Affected:** Gateway version before 14.1-73.37
- **Affected:** Gateway version before 13.1-64.23


[[PAGE_BREAK]]

## Vendor: Dell (Total 8 | New 0 | Modified 8 | Unscored 0)

### [CVE-2026-73598](https://nvd.nist.gov/vuln/detail/CVE-2026-73598) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-29T13:17:51.123000+00:00
- **Last Modified:** 2026-09-30T04:18:31.427000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains an Incorrect Permission Assignment for Critical Resource vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16

### [CVE-2026-73597](https://nvd.nist.gov/vuln/detail/CVE-2026-73597) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-29T12:17:11.687000+00:00
- **Last Modified:** 2026-09-29T18:56:13.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains a Cross-Site Request Forgery (CSRF) vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16

### [CVE-2026-73594](https://nvd.nist.gov/vuln/detail/CVE-2026-73594) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **Published:** 2026-09-29T12:17:11.290000+00:00
- **Last Modified:** 2026-09-30T04:18:30.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains an Improper Certificate Validation vulnerability. An unauthenticated attacker with adjacent network access could potentially exploit this vulnerability, leading to Information disclosure, Information tampering, and Protection mechanism bypass.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.36

### [CVE-2026-76114](https://nvd.nist.gov/vuln/detail/CVE-2026-76114) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-29T13:17:52.100000+00:00
- **Last Modified:** 2026-09-29T18:56:13.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains a Cleartext Transmission of Sensitive Information vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16

### [CVE-2026-73599](https://nvd.nist.gov/vuln/detail/CVE-2026-73599) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2026-09-29T13:17:51.763000+00:00
- **Last Modified:** 2026-09-29T18:56:13.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains an URL Redirection to Untrusted Site ('Open Redirect') vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16

### [CVE-2026-73595](https://nvd.nist.gov/vuln/detail/CVE-2026-73595) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-29T12:17:11.427000+00:00
- **Last Modified:** 2026-09-30T04:18:31.030000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains a Download of Code Without Integrity Check vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.36

### [CVE-2026-73596](https://nvd.nist.gov/vuln/detail/CVE-2026-73596) (Modified)
- **CVSS Base Score:** 3.8
- **Severity:** LOW
- **Published:** 2026-09-29T12:17:11.557000+00:00
- **Last Modified:** 2026-09-30T04:18:31.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains an Initialization of a Resource with an Insecure Default vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16

### [CVE-2026-73593](https://nvd.nist.gov/vuln/detail/CVE-2026-73593) (Modified)
- **CVSS Base Score:** 3.0
- **Severity:** LOW
- **Published:** 2026-09-29T12:17:11.160000+00:00
- **Last Modified:** 2026-09-29T18:56:13.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Policy Manager contains an Active Debug Code vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Policy Manager version prior to 5.34.00.16


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 5 | New 0 | Modified 5 | Unscored 0)

### [CVE-2016-20087](https://nvd.nist.gov/vuln/detail/CVE-2016-20087) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-06-19T15:16:32.403000+00:00
- **Last Modified:** 2026-09-29T09:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Fortitude HTTP contains an unquoted service path vulnerability that allows local users to execute arbitrary code with elevated privileges.
- **PoC References:**
  - [https://www.exploit-db.com/exploits/40461](https://www.exploit-db.com/exploits/40461)
- **Affected:** Fortitude HTTP version 1.0.4.0

### [CVE-2025-53379](https://nvd.nist.gov/vuln/detail/CVE-2025-53379) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-07-14T16:16:42.477000+00:00
- **Last Modified:** 2026-09-29T19:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A out-of-bounds read vulnerability in Fortinet FortiAuthenticator 6.6.0 through 6.6.2, FortiAuthenticator 6.5 all versions may allow a remote unauthenticated attacker to retrieve sensitive information via a specially crafted request.
- **Affected:** FortiAuthenticator version 6.6.0 through 6.6.2
- **Affected:** FortiAuthenticator version 6.5 all versions

### [CVE-2025-43892](https://nvd.nist.gov/vuln/detail/CVE-2025-43892) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-07-14T16:16:42.340000+00:00
- **Last Modified:** 2026-09-29T14:10:00.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A buffer over-read vulnerability in Fortinet FortiOS versions may allow an authenticated remote attacker to return a portion of device memory in the redirect response via submitting a specially crafted request.
- **Affected:** FortiOS version 7.6.0 through 7.6.3
- **Affected:** FortiOS version 7.4.0 through 7.4.8
- **Affected:** FortiOS version 7.2 all versions
- **Affected:** FortiOS version 7.0 all versions
- **Affected:** FortiOS version 6.4 all versions

### [CVE-2025-62675](https://nvd.nist.gov/vuln/detail/CVE-2025-62675) (Modified)
- **CVSS Base Score:** 3.4
- **Severity:** LOW
- **Published:** 2026-07-14T16:16:42.617000+00:00
- **Last Modified:** 2026-09-29T15:10:00.193000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An Improper Neutralization of CRLF Sequences in HTTP Headers ('HTTP Response Splitting') vulnerability in Fortinet FortiOS and FortiProxy may allow an attacker to inject arbitrary headers.
- **Affected:** FortiOS version 7.6.0 through 7.6.4
- **Affected:** FortiOS version 7.4 all versions
- **Affected:** FortiOS version 7.2 all versions
- **Affected:** FortiProxy version 7.6.0 through 7.6.4
- **Affected:** FortiProxy version 7.4 all versions
- **Affected:** FortiProxy version 7.2 all versions

### [CVE-2025-62826](https://nvd.nist.gov/vuln/detail/CVE-2025-62826) (Modified)
- **CVSS Base Score:** 3.1
- **Severity:** LOW
- **Published:** 2026-07-14T16:16:42.850000+00:00
- **Last Modified:** 2026-09-29T15:10:00.193000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An Improper Neutralization of CRLF Sequences in HTTP Headers ('HTTP Response Splitting') vulnerability in Fortinet FortiOS and FortiProxy may allow an attacker to inject arbitrary headers via crafted HTTP requests.
- **Affected:** FortiOS version 7.6.0 through 7.6.4
- **Affected:** FortiOS version 7.4 all versions
- **Affected:** FortiOS version 7.2 all versions
- **Affected:** FortiProxy version 7.6.0 through 7.6.4
- **Affected:** FortiProxy version 7.4 all versions
- **Affected:** FortiProxy version 7.2 all versions


[[PAGE_BREAK]]

## Vendor: HP (Total 1 | New 0 | Modified 1 | Unscored 1)

### [CVE-2026-19915](https://nvd.nist.gov/vuln/detail/CVE-2026-19915) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-22T15:17:09.750000+00:00
- **Last Modified:** 2026-09-29T17:17:08.570000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A potential security vulnerability has been identified in the HP Support Assistant for versions prior to 9.55.10.0. The vulnerability could potentially allow a local attacker to escalate privileges due to insufficient access controls.
- **Affected:** HP Support Assistant version prior to 9.55.10.0


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 53 | New 2 | Modified 51 | Unscored 1)

### [CVE-2023-54400](https://nvd.nist.gov/vuln/detail/CVE-2023-54400)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-29T16:17:04.070000+00:00
- **Last Modified:** 2026-09-29T16:17:04.070000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Fumasoft Fumeng Cloud contains a SQL injection vulnerability in the AjaxMethod.ashx endpoint that allows unauthenticated remote attackers to inject arbitrary SQL through the Name parameter of the getEmpByname action without any authentication.
- **PoC References:**
  - [https://github.com/emadshanab/goby-poc/blob/main/fumengyun%20%20AjaxMethod.ashx%20SQL%20injection.json](https://github.com/emadshanab/goby-poc/blob/main/fumengyun%20%20AjaxMethod.ashx%20SQL%20injection.json)
  - [https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/fumasoft-sqli.yaml](https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/fumasoft-sqli.yaml)
- **Affected:** Fumeng Cloud

### [CVE-2026-93853](https://nvd.nist.gov/vuln/detail/CVE-2026-93853)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-09-29T21:19:39.140000+00:00
- **Last Modified:** 2026-09-29T21:19:39.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Unverified ownership in Barman snapshot backup deletion allows a principal who can write the backup catalog to cause Barman to delete unrelated cloud snapshots.
- **Affected:** Barman version 3.4.0
- **Affected:** Barman version 3.6.0
- **Affected:** Barman version 3.7.0
- **Affected:** Barman version 3.20.0

### [CVE-2026-69865](https://nvd.nist.gov/vuln/detail/CVE-2026-69865) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-09-17T23:18:34.670000+00:00
- **Last Modified:** 2026-09-29T18:52:57.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authorization bypass through user-controlled key in Microsoft Container Registry allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Container Registry

### [CVE-2026-69431](https://nvd.nist.gov/vuln/detail/CVE-2026-69431) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:06.903000+00:00
- **Last Modified:** 2026-09-29T14:50:53.670000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Telnet Client allows an unauthorized attacker to execute code over a network.
- **Affected:** Telnet Client

### [CVE-2026-87701](https://nvd.nist.gov/vuln/detail/CVE-2026-87701) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **Published:** 2026-09-17T23:18:53.623000+00:00
- **Last Modified:** 2026-09-29T18:52:30.420000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements in output used by a downstream component ('injection') in Azure Cosmos DB allows an authorized attacker to elevate privileges over a network.
- **Affected:** Azure Cosmos DB

### [CVE-2026-69854](https://nvd.nist.gov/vuln/detail/CVE-2026-69854) (Modified)
- **CVSS Base Score:** 9.0
- **Severity:** CRITICAL
- **Published:** 2026-09-08T18:19:56.910000+00:00
- **Last Modified:** 2026-09-29T19:53:31.070000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authentication in Spring Cloud Azure allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69522](https://nvd.nist.gov/vuln/detail/CVE-2026-69522) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:19.697000+00:00
- **Last Modified:** 2026-09-29T22:17:46.983000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Visual Studio allows an unauthorized attacker to execute code over a network.
- **Affected:** Visual Studio

### [CVE-2026-69360](https://nvd.nist.gov/vuln/detail/CVE-2026-69360) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:55.790000+00:00
- **Last Modified:** 2026-09-29T20:24:41.200000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Office Word allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Office Word

### [CVE-2026-70351](https://nvd.nist.gov/vuln/detail/CVE-2026-70351) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:08.237000+00:00
- **Last Modified:** 2026-09-29T19:47:02.153000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Microsoft WebP Image Extension allows an unauthorized attacker to execute code over a network.
- **Affected:** WebP Image Extension

### [CVE-2026-77504](https://nvd.nist.gov/vuln/detail/CVE-2026-77504) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:37.740000+00:00
- **Last Modified:** 2026-09-29T19:45:52.603000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Microsoft Office Word allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Office Word

### [CVE-2026-77908](https://nvd.nist.gov/vuln/detail/CVE-2026-77908) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:41+00:00
- **Last Modified:** 2026-09-29T19:40:46.520000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Dynamics 365 allows an authorized attacker to execute code over a network.
- **Affected:** Microsoft Dynamics 365

### [CVE-2026-68828](https://nvd.nist.gov/vuln/detail/CVE-2026-68828) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:29.640000+00:00
- **Last Modified:** 2026-09-29T16:27:15.227000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69439](https://nvd.nist.gov/vuln/detail/CVE-2026-69439) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:07.960000+00:00
- **Last Modified:** 2026-09-29T14:05:54.677000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in .NET and Visual Studio allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** .NET
- **Affected:** Visual Studio

### [CVE-2026-69485](https://nvd.nist.gov/vuln/detail/CVE-2026-69485) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:14.667000+00:00
- **Last Modified:** 2026-09-29T13:57:38.333000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Remote Desktop Client allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-85921](https://nvd.nist.gov/vuln/detail/CVE-2026-85921) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **Published:** 2026-09-14T18:20:20.047000+00:00
- **Last Modified:** 2026-09-29T19:24:48.280000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Secure Kernel Mode allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows Secure Kernel Mode

### [CVE-2026-69380](https://nvd.nist.gov/vuln/detail/CVE-2026-69380) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:58.803000+00:00
- **Last Modified:** 2026-09-29T15:17:09.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Microsoft Exchange Server allows an authorized attacker to elevate privileges over a network.
- **Affected:** Exchange Server

### [CVE-2026-69438](https://nvd.nist.gov/vuln/detail/CVE-2026-69438) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:07.777000+00:00
- **Last Modified:** 2026-09-29T14:47:43.123000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect conversion between numeric types in Microsoft JScript allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft JScript

### [CVE-2026-69530](https://nvd.nist.gov/vuln/detail/CVE-2026-69530) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:20.883000+00:00
- **Last Modified:** 2026-09-29T13:46:40.093000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Reliable Multicast Transport Driver (RMCAST) allows an unauthorized attacker to execute code over a network.
- **Affected:** RMCAST

### [CVE-2026-69365](https://nvd.nist.gov/vuln/detail/CVE-2026-69365) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:56.573000+00:00
- **Last Modified:** 2026-09-29T18:26:31.883000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Local Security Authority Server (lsasrv) allows an authorized attacker to elevate privileges over a network.
- **Affected:** lsasrv

### [CVE-2026-69418](https://nvd.nist.gov/vuln/detail/CVE-2026-69418) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:04.827000+00:00
- **Last Modified:** 2026-09-29T14:52:21.470000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Volume Manager Driver allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69359](https://nvd.nist.gov/vuln/detail/CVE-2026-69359) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:55.587000+00:00
- **Last Modified:** 2026-09-29T20:05:06.273000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Active Directory Domain Services allows an authorized attacker to elevate privileges locally.
- **Affected:** Active Directory Domain Services

### [CVE-2026-56198](https://nvd.nist.gov/vuln/detail/CVE-2026-56198) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:17:42.793000+00:00
- **Last Modified:** 2026-09-29T16:28:55.183000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Trace Data Helper allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Trace Data Helper

### [CVE-2026-68850](https://nvd.nist.gov/vuln/detail/CVE-2026-68850) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:33.747000+00:00
- **Last Modified:** 2026-09-29T16:25:09.110000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Account allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Account

### [CVE-2026-68885](https://nvd.nist.gov/vuln/detail/CVE-2026-68885) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:35.780000+00:00
- **Last Modified:** 2026-09-29T16:04:49.007000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68888](https://nvd.nist.gov/vuln/detail/CVE-2026-68888) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:36.333000+00:00
- **Last Modified:** 2026-09-29T15:57:50.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Standard XPS allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-69407](https://nvd.nist.gov/vuln/detail/CVE-2026-69407) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:03.367000+00:00
- **Last Modified:** 2026-09-29T14:53:52.940000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Volume Manager Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Volume Manager Driver

### [CVE-2026-69432](https://nvd.nist.gov/vuln/detail/CVE-2026-69432) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:07.090000+00:00
- **Last Modified:** 2026-09-29T14:48:55.213000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Volume Manager Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-77909](https://nvd.nist.gov/vuln/detail/CVE-2026-77909) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:41.117000+00:00
- **Last Modified:** 2026-09-29T19:40:07.290000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insufficiently protected credentials in Azure CycleCloud allows an authorized attacker to disclose information over a network.
- **Affected:** Azure CycleCloud

### [CVE-2026-100208](https://nvd.nist.gov/vuln/detail/CVE-2026-100208) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-25T20:17:04.760000+00:00
- **Last Modified:** 2026-09-29T21:39:02.570000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Microsoft Office Outlook allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Office Outlook

### [CVE-2026-69805](https://nvd.nist.gov/vuln/detail/CVE-2026-69805) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:52.063000+00:00
- **Last Modified:** 2026-09-29T19:54:00.403000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External control of file name or path in .NET allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** .NET

### [CVE-2026-69378](https://nvd.nist.gov/vuln/detail/CVE-2026-69378) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:58.543000+00:00
- **Last Modified:** 2026-09-29T15:54:45.013000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled recursion in Microsoft Exchange Server allows an unauthorized attacker to deny service over a network.
- **Affected:** Exchange Server

### [CVE-2026-69384](https://nvd.nist.gov/vuln/detail/CVE-2026-69384) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-08T18:18:59.373000+00:00
- **Last Modified:** 2026-09-29T13:31:04.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Virtual Hard Disk (VHD) Miniport Driver allows an unauthorized attacker to deny service locally.
- **Affected:** Virtual Hard Disk (VHD) Miniport Driver

### [CVE-2026-77897](https://nvd.nist.gov/vuln/detail/CVE-2026-77897) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:20:39.850000+00:00
- **Last Modified:** 2026-09-29T19:42:55.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Relative path traversal in Power Automate allows an authorized attacker to elevate privileges locally.
- **Affected:** Power Automate

### [CVE-2026-69605](https://nvd.nist.gov/vuln/detail/CVE-2026-69605) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:31.547000+00:00
- **Last Modified:** 2026-09-29T19:31:48.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Install Service allows an authorized attacker to elevate privileges locally.
- **Affected:** Microsoft Install Service

### [CVE-2026-69611](https://nvd.nist.gov/vuln/detail/CVE-2026-69611) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:32.520000+00:00
- **Last Modified:** 2026-09-29T18:54:04.397000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Virtual Hard Disk (VHD) Miniport Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** Virtual Hard Disk (VHD) Miniport Driver

### [CVE-2026-69401](https://nvd.nist.gov/vuln/detail/CVE-2026-69401) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:02.413000+00:00
- **Last Modified:** 2026-09-29T14:54:34.840000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Audio Video Control Transport Protocol allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69806](https://nvd.nist.gov/vuln/detail/CVE-2026-69806) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:52.190000+00:00
- **Last Modified:** 2026-09-29T14:16:46.390000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in .NET allows an authorized attacker to elevate privileges locally.
- **Affected:** .NET

### [CVE-2026-69516](https://nvd.nist.gov/vuln/detail/CVE-2026-69516) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-08T18:19:19.157000+00:00
- **Last Modified:** 2026-09-29T13:48:51.383000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Connected Devices Platform Service (Cdpsvc) allows an authorized attacker to elevate privileges locally.
- **Affected:** Connected Devices Platform Service (Cdpsvc)

### [CVE-2026-65812](https://nvd.nist.gov/vuln/detail/CVE-2026-65812) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:18.520000+00:00
- **Last Modified:** 2026-09-29T16:27:44.390000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insertion of sensitive information into sent data in Microsoft Teams for Android allows an authorized attacker to disclose information over a network.
- **Affected:** Microsoft Teams for Android

### [CVE-2026-69361](https://nvd.nist.gov/vuln/detail/CVE-2026-69361) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:55.997000+00:00
- **Last Modified:** 2026-09-29T20:20:52.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Server-side request forgery (ssrf) in Microsoft Exchange Server allows an authorized attacker to perform spoofing over a network.
- **Affected:** Microsoft Exchange Server

### [CVE-2026-62762](https://nvd.nist.gov/vuln/detail/CVE-2026-62762) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:17:59.347000+00:00
- **Last Modified:** 2026-09-29T16:28:29.613000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Active Directory Domain Services allows an authorized attacker to deny service over a network.
- **Affected:** Active Directory Domain Services

### [CVE-2026-69375](https://nvd.nist.gov/vuln/detail/CVE-2026-69375) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:58.057000+00:00
- **Last Modified:** 2026-09-29T15:55:25.487000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authorization bypass through user-controlled key in Microsoft Exchange Server allows an authorized attacker to perform tampering over a network.
- **Affected:** Microsoft Exchange Server

### [CVE-2026-69395](https://nvd.nist.gov/vuln/detail/CVE-2026-69395) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:01.710000+00:00
- **Last Modified:** 2026-09-29T15:03:46.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of externally-controlled format string in Active Directory Certificate Services (AD CS) allows an authorized attacker to disclose information over a network.
- **Affected:** Active Directory Certificate Services (AD CS)

### [CVE-2026-69382](https://nvd.nist.gov/vuln/detail/CVE-2026-69382) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:59.110000+00:00
- **Last Modified:** 2026-09-29T15:05:31.930000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of a broken or risky cryptographic algorithm in Microsoft Exchange Server allows an unauthorized attacker to disclose information over a network.
- **Affected:** Microsoft Exchange Server

### [CVE-2026-69559](https://nvd.nist.gov/vuln/detail/CVE-2026-69559) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:19:24.600000+00:00
- **Last Modified:** 2026-09-29T14:21:40.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Origin validation error in Microsoft Teams for Android allows an authorized attacker to disclose information over a network.
- **Affected:** Microsoft Teams for Android

### [CVE-2026-69367](https://nvd.nist.gov/vuln/detail/CVE-2026-69367) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:56.893000+00:00
- **Last Modified:** 2026-09-29T19:34:22.627000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-69376](https://nvd.nist.gov/vuln/detail/CVE-2026-69376) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:58.203000+00:00
- **Last Modified:** 2026-09-29T19:33:15.010000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2025-59868](https://nvd.nist.gov/vuln/detail/CVE-2025-59868) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-06-27T02:16:28.593000+00:00
- **Last Modified:** 2026-09-29T19:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** HCL Traveler for Microsoft Outlook is susceptible to a sensitive data exposure vulnerability.
- **Affected:** N/A

### [CVE-2026-68852](https://nvd.nist.gov/vuln/detail/CVE-2026-68852) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:34.053000+00:00
- **Last Modified:** 2026-09-29T16:23:57.527000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Microsoft Account allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Account

### [CVE-2026-68881](https://nvd.nist.gov/vuln/detail/CVE-2026-68881) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:35.440000+00:00
- **Last Modified:** 2026-09-29T16:11:28.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Standard XPS allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Standard XPS

### [CVE-2026-68895](https://nvd.nist.gov/vuln/detail/CVE-2026-68895) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:37.853000+00:00
- **Last Modified:** 2026-09-29T15:56:47.863000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Numeric truncation error in Internet Storage Name Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-68843](https://nvd.nist.gov/vuln/detail/CVE-2026-68843) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-09-08T18:18:32.287000+00:00
- **Last Modified:** 2026-09-29T12:33:46.390000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Word allows an authorized attacker to disclose information locally.
- **Affected:** Microsoft Office Word

### [CVE-2026-95394](https://nvd.nist.gov/vuln/detail/CVE-2026-95394) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-29T10:17:15.757000+00:00
- **Last Modified:** 2026-09-29T21:36:39.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft Network Monitor file parser large loop in 4.6.0 to 4.6.8 and 4.4.0 to 4.4.18 allows denial of service
- **PoC References:**
  - [https://gitlab.com/wireshark/wireshark/-/work_items/21523](https://gitlab.com/wireshark/wireshark/-/work_items/21523)
- **Affected:** Network Monitor version 4.6.0-4.6.8
- **Affected:** Network Monitor version 4.4.0-4.4.18


[[PAGE_BREAK]]

## Vendor: Toshiba (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-96420](https://nvd.nist.gov/vuln/detail/CVE-2026-96420) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-09-29T10:17:16.790000+00:00
- **Last Modified:** 2026-09-29T21:36:39.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Toshiba file parser crash in 4.6.0 to 4.6.8 and 4.4.0 to 4.4.18 allows denial of service
- **PoC References:**
  - [https://gitlab.com/wireshark/wireshark/-/work_items/21541](https://gitlab.com/wireshark/wireshark/-/work_items/21541)
- **Affected:** file parser version 4.6.0-4.6.8
- **Affected:** file parser version 4.4.0-4.4.18


[[PAGE_BREAK]]

## Vendor: Zoom (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-101146](https://nvd.nist.gov/vuln/detail/CVE-2026-101146) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-09-28T21:17:12.600000+00:00
- **Last Modified:** 2026-09-29T18:57:24.350000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A security flaw has been discovered in Eleveo Quality Management 9.7.0, allowing information disclosure through remote manipulation.
- **Affected:** Eleveo Quality Management version 9.7.0

### [CVE-2026-101143](https://nvd.nist.gov/vuln/detail/CVE-2026-101143) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-09-28T20:17:08.870000+00:00
- **Last Modified:** 2026-09-29T14:17:18.840000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability was found in Eleveo Quality Management 9.7.0. Affected by this issue is some unknown functionality of the file /qm/cz.zoom.scorecard.webui.Scorecard/cz.zoom.scorecard.webui.Scorecard/QMBODownload. The manipulation results in information disclosure.
- **Affected:** Eleveo Quality Management version 9.7.0


[[PAGE_BREAK]]

## Vendor: canonical (Total 3 | New 0 | Modified 3 | Unscored 0)

### [CVE-2026-100689](https://nvd.nist.gov/vuln/detail/CVE-2026-100689) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **Published:** 2026-09-26T14:16:53.420000+00:00
- **Last Modified:** 2026-09-29T21:35:07.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** GitPython before 3.1.62 does not validate the `path` field read from an untrusted .gitmodules file when updating submodules.
- **PoC References:**
  - [https://github.com/gitpython-developers/GitPython/security/advisories/GHSA-59cr-6r3x-644w](https://github.com/gitpython-developers/GitPython/security/advisories/GHSA-59cr-6r3x-644w)
- **Affected:** GitPython version before 3.1.62

### [CVE-2026-102269](https://nvd.nist.gov/vuln/detail/CVE-2026-102269) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **Published:** 2026-09-28T21:17:14.773000+00:00
- **Last Modified:** 2026-09-29T14:17:19.640000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** PyJWT signature segment decoding accepts characters outside the canonical Base64URL representation, allowing base64url_decode to produce the same signature bytes for different serialized segments.
- **PoC References:**
  - [https://github.com/jpadilla/pyjwt/commit/e6f48401001609a8f99e71fcaf355fb895d508a8](https://github.com/jpadilla/pyjwt/commit/e6f48401001609a8f99e71fcaf355fb895d508a8)
  - [https://github.com/jpadilla/pyjwt/releases/tag/2.14.0](https://github.com/jpadilla/pyjwt/releases/tag/2.14.0)
  - [https://github.com/jpadilla/pyjwt/security/advisories/GHSA-hxm8-2xgr-2p9m](https://github.com/jpadilla/pyjwt/security/advisories/GHSA-hxm8-2xgr-2p9m)
- **Affected:** PyJWT version prior to 2.14.0

### [CVE-2025-13736](https://nvd.nist.gov/vuln/detail/CVE-2025-13736) (Modified)
- **CVSS Base Score:** 3.7
- **Severity:** LOW
- **Published:** 2026-08-06T08:16:28.657000+00:00
- **Last Modified:** 2026-09-29T14:10:00.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When Multi-Attribute Login is enabled, the login interface fails to consistently mask the existence of user accounts, increasing the risk of brute force attacks, social engineering attacks, and targeted information leakage.
- **Affected:** Multi-Attribute Login


[[PAGE_BREAK]]

## Vendor: cloudflare (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-77581](https://nvd.nist.gov/vuln/detail/CVE-2026-77581) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-24T16:17:10.943000+00:00
- **Last Modified:** 2026-09-29T19:07:47.037000+00:00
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

## Vendor: docker (Total 14 | New 2 | Modified 12 | Unscored 3)

### [CVE-2026-53988](https://nvd.nist.gov/vuln/detail/CVE-2026-53988)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **Published:** 2026-09-29T20:17:20.403000+00:00
- **Last Modified:** 2026-09-29T20:17:20.403000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Dockhand before 1.0.40 contains an authentication bypass vulnerability in its git webhook endpoints that allows unauthenticated remote attackers to trigger arbitrary stack redeployments by exploiting a null webhook secret guard condition.
- **PoC References:**
  - [https://github.com/Finsys/dockhand/releases/tag/v1.0.40](https://github.com/Finsys/dockhand/releases/tag/v1.0.40)
- **Affected:** Dockhand version before 1.0.40

### [CVE-2026-103053](https://nvd.nist.gov/vuln/detail/CVE-2026-103053)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2026-09-30T01:16:36.563000+00:00
- **Last Modified:** 2026-09-30T01:16:36.563000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** AiSOC versions 9.0.0 before 12.0.0 fail to enforce authentication on the response-action API endpoints when AISOC_DEV_MODE is enabled and AISOC_ACTIONS_SERVICE_TOKEN is empty in the default Docker Compose deployment.
- **PoC References:**
  - [https://github.com/beenuar/AiSOC/blob/v11.2.0/services/actions/app/security/authz.py#L104-L121](https://github.com/beenuar/AiSOC/blob/v11.2.0/services/actions/app/security/authz.py#L104-L121)
  - [https://github.com/beenuar/AiSOC/commit/dac39723404130312daba15d42d19114f09f75b2](https://github.com/beenuar/AiSOC/commit/dac39723404130312daba15d42d19114f09f75b2)
  - [https://github.com/beenuar/AiSOC/releases/tag/v12.0.0](https://github.com/beenuar/AiSOC/releases/tag/v12.0.0)
  - [https://github.com/beenuar/AiSOC/security/advisories/GHSA-g4h7-p63q-r8r4](https://github.com/beenuar/AiSOC/security/advisories/GHSA-g4h7-p63q-r8r4)
- **Affected:** AiSOC version 9.0.0
- **Affected:** AiSOC version 12.0.0

### [CVE-2026-82973](https://nvd.nist.gov/vuln/detail/CVE-2026-82973) (Modified)
- **CVSS Base Score:** 9.4
- **Severity:** CRITICAL
- **Published:** 2026-09-29T13:17:52.963000+00:00
- **Last Modified:** 2026-09-29T21:36:39.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper neutralization of CRLF sequences in IMAP command construction in psyb0t/docker-mailbox before 0.4.13 allows a remote unauthenticated attacker, when bearer-token authentication is not configured, to inject additional IMAP commands into an authenticated upstream mailbox connection via crafted folder, UID, or search values.
- **PoC References:**
  - [https://gitlab.com/psyb0t/docker-mailbox/-/commit/90e6b492d42e011d0ba2c825795b33d054ee6636](https://gitlab.com/psyb0t/docker-mailbox/-/commit/90e6b492d42e011d0ba2c825795b33d054ee6636)
- **Affected:** docker-mailbox version before 0.4.13

### [CVE-2026-88887](https://nvd.nist.gov/vuln/detail/CVE-2026-88887) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **Published:** 2026-09-10T14:17:17.693000+00:00
- **Last Modified:** 2026-09-29T23:17:24.400000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Renovate is vulnerable to a container registry credential exposure when listing tags/digests for a container image. A malicious registry can specify a Link header pointing to an attacker-controlled host and receive the credentials Renovate uses for that registry.
- **PoC References:**
  - [https://github.com/renovatebot/renovate/security/advisories/GHSA-v73q-hvqx-hxwx](https://github.com/renovatebot/renovate/security/advisories/GHSA-v73q-hvqx-hxwx)
- **Affected:** npm version 44.11.2
- **Affected:** renovate/renovate version 44.11.2
- **Affected:** Mend Renovate CE version 15.4.0
- **Affected:** Mend Renovate EE version 15.4.0
- **Affected:** mend-renovate-enterprise-edition Helm chart version 10.4.0

### [CVE-2026-88889](https://nvd.nist.gov/vuln/detail/CVE-2026-88889) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-10T14:17:18.033000+00:00
- **Last Modified:** 2026-09-29T23:17:24.697000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Renovate before 44.14.7 contains a command injection vulnerability in the Maven Wrapper manager that allows attackers to execute arbitrary commands by specifying a malicious distributionType parameter in maven-wrapper.properties.
- **PoC References:**
  - [https://github.com/renovatebot/renovate/security/advisories/GHSA-f2v7-35mm-3hx7](https://github.com/renovatebot/renovate/security/advisories/GHSA-f2v7-35mm-3hx7)
- **Affected:** Renovate version 44.14.7

### [CVE-2026-88886](https://nvd.nist.gov/vuln/detail/CVE-2026-88886) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-09-10T14:17:17.517000+00:00
- **Last Modified:** 2026-09-29T23:17:24.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Renovate is a dependency update automation tool. In versions before 44.14.7, the manager/gradle-wrapper module does not escape the distributionUrl value read from a repository's gradle/wrapper/gradle-wrapper.properties file.
- **PoC References:**
  - [https://github.com/renovatebot/renovate/security/advisories/GHSA-7chm-46wx-888m](https://github.com/renovatebot/renovate/security/advisories/GHSA-7chm-46wx-888m)
- **Affected:** Renovate CE/EE distributions version before 15.4.0
- **Affected:** mend-renovate-enterprise-edition Helm chart version before 10.4.0
- **Affected:** Renovate version before 44.14.7

### [CVE-2026-87114](https://nvd.nist.gov/vuln/detail/CVE-2026-87114) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-09-28T17:17:51.530000+00:00
- **Last Modified:** 2026-09-29T21:29:07.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw was found in kube-compare. When processing a 'container://' reference path, the tool incorrectly executes an untrusted container image's entrypoint instead of merely extracting data from a stopped container.
- **Affected:** kube-compare

### [CVE-2026-88888](https://nvd.nist.gov/vuln/detail/CVE-2026-88888) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-10T14:17:17.870000+00:00
- **Last Modified:** 2026-09-29T23:17:24.553000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Renovate before 44.14.7 contains a command injection vulnerability in the Mix manager when processing private dependencies with unescaped organization parameters.
- **PoC References:**
  - [https://github.com/renovatebot/renovate/security/advisories/GHSA-v85g-rq5w-c46q](https://github.com/renovatebot/renovate/security/advisories/GHSA-v85g-rq5w-c46q)
- **Affected:** Renovate version 44.14.7

### [CVE-2026-88885](https://nvd.nist.gov/vuln/detail/CVE-2026-88885) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **Published:** 2026-09-10T14:17:17.350000+00:00
- **Last Modified:** 2026-09-29T23:17:24.097000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Renovate before 44.14.7 contains a command injection vulnerability in the gomod manager when processing unescaped depName parameters in import-path update commands with binarySource=docker mode.
- **PoC References:**
  - [https://github.com/renovatebot/renovate/security/advisories/GHSA-mpf8-qxrw-gq3w](https://github.com/renovatebot/renovate/security/advisories/GHSA-mpf8-qxrw-gq3w)
- **Affected:** Renovate version before 44.14.7

### [CVE-2026-88884](https://nvd.nist.gov/vuln/detail/CVE-2026-88884) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **Published:** 2026-09-10T14:17:17.173000+00:00
- **Last Modified:** 2026-09-29T23:17:23.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Renovate is a dependency update automation tool. In versions before 44.3.1, digest updates are not subject to the internal `minimumReleaseAge` checks. A newly published, potentially malicious dependency version can cause a PR to be raised and CI workflows to potentially run before the configured minimum release age has elapsed.
- **PoC References:**
  - [https://github.com/renovatebot/renovate/security/advisories/GHSA-g4qr-hw2h-687r](https://github.com/renovatebot/renovate/security/advisories/GHSA-g4qr-hw2h-687r)
- **Affected:** Renovate version before 44.3.1
- **Affected:** Mend Renovate CE/EE images version before 15.4.0
- **Affected:** mend-renovate-ce Helm chart version before 15.4.0
- **Affected:** mend-renovate-enterprise-edition Helm chart version before 10.4.0

### [CVE-2026-76227](https://nvd.nist.gov/vuln/detail/CVE-2026-76227) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-08-19T14:17:49.307000+00:00
- **Last Modified:** 2026-09-29T23:17:22.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Renovate versions from 42.68.1 before 42.96.3 and from 43.0.0 before 43.4.4, including the renovate/renovate Docker images, and Mend Renovate CE/EE images (renovate-ce, renovate-ee-server, renovate-ee-worker) from 13.3.0 before 13.6.0, fail to restrict environment variables to an allowlist when spawning child processes.
- **PoC References:**
  - [https://github.com/renovatebot/renovate/security/advisories/GHSA-8wc6-vgrq-x6cf](https://github.com/renovatebot/renovate/security/advisories/GHSA-8wc6-vgrq-x6cf)
- **Affected:** renovate/renovate version 42.68.1 - 42.96.3, 43.0.0 - 43.4.4
- **Affected:** renovate-ce version 13.3.0 - 13.6.0
- **Affected:** renovate-ee-server version 13.3.0 - 13.6.0
- **Affected:** renovate-ee-worker version 13.3.0 - 13.6.0

### [CVE-2025-27770](https://nvd.nist.gov/vuln/detail/CVE-2025-27770) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-08-17T16:16:46.447000+00:00
- **Last Modified:** 2026-09-29T10:10:00.263000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** UpTrain is vulnerable to remote code execution via the `/create_project` endpoint in versions 0.7.1 and prior.
- **PoC References:**
  - [https://github.com/uptrain-ai/uptrain/blob/a31cc14eddcb6c0b0b12cbed15f086d98c441c6f/uptrain/dashboard/backend/app.py#L691C22-L691C36](https://github.com/uptrain-ai/uptrain/blob/a31cc14eddcb6c0b0b12cbed15f086d98c441c6f/uptrain/dashboard/backend/app.py#L691C22-L691C36)
  - [https://securitylab.github.com/advisories/GHSL-2024-198_GHSL-2024-199_Uptrain/](https://securitylab.github.com/advisories/GHSL-2024-198_GHSL-2024-199_Uptrain/)
- **Affected:** UpTrain version 0.7.1
- **Affected:** UpTrain version prior

### [CVE-2025-27771](https://nvd.nist.gov/vuln/detail/CVE-2025-27771) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-08-17T16:16:46.580000+00:00
- **Last Modified:** 2026-09-29T10:10:00.263000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** UpTrain is vulnerable to remote code execution via the `/add_prompts` endpoint in versions 0.7.1 and prior.
- **PoC References:**
  - [https://github.com/uptrain-ai/uptrain/blob/a31cc14eddcb6c0b0b12cbed15f086d98c441c6f/uptrain/dashboard/backend/app.py#L773C22-L773C30](https://github.com/uptrain-ai/uptrain/blob/a31cc14eddcb6c0b0b12cbed15f086d98c441c6f/uptrain/dashboard/backend/app.py#L773C22-L773C30)
  - [https://securitylab.github.com/advisories/GHSL-2024-200_GHSL-2024-201_Uptrain/](https://securitylab.github.com/advisories/GHSL-2024-200_GHSL-2024-201_Uptrain/)
- **Affected:** UpTrain version 0.7.1
- **Affected:** UpTrain version prior

### [CVE-2025-27772](https://nvd.nist.gov/vuln/detail/CVE-2025-27772) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-08-17T16:16:46.710000+00:00
- **Last Modified:** 2026-09-29T10:10:00.263000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** UpTrain is vulnerable to remote code execution via the `/new_run` endpoint in versions 0.7.1 and prior.
- **PoC References:**
  - [https://github.com/uptrain-ai/uptrain/blob/a31cc14eddcb6c0b0b12cbed15f086d98c441c6f/uptrain/dashboard/backend/app.py#L773](https://github.com/uptrain-ai/uptrain/blob/a31cc14eddcb6c0b0b12cbed15f086d98c441c6f/uptrain/dashboard/backend/app.py#L773)
  - [https://securitylab.github.com/advisories/GHSL-2024-200_GHSL-2024-201_Uptrain/](https://securitylab.github.com/advisories/GHSL-2024-200_GHSL-2024-201_Uptrain/)
- **Affected:** UpTrain version 0.7.1
- **Affected:** UpTrain version prior


[[PAGE_BREAK]]

## Vendor: elastic (Total 7 | New 0 | Modified 7 | Unscored 0)

### [CVE-2026-94397](https://nvd.nist.gov/vuln/detail/CVE-2026-94397) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-26T21:16:56.143000+00:00
- **Last Modified:** 2026-09-29T20:20:00.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Elasticsearch can lead denial of service via Excessive Allocation (CAPEC-130)
- **Affected:** Elasticsearch

### [CVE-2026-94398](https://nvd.nist.gov/vuln/detail/CVE-2026-94398) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-26T21:16:56.277000+00:00
- **Last Modified:** 2026-09-29T20:19:32.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Elasticsearch can lead denial of service via Excessive Allocation (CAPEC-130)
- **Affected:** Elasticsearch

### [CVE-2026-94399](https://nvd.nist.gov/vuln/detail/CVE-2026-94399) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-26T21:16:56.393000+00:00
- **Last Modified:** 2026-09-29T20:15:11.523000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Elasticsearch can lead denial of service via Excessive Allocation (CAPEC-130)
- **Affected:** Elasticsearch

### [CVE-2026-94400](https://nvd.nist.gov/vuln/detail/CVE-2026-94400) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-26T21:16:56.513000+00:00
- **Last Modified:** 2026-09-29T20:08:27.480000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Kibana can lead denial of service via Excessive Allocation (CAPEC-130)
- **Affected:** Kibana

### [CVE-2026-94396](https://nvd.nist.gov/vuln/detail/CVE-2026-94396) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-26T21:16:56.027000+00:00
- **Last Modified:** 2026-09-29T18:42:12.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Elasticsearch can lead denial of service via Excessive Allocation (CAPEC-130)
- **Affected:** Elasticsearch

### [CVE-2026-82294](https://nvd.nist.gov/vuln/detail/CVE-2026-82294) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-26T21:16:55.783000+00:00
- **Last Modified:** 2026-09-29T18:41:14+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Elasticsearch can lead to denial of service via Excessive Allocation (CAPEC-130).
- **Affected:** Elasticsearch

### [CVE-2026-82300](https://nvd.nist.gov/vuln/detail/CVE-2026-82300) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-09-26T21:16:55.907000+00:00
- **Last Modified:** 2026-09-29T18:40:29.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled Resource Consumption (CWE-400) in Elasticsearch can lead to denial of service via Excessive Allocation (CAPEC-130).
- **Affected:** Elasticsearch


[[PAGE_BREAK]]

## Vendor: facebook (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-92161](https://nvd.nist.gov/vuln/detail/CVE-2026-92161) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-09-25T16:17:29.387000+00:00
- **Last Modified:** 2026-09-29T20:17:28.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** FriendsOfFlarum OAuth allows users to log in to Flarum with GitHub, Twitter, Facebook, and other providers. An unauthenticated attacker can configure a Discord account with a verified phone number, then sign in to cause Flarum to match the trusted address, link the attacker-controlled Discord identity to the existing user, and authenticate as the victim without a password or victim interaction.
- **PoC References:**
  - [https://github.com/FriendsOfFlarum/oauth/commit/baca3466b3b7be51c70a7e0ba966901aefeb344a](https://github.com/FriendsOfFlarum/oauth/commit/baca3466b3b7be51c70a7e0ba966901aefeb344a)
  - [https://github.com/FriendsOfFlarum/oauth/commit/bb4bf376832e6bb68c579715d2a4b5a92c4a2567](https://github.com/FriendsOfFlarum/oauth/commit/bb4bf376832e6bb68c579715d2a4b5a92c4a2567)
  - [https://github.com/FriendsOfFlarum/oauth/releases/tag/1.7.4](https://github.com/FriendsOfFlarum/oauth/releases/tag/1.7.4)
  - [https://github.com/FriendsOfFlarum/oauth/releases/tag/2.0.0-beta.4](https://github.com/FriendsOfFlarum/oauth/releases/tag/2.0.0-beta.4)
  - [https://github.com/FriendsOfFlarum/oauth/security/advisories/GHSA-g7vj-c29h-3h5m](https://github.com/FriendsOfFlarum/oauth/security/advisories/GHSA-g7vj-c29h-3h5m)
- **Affected:** FriendsOfFlarum OAuth version prior to 1.7.4 and 2.0.0-beta.4


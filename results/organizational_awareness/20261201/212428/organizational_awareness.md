# Structured CVE Intelligence Report

**Generated:** 2026-12-01 20:24 UTC  
**Window:** Last 24 hours
**New CVEs:** 4
**Top Vendor by Count:** Dell (72)
**Modified CVEs:** 168
**Known Exploited (KEV):** 10

---

## Vendor: Atlassian (Total 11 | New 0 | Modified 11 | Unscored 0)

### [CVE-2026-82489](https://nvd.nist.gov/vuln/detail/CVE-2026-82489) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (67th percentile)
- **Published:** 2026-11-25T15:17:52.040000+00:00
- **Last Modified:** 2026-12-01T17:17:43.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** openIMIS before 2026-10 contains an unauthenticated remote code execution vulnerability in the report module (openimis-be-report_py) where the /api/report/reportbro/preview endpoint evaluates printIf expressions server-side using simpleeval with an insufficient name-prefix blocklist.
- **Affected:** N/A

### [CVE-2026-82493](https://nvd.nist.gov/vuln/detail/CVE-2026-82493) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (67th percentile)
- **Published:** 2026-11-25T15:17:52.640000+00:00
- **Last Modified:** 2026-12-01T17:17:44.240000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** openIMIS before 2026-10 contains a remote code execution vulnerability in the report module's overrideReport GraphQL mutation, which stores submitted report definitions without proper validation before rendering them with the simpleeval expression evaluator. An attacker holding only limited report add, edit, or query privileges can craft a printIf expression that leverages the datetime module to reach os.system functions, bypassing the name-prefix blocklist to execute arbitrary operating-system commands as root whenever the malicious report is later rendered by any viewer, including administrators or scheduled jobs.
- **Affected:** N/A

### [CVE-2026-82492](https://nvd.nist.gov/vuln/detail/CVE-2026-82492) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-11-25T15:17:52.500000+00:00
- **Last Modified:** 2026-12-01T17:17:44.110000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** openIMIS before 2026-10 contains an improper validation vulnerability in the deduplication service that allows a caller to bypass column path validation and retrieve an administrator's JWT signing key.
- **Affected:** N/A

### [CVE-2026-82491](https://nvd.nist.gov/vuln/detail/CVE-2026-82491) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-11-25T15:17:52.353000+00:00
- **Last Modified:** 2026-12-01T17:17:43.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** openIMIS before 2026-10 contains an information disclosure vulnerability in the core export mixin that allows authenticated users to export another user's JWT signing key.
- **Affected:** N/A

### [CVE-2026-82490](https://nvd.nist.gov/vuln/detail/CVE-2026-82490) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-11-25T15:17:52.200000+00:00
- **Last Modified:** 2026-12-01T17:17:43.847000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** openIMIS before 2026-10 contains a missing authorization vulnerability in the OpenSearch reporting dashboard proxy, where the nginx auth_request only verifies login status without checking the declared right before attaching a hardcoded administrative credential to the proxied request, and the backend OpenSearch cluster has its security plugin disabled via a hardcoded compose setting. Any authenticated account, including self-registered or zero-rights users, can exploit this flaw to gain read, write, and delete access to the OpenSearch cluster.
- **Affected:** N/A

### [CVE-2026-120705](https://nvd.nist.gov/vuln/detail/CVE-2026-120705) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 21.2% chance of exploitation in 30 days (98th percentile)
- **Published:** 2026-11-30T18:18:29.670000+00:00
- **Last Modified:** 2026-11-30T20:55:31.557000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-27
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** GeoServer is an open source server that allows users to share and edit geospatial data. Prior to "org.geoserver:gs-wfs-core" versions 2.27.7, 2.28.6, and 3.0.2 and prior to "org.geotools:gt-metadata" versions 33.7, 34.6, and 35.2, GeoServer exposes the built-in WFS 2.0 stored query urn:ogc:def:query:OGC-WFS::GetFeatureById through the public GetFeature operation. The stored query substituted the caller's ID parameter into an XML template without escaping, then parsed the result without GeoServer's entity resolver. An unauthenticated caller could inject XML, including an xi:include, into the query. This issue has been patched in "org.geoserver:gs-wfs-core" versions 2.27.7, 2.28.6, and 3.0.2 and "org.geotools:gt-metadata" versions 33.7, 34.6, and 35.2.
- **PoC References:**
  - [https://github.com/geoserver/geoserver/pull/9928](https://github.com/geoserver/geoserver/pull/9928)
  - [https://github.com/geoserver/geoserver/releases/tag/2.27.7](https://github.com/geoserver/geoserver/releases/tag/2.27.7)
  - [https://github.com/geoserver/geoserver/releases/tag/2.28.6](https://github.com/geoserver/geoserver/releases/tag/2.28.6)
  - [https://github.com/geoserver/geoserver/releases/tag/3.0.2](https://github.com/geoserver/geoserver/releases/tag/3.0.2)
  - [https://github.com/geoserver/geoserver/security/advisories/GHSA-39mw-5chv-jh47](https://github.com/geoserver/geoserver/security/advisories/GHSA-39mw-5chv-jh47)
- **Affected:** N/A

### [CVE-2026-129243](https://nvd.nist.gov/vuln/detail/CVE-2026-129243) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 71.2% chance of exploitation in 30 days (99th percentile)
- **Published:** 2026-11-30T18:18:30.483000+00:00
- **Last Modified:** 2026-11-30T20:54:53.117000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-27
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** GeoServer is an open source server that allows users to share and edit geospatial data. Prior to "org.geoserver:gs-ows" versions 2.27.7, 2.28.6, and 3.0.2, a service parameter with a prefix, such as service=x/WFS, was resolved to the WFS service by the dispatcher, but service security checked the unresolved name x/WFS. No rule matched, so operations restricted in service security ran without a role check. The default configuration restricts CreateStoredQuery and DropStoredQuery to administrators, so anonymous users could create and delete WFS stored queries. This issue has been patched in versions 2.27.7, 2.28.6, and 3.0.2.
- **PoC References:**
  - [https://github.com/geoserver/geoserver/releases/tag/2.27.7](https://github.com/geoserver/geoserver/releases/tag/2.27.7)
  - [https://github.com/geoserver/geoserver/releases/tag/2.28.6](https://github.com/geoserver/geoserver/releases/tag/2.28.6)
  - [https://github.com/geoserver/geoserver/releases/tag/3.0.2](https://github.com/geoserver/geoserver/releases/tag/3.0.2)
  - [https://github.com/geoserver/geoserver/security/advisories/GHSA-rv5g-g2r9-58rj](https://github.com/geoserver/geoserver/security/advisories/GHSA-rv5g-g2r9-58rj)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-129243](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-129243)
- **Affected:** N/A

### [CVE-2026-82495](https://nvd.nist.gov/vuln/detail/CVE-2026-82495) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (50th percentile)
- **Published:** 2026-11-25T15:17:52.947000+00:00
- **Last Modified:** 2026-12-01T17:17:44.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** openIMIS before 2026-10 contains a broken access control vulnerability in the FHIR R4 module that allows any authenticated attacker to delete Coverage policy records.
- **Affected:** openIMIS version before 2026-10

### [CVE-2026-82976](https://nvd.nist.gov/vuln/detail/CVE-2026-82976) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-11-03T19:18:10.850000+00:00
- **Last Modified:** 2026-11-30T21:17:33.520000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A flaw was found in the image-customization-controller used in OpenShift's bare metal provisioning stack. The controller registers an HTTP file server on port 8084 with no authentication. An adjacent network attacker can enumerate all image UUIDs via directory listing, download any image, extract the embedded Ignition config, and recover the cluster pull secret and SSH key.
- **PoC References:**
  - [https://github.com/openshift/image-customization-controller](https://github.com/openshift/image-customization-controller)
- **Affected:** image-customization-controller version all versions

### [CVE-2026-137326](https://nvd.nist.gov/vuln/detail/CVE-2026-137326) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-11-26T03:16:39.523000+00:00
- **Last Modified:** 2026-12-01T05:18:39.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** ICU4C through 79.1 contains a use-after-free and double free vulnerability in the x11-compound-text converter because cloning shares the extraInfo block without a safeClone handler.
- **PoC References:**
  - [https://github.com/unicode-org/icu/blob/release-79.1/icu4c/source/common/ucnv_ct.cpp#L305-L319](https://github.com/unicode-org/icu/blob/release-79.1/icu4c/source/common/ucnv_ct.cpp#L305-L319)
  - [https://github.com/unicode-org/icu/pull/4297](https://github.com/unicode-org/icu/pull/4297)
  - [https://github.com/unicode-org/icu/pull/4376](https://github.com/unicode-org/icu/pull/4376)
- **Affected:** N/A

### [CVE-2026-82494](https://nvd.nist.gov/vuln/detail/CVE-2026-82494) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-11-25T15:17:52.790000+00:00
- **Last Modified:** 2026-12-01T17:17:44.367000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** openIMIS before 2026-10 contains a missing authorization vulnerability in the FHIR R4 module that allows an authenticated attacker with limited district-level access to receive subscription notifications for data outside their authorized scope.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Cisco (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2009-2631](https://nvd.nist.gov/vuln/detail/CVE-2009-2631) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 4.8% chance of exploitation in 30 days (92nd percentile)
- **Published:** 2009-12-04T11:30:00.437000+00:00
- **Last Modified:** 2026-12-01T01:17:07.577000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Multiple clientless SSL VPN products retrieve remote URLs and rewrite them to violate the same origin policy, allowing cross-site scripting attacks and other exploits.
- **PoC References:**
  - [http://seclists.org/fulldisclosure/2006/Jun/238](http://seclists.org/fulldisclosure/2006/Jun/238)
  - [http://seclists.org/fulldisclosure/2006/Jun/269](http://seclists.org/fulldisclosure/2006/Jun/269)
  - [http://seclists.org/fulldisclosure/2006/Jun/270](http://seclists.org/fulldisclosure/2006/Jun/270)
- **Affected:** Adaptive Security Appliance version all
- **Affected:** E-Class SSL VPN version all
- **Affected:** SSL VPN version all
- **Affected:** StoneGate version all
- **Affected:** SecureWire Access Gateway version all
- **Affected:** Secure Access version all
- **Affected:** CallPilot version all
- **Affected:** Access Gateway version all


[[PAGE_BREAK]]

## Vendor: Dell (Total 72 | New 1 | Modified 71 | Unscored 0)

### [CVE-2026-81078](https://nvd.nist.gov/vuln/detail/CVE-2026-81078)
- **CVSS Base Score:** 6.2
- **Severity:** MEDIUM
- **Published:** 2026-12-01T12:17:35.460000+00:00
- **Last Modified:** 2026-12-01T12:17:35.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Missing Authentication for Critical Function vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-116445](https://nvd.nist.gov/vuln/detail/CVE-2026-116445) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-11-24T18:18:47.277000+00:00
- **Last Modified:** 2026-12-01T20:17:48.260000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerStore SDNAS contains a local privilege-escalation vulnerability that could allow a low-privileged attacker to execute code in the kernel on the NAS node.
- **Affected:** PowerStore SDNAS version all

### [CVE-2026-81062](https://nvd.nist.gov/vuln/detail/CVE-2026-81062) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-11-30T11:17:45.180000+00:00
- **Last Modified:** 2026-12-01T20:19:22.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Script injection.
- **Affected:** N/A

### [CVE-2026-80453](https://nvd.nist.gov/vuln/detail/CVE-2026-80453) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-11-27T09:17:04.077000+00:00
- **Last Modified:** 2026-12-01T20:19:17.457000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Download of Code Without Integrity Check vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81079](https://nvd.nist.gov/vuln/detail/CVE-2026-81079) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **Published:** 2026-12-01T12:17:35.587000+00:00
- **Last Modified:** 2026-12-01T15:18:11.060000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of CRLF Sequences in HTTP Headers vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80485](https://nvd.nist.gov/vuln/detail/CVE-2026-80485) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (68th percentile)
- **Published:** 2026-11-27T14:17:06.203000+00:00
- **Last Modified:** 2026-12-01T05:18:45.750000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80477](https://nvd.nist.gov/vuln/detail/CVE-2026-80477) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-11-27T10:17:30.073000+00:00
- **Last Modified:** 2026-12-01T05:18:45.570000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80472](https://nvd.nist.gov/vuln/detail/CVE-2026-80472) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-11-27T10:17:29.417000+00:00
- **Last Modified:** 2026-12-01T05:18:45.167000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81057](https://nvd.nist.gov/vuln/detail/CVE-2026-81057) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-11-30T10:16:47.943000+00:00
- **Last Modified:** 2026-12-01T20:19:21.067000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Privilege Management vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80501](https://nvd.nist.gov/vuln/detail/CVE-2026-80501) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-27T14:17:06.713000+00:00
- **Last Modified:** 2026-12-01T20:19:18.550000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Incorrect Permission Assignment for Critical Resource vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81060](https://nvd.nist.gov/vuln/detail/CVE-2026-81060) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-11-30T10:16:48.360000+00:00
- **Last Modified:** 2026-12-01T05:18:46.930000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Filesystem access for attacker.
- **Affected:** N/A

### [CVE-2026-80498](https://nvd.nist.gov/vuln/detail/CVE-2026-80498) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-11-27T14:17:06.337000+00:00
- **Last Modified:** 2026-12-01T05:18:45.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Use of Hard-coded Cryptographic Key vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80451](https://nvd.nist.gov/vuln/detail/CVE-2026-80451) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-11-27T09:17:03.817000+00:00
- **Last Modified:** 2026-12-01T05:18:44.250000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Use of Hard-coded Cryptographic Key vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80268](https://nvd.nist.gov/vuln/detail/CVE-2026-80268) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-11-27T09:17:03.140000+00:00
- **Last Modified:** 2026-12-01T05:18:43.667000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Exposure of Resource to Wrong Sphere vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81066](https://nvd.nist.gov/vuln/detail/CVE-2026-81066) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-11-30T11:17:45.887000+00:00
- **Last Modified:** 2026-12-01T20:19:22.963000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Script injection.
- **Affected:** N/A

### [CVE-2026-80510](https://nvd.nist.gov/vuln/detail/CVE-2026-80510) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-11-27T16:18:12.660000+00:00
- **Last Modified:** 2026-12-01T20:19:19.217000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Authorization Bypass Through User-Controlled Key vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80500](https://nvd.nist.gov/vuln/detail/CVE-2026-80500) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-11-27T14:17:06.587000+00:00
- **Last Modified:** 2026-12-01T20:19:18.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Authentication vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80450](https://nvd.nist.gov/vuln/detail/CVE-2026-80450) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-27T09:17:03.683000+00:00
- **Last Modified:** 2026-12-01T20:19:17.327000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Certificate Validation vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80448](https://nvd.nist.gov/vuln/detail/CVE-2026-80448) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-11-27T09:17:03.407000+00:00
- **Last Modified:** 2026-12-01T20:19:17.073000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Server-Side Request Forgery (SSRF) vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81077](https://nvd.nist.gov/vuln/detail/CVE-2026-81077) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **Published:** 2026-12-01T12:17:35.340000+00:00
- **Last Modified:** 2026-12-01T16:18:29.637000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Incorrect Authorization vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80505](https://nvd.nist.gov/vuln/detail/CVE-2026-80505) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-11-27T15:17:41.340000+00:00
- **Last Modified:** 2026-12-01T20:19:18.803000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Access Control vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Information disclosure.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80296](https://nvd.nist.gov/vuln/detail/CVE-2026-80296) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-11-25T13:17:32.900000+00:00
- **Last Modified:** 2026-12-01T16:18:29.183000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains a Path Traversal vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80459](https://nvd.nist.gov/vuln/detail/CVE-2026-80459) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-11-27T10:17:28.887000+00:00
- **Last Modified:** 2026-12-01T05:18:44.583000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Insecure Temporary File vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81041](https://nvd.nist.gov/vuln/detail/CVE-2026-81041) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-11-27T17:18:01.733000+00:00
- **Last Modified:** 2026-12-01T20:19:19.623000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Certificate Validation vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81075](https://nvd.nist.gov/vuln/detail/CVE-2026-81075) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-12-01T12:17:35.090000+00:00
- **Last Modified:** 2026-12-01T15:18:10.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Server-Side Request Forgery (SSRF) vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81047](https://nvd.nist.gov/vuln/detail/CVE-2026-81047) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-11-27T17:18:02.263000+00:00
- **Last Modified:** 2026-12-01T20:19:20.100000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Authentication vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80460](https://nvd.nist.gov/vuln/detail/CVE-2026-80460) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-11-27T10:17:29.020000+00:00
- **Last Modified:** 2026-12-01T20:19:17.810000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Missing Authorization vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81070](https://nvd.nist.gov/vuln/detail/CVE-2026-81070) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-12-01T11:18:58.093000+00:00
- **Last Modified:** 2026-12-01T16:18:29.310000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Authentication vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81076](https://nvd.nist.gov/vuln/detail/CVE-2026-81076) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-12-01T12:17:35.217000+00:00
- **Last Modified:** 2026-12-01T14:18:22.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Missing Authentication for Critical Function vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81053](https://nvd.nist.gov/vuln/detail/CVE-2026-81053) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-11-27T17:18:02.527000+00:00
- **Last Modified:** 2026-12-01T20:19:20.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80471](https://nvd.nist.gov/vuln/detail/CVE-2026-80471) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-11-27T10:17:29.280000+00:00
- **Last Modified:** 2026-12-01T05:18:44.963000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80461](https://nvd.nist.gov/vuln/detail/CVE-2026-80461) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-11-27T10:17:29.147000+00:00
- **Last Modified:** 2026-12-01T05:18:44.780000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Verification of Cryptographic Signature vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80473](https://nvd.nist.gov/vuln/detail/CVE-2026-80473) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-11-27T10:17:29.543000+00:00
- **Last Modified:** 2026-12-01T20:19:17.930000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80245](https://nvd.nist.gov/vuln/detail/CVE-2026-80245) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-11-27T09:17:02.753000+00:00
- **Last Modified:** 2026-12-01T20:19:15.007000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Buffer Copy without Checking Size of Input ('Classic Buffer Overflow') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80261](https://nvd.nist.gov/vuln/detail/CVE-2026-80261) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-11-25T09:17:21.383000+00:00
- **Last Modified:** 2026-12-01T20:19:15.550000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains an Argument Injection vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81044](https://nvd.nist.gov/vuln/detail/CVE-2026-81044) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-11-27T17:18:01.990000+00:00
- **Last Modified:** 2026-12-01T20:19:19.940000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81056](https://nvd.nist.gov/vuln/detail/CVE-2026-81056) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-11-30T10:16:47.790000+00:00
- **Last Modified:** 2026-12-01T20:19:20.923000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Insertion of Sensitive Information into Log File vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81054](https://nvd.nist.gov/vuln/detail/CVE-2026-81054) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-11-27T17:18:02.673000+00:00
- **Last Modified:** 2026-12-01T20:19:20.637000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Insertion of Sensitive Information into Log File vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80511](https://nvd.nist.gov/vuln/detail/CVE-2026-80511) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-11-27T16:18:12.780000+00:00
- **Last Modified:** 2026-12-01T20:19:19.357000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Authentication Bypass by Spoofing vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80506](https://nvd.nist.gov/vuln/detail/CVE-2026-80506) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-11-27T15:17:41.460000+00:00
- **Last Modified:** 2026-12-01T20:19:18.930000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Use of Hard-coded Cryptographic Key vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80484](https://nvd.nist.gov/vuln/detail/CVE-2026-80484) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-27T14:17:06.057000+00:00
- **Last Modified:** 2026-12-01T20:19:18.307000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Use of Hard-coded Cryptographic Key vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81058](https://nvd.nist.gov/vuln/detail/CVE-2026-81058) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-11-30T10:16:48.080000+00:00
- **Last Modified:** 2026-12-01T05:18:46.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Improper Restriction of XML External Entity Reference vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Command execution.
- **Affected:** N/A

### [CVE-2026-80504](https://nvd.nist.gov/vuln/detail/CVE-2026-80504) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-11-27T14:17:07.100000+00:00
- **Last Modified:** 2026-12-01T20:19:18.670000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80272](https://nvd.nist.gov/vuln/detail/CVE-2026-80272) (Modified)
- **CVSS Base Score:** 5.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-11-25T10:17:16.157000+00:00
- **Last Modified:** 2026-12-01T20:19:15.800000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains a Missing Authorization vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80249](https://nvd.nist.gov/vuln/detail/CVE-2026-80249) (Modified)
- **CVSS Base Score:** 5.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-11-25T08:16:46.220000+00:00
- **Last Modified:** 2026-12-01T20:19:15.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains a Server-Side Request Forgery (SSRF) vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80246](https://nvd.nist.gov/vuln/detail/CVE-2026-80246) (Modified)
- **CVSS Base Score:** 5.1
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-11-27T09:17:02.883000+00:00
- **Last Modified:** 2026-12-01T20:19:15.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Stack-based Buffer Overflow vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80265](https://nvd.nist.gov/vuln/detail/CVE-2026-80265) (Modified)
- **CVSS Base Score:** 5.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-11-25T09:17:21.900000+00:00
- **Last Modified:** 2026-12-01T16:18:29.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains a Server-Side Request Forgery (SSRF) vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81040](https://nvd.nist.gov/vuln/detail/CVE-2026-81040) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-11-27T16:18:13.027000+00:00
- **Last Modified:** 2026-12-01T20:19:19.503000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81061](https://nvd.nist.gov/vuln/detail/CVE-2026-81061) (Modified)
- **CVSS Base Score:** 4.0
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-11-30T10:16:48.507000+00:00
- **Last Modified:** 2026-12-01T20:19:21.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Missing Authentication for Critical Function vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Remote execution.
- **Affected:** N/A

### [CVE-2026-80454](https://nvd.nist.gov/vuln/detail/CVE-2026-80454) (Modified)
- **CVSS Base Score:** 3.6
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-11-27T09:17:04.210000+00:00
- **Last Modified:** 2026-12-01T20:19:17.580000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80449](https://nvd.nist.gov/vuln/detail/CVE-2026-80449) (Modified)
- **CVSS Base Score:** 3.6
- **Severity:** LOW
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-11-27T09:17:03.550000+00:00
- **Last Modified:** 2026-12-01T20:19:17.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81064](https://nvd.nist.gov/vuln/detail/CVE-2026-81064) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-30T11:17:45.537000+00:00
- **Last Modified:** 2026-12-01T20:19:22.343000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Insertion of Sensitive Information into Log File vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Information exposure.
- **Affected:** N/A

### [CVE-2026-81059](https://nvd.nist.gov/vuln/detail/CVE-2026-81059) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-11-30T10:16:48.220000+00:00
- **Last Modified:** 2026-12-01T20:19:21.257000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Insertion of Sensitive Information into Log File vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Information exposure and Unauthorized access.
- **Affected:** N/A

### [CVE-2026-81042](https://nvd.nist.gov/vuln/detail/CVE-2026-81042) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-27T17:18:01.860000+00:00
- **Last Modified:** 2026-12-01T20:19:19.783000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Insertion of Sensitive Information into Log File vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80482](https://nvd.nist.gov/vuln/detail/CVE-2026-80482) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-27T14:17:05.767000+00:00
- **Last Modified:** 2026-12-01T20:19:18.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a J2EE Bad Practices: Use of System.exit() vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80368](https://nvd.nist.gov/vuln/detail/CVE-2026-80368) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-11-25T14:17:10.540000+00:00
- **Last Modified:** 2026-12-01T20:19:16.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains an Improper Output Neutralization for Logs vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81072](https://nvd.nist.gov/vuln/detail/CVE-2026-81072) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **Published:** 2026-12-01T12:17:34.727000+00:00
- **Last Modified:** 2026-12-01T16:18:29.420000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Certificate Validation vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81073](https://nvd.nist.gov/vuln/detail/CVE-2026-81073) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **Published:** 2026-12-01T12:17:34.847000+00:00
- **Last Modified:** 2026-12-01T15:18:10.840000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Improper Neutralization of Formula Elements in a CSV File vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81071](https://nvd.nist.gov/vuln/detail/CVE-2026-81071) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-12-01T11:18:58.227000+00:00
- **Last Modified:** 2026-12-01T14:18:22.847000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Missing Authorization vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81055](https://nvd.nist.gov/vuln/detail/CVE-2026-81055) (Modified)
- **CVSS Base Score:** 2.9
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-11-27T17:18:02.803000+00:00
- **Last Modified:** 2026-12-01T20:19:20.783000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Observable Timing Discrepancy vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81050](https://nvd.nist.gov/vuln/detail/CVE-2026-81050) (Modified)
- **CVSS Base Score:** 2.9
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-27T17:18:02.397000+00:00
- **Last Modified:** 2026-12-01T20:19:20.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Insufficient Logging vulnerability. An unauthenticated local attacker could potentially exploit this vulnerability, leading to Session theft.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80455](https://nvd.nist.gov/vuln/detail/CVE-2026-80455) (Modified)
- **CVSS Base Score:** 2.9
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-11-27T09:17:04.347000+00:00
- **Last Modified:** 2026-12-01T20:19:17.693000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Missing Release of Memory after Effective Lifetime vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81069](https://nvd.nist.gov/vuln/detail/CVE-2026-81069) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-11-30T12:18:05.663000+00:00
- **Last Modified:** 2026-12-01T20:19:23.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Use of Insufficiently Random Values vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Information exposure.
- **Affected:** N/A

### [CVE-2026-81067](https://nvd.nist.gov/vuln/detail/CVE-2026-81067) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-11-30T11:17:46.017000+00:00
- **Last Modified:** 2026-12-01T20:19:23.267000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains an Invocation of Process Using Visible Sensitive Information vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Information exposure.
- **Affected:** N/A

### [CVE-2026-81065](https://nvd.nist.gov/vuln/detail/CVE-2026-81065) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-11-30T11:17:45.760000+00:00
- **Last Modified:** 2026-12-01T20:19:22.613000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition, versions prior to 5.36.00.16, contains a Use of Externally-Controlled Format String vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Remote execution.
- **Affected:** N/A

### [CVE-2026-80509](https://nvd.nist.gov/vuln/detail/CVE-2026-80509) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-11-27T16:18:12.533000+00:00
- **Last Modified:** 2026-12-01T20:19:19.080000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Use of a Broken or Risky Cryptographic Algorithm vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80478](https://nvd.nist.gov/vuln/detail/CVE-2026-80478) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-11-27T10:17:30.210000+00:00
- **Last Modified:** 2026-12-01T20:19:18.047000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Invocation of Process Using Visible Sensitive Information vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80292](https://nvd.nist.gov/vuln/detail/CVE-2026-80292) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-11-25T13:17:32.370000+00:00
- **Last Modified:** 2026-12-01T20:19:16.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains a Time-of-check Time-of-use (TOCTOU) Race Condition vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80266](https://nvd.nist.gov/vuln/detail/CVE-2026-80266) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-11-25T09:17:22.027000+00:00
- **Last Modified:** 2026-12-01T20:19:15.673000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains an Improper Removal of Sensitive Information Before Storage or Transfer vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80250](https://nvd.nist.gov/vuln/detail/CVE-2026-80250) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-11-25T09:17:20.713000+00:00
- **Last Modified:** 2026-12-01T20:19:15.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) Virtual Edition contains an Invocation of Process Using Visible Sensitive Information vulnerability.
- **Affected:** Dell Secure Connect Gateway (SCG) Virtual Edition version prior to 5.36.00.16

### [CVE-2026-81074](https://nvd.nist.gov/vuln/detail/CVE-2026-81074) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **Published:** 2026-12-01T12:17:34.970000+00:00
- **Last Modified:** 2026-12-01T16:18:29.523000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains a Use After Free vulnerability. A low privileged local attacker could potentially exploit this vulnerability, leading to Denial of service.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16

### [CVE-2026-80476](https://nvd.nist.gov/vuln/detail/CVE-2026-80476) (Modified)
- **CVSS Base Score:** 2.5
- **Severity:** LOW
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-11-27T10:17:29.943000+00:00
- **Last Modified:** 2026-12-01T05:18:45.370000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway - Virtual Edition contains an Exposure of Data Element to Wrong Session vulnerability.
- **Affected:** Dell Secure Connect Gateway - Virtual Edition version prior to 5.36.00.16


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-59839](https://nvd.nist.gov/vuln/detail/CVE-2026-59839) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-07-14T16:17:03.047000+00:00
- **Last Modified:** 2026-12-01T09:17:39.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A path traversal vulnerability in Fortinet FortiOS and FortiProxy may allow attacker to execute unauthorized code or commands via crafted CLI commands.
- **Affected:** FortiProxy version 7.6.0 through 7.6.5, 7.4.0 through 7.4.13, 7.2 all versions, 7.0 all versions
- **Affected:** FortiOS version 7.6.0 through 7.6.6, 7.4.0 through 7.4.9, 7.2 all versions, 7.0 all versions, 6.4 all versions
- **Affected:** FortiPAM version 9 versions from 1.0 all versions through 1.8.0


[[PAGE_BREAK]]

## Vendor: Fortra (Total 1 | New 1 | Modified 0 | Unscored 0)

### [CVE-2026-126783](https://nvd.nist.gov/vuln/detail/CVE-2026-126783)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-11-30T22:17:26.663000+00:00
- **Last Modified:** 2026-11-30T22:17:26.663000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Fortra's Globalscape EFT uses a predictable pseudo-random number generator when creating web authentication and session-related tokens. An authenticated attacker can collect tokens, recover the generator state, predict future tokens, and use a predicted token to access another user's active web session.
- **Affected:** Globalscape EFT version all versions


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 44 | New 0 | Modified 44 | Unscored 0)

### [CVE-2026-116928](https://nvd.nist.gov/vuln/detail/CVE-2026-116928) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 8.5% chance of exploitation in 30 days (95th percentile)
- **Published:** 2026-11-10T19:19:21.287000+00:00
- **Last Modified:** 2026-12-01T16:09:20.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Microsoft Windows Search Component allows an unauthorized attacker to execute code over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2024-3566](https://nvd.nist.gov/vuln/detail/CVE-2024-3566) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 6.8% chance of exploitation in 30 days (94th percentile)
- **Published:** 2024-04-10T16:15:16.083000+00:00
- **Last Modified:** 2026-12-01T01:17:08.767000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A command inject vulnerability allows an attacker to perform command injection on Windows applications that indirectly depend on the CreateProcess function when the specific conditions are satisfied.
- **PoC References:**
  - [https://flatt.tech/research/posts/batbadbut-you-cant-securely-execute-commands-on-windows/](https://flatt.tech/research/posts/batbadbut-you-cant-securely-execute-commands-on-windows/)
  - [https://github.com/nu11secur1ty/Windows11Exploits/tree/main/2024/CVE-2024-3566](https://github.com/nu11secur1ty/Windows11Exploits/tree/main/2024/CVE-2024-3566)
- **Affected:** haskell:process_library
- **Affected:** nodejs:node.js
- **Affected:** php:php
- **Affected:** rust-lang:rust
- **Affected:** yt-dlp_project:yt-dlp

### [CVE-2026-118149](https://nvd.nist.gov/vuln/detail/CVE-2026-118149) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (67th percentile)
- **Published:** 2026-11-10T19:19:36.440000+00:00
- **Last Modified:** 2026-12-01T17:02:16.587000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Exchange Server allows an authorized attacker to execute code over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-118207](https://nvd.nist.gov/vuln/detail/CVE-2026-118207) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (68th percentile)
- **Published:** 2026-11-10T19:19:37.653000+00:00
- **Last Modified:** 2026-12-01T16:59:11.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Microsoft Exchange Server allows an authorized attacker to execute code over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-113814](https://nvd.nist.gov/vuln/detail/CVE-2026-113814) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-11-10T19:18:59.373000+00:00
- **Last Modified:** 2026-12-01T16:19:11.780000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Storage Spaces Controller allows an unauthorized attacker to execute code over a network.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-113760](https://nvd.nist.gov/vuln/detail/CVE-2026-113760) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-11-10T19:18:54.827000+00:00
- **Last Modified:** 2026-12-01T15:30:16.023000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows XWizard Framework allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-132814](https://nvd.nist.gov/vuln/detail/CVE-2026-132814) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-11-22T06:17:11.353000+00:00
- **Last Modified:** 2026-12-01T20:18:23.147000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The WPO365 | SEAMLESS WORDPRESS + MICROSOFT INTEGRATION (WPO365 | LOGIN) WordPress plugin before 45.0 does not verify that a Microsoft ID token was issued for the site's own application and tenant when multi-tenant sign-in is enabled with an empty list of allowed tenants, allowing unauthenticated attackers to log in as an existing user, including an administrator, with a token Microsoft issued to an application they control.
- **Affected:** WPO365 | SEAMLESS WORDPRESS + MICROSOFT INTEGRATION (WPO365 | LOGIN) version before 45.0

### [CVE-2026-116710](https://nvd.nist.gov/vuln/detail/CVE-2026-116710) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-11-10T19:19:13.230000+00:00
- **Last Modified:** 2026-12-01T16:11:00.780000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Message Queuing allows an unauthorized attacker to execute code over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-70229](https://nvd.nist.gov/vuln/detail/CVE-2026-70229) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-10-13T19:01:09.633000+00:00
- **Last Modified:** 2026-11-23T21:52:27.689000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Active Directory Domain Services allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-119886](https://nvd.nist.gov/vuln/detail/CVE-2026-119886) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-11-10T19:20:08.410000+00:00
- **Last Modified:** 2026-12-01T19:50:35.477000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Telephony Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-114170](https://nvd.nist.gov/vuln/detail/CVE-2026-114170) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-11-10T19:19:10.690000+00:00
- **Last Modified:** 2026-12-01T16:14:46.207000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-116714](https://nvd.nist.gov/vuln/detail/CVE-2026-116714) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-11-10T19:19:13.820000+00:00
- **Last Modified:** 2026-12-01T16:09:58.363000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Windows AppX Deployment Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_server_2022 version 2022

### [CVE-2026-113758](https://nvd.nist.gov/vuln/detail/CVE-2026-113758) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-11-10T19:18:54.460000+00:00
- **Last Modified:** 2026-12-01T15:31:25.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113765](https://nvd.nist.gov/vuln/detail/CVE-2026-113765) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-11-10T19:18:55.783000+00:00
- **Last Modified:** 2026-12-01T15:01:17.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows File Server Resource Management Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_server_2016 version all
- **Affected:** windows_server_2019 version all
- **Affected:** windows_server_2022 version all

### [CVE-2026-8863](https://nvd.nist.gov/vuln/detail/CVE-2026-8863) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-06-09T19:17:59.210000+00:00
- **Last Modified:** 2026-12-01T02:18:07.143000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple Microsoft-sigend UEFI SHIM bootloaders are vulnerable to SecureBoot bypass. An attacker with administrative privileges or the ability to modify the boot process could use one of the vulnerable shim bootloaders to bypass Secure Boot protections and execute arbitrary code before the operating system loads.
- **Affected:** UEFI SHIM bootloader version vulnerable

### [CVE-2026-8501](https://nvd.nist.gov/vuln/detail/CVE-2026-8501) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-06-01T17:17:35.513000+00:00
- **Last Modified:** 2026-12-01T01:17:11.830000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in the PCTCore64.sys Windows kernel driver allows a local attacker to perform sensitive and privileged operations.
- **Affected:** PCTCore64.sys

### [CVE-2026-113767](https://nvd.nist.gov/vuln/detail/CVE-2026-113767) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-11-10T19:18:56.090000+00:00
- **Last Modified:** 2026-11-30T21:40:20.510000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Inclusion of functionality from untrusted control sphere in Windows COM+ Event System Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-119941](https://nvd.nist.gov/vuln/detail/CVE-2026-119941) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-11-10T19:20:16.850000+00:00
- **Last Modified:** 2026-11-30T20:40:45.427000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Volume Shadow Copy allows an unauthorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-118153](https://nvd.nist.gov/vuln/detail/CVE-2026-118153) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (71st percentile)
- **Published:** 2026-11-10T19:19:37.173000+00:00
- **Last Modified:** 2026-12-01T17:00:43.260000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Inefficient algorithmic complexity in Microsoft Exchange Server allows an unauthorized attacker to deny service over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-116706](https://nvd.nist.gov/vuln/detail/CVE-2026-116706) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-11-10T19:19:12.017000+00:00
- **Last Modified:** 2026-12-01T16:13:27.283000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Link Layer Topology Discovery Protocol allows an unauthorized attacker to execute code over an adjacent network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113768](https://nvd.nist.gov/vuln/detail/CVE-2026-113768) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-11-10T19:18:56.273000+00:00
- **Last Modified:** 2026-11-30T21:38:40.307000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Performance Counters allows an unauthorized attacker to execute code over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-121680](https://nvd.nist.gov/vuln/detail/CVE-2026-121680) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-11-10T18:24:01.333000+00:00
- **Last Modified:** 2026-11-30T16:16:19.018000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Windows NTLM allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-118157](https://nvd.nist.gov/vuln/detail/CVE-2026-118157) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (64th percentile)
- **Published:** 2026-11-10T19:19:37.493000+00:00
- **Last Modified:** 2026-12-01T16:59:52.660000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Weak authentication in Microsoft Exchange Server allows an authorized attacker to elevate privileges over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-118208](https://nvd.nist.gov/vuln/detail/CVE-2026-118208) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-11-10T19:19:37.800000+00:00
- **Last Modified:** 2026-12-01T16:58:18.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Microsoft Exchange Server allows an authorized attacker to perform spoofing over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-119888](https://nvd.nist.gov/vuln/detail/CVE-2026-119888) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-11-10T19:20:08.803000+00:00
- **Last Modified:** 2026-12-01T19:28:40.800000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Audio Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-95922](https://nvd.nist.gov/vuln/detail/CVE-2026-95922) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-11-10T19:21:45.267000+00:00
- **Last Modified:** 2026-12-01T16:33:59.053000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Graphics Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** 365_copilot
- **Affected:** microsoft_365
- **Affected:** office_2021
- **Affected:** office_2024
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113819](https://nvd.nist.gov/vuln/detail/CVE-2026-113819) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-11-10T19:19:01.930000+00:00
- **Last Modified:** 2026-12-01T16:15:22.543000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-116707](https://nvd.nist.gov/vuln/detail/CVE-2026-116707) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-11-10T19:19:12.660000+00:00
- **Last Modified:** 2026-12-01T16:12:12.897000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Link Layer Topology Discovery Protocol allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113755](https://nvd.nist.gov/vuln/detail/CVE-2026-113755) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-11-10T19:18:53.853000+00:00
- **Last Modified:** 2026-12-01T15:46:05.360000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Filter Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113762](https://nvd.nist.gov/vuln/detail/CVE-2026-113762) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-11-10T19:18:55.153000+00:00
- **Last Modified:** 2026-12-01T15:14:07.030000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Broadcast DVR User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2

### [CVE-2026-113769](https://nvd.nist.gov/vuln/detail/CVE-2026-113769) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-11-10T19:18:56.470000+00:00
- **Last Modified:** 2026-11-30T21:37:17.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows COM+ Event System Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-119884](https://nvd.nist.gov/vuln/detail/CVE-2026-119884) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-11-10T19:20:08.037000+00:00
- **Last Modified:** 2026-12-01T19:53:06.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kernel allows an unauthorized attacker to elevate privileges with a physical attack.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-119885](https://nvd.nist.gov/vuln/detail/CVE-2026-119885) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-11-10T19:20:08.223000+00:00
- **Last Modified:** 2026-12-01T19:51:49.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Storport Miniport Driver allows an unauthorized attacker to elevate privileges with a physical attack.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-119887](https://nvd.nist.gov/vuln/detail/CVE-2026-119887) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-11-10T19:20:08.617000+00:00
- **Last Modified:** 2026-12-01T19:49:35.567000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Installer allows an unauthorized attacker to disclose information over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-119940](https://nvd.nist.gov/vuln/detail/CVE-2026-119940) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-11-10T19:20:16.650000+00:00
- **Last Modified:** 2026-11-30T20:41:51.893000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows Kerberos allows an authorized attacker to deny service over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113763](https://nvd.nist.gov/vuln/detail/CVE-2026-113763) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-11-10T19:18:55.353000+00:00
- **Last Modified:** 2026-12-01T15:05:50.110000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of a broken or risky cryptographic algorithm in Windows DPAPI (Data Protection Application Programming Interface) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113757](https://nvd.nist.gov/vuln/detail/CVE-2026-113757) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-11-10T19:18:54.267000+00:00
- **Last Modified:** 2026-12-01T15:43:51.267000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows FileCrypt Driver allows an authorized attacker to disclose information locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113773](https://nvd.nist.gov/vuln/detail/CVE-2026-113773) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (52nd percentile)
- **Published:** 2026-11-10T19:18:58.863000+00:00
- **Last Modified:** 2026-12-01T16:20:04.037000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows DHCP Server allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** windows_server_2016 version all
- **Affected:** windows_server_2019 version all
- **Affected:** windows_server_2022 version all

### [CVE-2026-113756](https://nvd.nist.gov/vuln/detail/CVE-2026-113756) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.8% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-11-10T19:18:54.053000+00:00
- **Last Modified:** 2026-12-01T15:44:59.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows FileCrypt Driver allows an authorized attacker to bypass a security feature over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113772](https://nvd.nist.gov/vuln/detail/CVE-2026-113772) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-11-10T19:18:58.303000+00:00
- **Last Modified:** 2026-12-01T16:21:11.073000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Redirected Drive Buffering allows an authorized attacker to disclose information locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113754](https://nvd.nist.gov/vuln/detail/CVE-2026-113754) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-11-10T19:18:53.683000+00:00
- **Last Modified:** 2026-12-01T15:54:38.383000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows FileCrypt Driver allows an authorized attacker to disclose information locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-102200](https://nvd.nist.gov/vuln/detail/CVE-2026-102200) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-11-10T19:17:39.573000+00:00
- **Last Modified:** 2026-12-01T15:54:10.810000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows NTFS allows an authorized attacker to perform tampering locally.
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113764](https://nvd.nist.gov/vuln/detail/CVE-2026-113764) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-11-10T19:18:55.597000+00:00
- **Last Modified:** 2026-12-01T15:04:41.320000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Projected File System allows an authorized attacker to disclose information locally.
- **Affected:** windows_10_1809 version 1809
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_11_26h2 version 26h2
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-113766](https://nvd.nist.gov/vuln/detail/CVE-2026-113766) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.3% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-11-10T19:18:55.930000+00:00
- **Last Modified:** 2026-11-30T21:56:48.260000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Weak authentication in Windows Language Experience Service allows an authorized attacker to perform tampering locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_11_26h2 version 26h2
- **Affected:** windows_server_2025 version 2025


[[PAGE_BREAK]]

## Vendor: Mitel (Total 5 | New 0 | Modified 5 | Unscored 0)

### [CVE-2026-133323](https://nvd.nist.gov/vuln/detail/CVE-2026-133323) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 12.4% chance of exploitation in 30 days (96th percentile)
- **Published:** 2026-11-19T17:18:52.880000+00:00
- **Last Modified:** 2026-12-01T20:18:23.883000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-25
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow an unauthenticated attacker to conduct a blind command injection attack due to insufficient parameter sanitization.
- **PoC References:**
  - [https://accenture.github.io/cyber-intelligence/micollab-exploitation/](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133323](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133323)
- **Affected:** MiCollab version through 10.3 (10.3.0.18)

### [CVE-2026-133303](https://nvd.nist.gov/vuln/detail/CVE-2026-133303) (Modified)
- **CVSS Base Score:** 9.0
- **Severity:** CRITICAL
- **EPSS:** 1.6% chance of exploitation in 30 days (76th percentile)
- **Published:** 2026-11-19T17:18:51.670000+00:00
- **Last Modified:** 2026-12-01T20:18:23.600000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-25
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow an unauthenticated attacker to leverage pre-staged malicious content to conduct an XML injection attack due to insufficient parameter validation.
- **PoC References:**
  - [https://accenture.github.io/cyber-intelligence/micollab-exploitation/](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133303](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133303)
- **Affected:** MiCollab version through 10.3 (10.3.0.18)

### [CVE-2026-133311](https://nvd.nist.gov/vuln/detail/CVE-2026-133311) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 1.1% chance of exploitation in 30 days (67th percentile)
- **Published:** 2026-11-19T17:18:52.740000+00:00
- **Last Modified:** 2026-12-01T20:18:23.740000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-25
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow an unauthenticated attacker, with knowledge of a specific system-generated random identifier or pre-staged content, to conduct an unauthorized access attack due to improper authentication mechanisms.
- **PoC References:**
  - [https://accenture.github.io/cyber-intelligence/micollab-exploitation/](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133311](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133311)
- **Affected:** MiCollab version through 10.3 (10.3.0.18)

### [CVE-2026-133324](https://nvd.nist.gov/vuln/detail/CVE-2026-133324) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-11-19T17:18:53.017000+00:00
- **Last Modified:** 2026-12-01T20:18:24.030000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-25
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow an unauthenticated attacker to conduct an authentication bypass attack due to improper handling of authentication.
- **PoC References:**
  - [https://accenture.github.io/cyber-intelligence/micollab-exploitation/](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133324](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133324)
- **Affected:** MiCollab version through 10.3 (10.3.0.18)

### [CVE-2026-133275](https://nvd.nist.gov/vuln/detail/CVE-2026-133275) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (61st percentile)
- **Published:** 2026-11-19T16:21:31.033000+00:00
- **Last Modified:** 2026-12-01T20:18:23.447000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-25
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the Audio, Web, and Video Conferencing (AWV) component of Mitel MiCollab through 10.3 (10.3.0.18) could allow an unauthenticated attacker to conduct an arbitrary file upload attack due to insufficient file type validation.
- **PoC References:**
  - [https://accenture.github.io/cyber-intelligence/micollab-exploitation/](https://accenture.github.io/cyber-intelligence/micollab-exploitation/)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133275](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-133275)
- **Affected:** MiCollab version through 10.3 (10.3.0.18)


[[PAGE_BREAK]]

## Vendor: Palo Alto Networks (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-111497](https://nvd.nist.gov/vuln/detail/CVE-2026-111497) (Modified)
- **CVSS Base Score:** 9.2
- **Severity:** CRITICAL
- **EPSS:** 100.0% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-10-22T13:35:41.975000+00:00
- **Last Modified:** 2026-11-27T13:30:06.604000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-27
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A buffer overflow vulnerability in the Brotli decoder (c/dec/decode.c) in Google Brotli versions 1.0.3 through 1.2.0 on all platforms allows a remote unauthenticated attacker to corrupt adjacent decoder state memory, disclose sensitive memory contents, cause a denial of service, or potentially execute arbitrary code using a crafted Brotli-compressed stream.





Users need to update any Brotli libraries or binaries between 1.0.3 through 1.2.0 to the latest available version: 1.0.10 or 1.1.1 or 1.2.1.
- **PoC References:**
  - [https://github.com/andybalholm/brotli/releases/tag/v1.2.7](https://github.com/andybalholm/brotli/releases/tag/v1.2.7)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Swift (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-119153](https://nvd.nist.gov/vuln/detail/CVE-2026-119153) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-11-26T16:17:49.680000+00:00
- **Last Modified:** 2026-12-01T20:17:49.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The Swift Performance Lite plugin for WordPress is vulnerable to Stored Cross-Site Scripting via the 'REQUEST_URI (gated by $_GET['force-cache'])' parameter in all versions up to, and including, 2.3.7.5 due to insufficient input sanitization and output escaping.
- **Affected:** Swift Performance Lite version all versions up to, and including, 2.3.7.5


[[PAGE_BREAK]]

## Vendor: VMware (Total 15 | New 1 | Modified 14 | Unscored 0)

### [CVE-2026-123903](https://nvd.nist.gov/vuln/detail/CVE-2026-123903)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 20.7% chance of exploitation in 30 days (98th percentile)
- **Published:** 2026-11-26T10:08:04.976000+00:00
- **Last Modified:** 2026-11-26T10:08:04.976000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware vCenter contains an authentication bypass vulnerability in the VMware Directory Service. Broadcom has evaluated the severity of this issue to be in the Critical severity range with a maximum CVSSv3 base score of 9.8.
Affected versions:
VMware vCenter Server 9.1.x.x: fixed in 9.1.2
VMware vCenter Server 9.0.x.x: fixed in 9.0.2.0300
VMware vCenter Server 8.0: fixed in 8.0 U3m
VMware Cloud Foundation 5.x: fixed in 5.2.5
VMware Telco Cloud Platform 3.0: fixed in KB463501
VMware Telco Cloud Platform 4.x: fixed in KB463501
VMware Telco Cloud Platform 5.0.x: fixed in KB463501
VMware Telco Cloud Platform 5.1.x: fixed in KB463501
VMware Telco Cloud Platform 5.2: fixed in KB463501
VMware Telco Cloud Infrastructure 3.0: fixed in KB463501
- **Affected:** N/A

### [CVE-2026-123911](https://nvd.nist.gov/vuln/detail/CVE-2026-123911) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.4% chance of exploitation in 30 days (73rd percentile)
- **Published:** 2026-11-26T11:17:01.500000+00:00
- **Last Modified:** 2026-12-01T12:17:28.993000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** ESX contains a use-after-free vulnerability in the I/O filter service.
- **Affected:** ESX version 9.1.x.x through 9.1.2.0-25946735, 9.0.x.x through 9.0.2.0200-25953133, 8.0 through 8.0U3m-25926933
- **Affected:** Cloud Foundation version 5.x through 5.2.5
- **Affected:** Telco Cloud Platform version 5.0.x through KB463501, 5.1.x through KB463501

### [CVE-2026-123910](https://nvd.nist.gov/vuln/detail/CVE-2026-123910) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.4% chance of exploitation in 30 days (73rd percentile)
- **Published:** 2026-11-26T11:17:01.373000+00:00
- **Last Modified:** 2026-12-01T12:17:28.873000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** ESX contains a heap out-of-bounds write vulnerability in the I/O filter service.
- **Affected:** ESX version 9.1.x.x through 9.1.2.0-25946735, 9.0.x.x through 9.0.2.0200-25953133, 8.0 through 8.0U3m-25926933
- **Affected:** Cloud Foundation version 5.x through 5.2.5
- **Affected:** Telco Cloud Platform version 5.0.x through KB463501, 5.1.x through KB463501

### [CVE-2026-123890](https://nvd.nist.gov/vuln/detail/CVE-2026-123890) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 4.9% chance of exploitation in 30 days (92nd percentile)
- **Published:** 2026-11-19T14:02:38.017000+00:00
- **Last Modified:** 2026-11-21T04:55:21.214000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-11-20
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware vCenter contains an authentication bypass vulnerability in the VMware Directory Service.
Affected versions: 9.1.x (fixed in 9.1.1.0200); 9.0.x (fixed in 9.0.2.0200); 8.0 (fixed in 8.0 U3m); 5.x (fixed in 5.2.5).
Telco Cloud Platform 3.0, 4.x, 5.0.x, 5.1.x, 5.2 and Telco Cloud Infrastructure 3.0 are also affected (see KB463116).
- **Affected:** N/A

### [CVE-2026-123912](https://nvd.nist.gov/vuln/detail/CVE-2026-123912) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-11-26T11:17:01.620000+00:00
- **Last Modified:** 2026-12-01T12:17:29.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware ESXi, Workstation, and Fusion contain an out-of-bounds write vulnerability in the XHCI USB controller.
- **Affected:** ESXi version 9.1.x.x through 9.1.2.0-25946735, 9.0.x.x through 9.0.2.0200-25953133, 8.0 through 8.0U3m-25926933
- **Affected:** Cloud Foundation version 5.x through 5.2.5
- **Affected:** Telco Cloud Platform version 5.0.x through KB463501, 5.1.x through KB463501
- **Affected:** Workstation version 25H2 through 26H1u1
- **Affected:** Fusion version 25H2 through 26H1u1

### [CVE-2026-105917](https://nvd.nist.gov/vuln/detail/CVE-2026-105917) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-11-27T05:18:58.960000+00:00
- **Last Modified:** 2026-12-01T20:17:44.467000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** File Permission Vulnerability in RV3000 Log Monitor for VMware.
- **Affected:** RV3000 Log Monitor for VMware (CIM) version before 98-09
- **Affected:** RV3000 Log Monitor for VMware version before 97-05

### [CVE-2026-123913](https://nvd.nist.gov/vuln/detail/CVE-2026-123913) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-11-26T11:17:01.743000+00:00
- **Last Modified:** 2026-12-01T12:17:29.250000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware ESX contains a stack-based buffer-overflow vulnerability in the VMkernel.
- **Affected:** ESX version 9.1.x.x (fixed in ESXi-9.1.2.0-25946735), 9.0.x.x (fixed in ESXi-9.0.2.0200-25953133), 8.0 (fixed in ESXi80U3m-25926933)
- **Affected:** Cloud Foundation version 5.x (fixed in 5.2.5)
- **Affected:** Telco Cloud Platform version 5.0.x (fixed in KB463501), 5.1.x (fixed in KB463501)

### [CVE-2026-82170](https://nvd.nist.gov/vuln/detail/CVE-2026-82170) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-11-24T17:18:53.647000+00:00
- **Last Modified:** 2026-12-01T20:19:23.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Virtual Storage Integrator for VMware vSphere Web Client contains a Server-Side Request Forgery SSRF vulnerability in httpRest.js.
- **Affected:** Dell Virtual Storage Integrator for VMware vSphere Web Client version prior to 10.12.0.0

### [CVE-2026-123920](https://nvd.nist.gov/vuln/detail/CVE-2026-123920) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-11-26T11:17:02.467000+00:00
- **Last Modified:** 2026-12-01T12:17:29.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware Avi Load Balancer contains a local privilege escalation vulnerability.
- **Affected:** VMware Avi Load Balancer version 32.1.1 through 32.1.3, 31.1.1 through 31.2.3, 30.1.1 through 30.2.6, 22.1.1 through 22.1.7

### [CVE-2026-123919](https://nvd.nist.gov/vuln/detail/CVE-2026-123919) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-11-26T11:17:02.347000+00:00
- **Last Modified:** 2026-12-01T12:17:29.620000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware Avi Load Balancer contains an insecure deserialization vulnerability.
- **Affected:** Avi Load Balancer version 32.1.1 through 32.1.3, 31.1.1 through 31.2.2, 30.1.1 through 30.2.7, 22.1.1 through 22.1.7

### [CVE-2026-123914](https://nvd.nist.gov/vuln/detail/CVE-2026-123914) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-11-26T11:17:01.867000+00:00
- **Last Modified:** 2026-12-01T12:17:29.373000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware ESX contains a security bypass vulnerability due to improper protection of the host configuration store.
- **Affected:** ESX version 9.1.x.x, 9.0.x.x, 8.0
- **Affected:** Cloud Foundation version 5.x
- **Affected:** Telco Cloud Platform version 5.0.x, 5.1.x

### [CVE-2026-123908](https://nvd.nist.gov/vuln/detail/CVE-2026-123908) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-11-26T11:17:01.127000+00:00
- **Last Modified:** 2026-12-01T12:17:28.737000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware vCenter contains a local privilege escalation vulnerability due to a flaw in a vpxd service script.
- **Affected:** vCenter Server version 9.1.x.x fixed in 9.1.2, 9.0.x.x fixed in 9.0.2.0300, 8.0 fixed in 8.0 U3m
- **Affected:** Cloud Foundation version 5.x fixed in 5.2.5
- **Affected:** Telco Cloud Platform version 3.0 fixed in KB463501, 4.x fixed in KB463501, 5.0.x fixed in KB463501, 5.1.x fixed in KB463501, 5.2 fixed in KB463501
- **Affected:** Telco Cloud Infrastructure version 3.0 fixed in KB463501

### [CVE-2026-123921](https://nvd.nist.gov/vuln/detail/CVE-2026-123921) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **EPSS:** 1.2% chance of exploitation in 30 days (69th percentile)
- **Published:** 2026-11-26T11:17:02.587000+00:00
- **Last Modified:** 2026-12-01T12:17:29.863000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware Avi Load Balancer contains a command injection vulnerability.
- **Affected:** VMware Avi Load Balancer version 32.1.1 through 32.1.3, 31.1.1 through 31.2.2, 30.1.1 through 30.2.7, 22.1.1 through 22.1.7

### [CVE-2026-123915](https://nvd.nist.gov/vuln/detail/CVE-2026-123915) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-11-26T11:17:01.987000+00:00
- **Last Modified:** 2026-12-01T12:17:29.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware ESX contains a signature verification bypass vulnerability allowing persistence of malicious files across reboots.
- **Affected:** ESX version 9.1.x.x, 9.0.x.x, 8.0
- **Affected:** Cloud Foundation version 5.x
- **Affected:** Telco Cloud Platform version 5.0.x, 5.1.x

### [CVE-2026-59349](https://nvd.nist.gov/vuln/detail/CVE-2026-59349) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (49th percentile)
- **Published:** 2026-11-30T08:17:58.333000+00:00
- **Last Modified:** 2026-12-01T20:19:11.213000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** SaajSoapMessageFactory, AxiomSoapMessageFactory, and DomPoxMessageFactory do not limit the size of the incoming message they parse. This can cause an OutOfMemoryError for the request being processed.
- **Affected:** Spring Web Services version fixed versions (with default maxMessageSize of 10MB)


[[PAGE_BREAK]]

## Vendor: canonical (Total 7 | New 0 | Modified 7 | Unscored 0)

### [CVE-2026-139217](https://nvd.nist.gov/vuln/detail/CVE-2026-139217) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-11-30T14:18:41.913000+00:00
- **Last Modified:** 2026-12-01T06:17:39.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved:

ntfs: reject index blocks with a too small entries offset

Index blocks read from the volume are checked for a plausible header, but
nothing keeps a block from placing its entries closer to the header than
ntfs_ib_alloc() does when it creates one.  The allocation adds the update
sequence array, one entry per 512-byte sector plus the terminator, to the
index header and aligns the result to 8 bytes, so the first entry of a
4096-byte block starts at offset 40, while a corrupt block may declare 16.

ntfs_ib_copy_tail() then copies the entries that follow the median entry
from the source block into a freshly allocated destination.  The tail is
sized as index_length minus entries_offset and the median entry, both from
the source, while the destination only has allocated_size minus the
canonical offset of room.  With the values above the tail is 4040 bytes
and the destination holds 4032, so the last 8 bytes are written past the
end of the new allocation, with contents taken from the mounted image.

Reject such a block when it is read: entries_offset must not be smaller
than the canonical offset for the block size.  Derive it from block_size
rather than from the block's own usa_count, which post_read_mst_fixup()
treats as "not protected" when it does not match the block size, and use
the same helper in ntfs_ib_alloc() so both stay in sync.
- **Affected:** N/A

### [CVE-2026-64574](https://nvd.nist.gov/vuln/detail/CVE-2026-64574) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-08-05T08:16:37.203000+00:00
- **Last Modified:** 2026-11-30T21:41:46.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability in the Linux kernel's mac80211 module allows an attacker to dereference freed memory in ieee80211_if_read_link().
- **Affected:** linux_kernel version 7.2

### [CVE-2026-139288](https://nvd.nist.gov/vuln/detail/CVE-2026-139288) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-11-30T14:18:52.457000+00:00
- **Last Modified:** 2026-12-01T06:17:41.517000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved:

RDMA/rxe: Clear pkt->qp before the early drop exits in rxe_rcv()

rxe_rcv() puts pkt->qp at its drop label, but leaves pkt->qp
uninitialized on the two paths that take an early goto:

	if (unlikely(skb->len < RXE_BTH_BYTES))
		goto drop;

	if (rxe_chk_dgid(rxe, skb) < 0)
		goto drop;

	pkt->opcode = bth_opcode(pkt);
	pkt->psn = bth_psn(pkt);
	pkt->qp = NULL;		<- too late for the gotos above
	...
drop:
	if (pkt->qp)
		rxe_put(pkt->qp);

pkt points into skb->cb, which rxe does not own at this point: the
network stack has used that space for its own state.  For IPv6,
ip6_rcv_core() memsets inet6_skb_parm and then writes

	IP6CB(skb)->nhoff = offsetof(struct ipv6hdr, nexthdr);

at offset 14, so the qword at cb + 8, which is where pkt->qp lives,
reads back as 0x0006000000000000 for every IPv6 packet.

Any IPv6 datagram to port 4791 whose payload is shorter than the BTH
takes the first goto and reaches the drop label with that value, so
rxe_put() runs refcount_dec_and_test() on 0x0006000000000150 and the
kernel faults, in softirq, on a non-canonical address:

	general protection fault, probably for non-canonical address
	0x0006000000000150: 0000 [#1] PREEMPT SMP
	RIP: 0010:__rxe_put+0x.../...
	Call Trace:
	 <IRQ>
	 rxe_rcv+0x.../... [rdma_rxe]
	 rxe_udp_encap_recv+0x.../... [rdma_rxe]
	 udp_queue_rcv_one_skb
	 ...
	Kernel panic - not syncing: Fatal exception in interrupt

The fault happens in softirq, so it panics even with panic_on_oops=0,
and with panic=0 the machine hangs until it is power cycled.  A remote
sender only needs to send an empty UDP datagram to port 4791; no RDMA
connection, GID or other state is involved and the rxe socket is bound
in init_net.

IPv4 is not affected: ip_rcv_core() memsets the whole inet_skb_parm, so
the pkt->qp slot is zero there.

Fix by clearing pkt->qp before the first early exit.  pkt->qp is only
ever assigned a reference-owning value by hdr_check() and
rxe_rcv_mcast_pkt(), both of which run after this point, so the put at
the drop label stays balanced.

The ordering has been unsafe since the driver was merged: the two early
gotos have preceded pkt->qp = NULL in every version since 8700e3e7c485.

Testing done: the driver was built and run on a 6.2 vendor tree that
carries this code, where a single 0-byte IPv6 datagram to port 4791
reproduced the panic above (that tree does not pull the UDP header in
rxe_udp_encap_recv(), so payloads of 0..3 bytes reach the first goto
there, versus 0..11 on mainline).  With this change, the same packets
are dropped as intended and tracing the drop label shows pkt->qp is 0
on every path that reaches it.  Not done: the mainline tree was not
built in the environment used to prepare this, and the reproducer is
left out of this message on purpose - both are available on request.
- **Affected:** N/A

### [CVE-2026-106069](https://nvd.nist.gov/vuln/detail/CVE-2026-106069) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-23T16:15:05.850000+00:00
- **Last Modified:** 2026-11-02T13:31:52.012000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw in Node.js TLS hostname verification can cause a server certificate to be validated against a different IP address than the one the client connected to, when the host is a non-canonical IPv4 literal with a leading zero, such as `0127.0.0.1`.

`tls.checkServerIdentity()` normalizes the host following the WHATWG URL rules, which read a leading-zero octet as octal (`0127.0.0.1` becomes `87.0.0.1`), while the connection is made through the operating system resolver, which on some platforms such as macOS reads it as decimal (`127.0.0.1`). A server at the connected address can then be authenticated with a certificate issued for another IP address.

This vulnerability affects Node.js **26.x**, **24.x**, and **22.x**.
- **Affected:** N/A

### [CVE-2026-64576](https://nvd.nist.gov/vuln/detail/CVE-2026-64576) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-08-05T08:16:37.483000+00:00
- **Last Modified:** 2026-12-01T14:51:25.683000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A Linux kernel vulnerability has been resolved by initializing extack in nh_res_bucket_migrate().
- **Affected:** linux_kernel version 7.2

### [CVE-2026-106072](https://nvd.nist.gov/vuln/detail/CVE-2026-106072) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-10-23T16:15:05.783000+00:00
- **Last Modified:** 2026-11-02T15:39:59.537000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw in Node.js TLS hostname verification allows a certificate with only a DNS SAN to authenticate an IP endpoint when the client connects using a non-canonical IPv4 spelling, such as `0177.0.0.1`, `0x7f.0.0.1`, `2130706433` or `127.1`.

`tls.checkServerIdentity()` did not classify these hosts as IP addresses, but normalized them to their canonical form and matched the result against the certificate DNS names. A certificate containing `DNS:127.0.0.1` and no `IP Address:127.0.0.1` SAN was therefore accepted, while the same certificate is correctly rejected for `127.0.0.1`. Exploitation requires a certificate with a numeric DNS SAN issued by a CA trusted by the client, and a platform resolver that accepts these spellings, such as glibc.

This vulnerability affects Node.js **26.x**, **24.x**, and **22.x**.
- **Affected:** N/A

### [CVE-2026-63585](https://nvd.nist.gov/vuln/detail/CVE-2026-63585) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-11-24T15:17:38.857000+00:00
- **Last Modified:** 2026-12-01T17:17:41.290000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** ExAws.S3 constructs S3 ACL grant headers in format_grant_header/1 by interpolating grantee identifiers without escaping. An attacker-influenced grantee value can inject an additional grantee into the header, granting an arbitrary principal the same permission in an unintended ACL grantee-injection and privilege-escalation issue.
- **PoC References:**
  - [https://github.com/ex-aws/ex_aws_s3/commit/4ce4d72219c0cb8de9356278203d8ea780311b75](https://github.com/ex-aws/ex_aws_s3/commit/4ce4d72219c0cb8de9356278203d8ea780311b75)
  - [https://github.com/ex-aws/ex_aws_s3/commit/dd422637a46203d01cc47fd832836758f8090556](https://github.com/ex-aws/ex_aws_s3/commit/dd422637a46203d01cc47fd832836758f8090556)
  - [https://github.com/ex-aws/ex_aws_s3/security/advisories/GHSA-6fg2-v8g4-vfg2](https://github.com/ex-aws/ex_aws_s3/security/advisories/GHSA-6fg2-v8g4-vfg2)
- **Affected:** ex_aws_s3 version 2.0.0 through 2.6.0


[[PAGE_BREAK]]

## Vendor: cloudflare (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-135403](https://nvd.nist.gov/vuln/detail/CVE-2026-135403) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (70th percentile)
- **Published:** 2026-11-25T17:17:45.720000+00:00
- **Last Modified:** 2026-11-30T21:17:20.060000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Ever Gauzy is an open source business management platform. Prior to 111.44.2, it has a vulnerability that allows an unauthenticated remote attacker to bypass the throttle limit.
- **PoC References:**
  - [https://github.com/ever-co/ever-gauzy/commit/3b63567b11d4e0d79381aeb140f82d0459a8db84](https://github.com/ever-co/ever-gauzy/commit/3b63567b11d4e0d79381aeb140f82d0459a8db84)
  - [https://github.com/ever-co/ever-gauzy/commit/70b1a856064b3a73a0cbd162aa372fc4b7999fb9](https://github.com/ever-co/ever-gauzy/commit/70b1a856064b3a73a0cbd162aa372fc4b7999fb9)
  - [https://github.com/ever-co/ever-gauzy/commit/7f7ab0c1c9aec22a2ad5ae462c8bbd9f4fafcf66](https://github.com/ever-co/ever-gauzy/commit/7f7ab0c1c9aec22a2ad5ae462c8bbd9f4fafcf66)
  - [https://github.com/ever-co/ever-gauzy/commit/a472bfa2484304f9bcfebab053ea1d3fdf4143e3](https://github.com/ever-co/ever-gauzy/commit/a472bfa2484304f9bcfebab053ea1d3fdf4143e3)
  - [https://github.com/ever-co/ever-gauzy/pull/10194](https://github.com/ever-co/ever-gauzy/pull/10194)
- **Affected:** Ever Gauzy version prior to 111.44.2


[[PAGE_BREAK]]

## Vendor: docker (Total 3 | New 1 | Modified 2 | Unscored 0)

### [CVE-2026-128061](https://nvd.nist.gov/vuln/detail/CVE-2026-128061)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **Published:** 2026-12-01T20:18:08.447000+00:00
- **Last Modified:** 2026-12-01T20:18:08.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** keystore credentials may be left as default values and are not automatically changed to secure random values in the official Docker image of Mirth Connect
- **Affected:** Mirth Connect version official Docker image

### [CVE-2026-77230](https://nvd.nist.gov/vuln/detail/CVE-2026-77230) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 1.6% chance of exploitation in 30 days (77th percentile)
- **Published:** 2026-11-25T19:17:39.077000+00:00
- **Last Modified:** 2026-12-01T17:17:43.540000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Camunda 8.8.0 before 8.8.47, 8.9.0 before 8.9.29, 8.10.0 before 8.10.10, and 8.11.0-alpha1 contain an insecure deserialization vulnerability in the persistent web session feature.
- **PoC References:**
  - [https://github.com/camunda/camunda/commit/5870c91d4ec8c2dae96db60f3261daed2273baf2](https://github.com/camunda/camunda/commit/5870c91d4ec8c2dae96db60f3261daed2273baf2)
  - [https://github.com/camunda/camunda/commit/82b490cd41a685118b63a378d8963334711b7d8d](https://github.com/camunda/camunda/commit/82b490cd41a685118b63a378d8963334711b7d8d)
  - [https://github.com/camunda/camunda/commit/aaf0498ec37dc9b43dbbab2616f3bf5303f911ce](https://github.com/camunda/camunda/commit/aaf0498ec37dc9b43dbbab2616f3bf5303f911ce)
  - [https://github.com/camunda/camunda/commit/fc363d6d0fc7999463f23d98700b292af1737916](https://github.com/camunda/camunda/commit/fc363d6d0fc7999463f23d98700b292af1737916)
  - [https://github.com/camunda/camunda/releases/tag/8.10.10](https://github.com/camunda/camunda/releases/tag/8.10.10)
- **Affected:** Camunda version 8.8.0 through 8.8.47, 8.9.0 through 8.9.29, 8.10.0 through 8.10.10, and 8.11.0-alpha1

### [CVE-2026-136998](https://nvd.nist.gov/vuln/detail/CVE-2026-136998) (Modified)
- **CVSS Base Score:** 5.6
- **Severity:** MEDIUM
- **Published:** 2026-12-01T14:18:11.663000+00:00
- **Last Modified:** 2026-12-01T17:17:32.557000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Docker Sandboxes versions since 0.43.0, before 0.55.0 recorded approved credential destinations but did not enforce them during proxy substitution for third-party kits.
- **PoC References:**
  - [https://github.com/docker/sbx-releases/releases/tag/v0.55.0](https://github.com/docker/sbx-releases/releases/tag/v0.55.0)
- **Affected:** Docker Sandboxes version 0.43.0 through 0.55.0


[[PAGE_BREAK]]

## Vendor: facebook (Total 3 | New 0 | Modified 3 | Unscored 0)

### [CVE-2025-55182](https://nvd.nist.gov/vuln/detail/CVE-2025-55182) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 99.7% chance of exploitation in 30 days (100th percentile)
- **Published:** 2025-12-03T15:40:56.894000+00:00
- **Last Modified:** 2026-10-07T17:58:00.859000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2025-12-05
- **Ransomware Use:** Known
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A pre-authentication remote code execution vulnerability exists in React Server Components versions 19.0.0, 19.1.0, 19.1.1, and 19.2.0 including the following packages: react-server-dom-parcel, react-server-dom-turbopack, and react-server-dom-webpack. The vulnerable code unsafely deserializes payloads from HTTP requests to Server Function endpoints.
- **Affected:** N/A

### [CVE-2026-135958](https://nvd.nist.gov/vuln/detail/CVE-2026-135958) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-11-27T12:17:06.260000+00:00
- **Last Modified:** 2026-12-01T20:18:41.930000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in jgwhite33 WP Review Slider wp-facebook-reviews allows Stored XSS.
- **Affected:** WP Review Slider version from n/a through 15.5

### [CVE-2026-135017](https://nvd.nist.gov/vuln/detail/CVE-2026-135017) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-11-25T09:17:17.957000+00:00
- **Last Modified:** 2026-12-01T20:18:32.263000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting') vulnerability in NextScripts NextScripts social-networks-auto-poster-facebook-twitter-g allows Stored XSS.
- **Affected:** NextScripts social-networks-auto-poster-facebook-twitter-g version from n/a through 4.5.2


[[PAGE_BREAK]]

## Vendor: microsoft (Total 5 | New 0 | Modified 5 | Unscored 0)

### [CVE-2026-118150](https://nvd.nist.gov/vuln/detail/CVE-2026-118150) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (61st percentile)
- **Published:** 2026-11-10T19:19:36.603000+00:00
- **Last Modified:** 2026-12-01T17:01:53.353000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authorization bypass through user-controlled key in Microsoft Exchange Server allows an authorized attacker to elevate privileges over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-118154](https://nvd.nist.gov/vuln/detail/CVE-2026-118154) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-11-10T19:19:37.340000+00:00
- **Last Modified:** 2026-12-01T17:00:13.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Reliance on untrusted inputs in a security decision in Microsoft Exchange Server allows an authorized attacker to elevate privileges over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-118151](https://nvd.nist.gov/vuln/detail/CVE-2026-118151) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-11-10T19:19:36.763000+00:00
- **Last Modified:** 2026-12-01T17:01:31.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External control of file name or path in Microsoft Exchange Server allows an authorized attacker to elevate privileges over a network.
- **Affected:** exchange_server_subscription_edition

### [CVE-2026-113761](https://nvd.nist.gov/vuln/detail/CVE-2026-113761) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-11-10T19:18:55.013000+00:00
- **Last Modified:** 2026-12-01T15:29:03.240000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Container Isolation FS Filter Driver (unionfs.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_26h1

### [CVE-2026-118152](https://nvd.nist.gov/vuln/detail/CVE-2026-118152) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-11-10T19:19:36.970000+00:00
- **Last Modified:** 2026-12-01T17:01:06.933000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Cross-site request forgery (csrf) in Microsoft Exchange Server allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** exchange_server_subscription_edition


[[PAGE_BREAK]]

## Vendor: vmware (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2021-21983](https://nvd.nist.gov/vuln/detail/CVE-2021-21983) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 68.8% chance of exploitation in 30 days (99th percentile)
- **Published:** 2021-03-31T18:15:14.723000+00:00
- **Last Modified:** 2026-12-01T19:17:07.177000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Arbitrary file write vulnerability in vRealize Operations Manager API prior to 8.4 may allow an authenticated malicious actor with network access to the vRealize Operations Manager API to write files to arbitrary locations on the underlying photon operating system.
- **PoC References:**
  - [http://packetstormsecurity.com/files/162349/VMware-vRealize-Operations-Manager-Server-Side-Request-Forgery-Code-Execution.html](http://packetstormsecurity.com/files/162349/VMware-vRealize-Operations-Manager-Server-Side-Request-Forgery-Code-Execution.html)
- **Affected:** cloud_foundation version 3.0 through 4.0.1
- **Affected:** vrealize_operations_manager version 7.0.0 through 8.3.0
- **Affected:** vrealize_suite_lifecycle_manager version 8.0, 8.0.1, 8.1, 8.2


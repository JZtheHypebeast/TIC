# Structured CVE Intelligence Report

**Generated:** 2026-10-30 15:48 UTC  
**Window:** Last 24 hours
**New CVEs:** 34
**Top Vendor by Count:** Microsoft (236)
**Modified CVEs:** 320
**Known Exploited (KEV):** 8 (1 newly added)

---

## Vendor: Cisco (Total 24 | New 6 | Modified 18 | Unscored 0)

### [CVE-2026-9535](https://nvd.nist.gov/vuln/detail/CVE-2026-9535)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-10-29T19:17:29.923000+00:00
- **Last Modified:** 2026-10-29T19:17:29.923000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A out-of-bounds read vulnerability exists in the vtkChacoReader InputGraph2 functionality of vtk. An attacker can provide a malicious file to trigger this vulnerability.
- **Affected:** vtk version 9.6.1

### [CVE-2026-9536](https://nvd.nist.gov/vuln/detail/CVE-2026-9536)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-29T19:17:30.047000+00:00
- **Last Modified:** 2026-10-29T19:17:30.047000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A heap-based buffer overflow vulnerability exists in the vtkWindBladeReader FindVariableOffsets functionality of vtk.
- **Affected:** vtk version 9.6.1

### [CVE-2026-8824](https://nvd.nist.gov/vuln/detail/CVE-2026-8824)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-29T19:17:28.330000+00:00
- **Last Modified:** 2026-10-29T19:17:28.330000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A memory corruption vulnerability exists in the vtkBMPReader ExecuteDataWithInformation functionality of vtk (version(s): 9.6.1). A specially crafted .bmp file can lead to a buffer overflow. An attacker can provide a malicious file to trigger this vulnerability.
- **Affected:** vtk version 9.6.1

### [CVE-2026-8822](https://nvd.nist.gov/vuln/detail/CVE-2026-8822)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-29T19:17:28.173000+00:00
- **Last Modified:** 2026-10-29T19:17:28.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A memory corruption vulnerability exists in the vtkDEMReader ReadProfiles functionality of vtk. A specially crafted USGS DEM can lead to a buffer overflow. An attacker can provide a malicious file to trigger this vulnerability.
- **Affected:** vtk version 9.6.1

### [CVE-2026-42057](https://nvd.nist.gov/vuln/detail/CVE-2026-42057)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-29T19:17:21.837000+00:00
- **Last Modified:** 2026-10-29T19:17:21.837000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An invalid pointer dereference vulnerability exists in the vtkPNGReader::vtkPNGReaderUpdate2 functionality of vtk 9.6. A specially crafted .png file can lead to a denial of service. An attacker can provide a malicious file to trigger this vulnerability.
- **Affected:** vtk version 9.6

### [CVE-2026-41216](https://nvd.nist.gov/vuln/detail/CVE-2026-41216)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-29T19:17:21.710000+00:00
- **Last Modified:** 2026-10-29T19:17:21.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An invalid pointer dereference vulnerability exists in the vtkPNGReader::ExecuteInformation functionality of vtk 9.6. A specially crafted .png file can lead to a denial of service. An attacker can provide a malicious file to trigger this vulnerability.
- **Affected:** vtk version 9.6

### [CVE-2026-20079](https://nvd.nist.gov/vuln/detail/CVE-2026-20079) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 88.7% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-03-04T17:17:35.838000+00:00
- **Last Modified:** 2026-09-16T20:08:37.499000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-09-09
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web interface of Cisco Secure Firewall Management Center (FMC) Software could allow an unauthenticated, remote attacker to bypass authentication and execute script files on an affected device to obtain root access to the underlying operating system.&nbsp;

This vulnerability is due to an improper system process that is created at boot time. An attacker could exploit this vulnerability by sending crafted HTTP requests to an affected device. A successful exploit could allow the attacker to execute a variety of scripts and commands that allow&nbsp;root access to the device.&nbsp;
- **Affected:** N/A

### [CVE-2026-20127](https://nvd.nist.gov/vuln/detail/CVE-2026-20127) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 89.3% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-02-25T16:14:20.137000+00:00
- **Last Modified:** 2026-06-16T17:57:59.054000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-02-25
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the peering authentication in Cisco Catalyst SD-WAN Controller, formerly SD-WAN vSmart, Cisco Catalyst SD-WAN Manager, formerly SD-WAN vManage, and Cisco Catalyst SD-WAN Validator, formerly SD-WAN vBond, could allow an unauthenticated, remote attacker to bypass authentication and obtain administrative privileges on an affected system.

This vulnerability exists because the peering authentication mechanism in an affected system is not working properly. An attacker could exploit this vulnerability by sending crafted requests to an affected system. A successful exploit could allow the attacker to log in to an affected Cisco Catalyst SD-WAN Controller as an internal, high-privileged, non-root&nbsp;user account. Using this account, the attacker could access NETCONF, which would then allow the attacker to manipulate network configuration for the SD-WAN fabric.&nbsp;
- **Affected:** N/A

### [CVE-2026-20332](https://nvd.nist.gov/vuln/detail/CVE-2026-20332) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-09-16T20:13:54.216000+00:00
- **Last Modified:** 2026-09-18T19:10:06.697000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, the Cisco Secure Adaptive Security Appliance Software, Cisco Secure Firewall Threat Defense Software and Cisco Secure Firewall Management Center Software engineering team has conducted a comprehensive internal security review. This review resulted in a software hardening release that addresses multiple internally discovered vulnerabilities. &nbsp;

The vulnerabilities tracked by CVE-2026-20332 are related to improper access control issues that are grouped under the Common Weakness Enumeration (CWE) Pillar CWE-284.
- **Affected:** N/A

### [CVE-2026-20329](https://nvd.nist.gov/vuln/detail/CVE-2026-20329) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-09-16T20:02:47.071000+00:00
- **Last Modified:** 2026-09-18T19:09:48.774000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, the Cisco Secure Adaptive Security Appliance Software, Cisco Secure Firewall Threat Defense Software and Cisco Secure Firewall Management Center Software engineering team has conducted a comprehensive internal security review. This review resulted in a software hardening release that addresses multiple internally discovered vulnerabilities. &nbsp;

The vulnerabilities tracked by CVE-2026-20329 are related to issues concerning improper handling of exceptional conditions that are grouped under the Common Weakness Enumeration (CWE) Pillar CWE-703.
- **Affected:** N/A

### [CVE-2026-20330](https://nvd.nist.gov/vuln/detail/CVE-2026-20330) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-09-16T20:03:09.987000+00:00
- **Last Modified:** 2026-09-18T19:09:17.609000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, the Cisco Secure Adaptive Security Appliance Software, Cisco Secure Firewall Threat Defense Software and Cisco Secure Firewall Management Center Software engineering team has conducted a comprehensive internal security review. This review resulted in a software hardening release that addresses multiple internally discovered vulnerabilities. &nbsp;

The vulnerabilities tracked by CVE-2026-20330 are related to improper neutralization issues that are grouped under the Common Weakness Enumeration (CWE) Pillar CWE-707.
- **Affected:** N/A

### [CVE-2026-76527](https://nvd.nist.gov/vuln/detail/CVE-2026-76527) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-10-21T23:17:29.660000+00:00
- **Last Modified:** 2026-10-29T18:17:34.913000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, Cisco has conducted a comprehensive internal security review. This review resulted in a software hardening release that addresses multiple internally discovered vulnerabilities. The vulnerabilities tracked by CVE-2026-76527 are related to improper check or handling of exceptional conditions and are grouped under the Common Weakness Enumeration (CWE) CWE-703.
- **Affected:** N/A

### [CVE-2026-42922](https://nvd.nist.gov/vuln/detail/CVE-2026-42922) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-10-29T04:18:36.777000+00:00
- **Last Modified:** 2026-10-29T16:21:34.310000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A authorization bypass vulnerability exists in the /nodered functionality of FUXA (version(s): 1.3.2-2809). A specially crafted HTTP request can lead to a arbitrary code execution. An attacker can make an unauthenticated HTTP request to trigger this vulnerability.
- **Affected:** N/A

### [CVE-2026-20331](https://nvd.nist.gov/vuln/detail/CVE-2026-20331) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-09-16T16:56:18.183000+00:00
- **Last Modified:** 2026-09-18T19:09:40.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, the Cisco Secure Adaptive Security Appliance Software, Cisco Secure Firewall Threat Defense Software and Cisco Secure Firewall Management Center Software engineering team has conducted a comprehensive internal security review. This review resulted in a software hardening release that addresses multiple internally discovered vulnerabilities. &nbsp;

The vulnerabilities tracked by CVE-2026-20331 are related to the failure of protection mechanisms issues that are grouped under the Common Weakness Enumeration (CWE) Pillar CWE-693.
- **Affected:** N/A

### [CVE-2026-76298](https://nvd.nist.gov/vuln/detail/CVE-2026-76298) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-21T23:17:27.817000+00:00
- **Last Modified:** 2026-10-30T15:32:05.750000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.4 and 10.2.8, a user who does not hold the "admin" or "power" Splunk roles could derive the PostgreSQL sidecar database superuser password and run arbitrary operating system commands as the user account running Splunk Enterprise on search head cluster members.
The vulnerability is possible because the PostgreSQL sidecar service derives a privileged database password from the search head cluster identifier that appears in search job logs.
For more information see About configuring role-based user access (https://help.splunk.com/en/splunk-enterprise/administer/manage-users-and-security/10.2/manage-splunk-platform-users-and-roles/about-configuring-role-based-user-access), server.conf (https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.2/configuration-file-reference/10.2.0-configuration-file-reference/server.conf), and Sidecar configuration settings (https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.4/splunk-sidecars/sidecar-configuration-settings) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-76418](https://nvd.nist.gov/vuln/detail/CVE-2026-76418) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-28T20:18:47.063000+00:00
- **Last Modified:** 2026-10-30T10:36:01.130000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-29 (new in this window)
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the Remote Access SSL VPN service of Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Cisco Secure Firewall Threat Defense (FTD) Software could allow an unauthenticated, remote attacker to cause the device to reload unexpectedly, resulting in a denial of service (DoS) condition. This vulnerability is due to logic errors when secondary authentication is configured on a tunnel group. An attacker could exploit this vulnerability by sending a crafted request when connecting to the SSL remote access VPN. A successful exploit could allow the attacker to cause the affected device to reload, resulting in a DoS condition.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-76418](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-76418)
- **Affected:** N/A

### [CVE-2026-76406](https://nvd.nist.gov/vuln/detail/CVE-2026-76406) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-21T23:17:29.180000+00:00
- **Last Modified:** 2026-10-29T19:58:05.377000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk SOAR versions below 8.7.0, an unauthenticated user with access to encrypted credential data from an affected Splunk SOAR instance could submit Basic authentication data to the Representational State Transfer (REST) API to expose and decrypt that encrypted credential data.
The vulnerability is possible because Splunk SOAR decrypts encrypted Basic authentication values before completing authentication checks.
The attack requires the unauthenticated user to have encrypted credential data from an affected Splunk SOAR instance. The unauthenticated user should not be able to exploit the vulnerability at will.
For more information see Using the REST API reference for Splunk SOAR (On-premises) (https://help.splunk.com/en/splunk-soar/soar-on-premises/rest-api-reference/8.5.0/using-the-splunk-soar-rest-api/using-the-rest-api-reference-for-splunk-soar-on-premises) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-20218](https://nvd.nist.gov/vuln/detail/CVE-2026-20218) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (50th percentile)
- **Published:** 2026-10-21T16:12:38.494000+00:00
- **Last Modified:** 2026-10-22T19:11:10.095000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Snort 3 Visual Basic for Applications (VBA) Decompression Engine of multiple Cisco products could allow an unauthenticated, remote attacker to cause the Snort 3 Detection Engine to restart unexpectedly, resulting in a denial of service (DoS) condition.&nbsp;&nbsp;

This vulnerability is due to improper range checking when Snort 3 decompresses VBA data, which is user controlled. An attacker could exploit this vulnerability by sending crafted VBA data to the Snort 3 Detection Engine of a targeted device. A successful exploit could allow the attacker to cause an overflow of stack data, which could result in a DoS condition.
- **Affected:** N/A

### [CVE-2026-42949](https://nvd.nist.gov/vuln/detail/CVE-2026-42949) (Modified)
- **CVSS Base Score:** 5.6
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-10-29T04:18:36.973000+00:00
- **Last Modified:** 2026-10-29T16:21:34.310000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A authorization bypass vulnerability exists in the /api/runscript functionality of FUXA (version(s): 1.3.2-2809). A specially crafted HTTP request can lead to execute priviledged operation. An attacker can make an unauthenticated HTTP request to trigger this vulnerability.
- **Affected:** N/A

### [CVE-2026-40063](https://nvd.nist.gov/vuln/detail/CVE-2026-40063) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-29T04:18:36.300000+00:00
- **Last Modified:** 2026-10-29T16:21:34.310000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A information disclosure vulnerability exists in the /nodered/fuxa/scripts functionality of FUXA (version(s): 1.3.2-2809). A specially crafted HTTP request can lead to an information leak. An attacker can make an unauthenticated HTTP request to trigger this vulnerability.
- **Affected:** N/A

### [CVE-2026-20316](https://nvd.nist.gov/vuln/detail/CVE-2026-20316) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 35.1% chance of exploitation in 30 days (98th percentile)
- **Published:** 2026-07-29T16:22:08.888000+00:00
- **Last Modified:** 2026-09-16T20:14:18.851000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-07-29
- **Ransomware Use:** Known
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web interface of Cisco Secure Firewall Management Center (FMC) Software could allow an unauthenticated, remote attacker to log in to an affected device using a low-privileged account to access sensitive data within the impacted systems.

This vulnerability is due to the presence of static user credentials for a low-privileged&nbsp;account. An attacker could exploit this vulnerability by using the account to log in to an affected system. A successful exploit could allow the attacker to log in to the affected system and access sensitive data as the low-privileged user.&nbsp;
Note:&nbsp;If the FMC management interface does not have public internet access, the attack surface that is associated with this vulnerability is reduced.&nbsp;&nbsp;
Cisco has assigned this security advisory a Security Impact Rating (SIR) of High rather than Medium as the score indicates. The reason is that this vulnerability can be used with other Cisco Secure FMC Software vulnerabilities to elevate privileges.
- **Affected:** N/A

### [CVE-2026-76295](https://nvd.nist.gov/vuln/detail/CVE-2026-76295) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-21T23:17:27.443000+00:00
- **Last Modified:** 2026-10-30T15:44:38.093000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.4, 10.2.8, 10.0.11, and 9.4.16, and Splunk Secure Gateway versions below 3.10.12, 3.9.26, and 3.8.73, a user who does not hold the "admin" or "power" Splunk roles could view dashboard and report listings beyond the requested filter scope while remaining within objects that the user can access.
The vulnerability is possible because Splunk Secure Gateway does not neutralize special characters in values before it creates filters for dashboard and report requests.
For more information see About configuring role-based user access (https://help.splunk.com/en/splunk-enterprise/administer/manage-users-and-security/10.2/manage-splunk-platform-users-and-roles/about-configuring-role-based-user-access) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-76296](https://nvd.nist.gov/vuln/detail/CVE-2026-76296) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-10-21T23:17:27.570000+00:00
- **Last Modified:** 2026-10-30T15:36:42.620000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.4, 10.2.8, 10.0.11, and 9.4.16, a user who does not hold the "admin" or "power" Splunk roles could create, move, edit, or delete sourcetype renaming configurations that they own in apps that they do not have permission to access.
The vulnerability is possible when Splunk Web is turned on because Splunk Web does not verify the required app permissions before it performs sourcetype renaming operations.
For more information see Rename source types at search time (https://help.splunk.com/en/splunk-enterprise/get-started/get-data-in/10.6/configure-source-types/rename-source-types-at-search-time) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-76297](https://nvd.nist.gov/vuln/detail/CVE-2026-76297) (Modified)
- **CVSS Base Score:** 4.2
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-10-21T23:17:27.690000+00:00
- **Last Modified:** 2026-10-30T15:34:32.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.4, 10.2.8, 10.0.11, and 9.4.16, an unauthenticated user could trick a user that holds a role with the edit_federated_providers capability into turning off all federated search providers. Successful exploitation could temporarily prevent federated searches from retrieving data from remote datasets.
The vulnerability is possible because the federated provider Representational State Transfer (REST) API accepts GET requests for actions that change provider state.
The vulnerability requires the attacker to phish the affected user by tricking them into initiating a request within their browser. The unauthenticated user should not be able to exploit the vulnerability at will.
For more information see Run federated searches over remote Splunk platform deployments (https://help.splunk.com/en/splunk-enterprise/search/federated-search/10.6/run-federated-searches-across-other-splunk-deployments/run-federated-searches-over-remote-splunk-platform-deployments) and Define roles on the Splunk platform with capabilities (https://help.splunk.com/en/splunk-enterprise/administer/manage-users-and-security/10.4/manage-splunk-platform-users-and-roles/define-roles-on-the-splunk-platform-with-capabilities) in the Splunk documentation.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Dell (Total 35 | New 18 | Modified 17 | Unscored 1)

### [CVE-2026-103799](https://nvd.nist.gov/vuln/detail/CVE-2026-103799)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-10-28T10:18:59.100000+00:00
- **Last Modified:** 2026-10-28T10:18:59.100000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain Management Center, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain a Missing Authorization vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to unauthorized system operation on managed systems.
- **Affected:** N/A

### [CVE-2026-91913](https://nvd.nist.gov/vuln/detail/CVE-2026-91913)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-10-30T14:17:10.757000+00:00
- **Last Modified:** 2026-10-30T14:17:10.757000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111505](https://nvd.nist.gov/vuln/detail/CVE-2026-111505)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **Published:** 2026-10-30T12:16:35.070000+00:00
- **Last Modified:** 2026-10-30T12:16:35.070000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-91917](https://nvd.nist.gov/vuln/detail/CVE-2026-91917)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **Published:** 2026-10-30T13:20:53.097000+00:00
- **Last Modified:** 2026-10-30T13:20:53.097000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Input Validation vulnerability. A low privileged attacker with adjacent network access could potentially exploit this vulnerability, leading to Code execution.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-101213](https://nvd.nist.gov/vuln/detail/CVE-2026-101213)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **Published:** 2026-10-30T12:16:34.130000+00:00
- **Last Modified:** 2026-10-30T12:16:34.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Privilege Management vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Elevation of privileges.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-91912](https://nvd.nist.gov/vuln/detail/CVE-2026-91912)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **Published:** 2026-10-30T14:17:10.617000+00:00
- **Last Modified:** 2026-10-30T14:17:10.617000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Use of Hard-coded Cryptographic Key vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Information disclosure.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111504](https://nvd.nist.gov/vuln/detail/CVE-2026-111504)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **Published:** 2026-10-30T12:16:34.943000+00:00
- **Last Modified:** 2026-10-30T12:16:34.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Neutralization of Argument Delimiters in a Command ('Argument Injection') vulnerability.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-101214](https://nvd.nist.gov/vuln/detail/CVE-2026-101214)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **Published:** 2026-10-30T12:16:34.260000+00:00
- **Last Modified:** 2026-10-30T12:16:34.260000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-101210](https://nvd.nist.gov/vuln/detail/CVE-2026-101210)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **Published:** 2026-10-30T12:16:34+00:00
- **Last Modified:** 2026-10-30T12:16:34+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-91914](https://nvd.nist.gov/vuln/detail/CVE-2026-91914)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-10-30T14:17:10.900000+00:00
- **Last Modified:** 2026-10-30T14:17:10.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Authentication Bypass by Spoofing vulnerability. An unauthenticated attacker with adjacent network access could potentially exploit this vulnerability, leading to Session theft.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111503](https://nvd.nist.gov/vuln/detail/CVE-2026-111503)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **Published:** 2026-10-30T13:18:28.453000+00:00
- **Last Modified:** 2026-10-30T13:18:28.453000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-91915](https://nvd.nist.gov/vuln/detail/CVE-2026-91915)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **Published:** 2026-10-30T14:17:11.063000+00:00
- **Last Modified:** 2026-10-30T14:17:11.063000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection') vulnerability.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111499](https://nvd.nist.gov/vuln/detail/CVE-2026-111499)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **Published:** 2026-10-30T14:16:37.623000+00:00
- **Last Modified:** 2026-10-30T14:16:37.623000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Incorrect Permission Assignment for Critical Resource vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Protection mechanism bypass.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111500](https://nvd.nist.gov/vuln/detail/CVE-2026-111500)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2026-10-30T14:16:37.760000+00:00
- **Last Modified:** 2026-10-30T14:16:37.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains a Missing Authentication for Critical Function vulnerability. An unauthenticated attacker with adjacent network access could potentially exploit this vulnerability, leading to Server-side request forgery.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111501](https://nvd.nist.gov/vuln/detail/CVE-2026-111501)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **Published:** 2026-10-30T13:18:28.203000+00:00
- **Last Modified:** 2026-10-30T13:18:28.203000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Improper Restriction of Excessive Authentication Attempts vulnerability. An unauthenticated attacker with adjacent network access could potentially exploit this vulnerability, leading to Launch of phishing attacks.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111498](https://nvd.nist.gov/vuln/detail/CVE-2026-111498)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **Published:** 2026-10-30T14:16:37.463000+00:00
- **Last Modified:** 2026-10-30T14:16:37.463000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** OpenManage Enterprise contains an Improper Resource Locking vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to Protection mechanism bypass.
- **Affected:** OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-111502](https://nvd.nist.gov/vuln/detail/CVE-2026-111502)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **Published:** 2026-10-30T13:18:28.333000+00:00
- **Last Modified:** 2026-10-30T13:18:28.333000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains an Insufficiently Protected Credentials vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to Information disclosure.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-101209](https://nvd.nist.gov/vuln/detail/CVE-2026-101209)
- **CVSS Base Score:** 2.7
- **Severity:** LOW
- **Published:** 2026-10-30T12:16:33.867000+00:00
- **Last Modified:** 2026-10-30T12:16:33.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell OpenManage Enterprise contains a Server-Side Request Forgery (SSRF) vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to Information exposure.
- **Affected:** Dell OpenManage Enterprise version prior to 4.8.0

### [CVE-2026-86400](https://nvd.nist.gov/vuln/detail/CVE-2026-86400) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-28T09:17:08.040000+00:00
- **Last Modified:** 2026-10-30T04:18:27.610000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Authentication vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges. This is a critical severity vulnerability as it allows an attacker to take complete control of the system. Dell recommends customers to upgrade at the earliest opportunity.
- **Affected:** N/A

### [CVE-2026-86397](https://nvd.nist.gov/vuln/detail/CVE-2026-86397) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-28T09:17:07.663000+00:00
- **Last Modified:** 2026-10-30T04:18:26.990000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Authentication vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to privileged account creation. This is a critical severity vulnerability as it allows an attacker to take complete control of the system. Dell recommends customers to upgrade at the earliest opportunity.
- **Affected:** N/A

### [CVE-2026-86384](https://nvd.nist.gov/vuln/detail/CVE-2026-86384) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-28T09:51:07.110000+00:00
- **Last Modified:** 2026-10-29T10:45:44.969000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Use of Hard-coded Cryptographic Key vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to credential exposure. The credentials may be used to access the system with privileges of the compromised user.
- **Affected:** N/A

### [CVE-2026-103780](https://nvd.nist.gov/vuln/detail/CVE-2026-103780) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.8% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-10-28T10:14:39.716000+00:00
- **Last Modified:** 2026-10-29T10:45:43.826000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain a Stack-based Buffer Overflow vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to command execution.
- **Affected:** N/A

### [CVE-2026-103792](https://nvd.nist.gov/vuln/detail/CVE-2026-103792) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-28T10:26:41.330000+00:00
- **Last Modified:** 2026-10-29T10:45:43.691000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain Management Center, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to Unauthorized access to managed systems.
- **Affected:** N/A

### [CVE-2025-38728](https://nvd.nist.gov/vuln/detail/CVE-2025-38728) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2025-09-04T16:15:42.867000+00:00
- **Last Modified:** 2026-10-30T13:18:07.957000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The Linux kernel has a vulnerability in the smb3 module that can cause a slab out of bounds error during mount to ksmbd due to a missing check in parse_server_interfaces().
- **Affected:** linux_kernel version 4.18, 6.17
- **Affected:** debian_linux version 11.0

### [CVE-2026-90717](https://nvd.nist.gov/vuln/detail/CVE-2026-90717) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-10-28T09:17:08.297000+00:00
- **Last Modified:** 2026-10-30T04:18:28.360000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain Management Center, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Authentication Bypass by Spoofing vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to Elevation of privileges. This vulnerability could impact other managed Data Domain systems.
- **Affected:** N/A

### [CVE-2026-86398](https://nvd.nist.gov/vuln/detail/CVE-2026-86398) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-10-28T09:17:07.790000+00:00
- **Last Modified:** 2026-10-30T04:18:27.150000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to filesystem access for attacker.
- **Affected:** N/A

### [CVE-2026-86396](https://nvd.nist.gov/vuln/detail/CVE-2026-86396) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 2.2% chance of exploitation in 30 days (82nd percentile)
- **Published:** 2026-10-28T09:17:07.540000+00:00
- **Last Modified:** 2026-10-30T04:18:26.840000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to command execution.
- **Affected:** N/A

### [CVE-2026-72144](https://nvd.nist.gov/vuln/detail/CVE-2026-72144) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-08-15T06:21:32.067000+00:00
- **Last Modified:** 2026-10-30T13:19:47.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel has been resolved by adding missing cleanup calls in the init error path.
- **Affected:** Linux kernel version affected by platform/x86: dell-laptop fix

### [CVE-2026-86399](https://nvd.nist.gov/vuln/detail/CVE-2026-86399) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 2.2% chance of exploitation in 30 days (82nd percentile)
- **Published:** 2026-10-28T09:17:07.913000+00:00
- **Last Modified:** 2026-10-30T04:18:27.357000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to Command execution.
- **Affected:** N/A

### [CVE-2026-86395](https://nvd.nist.gov/vuln/detail/CVE-2026-86395) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 2.2% chance of exploitation in 30 days (82nd percentile)
- **Published:** 2026-10-28T09:17:07.400000+00:00
- **Last Modified:** 2026-10-30T04:18:26.680000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain Virtual Edition, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to Command execution.
- **Affected:** N/A

### [CVE-2026-86394](https://nvd.nist.gov/vuln/detail/CVE-2026-86394) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 2.2% chance of exploitation in 30 days (82nd percentile)
- **Published:** 2026-10-28T10:17:10.990000+00:00
- **Last Modified:** 2026-10-30T04:18:26.470000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to Command execution.
- **Affected:** N/A

### [CVE-2026-86393](https://nvd.nist.gov/vuln/detail/CVE-2026-86393) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-28T10:17:10.860000+00:00
- **Last Modified:** 2026-10-30T04:18:26.257000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Privilege Management vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to Elevation of privileges.
- **Affected:** N/A

### [CVE-2026-86389](https://nvd.nist.gov/vuln/detail/CVE-2026-86389) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-10-28T10:17:10.150000+00:00
- **Last Modified:** 2026-10-30T04:18:26.020000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Integer Overflow or Wraparound vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to Code execution.
- **Affected:** N/A

### [CVE-2026-90720](https://nvd.nist.gov/vuln/detail/CVE-2026-90720) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-10-28T09:17:08.550000+00:00
- **Last Modified:** 2026-10-30T04:18:28.530000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, Feature Release versions 7.7.1.0 through 8.8, LTS2024 release versions 7.13.1.0 through 7.13.1.80, LTS2025 release versions 8.3.1.0 through 8.3.1.40, LTS2026 release versions 8.6.1.0 through 8.6.1.20, contain an Improper Validation of Integrity Check Value vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to Protection mechanism bypass.
- **Affected:** N/A

### [CVE-2026-93129](https://nvd.nist.gov/vuln/detail/CVE-2026-93129) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-09-17T17:18:07.693000+00:00
- **Last Modified:** 2026-10-30T13:20:58.200000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A buffer overread vulnerability in the Linux kernel's platform/x86: dell-wmi-base module has been resolved.
- **Affected:** Linux kernel version platform/x86: dell-wmi-base


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 10 | New 0 | Modified 10 | Unscored 0)

### [CVE-2026-107656](https://nvd.nist.gov/vuln/detail/CVE-2026-107656) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-10-26T13:45:03.962000+00:00
- **Last Modified:** 2026-10-27T06:54:55.555000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An authentication bypass using an alternate path or channel vulnerability in Fortinet FortiSandbox 5.0.0 through 5.0.6, FortiSandbox 4.4.0 through 4.4.9, FortiSandbox 4.2 all versions, FortiSandbox PaaS 5.0.0 through 5.0.6, FortiSandbox PaaS 4.4 all versions, FortiSandbox PaaS 4.2 all versions may allow attacker to execute unauthorized code or commands via crafted HTTP requests
- **Affected:** N/A

### [CVE-2026-84387](https://nvd.nist.gov/vuln/detail/CVE-2026-84387) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.6% chance of exploitation in 30 days (75th percentile)
- **Published:** 2026-09-08T17:18:37.290000+00:00
- **Last Modified:** 2026-10-29T17:18:10.893000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An Improper Neutralization of Special Elements used in a Command ('Command Injection') vulnerability in Fortinet FortiSandbox versions.
- **Affected:** FortiSandbox version 5.2.0, 5.0.0 through 5.0.6, 4.4.0 through 4.4.9, 4.2 all versions

### [CVE-2026-23705](https://nvd.nist.gov/vuln/detail/CVE-2026-23705) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-13T18:17:23.320000+00:00
- **Last Modified:** 2026-10-29T16:18:08.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability in Fortinet products.
- **Affected:** FortiAnalyzer version 7.6.0 through 7.6.2, 7.4.0 through 7.4.6, 7.2.0 through 7.2.13
- **Affected:** FortiManager version 7.4.0 through 7.4.6, 7.2 all versions

### [CVE-2026-68293](https://nvd.nist.gov/vuln/detail/CVE-2026-68293) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-08-10T13:20:18.693000+00:00
- **Last Modified:** 2026-10-30T13:19:43.127000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A buffer overflow vulnerability in the Linux kernel's mlx5 module has been resolved by extending the mcia_reg layout to 32 dwords.
- **Affected:** N/A

### [CVE-2026-39814](https://nvd.nist.gov/vuln/detail/CVE-2026-39814) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-04-14T16:16:45.850000+00:00
- **Last Modified:** 2026-10-29T17:18:09.020000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple Relative Path Traversal vulnerabilities in Fortinet FortiWeb may allow a local privileged attacker to execute unauthorized code on the underlying system via crafted CLI commands.
- **Affected:** FortiWeb version 8.0.0 through 8.0.2, 7.6.0 through 7.6.6, 7.4.1 through 7.4.13, 7.2.7 through 7.2.13, 7.0.10 through 7.0.12

### [CVE-2026-59837](https://nvd.nist.gov/vuln/detail/CVE-2026-59837) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (52nd percentile)
- **Published:** 2026-07-14T16:17:02.853000+00:00
- **Last Modified:** 2026-10-29T17:18:09.923000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A stack-based buffer overflow vulnerability in Fortinet FortiOS and FortiProxy may allow a privileged authenticated attacker to execute arbitrary code or commands via crafted HTTP requests.
- **Affected:** FortiProxy version 7.4.0 through 7.4.13, 7.2 all versions
- **Affected:** FortiOS version 7.4.0 through 7.4.1, 7.2 all versions, 7.0 all versions, 6.4 all versions
- **Affected:** FortiPAM version 9 versions from 1.0 all versions through 1.8.0 through 1.8.2

### [CVE-2026-71408](https://nvd.nist.gov/vuln/detail/CVE-2026-71408) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (50th percentile)
- **Published:** 2026-08-12T13:17:25.677000+00:00
- **Last Modified:** 2026-10-29T17:18:10.297000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A allocation of resources without limits or throttling vulnerability in Fortinet FortiOS may allow an unauthenticated attacker to perform a slow HTTP DoS attack on the web interface via crafted HTTP requests.
- **Affected:** FortiOS version 7.6.0 through 7.6.6, 7.4 all versions, 7.2 all versions, 7.0 all versions, 6.4 all versions

### [CVE-2026-106170](https://nvd.nist.gov/vuln/detail/CVE-2026-106170) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T17:37:10.883000+00:00
- **Last Modified:** 2026-10-16T15:31:56.123000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An Uncaught Exception vulnerability [CWE-248] vulnerability in Fortinet FortiSandbox 5.2.0 through 5.2.1, FortiSandbox 5.0.0 through 5.0.6, FortiSandbox 4.4 all versions may allow  a privileged attacker to deny access to the GUI and CLI persistently via crafted HTTP requests.
- **Affected:** N/A

### [CVE-2026-84392](https://nvd.nist.gov/vuln/detail/CVE-2026-84392) (Modified)
- **CVSS Base Score:** 2.7
- **Severity:** LOW
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-09-08T17:18:37.670000+00:00
- **Last Modified:** 2026-10-29T17:18:11.017000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A NULL Pointer Dereference vulnerability in Fortinet FortiOS and FortiPAM may allow an authenticated attacker to crash the httpsd daemon via crafted HTTP requests.
- **Affected:** FortiOS version 7.4 all versions, 7.2 all versions, 7.0 all versions, 6.4 all versions
- **Affected:** FortiPAM version 10 versions from 1.0 all versions through 1.9.0
- **Affected:** FortiProxy version 7.6.0 through 7.6.6, 7.4 all versions, 7.2 all versions

### [CVE-2026-106175](https://nvd.nist.gov/vuln/detail/CVE-2026-106175) (Modified)
- **CVSS Base Score:** 2.3
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-10-13T18:17:14.823000+00:00
- **Last Modified:** 2026-10-29T17:17:56.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A Double Free vulnerability [CWE-415] in Fortinet products may allow a local authenticated attacker to crash the newcli daemon via crafted CLI commands.
- **Affected:** FortiOS version 7.6.0 through 7.6.8, 7.4 all versions, 7.2 all versions, 7.0 all versions
- **Affected:** FortiProxy version 7.6.0 through 7.6.6, 7.4 all versions, 7.2 all versions, 7.0 all versions
- **Affected:** FortiSwitch version 7.6.0 through 7.6.6, 7.4 all versions, 7.2 all versions


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 236 | New 2 | Modified 234 | Unscored 0)

### [CVE-2026-107239](https://nvd.nist.gov/vuln/detail/CVE-2026-107239)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-29T23:16:54.887000+00:00
- **Last Modified:** 2026-10-29T23:16:54.887000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability allowing a member of the Veeam Virtualization Extensions Users group to perform remote code execution (RCE) on servers running the Veeam Management Pack for Microsoft System Center Collector service.
- **Affected:** Veeam Management Pack for Microsoft System Center Collector service

### [CVE-2026-107238](https://nvd.nist.gov/vuln/detail/CVE-2026-107238)
- **CVSS Base Score:** 8.7
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-10-29T23:16:54.760000+00:00
- **Last Modified:** 2026-10-29T23:16:54.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability allowing an authenticated domain user to perform remote code execution (RCE) as the LocalSystem account on servers running the Veeam Management Pack for Microsoft System Center Collector service.
- **Affected:** Veeam Management Pack for Microsoft System Center Collector service

### [CVE-2026-111497](https://nvd.nist.gov/vuln/detail/CVE-2026-111497) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 82.6% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-10-22T14:17:37.190000+00:00
- **Last Modified:** 2026-10-30T11:17:32.020000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-27
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A buffer overflow vulnerability in the Brotli decoder (c/dec/decode.c) in Google Brotli versions 1.0.3 through 1.2.0 on all platforms allows a remote unauthenticated attacker to corrupt adjacent decoder state memory, disclose sensitive memory contents, cause a denial of service, or potentially execute arbitrary code using a crafted Brotli-compressed stream.





Users need to update any Brotli libraries or binaries between 1.0.3 through 1.2.0 to the latest available version: 1.0.10 or 1.1.1 or 1.2.1.
- **PoC References:**
  - [https://github.com/andybalholm/brotli/releases/tag/v1.2.7](https://github.com/andybalholm/brotli/releases/tag/v1.2.7)
  - [https://github.com/advisories/GHSA-9v8h-qqgm-4m35](https://github.com/advisories/GHSA-9v8h-qqgm-4m35)
  - [https://github.com/dotnet/announcements/issues/494](https://github.com/dotnet/announcements/issues/494)
  - [https://github.com/google/brotli/releases/tag/v1.0.10](https://github.com/google/brotli/releases/tag/v1.0.10)
  - [https://github.com/google/brotli/releases/tag/v1.1.1](https://github.com/google/brotli/releases/tag/v1.1.1)
- **Affected:** N/A

### [CVE-2026-83693](https://nvd.nist.gov/vuln/detail/CVE-2026-83693) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-10-13T19:20:12.390000+00:00
- **Last Modified:** 2026-10-29T20:49:34.373000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Error Reporting allows an unauthorized attacker to execute code over a network.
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

### [CVE-2026-83517](https://nvd.nist.gov/vuln/detail/CVE-2026-83517) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-10-13T19:19:57.447000+00:00
- **Last Modified:** 2026-10-29T20:00:29.097000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Windows Media Foundation allows an unauthorized attacker to execute code over a network.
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

### [CVE-2026-83519](https://nvd.nist.gov/vuln/detail/CVE-2026-83519) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-10-13T19:19:57.757000+00:00
- **Last Modified:** 2026-10-29T20:00:14.243000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Error Reporting allows an unauthorized attacker to execute code over a network.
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

### [CVE-2026-83578](https://nvd.nist.gov/vuln/detail/CVE-2026-83578) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-10-13T19:20:00.457000+00:00
- **Last Modified:** 2026-10-29T19:59:34.033000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Windows PowerShell allows an unauthorized attacker to execute code over a network.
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

### [CVE-2026-83748](https://nvd.nist.gov/vuln/detail/CVE-2026-83748) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:20:20.500000+00:00
- **Last Modified:** 2026-10-29T19:04:51.200000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Error Reporting allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83910](https://nvd.nist.gov/vuln/detail/CVE-2026-83910) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-10-13T19:20:46.063000+00:00
- **Last Modified:** 2026-10-29T18:18:54.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in RPC Runtime allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2024-53224](https://nvd.nist.gov/vuln/detail/CVE-2024-53224) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2024-12-27T14:15:30.583000+00:00
- **Last Modified:** 2026-10-30T13:17:46.010000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved: RDMA/mlx5: Move events notifier registration to be after device registration
- **Affected:** linux_kernel version linux_kernel

### [CVE-2026-96203](https://nvd.nist.gov/vuln/detail/CVE-2026-96203) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-10-29T16:20:09.003000+00:00
- **Last Modified:** 2026-10-30T04:18:30.887000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-96199](https://nvd.nist.gov/vuln/detail/CVE-2026-96199) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-10-29T16:20:08.737000+00:00
- **Last Modified:** 2026-10-30T04:18:30.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Edge version Chromium-based

### [CVE-2026-96198](https://nvd.nist.gov/vuln/detail/CVE-2026-96198) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-10-29T16:20:08.607000+00:00
- **Last Modified:** 2026-10-30T04:18:30.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Edge version Chromium-based

### [CVE-2026-96196](https://nvd.nist.gov/vuln/detail/CVE-2026-96196) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-10-29T16:20:08.477000+00:00
- **Last Modified:** 2026-10-30T04:18:30.417000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incomplete list of disallowed inputs in Microsoft Edge (Chromium-based) allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-96192](https://nvd.nist.gov/vuln/detail/CVE-2026-96192) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-10-29T16:20:08.347000+00:00
- **Last Modified:** 2026-10-30T04:18:30.280000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Edge for iOS allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Edge version iOS

### [CVE-2026-88077](https://nvd.nist.gov/vuln/detail/CVE-2026-88077) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-29T16:19:52.807000+00:00
- **Last Modified:** 2026-10-30T04:18:28.003000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-85897](https://nvd.nist.gov/vuln/detail/CVE-2026-85897) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-10-29T16:19:45.220000+00:00
- **Last Modified:** 2026-10-30T04:18:25.693000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Edge version Chromium-based

### [CVE-2026-85890](https://nvd.nist.gov/vuln/detail/CVE-2026-85890) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-10-29T16:19:45.017000+00:00
- **Last Modified:** 2026-10-30T04:18:25.537000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-83688](https://nvd.nist.gov/vuln/detail/CVE-2026-83688) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:20:11.453000+00:00
- **Last Modified:** 2026-10-29T20:50:31.953000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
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

### [CVE-2026-83725](https://nvd.nist.gov/vuln/detail/CVE-2026-83725) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-10-13T19:20:17.807000+00:00
- **Last Modified:** 2026-10-29T20:02:26.770000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Windows Search Component allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83716](https://nvd.nist.gov/vuln/detail/CVE-2026-83716) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:16.243000+00:00
- **Last Modified:** 2026-10-29T19:53:08.563000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Hyper-V allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83728](https://nvd.nist.gov/vuln/detail/CVE-2026-83728) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:18.330000+00:00
- **Last Modified:** 2026-10-29T19:47:51.993000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper validation of syntactic correctness of input in Windows Hyper-V allows an authorized attacker to perform spoofing locally.
- **Affected:** N/A

### [CVE-2026-83523](https://nvd.nist.gov/vuln/detail/CVE-2026-83523) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:19:58.450000+00:00
- **Last Modified:** 2026-10-29T18:24:23.233000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Image Acquisition allows an unauthorized attacker to execute code over a network.
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83923](https://nvd.nist.gov/vuln/detail/CVE-2026-83923) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-10-13T19:20:48.297000+00:00
- **Last Modified:** 2026-10-29T18:22:06.947000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Relative path traversal in OpenSSH for Windows allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83643](https://nvd.nist.gov/vuln/detail/CVE-2026-83643) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:20:05.150000+00:00
- **Last Modified:** 2026-10-29T18:19:08.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Error Reporting allows an unauthorized attacker to execute code over a network.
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

### [CVE-2026-83759](https://nvd.nist.gov/vuln/detail/CVE-2026-83759) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:20:22.380000+00:00
- **Last Modified:** 2026-10-29T18:15:36.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Windows Encrypting File System (EFS) allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83784](https://nvd.nist.gov/vuln/detail/CVE-2026-83784) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-10-13T19:20:27.570000+00:00
- **Last Modified:** 2026-10-29T17:06:05.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Absolute path traversal in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-96951](https://nvd.nist.gov/vuln/detail/CVE-2026-96951) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 9.8% chance of exploitation in 30 days (96th percentile)
- **Published:** 2026-10-13T19:22:07.760000+00:00
- **Last Modified:** 2026-10-29T16:20:22.137000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-13
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in Windows Shell allows an unauthorized attacker to bypass a security feature over a network.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-96951](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-96951)
- **Affected:** N/A

### [CVE-2026-96202](https://nvd.nist.gov/vuln/detail/CVE-2026-96202) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (61st percentile)
- **Published:** 2026-10-13T19:21:46.520000+00:00
- **Last Modified:** 2026-10-29T16:20:08.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Raw Image Extension allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83831](https://nvd.nist.gov/vuln/detail/CVE-2026-83831) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-10-27T21:19:08.030000+00:00
- **Last Modified:** 2026-10-29T16:19:15.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-80097](https://nvd.nist.gov/vuln/detail/CVE-2026-80097) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-09-08T17:13:54.810000+00:00
- **Last Modified:** 2026-10-14T23:09:11.812000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authentication in Microsoft Authenticator allows an unauthorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85899](https://nvd.nist.gov/vuln/detail/CVE-2026-85899) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-29T16:19:45.410000+00:00
- **Last Modified:** 2026-10-30T04:18:25.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Edge (Chromium-based) allows an authorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-83674](https://nvd.nist.gov/vuln/detail/CVE-2026-83674) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-10-13T19:20:09.393000+00:00
- **Last Modified:** 2026-10-29T20:51:14.063000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Weak authentication in Active Directory Federation Services (AD FS) allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022

### [CVE-2026-83522](https://nvd.nist.gov/vuln/detail/CVE-2026-83522) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-10-13T19:19:58.267000+00:00
- **Last Modified:** 2026-10-29T18:24:49.460000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Reliance on untrusted inputs in a security decision in Windows IKE Extension allows an unauthorized attacker to perform spoofing over a network.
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

### [CVE-2026-83914](https://nvd.nist.gov/vuln/detail/CVE-2026-83914) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-10-13T19:20:46.750000+00:00
- **Last Modified:** 2026-10-29T18:18:32.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft XML allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-88094](https://nvd.nist.gov/vuln/detail/CVE-2026-88094) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-10-13T19:21:27.320000+00:00
- **Last Modified:** 2026-10-29T16:19:54.767000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements in output used by a downstream component ('injection') in Azure Storage Library allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-85881](https://nvd.nist.gov/vuln/detail/CVE-2026-85881) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (52nd percentile)
- **Published:** 2026-10-13T19:21:15.190000+00:00
- **Last Modified:** 2026-10-29T19:54:59.780000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Microsoft Graphics Component allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-114148](https://nvd.nist.gov/vuln/detail/CVE-2026-114148) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-29T16:17:58.693000+00:00
- **Last Modified:** 2026-10-30T14:16:38.440000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect default permissions in ASP.NET Core allows an authorized attacker to elevate privileges locally.
- **Affected:** ASP.NET Core version default permissions

### [CVE-2026-83699](https://nvd.nist.gov/vuln/detail/CVE-2026-83699) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-10-13T19:20:13.480000+00:00
- **Last Modified:** 2026-10-30T13:33:11.083000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Client-Side Caching (CSC) Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83698](https://nvd.nist.gov/vuln/detail/CVE-2026-83698) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:20:13.293000+00:00
- **Last Modified:** 2026-10-30T13:08:53.323000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Client-Side Caching (CSC) Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69966](https://nvd.nist.gov/vuln/detail/CVE-2026-69966) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:19:06.983000+00:00
- **Last Modified:** 2026-10-29T20:56:50.333000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Microsoft Streaming Service allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-96108](https://nvd.nist.gov/vuln/detail/CVE-2026-96108) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:21:45.583000+00:00
- **Last Modified:** 2026-10-29T20:05:36.193000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83741](https://nvd.nist.gov/vuln/detail/CVE-2026-83741) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-10-13T19:20:19.983000+00:00
- **Last Modified:** 2026-10-29T20:03:56.043000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Internet Explorer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83513](https://nvd.nist.gov/vuln/detail/CVE-2026-83513) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:19:56.640000+00:00
- **Last Modified:** 2026-10-29T20:01:39.223000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83514](https://nvd.nist.gov/vuln/detail/CVE-2026-83514) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:19:56.930000+00:00
- **Last Modified:** 2026-10-29T20:01:16.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Partition Management Driver allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83735](https://nvd.nist.gov/vuln/detail/CVE-2026-83735) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-10-13T19:20:18.857000+00:00
- **Last Modified:** 2026-10-29T20:01:09.470000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Release of invalid pointer or reference in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83583](https://nvd.nist.gov/vuln/detail/CVE-2026-83583) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:20:02.367000+00:00
- **Last Modified:** 2026-10-29T19:58:47.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows Geotag Broker allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83586](https://nvd.nist.gov/vuln/detail/CVE-2026-83586) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:20:02.897000+00:00
- **Last Modified:** 2026-10-29T19:58:19.773000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Weak authentication in Windows Resilient File System (ReFS) Deduplication Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all
- **Affected:** windows_11_24h2 version all
- **Affected:** windows_11_25h2 version all
- **Affected:** windows_11_26h1 version all
- **Affected:** windows_11_26h2 version all
- **Affected:** windows_server_2025 version all

### [CVE-2026-83587](https://nvd.nist.gov/vuln/detail/CVE-2026-83587) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:03.033000+00:00
- **Last Modified:** 2026-10-29T19:57:50.823000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Core Messaging allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83641](https://nvd.nist.gov/vuln/detail/CVE-2026-83641) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:04.700000+00:00
- **Last Modified:** 2026-10-29T19:57:28.427000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Media allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83692](https://nvd.nist.gov/vuln/detail/CVE-2026-83692) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:12.240000+00:00
- **Last Modified:** 2026-10-29T19:56:29.323000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Bind Filter Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_11_26h2 version 26h2
- **Affected:** windows_server_2022 version 2022
- **Affected:** windows_server_2025 version 2025

### [CVE-2026-83700](https://nvd.nist.gov/vuln/detail/CVE-2026-83700) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:13.660000+00:00
- **Last Modified:** 2026-10-29T19:56:01.737000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Now Playing Session Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85864](https://nvd.nist.gov/vuln/detail/CVE-2026-85864) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:21:13.220000+00:00
- **Last Modified:** 2026-10-29T19:55:36.980000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper privilege management in Python allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-87692](https://nvd.nist.gov/vuln/detail/CVE-2026-87692) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 2.3% chance of exploitation in 30 days (83rd percentile)
- **Published:** 2026-10-13T19:21:21.683000+00:00
- **Last Modified:** 2026-10-29T19:52:04.607000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Exchange Server allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83721](https://nvd.nist.gov/vuln/detail/CVE-2026-83721) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:17.027000+00:00
- **Last Modified:** 2026-10-29T19:51:38.383000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83709](https://nvd.nist.gov/vuln/detail/CVE-2026-83709) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:15.200000+00:00
- **Last Modified:** 2026-10-29T19:49:56.310000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTLM allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83726](https://nvd.nist.gov/vuln/detail/CVE-2026-83726) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:17.983000+00:00
- **Last Modified:** 2026-10-29T19:48:49.893000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DWM Core Library allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83727](https://nvd.nist.gov/vuln/detail/CVE-2026-83727) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:18.153000+00:00
- **Last Modified:** 2026-10-29T19:48:16.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Overlay Filter allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83732](https://nvd.nist.gov/vuln/detail/CVE-2026-83732) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:20:18.503000+00:00
- **Last Modified:** 2026-10-29T19:47:31.840000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85829](https://nvd.nist.gov/vuln/detail/CVE-2026-85829) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-13T19:21:08.310000+00:00
- **Last Modified:** 2026-10-29T19:46:39.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Wired AutoConfig Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85832](https://nvd.nist.gov/vuln/detail/CVE-2026-85832) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:21:08.827000+00:00
- **Last Modified:** 2026-10-29T19:45:29.340000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Background Intelligent Transfer Service (BITS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85833](https://nvd.nist.gov/vuln/detail/CVE-2026-85833) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-13T19:21:09.117000+00:00
- **Last Modified:** 2026-10-29T19:45:04.367000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Modern Device Management (MDM) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85842](https://nvd.nist.gov/vuln/detail/CVE-2026-85842) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-13T19:21:10.197000+00:00
- **Last Modified:** 2026-10-29T19:43:31.580000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of externally-controlled format string in Windows Image Acquisition allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85843](https://nvd.nist.gov/vuln/detail/CVE-2026-85843) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:21:10.337000+00:00
- **Last Modified:** 2026-10-29T19:43:03.027000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Background Intelligent Transfer Service (BITS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85848](https://nvd.nist.gov/vuln/detail/CVE-2026-85848) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:21:10.860000+00:00
- **Last Modified:** 2026-10-29T19:41:28.200000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Background Intelligent Transfer Service (BITS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85849](https://nvd.nist.gov/vuln/detail/CVE-2026-85849) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:21:11.043000+00:00
- **Last Modified:** 2026-10-29T19:41:10.637000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Windows AppX Deployment Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85850](https://nvd.nist.gov/vuln/detail/CVE-2026-85850) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:21:11.207000+00:00
- **Last Modified:** 2026-10-29T19:40:26.500000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Release of invalid pointer or reference in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85851](https://nvd.nist.gov/vuln/detail/CVE-2026-85851) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:21:11.327000+00:00
- **Last Modified:** 2026-10-29T19:40:05.963000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows SmartScreen allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85858](https://nvd.nist.gov/vuln/detail/CVE-2026-85858) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-10-13T19:21:12.410000+00:00
- **Last Modified:** 2026-10-29T19:36:29.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Win32 Kernel Subsystem allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85860](https://nvd.nist.gov/vuln/detail/CVE-2026-85860) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-10-13T19:21:12.713000+00:00
- **Last Modified:** 2026-10-29T19:35:12.323000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Message Queuing Queue Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85861](https://nvd.nist.gov/vuln/detail/CVE-2026-85861) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-10-13T19:21:12.897000+00:00
- **Last Modified:** 2026-10-29T19:34:06.903000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Clipboard User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85863](https://nvd.nist.gov/vuln/detail/CVE-2026-85863) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-10-13T19:21:13.060000+00:00
- **Last Modified:** 2026-10-29T19:33:38.607000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Clipboard User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83753](https://nvd.nist.gov/vuln/detail/CVE-2026-83753) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:21.443000+00:00
- **Last Modified:** 2026-10-29T18:59:29.307000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Camera Frame Server Monitor allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83757](https://nvd.nist.gov/vuln/detail/CVE-2026-83757) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:22.063000+00:00
- **Last Modified:** 2026-10-29T18:43:07.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83712](https://nvd.nist.gov/vuln/detail/CVE-2026-83712) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:15.543000+00:00
- **Last Modified:** 2026-10-29T18:41:55.830000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Windows NTFS allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83704](https://nvd.nist.gov/vuln/detail/CVE-2026-83704) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:20:14.363000+00:00
- **Last Modified:** 2026-10-29T18:41:46.177000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83690](https://nvd.nist.gov/vuln/detail/CVE-2026-83690) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:20:11.853000+00:00
- **Last Modified:** 2026-10-29T18:34:17.527000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83691](https://nvd.nist.gov/vuln/detail/CVE-2026-83691) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:12.047000+00:00
- **Last Modified:** 2026-10-29T18:34:10.343000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows DHCP Server allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83758](https://nvd.nist.gov/vuln/detail/CVE-2026-83758) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:22.200000+00:00
- **Last Modified:** 2026-10-29T18:32:45.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Error Reporting allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83669](https://nvd.nist.gov/vuln/detail/CVE-2026-83669) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-10-13T19:20:08.700000+00:00
- **Last Modified:** 2026-10-29T18:25:41.727000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Error Reporting allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83678](https://nvd.nist.gov/vuln/detail/CVE-2026-83678) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:09.920000+00:00
- **Last Modified:** 2026-10-29T18:24:24.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows TCP/IP allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83679](https://nvd.nist.gov/vuln/detail/CVE-2026-83679) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:10.103000+00:00
- **Last Modified:** 2026-10-29T18:24:19.910000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Defender Firewall Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83659](https://nvd.nist.gov/vuln/detail/CVE-2026-83659) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:20:07.660000+00:00
- **Last Modified:** 2026-10-29T18:23:53.423000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Windows User Profile Service allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83654](https://nvd.nist.gov/vuln/detail/CVE-2026-83654) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:20:06.790000+00:00
- **Last Modified:** 2026-10-29T18:23:49.727000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Modern Device Management (MDM) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_11_26h2 version 26h2
- **Affected:** windows_server_2022 version 2022
- **Affected:** windows_server_2025 version 2025

### [CVE-2026-83650](https://nvd.nist.gov/vuln/detail/CVE-2026-83650) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:06.260000+00:00
- **Last Modified:** 2026-10-29T18:22:53.617000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Media allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83847](https://nvd.nist.gov/vuln/detail/CVE-2026-83847) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:20:33.300000+00:00
- **Last Modified:** 2026-10-29T18:21:31.007000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Account allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83863](https://nvd.nist.gov/vuln/detail/CVE-2026-83863) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:35.670000+00:00
- **Last Modified:** 2026-10-29T18:21:27.320000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Servicing Stack Updates allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83877](https://nvd.nist.gov/vuln/detail/CVE-2026-83877) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:20:38.310000+00:00
- **Last Modified:** 2026-10-29T18:21:02.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in HID Parser Library allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83902](https://nvd.nist.gov/vuln/detail/CVE-2026-83902) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-10-13T19:20:44.413000+00:00
- **Last Modified:** 2026-10-29T18:20:39.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Direct Composition allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83903](https://nvd.nist.gov/vuln/detail/CVE-2026-83903) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:20:44.593000+00:00
- **Last Modified:** 2026-10-29T18:20:36.287000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Direct Composition allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83912](https://nvd.nist.gov/vuln/detail/CVE-2026-83912) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-10-13T19:20:46.430000+00:00
- **Last Modified:** 2026-10-29T18:18:46.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Direct Composition allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83913](https://nvd.nist.gov/vuln/detail/CVE-2026-83913) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:20:46.607000+00:00
- **Last Modified:** 2026-10-29T18:18:41.193000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83918](https://nvd.nist.gov/vuln/detail/CVE-2026-83918) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-10-13T19:20:47.417000+00:00
- **Last Modified:** 2026-10-29T18:17:09.377000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83919](https://nvd.nist.gov/vuln/detail/CVE-2026-83919) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-13T19:20:47.593000+00:00
- **Last Modified:** 2026-10-29T18:17:06.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Internet Messaging API allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83920](https://nvd.nist.gov/vuln/detail/CVE-2026-83920) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-10-13T19:20:47.770000+00:00
- **Last Modified:** 2026-10-29T18:17:04.183000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83922](https://nvd.nist.gov/vuln/detail/CVE-2026-83922) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:20:48.127000+00:00
- **Last Modified:** 2026-10-29T18:16:58.247000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Direct Composition allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83569](https://nvd.nist.gov/vuln/detail/CVE-2026-83569) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:19:59.357000+00:00
- **Last Modified:** 2026-10-29T18:16:36.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in HID Parser Library allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-70110](https://nvd.nist.gov/vuln/detail/CVE-2026-70110) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:19:22.750000+00:00
- **Last Modified:** 2026-10-29T18:16:04.463000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Microsoft PostScript Printer Driver allows an unauthorized attacker to elevate privileges locally.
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

### [CVE-2026-70109](https://nvd.nist.gov/vuln/detail/CVE-2026-70109) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:19:22.577000+00:00
- **Last Modified:** 2026-10-29T18:15:36.490000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft PostScript Printer Driver allows an unauthorized attacker to elevate privileges locally.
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

### [CVE-2026-85318](https://nvd.nist.gov/vuln/detail/CVE-2026-85318) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-10-13T19:20:52.893000+00:00
- **Last Modified:** 2026-10-29T18:15:28.133000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Servicing Stack Updates allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83762](https://nvd.nist.gov/vuln/detail/CVE-2026-83762) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:20:22.863000+00:00
- **Last Modified:** 2026-10-29T18:14:39.220000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32K allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83763](https://nvd.nist.gov/vuln/detail/CVE-2026-83763) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-10-13T19:20:23.017000+00:00
- **Last Modified:** 2026-10-29T18:13:39.057000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows Input System allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83518](https://nvd.nist.gov/vuln/detail/CVE-2026-83518) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:19:57.633000+00:00
- **Last Modified:** 2026-10-29T18:11:23.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in RPC Runtime allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1

### [CVE-2026-83767](https://nvd.nist.gov/vuln/detail/CVE-2026-83767) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:24.897000+00:00
- **Last Modified:** 2026-10-29T17:37:46.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83769](https://nvd.nist.gov/vuln/detail/CVE-2026-83769) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-10-13T19:20:25.280000+00:00
- **Last Modified:** 2026-10-29T17:36:36.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in OpenSSH for Windows allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-62765](https://nvd.nist.gov/vuln/detail/CVE-2026-62765) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-10-27T22:17:29.267000+00:00
- **Last Modified:** 2026-10-30T14:17:07.377000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-118641](https://nvd.nist.gov/vuln/detail/CVE-2026-118641) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-10-28T19:17:31.897000+00:00
- **Last Modified:** 2026-10-29T21:17:15.900000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** n8n before 1.123.85, 2.x before 2.43.5, and 2.44.x before 2.44.1 contains an OData $filter injection vulnerability in the Microsoft Outlook contact lookup and Microsoft SharePoint v1 item update nodes, which build $filter string literals from expression-bindable parameters without escaping. Attackers who supply untrusted input to such workflows can inject single quotes to dump the bound mailbox's entire contact list or redirect SharePoint writes onto unintended list items within the stored credential's scope.
- **PoC References:**
  - [https://github.com/n8n-io/n8n/security/advisories/GHSA-mgpr-56r4-5c67](https://github.com/n8n-io/n8n/security/advisories/GHSA-mgpr-56r4-5c67)
- **Affected:** N/A

### [CVE-2026-83670](https://nvd.nist.gov/vuln/detail/CVE-2026-83670) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-10-13T19:20:08.860000+00:00
- **Last Modified:** 2026-10-29T20:52:09.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Function Discovery Service (fdwsd.dll) allows an unauthorized attacker to disclose information over a network.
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

### [CVE-2026-83739](https://nvd.nist.gov/vuln/detail/CVE-2026-83739) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:20:19.533000+00:00
- **Last Modified:** 2026-10-29T20:03:08.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Bluetooth Service allows an unauthorized attacker to execute code over an adjacent network.
- **Affected:** N/A

### [CVE-2026-83516](https://nvd.nist.gov/vuln/detail/CVE-2026-83516) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (71st percentile)
- **Published:** 2026-10-13T19:19:57.300000+00:00
- **Last Modified:** 2026-10-29T20:00:59.603000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Local Security Authority Subsystem Service (LSASS) allows an unauthorized attacker to deny service over a network.
- **Affected:** windows_10_1809
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_11_26h2
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2025

### [CVE-2026-83754](https://nvd.nist.gov/vuln/detail/CVE-2026-83754) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (52nd percentile)
- **Published:** 2026-10-13T19:20:21.597000+00:00
- **Last Modified:** 2026-10-29T18:58:20.433000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in OpenSSH for Windows allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83665](https://nvd.nist.gov/vuln/detail/CVE-2026-83665) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (71st percentile)
- **Published:** 2026-10-13T19:20:08.023000+00:00
- **Last Modified:** 2026-10-29T18:25:58.600000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows DHCP Server allows an unauthorized attacker to deny service over a network.
- **Affected:** windows_10_1809 version all
- **Affected:** windows_server_2012 - r2 version all
- **Affected:** windows_server_2016 version all
- **Affected:** windows_server_2019 version all
- **Affected:** windows_server_2022 version all

### [CVE-2026-83677](https://nvd.nist.gov/vuln/detail/CVE-2026-83677) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-10-13T19:20:09.793000+00:00
- **Last Modified:** 2026-10-29T18:24:30.053000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing release of memory after effective lifetime in Windows DHCP Client allows an unauthorized attacker to deny service over a network.
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83655](https://nvd.nist.gov/vuln/detail/CVE-2026-83655) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (71st percentile)
- **Published:** 2026-10-13T19:20:06.973000+00:00
- **Last Modified:** 2026-10-29T18:24:13.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Network Policy Server (NPS) allows an unauthorized attacker to deny service over a network.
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

### [CVE-2026-83645](https://nvd.nist.gov/vuln/detail/CVE-2026-83645) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (69th percentile)
- **Published:** 2026-10-13T19:20:05.500000+00:00
- **Last Modified:** 2026-10-29T18:18:28.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Allocation of resources without limits or throttling in Active Directory Federation Services (AD FS) allows an unauthorized attacker to deny service over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022

### [CVE-2026-83647](https://nvd.nist.gov/vuln/detail/CVE-2026-83647) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (70th percentile)
- **Published:** 2026-10-13T19:20:05.780000+00:00
- **Last Modified:** 2026-10-29T18:17:28.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Active Directory Domain Services allows an unauthorized attacker to deny service over a network.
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

### [CVE-2026-85319](https://nvd.nist.gov/vuln/detail/CVE-2026-85319) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-10-13T19:20:53.080000+00:00
- **Last Modified:** 2026-10-29T18:13:21.667000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Allocation of resources without limits or throttling in Active Directory Federation Services (AD FS) allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-85321](https://nvd.nist.gov/vuln/detail/CVE-2026-85321) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (64th percentile)
- **Published:** 2026-10-13T19:20:53.400000+00:00
- **Last Modified:** 2026-10-29T18:07:46.357000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Allocation of resources without limits or throttling in Active Directory Federation Services (AD FS) allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-96187](https://nvd.nist.gov/vuln/detail/CVE-2026-96187) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-10-29T16:20:08.143000+00:00
- **Last Modified:** 2026-10-30T14:17:11.230000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to disclose information over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-83715](https://nvd.nist.gov/vuln/detail/CVE-2026-83715) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:20:16.060000+00:00
- **Last Modified:** 2026-10-29T19:53:24.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Error Reporting allows an authorized attacker to perform tampering locally.
- **Affected:** N/A

### [CVE-2026-85856](https://nvd.nist.gov/vuln/detail/CVE-2026-85856) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:21:12.050000+00:00
- **Last Modified:** 2026-10-29T19:37:34.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Internet Connection Sharing (ICS) allows an authorized attacker to execute code over an adjacent network.
- **Affected:** N/A

### [CVE-2026-83696](https://nvd.nist.gov/vuln/detail/CVE-2026-83696) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:20:12.987000+00:00
- **Last Modified:** 2026-10-30T13:04:52.310000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Cloud Files Mini Filter Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83722](https://nvd.nist.gov/vuln/detail/CVE-2026-83722) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-10-13T19:20:17.173000+00:00
- **Last Modified:** 2026-10-30T12:59:21.580000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Local Security Authority Server (lsasrv) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70198](https://nvd.nist.gov/vuln/detail/CVE-2026-70198) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:19:33.910000+00:00
- **Last Modified:** 2026-10-29T20:54:49.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83666](https://nvd.nist.gov/vuln/detail/CVE-2026-83666) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-10-13T19:20:08.177000+00:00
- **Last Modified:** 2026-10-29T20:53:52.960000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Active Directory Certificate Services (AD CS) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022

### [CVE-2026-83694](https://nvd.nist.gov/vuln/detail/CVE-2026-83694) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:12.597000+00:00
- **Last Modified:** 2026-10-29T20:47:35.403000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Volume Manager Extension Driver allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-95943](https://nvd.nist.gov/vuln/detail/CVE-2026-95943) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-10-13T19:21:44.983000+00:00
- **Last Modified:** 2026-10-29T20:05:15.323000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Connected Devices Platform Service (Cdpsvc) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83740](https://nvd.nist.gov/vuln/detail/CVE-2026-83740) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:19.793000+00:00
- **Last Modified:** 2026-10-29T20:03:29.203000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Hello allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83738](https://nvd.nist.gov/vuln/detail/CVE-2026-83738) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-10-13T19:20:19.343000+00:00
- **Last Modified:** 2026-10-29T20:02:44.773000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83580](https://nvd.nist.gov/vuln/detail/CVE-2026-83580) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:20:00.910000+00:00
- **Last Modified:** 2026-10-29T19:59:16.927000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Client-Side Caching (CSC) Service allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-85943](https://nvd.nist.gov/vuln/detail/CVE-2026-85943) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-10-13T19:21:21.050000+00:00
- **Last Modified:** 2026-10-29T19:56:07.067000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Reliable Multicast Transport Driver (RMCAST) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83701](https://nvd.nist.gov/vuln/detail/CVE-2026-83701) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:13.810000+00:00
- **Last Modified:** 2026-10-29T19:55:39.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Now Playing Session Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83702](https://nvd.nist.gov/vuln/detail/CVE-2026-83702) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:13.973000+00:00
- **Last Modified:** 2026-10-29T19:55:16.733000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83687](https://nvd.nist.gov/vuln/detail/CVE-2026-83687) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:11.297000+00:00
- **Last Modified:** 2026-10-29T19:54:45.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Connected User Experiences and Telemetry allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83689](https://nvd.nist.gov/vuln/detail/CVE-2026-83689) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:11.650000+00:00
- **Last Modified:** 2026-10-29T19:54:23.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Error Reporting allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_11_26h2 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-83717](https://nvd.nist.gov/vuln/detail/CVE-2026-83717) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-10-13T19:20:16.407000+00:00
- **Last Modified:** 2026-10-29T19:52:36.503000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83718](https://nvd.nist.gov/vuln/detail/CVE-2026-83718) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:16.580000+00:00
- **Last Modified:** 2026-10-29T19:52:22.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83720](https://nvd.nist.gov/vuln/detail/CVE-2026-83720) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:16.903000+00:00
- **Last Modified:** 2026-10-29T19:51:58.557000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kerberos allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83724](https://nvd.nist.gov/vuln/detail/CVE-2026-83724) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:17.630000+00:00
- **Last Modified:** 2026-10-29T19:50:58.853000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Management Instrumentation allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83707](https://nvd.nist.gov/vuln/detail/CVE-2026-83707) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:14.853000+00:00
- **Last Modified:** 2026-10-29T19:50:41.150000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Event Tracing allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83708](https://nvd.nist.gov/vuln/detail/CVE-2026-83708) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:15.010000+00:00
- **Last Modified:** 2026-10-29T19:50:18.413000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83710](https://nvd.nist.gov/vuln/detail/CVE-2026-83710) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:15.377000+00:00
- **Last Modified:** 2026-10-29T19:49:31.740000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Device Association Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85834](https://nvd.nist.gov/vuln/detail/CVE-2026-85834) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-10-13T19:21:09.310000+00:00
- **Last Modified:** 2026-10-29T19:44:36.703000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows TCP/IP allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85846](https://nvd.nist.gov/vuln/detail/CVE-2026-85846) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-10-13T19:21:10.523000+00:00
- **Last Modified:** 2026-10-29T19:42:36.070000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Web Account Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85853](https://nvd.nist.gov/vuln/detail/CVE-2026-85853) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-10-13T19:21:11.623000+00:00
- **Last Modified:** 2026-10-29T19:39:08.070000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DWM Core Library allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85854](https://nvd.nist.gov/vuln/detail/CVE-2026-85854) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-10-13T19:21:11.780000+00:00
- **Last Modified:** 2026-10-29T19:38:34.787000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DWM Core Library allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85855](https://nvd.nist.gov/vuln/detail/CVE-2026-85855) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:21:11.930000+00:00
- **Last Modified:** 2026-10-29T19:38:04.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DWM Core Library allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83749](https://nvd.nist.gov/vuln/detail/CVE-2026-83749) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-10-13T19:20:20.693000+00:00
- **Last Modified:** 2026-10-29T19:03:33.673000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Overlay Filter allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83750](https://nvd.nist.gov/vuln/detail/CVE-2026-83750) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-10-13T19:20:20.893000+00:00
- **Last Modified:** 2026-10-29T19:02:26.230000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Error Reporting allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83751](https://nvd.nist.gov/vuln/detail/CVE-2026-83751) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:21.103000+00:00
- **Last Modified:** 2026-10-29T19:01:16.097000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows MIDI Service Module allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83752](https://nvd.nist.gov/vuln/detail/CVE-2026-83752) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-10-13T19:20:21.243000+00:00
- **Last Modified:** 2026-10-29T19:00:43.613000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83675](https://nvd.nist.gov/vuln/detail/CVE-2026-83675) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:09.527000+00:00
- **Last Modified:** 2026-10-29T18:25:23.837000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_24h2 version all
- **Affected:** windows_11_25h2 version all
- **Affected:** windows_11_26h1 version all
- **Affected:** windows_11_26h2 version all
- **Affected:** windows_server_2025 version all

### [CVE-2026-83676](https://nvd.nist.gov/vuln/detail/CVE-2026-83676) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:09.653000+00:00
- **Last Modified:** 2026-10-29T18:25:19.880000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_11_26h2 version 26h2
- **Affected:** windows_server_2022 version 2022
- **Affected:** windows_server_2025 version 2025

### [CVE-2026-83680](https://nvd.nist.gov/vuln/detail/CVE-2026-83680) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-10-13T19:20:10.233000+00:00
- **Last Modified:** 2026-10-29T18:23:24.750000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Installer allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83682](https://nvd.nist.gov/vuln/detail/CVE-2026-83682) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:10.527000+00:00
- **Last Modified:** 2026-10-29T18:23:17.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows TCP/IP allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-83846](https://nvd.nist.gov/vuln/detail/CVE-2026-83846) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-10-13T19:20:33.147000+00:00
- **Last Modified:** 2026-10-29T18:21:39.253000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Connected Devices Platform Service (Cdpsvc) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83868](https://nvd.nist.gov/vuln/detail/CVE-2026-83868) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-10-13T19:20:36.517000+00:00
- **Last Modified:** 2026-10-29T18:21:23.953000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Microsoft Bluetooth Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83901](https://nvd.nist.gov/vuln/detail/CVE-2026-83901) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:44.220000+00:00
- **Last Modified:** 2026-10-29T18:20:48.167000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Win32 Kernel Subsystem allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83644](https://nvd.nist.gov/vuln/detail/CVE-2026-83644) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:05.340000+00:00
- **Last Modified:** 2026-10-29T18:19:45.417000+00:00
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

### [CVE-2026-83908](https://nvd.nist.gov/vuln/detail/CVE-2026-83908) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:45.700000+00:00
- **Last Modified:** 2026-10-29T18:19:31.763000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Release of invalid pointer or reference in RPC Runtime allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83911](https://nvd.nist.gov/vuln/detail/CVE-2026-83911) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:46.250000+00:00
- **Last Modified:** 2026-10-29T18:18:51.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Storage allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83915](https://nvd.nist.gov/vuln/detail/CVE-2026-83915) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:46.927000+00:00
- **Last Modified:** 2026-10-29T18:18:25.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Diagnostic Policy Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83916](https://nvd.nist.gov/vuln/detail/CVE-2026-83916) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:47.080000+00:00
- **Last Modified:** 2026-10-29T18:18:22.500000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Error Reporting allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83917](https://nvd.nist.gov/vuln/detail/CVE-2026-83917) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:47.253000+00:00
- **Last Modified:** 2026-10-29T18:18:19.523000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows ALPC allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83921](https://nvd.nist.gov/vuln/detail/CVE-2026-83921) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-10-13T19:20:47.947000+00:00
- **Last Modified:** 2026-10-29T18:17:01.510000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83564](https://nvd.nist.gov/vuln/detail/CVE-2026-83564) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:19:58.570000+00:00
- **Last Modified:** 2026-10-29T18:05:34.373000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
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

### [CVE-2026-85828](https://nvd.nist.gov/vuln/detail/CVE-2026-85828) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-10-13T19:21:08.137000+00:00
- **Last Modified:** 2026-10-29T17:58:40.283000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in WebDAV allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83785](https://nvd.nist.gov/vuln/detail/CVE-2026-83785) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:20:27.863000+00:00
- **Last Modified:** 2026-10-29T16:17:07.873000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows COM+ Event System Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83706](https://nvd.nist.gov/vuln/detail/CVE-2026-83706) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-13T19:20:14.730000+00:00
- **Last Modified:** 2026-10-29T18:41:51.027000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85841](https://nvd.nist.gov/vuln/detail/CVE-2026-85841) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (50th percentile)
- **Published:** 2026-10-13T19:21:10.050000+00:00
- **Last Modified:** 2026-10-29T19:44:05.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows DHCP Server allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83667](https://nvd.nist.gov/vuln/detail/CVE-2026-83667) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.2% chance of exploitation in 30 days (69th percentile)
- **Published:** 2026-10-13T19:20:08.333000+00:00
- **Last Modified:** 2026-10-29T20:53:15.573000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Active Directory Domain Services allows an authorized attacker to deny service over a network.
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

### [CVE-2026-96206](https://nvd.nist.gov/vuln/detail/CVE-2026-96206) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-10-13T19:21:46.757000+00:00
- **Last Modified:** 2026-10-29T20:04:36.877000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Subsystem for Linux allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83683](https://nvd.nist.gov/vuln/detail/CVE-2026-83683) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.3% chance of exploitation in 30 days (70th percentile)
- **Published:** 2026-10-13T19:20:10.707000+00:00
- **Last Modified:** 2026-10-29T19:57:08.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Absolute path traversal in Windows Encrypting File System (EFS) allows an authorized attacker to disclose information over a network.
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

### [CVE-2026-83685](https://nvd.nist.gov/vuln/detail/CVE-2026-83685) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.3% chance of exploitation in 30 days (70th percentile)
- **Published:** 2026-10-13T19:20:10.903000+00:00
- **Last Modified:** 2026-10-29T19:56:45.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows IKE Extension allows an authorized attacker to deny service over a network.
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

### [CVE-2026-83703](https://nvd.nist.gov/vuln/detail/CVE-2026-83703) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (52nd percentile)
- **Published:** 2026-10-13T19:20:14.177000+00:00
- **Last Modified:** 2026-10-29T19:54:59.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Wi-Fi Driver allows an unauthorized attacker to deny service over an adjacent network.
- **Affected:** N/A

### [CVE-2026-85840](https://nvd.nist.gov/vuln/detail/CVE-2026-85840) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.0% chance of exploitation in 30 days (61st percentile)
- **Published:** 2026-10-13T19:21:09.873000+00:00
- **Last Modified:** 2026-10-29T19:44:22.507000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Files or directories accessible to external parties in Windows Event Viewer allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-85847](https://nvd.nist.gov/vuln/detail/CVE-2026-85847) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-13T19:21:10.683000+00:00
- **Last Modified:** 2026-10-29T19:41:45.620000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Print Spooler Components allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-85859](https://nvd.nist.gov/vuln/detail/CVE-2026-85859) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-10-13T19:21:12.540000+00:00
- **Last Modified:** 2026-10-29T19:35:31.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Message Queuing Queue Manager allows an authorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-83671](https://nvd.nist.gov/vuln/detail/CVE-2026-83671) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:20:09.060000+00:00
- **Last Modified:** 2026-10-29T18:25:36.387000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Hyper-V allows an authorized attacker to disclose information locally.
- **Affected:** windows_10_1809 version all
- **Affected:** windows_10_21h2 version all
- **Affected:** windows_10_22h2 version all
- **Affected:** windows_11_23h2 version all
- **Affected:** windows_11_24h2 version all
- **Affected:** windows_11_25h2 version all
- **Affected:** windows_11_26h1 version all
- **Affected:** windows_11_26h2 version all
- **Affected:** windows_server_2019 version all
- **Affected:** windows_server_2022 version all
- **Affected:** windows_server_2025 version all

### [CVE-2026-83521](https://nvd.nist.gov/vuln/detail/CVE-2026-83521) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-10-13T19:19:58.087000+00:00
- **Last Modified:** 2026-10-29T18:25:14.607000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows IKE Extension allows an authorized attacker to disclose information over a network.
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

### [CVE-2026-83651](https://nvd.nist.gov/vuln/detail/CVE-2026-83651) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.0% chance of exploitation in 30 days (64th percentile)
- **Published:** 2026-10-13T19:20:06.437000+00:00
- **Last Modified:** 2026-10-29T18:23:26+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows GDI allows an unauthorized attacker to disclose information over a network.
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

### [CVE-2026-83649](https://nvd.nist.gov/vuln/detail/CVE-2026-83649) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.2% chance of exploitation in 30 days (69th percentile)
- **Published:** 2026-10-13T19:20:06.100000+00:00
- **Last Modified:** 2026-10-29T18:22:30.653000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Local Security Authority Subsystem Service (LSASS) allows an authorized attacker to deny service over a network.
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

### [CVE-2026-83648](https://nvd.nist.gov/vuln/detail/CVE-2026-83648) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.2% chance of exploitation in 30 days (69th percentile)
- **Published:** 2026-10-13T19:20:05.953000+00:00
- **Last Modified:** 2026-10-29T18:22:06.463000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Active Directory Domain Services allows an authorized attacker to deny service over a network.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_11_26h2 version 26h2
- **Affected:** windows_server_2022 version 2022
- **Affected:** windows_server_2025 version 2025

### [CVE-2026-83906](https://nvd.nist.gov/vuln/detail/CVE-2026-83906) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.0% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-10-13T19:20:45.400000+00:00
- **Last Modified:** 2026-10-29T18:20:21.920000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect implementation of authentication algorithm in Windows Shell allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-83515](https://nvd.nist.gov/vuln/detail/CVE-2026-83515) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.0% chance of exploitation in 30 days (64th percentile)
- **Published:** 2026-10-13T19:19:57.117000+00:00
- **Last Modified:** 2026-10-29T18:10:33.073000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in RPC Runtime allows an unauthorized attacker to disclose information over a network.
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

### [CVE-2026-83719](https://nvd.nist.gov/vuln/detail/CVE-2026-83719) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-10-13T19:20:16.753000+00:00
- **Last Modified:** 2026-10-30T13:39:57.903000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Servicing Stack Updates allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83695](https://nvd.nist.gov/vuln/detail/CVE-2026-83695) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:20:12.783000+00:00
- **Last Modified:** 2026-10-30T13:00:35.660000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Event Logging Service allows an authorized attacker to disclose information locally.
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

### [CVE-2026-69967](https://nvd.nist.gov/vuln/detail/CVE-2026-69967) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:19:07.167000+00:00
- **Last Modified:** 2026-10-29T20:55:43.453000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Overlay Filter allows an authorized attacker to disclose information locally.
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

### [CVE-2026-83760](https://nvd.nist.gov/vuln/detail/CVE-2026-83760) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-10-13T19:20:22.543000+00:00
- **Last Modified:** 2026-10-29T20:04:57.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Bluetooth Driver allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83737](https://nvd.nist.gov/vuln/detail/CVE-2026-83737) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:20:19.137000+00:00
- **Last Modified:** 2026-10-29T20:02:00.967000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83736](https://nvd.nist.gov/vuln/detail/CVE-2026-83736) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-10-13T19:20:18.983000+00:00
- **Last Modified:** 2026-10-29T20:01:26.940000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83571](https://nvd.nist.gov/vuln/detail/CVE-2026-83571) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:19:59.680000+00:00
- **Last Modified:** 2026-10-29T19:59:51.920000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Audio Service allows an authorized attacker to disclose information locally.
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

### [CVE-2026-83705](https://nvd.nist.gov/vuln/detail/CVE-2026-83705) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:20:14.547000+00:00
- **Last Modified:** 2026-10-29T19:54:09.037000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows HTTP.sys allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83713](https://nvd.nist.gov/vuln/detail/CVE-2026-83713) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (61st percentile)
- **Published:** 2026-10-13T19:20:15.703000+00:00
- **Last Modified:** 2026-10-29T19:53:54.400000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83714](https://nvd.nist.gov/vuln/detail/CVE-2026-83714) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-10-13T19:20:15.877000+00:00
- **Last Modified:** 2026-10-29T19:53:40.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows HTTP.sys allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83723](https://nvd.nist.gov/vuln/detail/CVE-2026-83723) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:20:17.437000+00:00
- **Last Modified:** 2026-10-29T19:51:13.437000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Event Logging Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83733](https://nvd.nist.gov/vuln/detail/CVE-2026-83733) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:20:18.673000+00:00
- **Last Modified:** 2026-10-29T19:46:54.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Print Spooler Components allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85830](https://nvd.nist.gov/vuln/detail/CVE-2026-85830) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:21:08.490000+00:00
- **Last Modified:** 2026-10-29T19:46:18.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Installer allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85831](https://nvd.nist.gov/vuln/detail/CVE-2026-85831) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:21:08.663000+00:00
- **Last Modified:** 2026-10-29T19:45:57.047000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Biometric Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85852](https://nvd.nist.gov/vuln/detail/CVE-2026-85852) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:21:11.453000+00:00
- **Last Modified:** 2026-10-29T19:39:40.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Management Instrumentation allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85857](https://nvd.nist.gov/vuln/detail/CVE-2026-85857) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:21:12.227000+00:00
- **Last Modified:** 2026-10-29T19:37:15.383000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insertion of sensitive information into log file in Windows Kernel-Mode Drivers allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85865](https://nvd.nist.gov/vuln/detail/CVE-2026-85865) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:21:13.410000+00:00
- **Last Modified:** 2026-10-29T19:24:29.230000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authentication in Windows DHCP Server allows an authorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-83747](https://nvd.nist.gov/vuln/detail/CVE-2026-83747) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:20:20.303000+00:00
- **Last Modified:** 2026-10-29T19:05:50.693000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Error Reporting allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83755](https://nvd.nist.gov/vuln/detail/CVE-2026-83755) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:20:21.747000+00:00
- **Last Modified:** 2026-10-29T18:44:14.293000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Win32K allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83686](https://nvd.nist.gov/vuln/detail/CVE-2026-83686) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:20:11.090000+00:00
- **Last Modified:** 2026-10-29T18:26:29.823000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Windows Search Component allows an authorized attacker to disclose information locally.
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

### [CVE-2026-83664](https://nvd.nist.gov/vuln/detail/CVE-2026-83664) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-10-13T19:20:07.843000+00:00
- **Last Modified:** 2026-10-29T18:26:06.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows Portable Device File System Driver allows an authorized attacker to disclose information locally.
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

### [CVE-2026-83668](https://nvd.nist.gov/vuln/detail/CVE-2026-83668) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-10-13T19:20:08.510000+00:00
- **Last Modified:** 2026-10-29T18:25:50.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows WLAN Service allows an authorized attacker to disclose information locally.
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

### [CVE-2026-83658](https://nvd.nist.gov/vuln/detail/CVE-2026-83658) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-10-13T19:20:07.510000+00:00
- **Last Modified:** 2026-10-29T18:23:59.780000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows Error Reporting allows an authorized attacker to disclose information locally.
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

### [CVE-2026-83657](https://nvd.nist.gov/vuln/detail/CVE-2026-83657) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:07.380000+00:00
- **Last Modified:** 2026-10-29T18:23:43.890000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Weak authentication in Windows Modern Device Management (MDM) allows an authorized attacker to perform tampering locally.
- **Affected:** windows_10_1809 version 1809
- **Affected:** windows_server_2019 version 2019

### [CVE-2026-83875](https://nvd.nist.gov/vuln/detail/CVE-2026-83875) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:20:37.717000+00:00
- **Last Modified:** 2026-10-29T18:21:06.880000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in HID Parser Library allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83884](https://nvd.nist.gov/vuln/detail/CVE-2026-83884) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-10-13T19:20:39.150000+00:00
- **Last Modified:** 2026-10-29T18:20:59.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in HID Parser Library allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83887](https://nvd.nist.gov/vuln/detail/CVE-2026-83887) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-10-13T19:20:39.560000+00:00
- **Last Modified:** 2026-10-29T18:20:56.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in HID Parser Library allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83892](https://nvd.nist.gov/vuln/detail/CVE-2026-83892) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-10-13T19:20:40.227000+00:00
- **Last Modified:** 2026-10-29T18:20:53.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in HID Parser Library allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83898](https://nvd.nist.gov/vuln/detail/CVE-2026-83898) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-10-13T19:20:42.650000+00:00
- **Last Modified:** 2026-10-29T18:20:50.987000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in HID Parser Library allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83904](https://nvd.nist.gov/vuln/detail/CVE-2026-83904) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-10-13T19:20:44.770000+00:00
- **Last Modified:** 2026-10-29T18:20:32.453000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in HID Parser Library allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83907](https://nvd.nist.gov/vuln/detail/CVE-2026-83907) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (61st percentile)
- **Published:** 2026-10-13T19:20:45.557000+00:00
- **Last Modified:** 2026-10-29T18:19:34.540000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Hello allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83933](https://nvd.nist.gov/vuln/detail/CVE-2026-83933) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:20:50.010000+00:00
- **Last Modified:** 2026-10-29T18:17:27.383000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Windows Update Orchestrator Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83764](https://nvd.nist.gov/vuln/detail/CVE-2026-83764) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-10-13T19:20:23.167000+00:00
- **Last Modified:** 2026-10-29T18:12:43.580000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Windows Clipboard User Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85320](https://nvd.nist.gov/vuln/detail/CVE-2026-85320) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:53.223000+00:00
- **Last Modified:** 2026-10-29T18:10:12.183000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Print Spooler Components allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83765](https://nvd.nist.gov/vuln/detail/CVE-2026-83765) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-10-13T19:20:23.323000+00:00
- **Last Modified:** 2026-10-29T17:54:20.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows DWM Core Library allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83787](https://nvd.nist.gov/vuln/detail/CVE-2026-83787) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:20:28.237000+00:00
- **Last Modified:** 2026-10-29T16:15:26.190000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insufficient verification of data authenticity in Windows DHCP Server allows an authorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-88090](https://nvd.nist.gov/vuln/detail/CVE-2026-88090) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-29T16:19:54.280000+00:00
- **Last Modified:** 2026-10-30T04:18:28.177000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-83646](https://nvd.nist.gov/vuln/detail/CVE-2026-83646) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-13T19:20:05.650000+00:00
- **Last Modified:** 2026-10-29T18:18:05.327000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Url redirection to untrusted site ('open redirect') in Active Directory Federation Services (AD FS) allows an authorized attacker to perform spoofing over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022

### [CVE-2026-83697](https://nvd.nist.gov/vuln/detail/CVE-2026-83697) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-10-13T19:20:13.137000+00:00
- **Last Modified:** 2026-10-30T13:01:03.563000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows Modern Device Management (MDM) allows an authorized attacker to perform tampering locally.
- **Affected:** N/A

### [CVE-2026-83672](https://nvd.nist.gov/vuln/detail/CVE-2026-83672) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-10-13T19:20:09.217000+00:00
- **Last Modified:** 2026-10-29T18:25:29.557000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Installer allows an authorized attacker to disclose information locally.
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

### [CVE-2026-83656](https://nvd.nist.gov/vuln/detail/CVE-2026-83656) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-10-13T19:20:07.240000+00:00
- **Last Modified:** 2026-10-29T18:24:06.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Modern Device Management (MDM) allows an authorized attacker to perform tampering locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_11_26h2 version 26h2
- **Affected:** windows_server_2022 version 2022
- **Affected:** windows_server_2025 version 2025

### [CVE-2026-83905](https://nvd.nist.gov/vuln/detail/CVE-2026-83905) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-10-13T19:20:45.147000+00:00
- **Last Modified:** 2026-10-29T18:20:29.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Shell allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83909](https://nvd.nist.gov/vuln/detail/CVE-2026-83909) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-10-13T19:20:45.883000+00:00
- **Last Modified:** 2026-10-29T18:19:28.943000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Win32 Kernel Subsystem allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83786](https://nvd.nist.gov/vuln/detail/CVE-2026-83786) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-10-13T19:20:28.053000+00:00
- **Last Modified:** 2026-10-29T16:16:18.243000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Generation of error message containing sensitive information in Windows NTFS allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85866](https://nvd.nist.gov/vuln/detail/CVE-2026-85866) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-10-13T19:21:13.560000+00:00
- **Last Modified:** 2026-10-29T15:53:02.467000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows ALPC allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83788](https://nvd.nist.gov/vuln/detail/CVE-2026-83788) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-10-13T19:20:28.390000+00:00
- **Last Modified:** 2026-10-29T16:14:49.760000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows RNDIS allows an unauthorized attacker to disclose information with a physical attack.
- **Affected:** N/A

### [CVE-2026-88078](https://nvd.nist.gov/vuln/detail/CVE-2026-88078) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-29T16:19:53.440000+00:00
- **Last Modified:** 2026-10-30T14:17:10.467000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper verification of cryptographic signature in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-85330](https://nvd.nist.gov/vuln/detail/CVE-2026-85330) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-29T16:19:31.123000+00:00
- **Last Modified:** 2026-10-30T14:17:10.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Microsoft Edge for Android allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** Microsoft Edge for Android

### [CVE-2026-20942](https://nvd.nist.gov/vuln/detail/CVE-2026-20942) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-29T16:18:08.593000+00:00
- **Last Modified:** 2026-10-30T14:17:05.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper restriction of rendered ui layers or frames in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** Microsoft Edge (Chromium-based)

### [CVE-2026-100132](https://nvd.nist.gov/vuln/detail/CVE-2026-100132) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-10-20T19:17:11.060000+00:00
- **Last Modified:** 2026-10-29T16:17:33.290000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Acrobat for Edge is affected by an out-of-bounds read vulnerability that could lead to disclosure of sensitive memory. An attacker could leverage this vulnerability to disclose sensitive information. Exploitation of this issue requires user interaction in that a victim must visit a maliciously crafted URL or interact with a compromised web page.
- **Affected:** N/A

### [CVE-2026-83766](https://nvd.nist.gov/vuln/detail/CVE-2026-83766) (Modified)
- **CVSS Base Score:** 4.2
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-10-13T19:20:23.500000+00:00
- **Last Modified:** 2026-10-29T17:53:20.373000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Windows Hyper-V allows an authorized attacker to bypass a security feature over an adjacent network.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: NetApp (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2024-9287](https://nvd.nist.gov/vuln/detail/CVE-2024-9287) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2024-10-22T17:15:06.697000+00:00
- **Last Modified:** 2026-10-30T11:17:30.110000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability has been found in the CPython `venv` module and CLI where path names provided when creating a virtual environment were not quoted properly, allowing the creator to inject commands into virtual environment "activation" scripts.
- **PoC References:**
  - [https://github.com/python/cpython/commit/633555735a023d3e4d92ba31da35b1205f9ecbd7](https://github.com/python/cpython/commit/633555735a023d3e4d92ba31da35b1205f9ecbd7)
  - [https://github.com/python/cpython/commit/8450b2482586857d689b6658f08de9c8179af7db](https://github.com/python/cpython/commit/8450b2482586857d689b6658f08de9c8179af7db)
  - [https://github.com/python/cpython/commit/9286ab3a107ea41bd3f3c3682ce2512692bdded8](https://github.com/python/cpython/commit/9286ab3a107ea41bd3f3c3682ce2512692bdded8)
  - [https://github.com/python/cpython/commit/ae961ae94bf19c8f8c7fbea3d1c25cc55ce8ae97](https://github.com/python/cpython/commit/ae961ae94bf19c8f8c7fbea3d1c25cc55ce8ae97)
  - [https://github.com/python/cpython/commit/d48cc82ed25e26b02eb97c6263d95dcaa1e9111b](https://github.com/python/cpython/commit/d48cc82ed25e26b02eb97c6263d95dcaa1e9111b)
- **Affected:** python version 3.14.0

### [CVE-2022-0778](https://nvd.nist.gov/vuln/detail/CVE-2022-0778) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 73.2% chance of exploitation in 30 days (99th percentile)
- **Published:** 2022-03-15T17:05:20.382000+00:00
- **Last Modified:** 2026-10-14T12:12:36.346000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The BN_mod_sqrt() function, which computes a modular square root, contains a bug that can cause it to loop forever for non-prime moduli. Internally this function is used when parsing certificates that contain elliptic curve public keys in compressed form or explicit elliptic curve parameters with a base point encoded in compressed form. It is possible to trigger the infinite loop by crafting a certificate that has invalid explicit curve parameters. Since certificate parsing happens prior to verification of the certificate signature, any process that parses an externally supplied certificate may thus be subject to a denial of service attack. The infinite loop can also be reached when parsing crafted private keys as they can contain explicit elliptic curve parameters. Thus vulnerable situations include: - TLS clients consuming server certificates - TLS servers consuming client certificates - Hosting providers taking certificates or private keys from customers - Certificate authorities parsing certification requests from subscribers - Anything else which parses ASN.1 elliptic curve parameters Also any other applications that use the BN_mod_sqrt() where the attacker can control the parameter values are vulnerable to this DoS issue. In the OpenSSL 1.0.2 version the public key is not parsed during initial parsing of the certificate which makes it slightly harder to trigger the infinite loop. However any operation which requires the public key from the certificate will trigger the infinite loop. In particular the attacker can use a self-signed certificate to trigger the loop during verification of the certificate signature. This issue affects OpenSSL versions 1.0.2, 1.1.1 and 3.0. It was addressed in the releases of 1.1.1n and 3.0.2 on the 15th March 2022. Fixed in OpenSSL 3.0.2 (Affected 3.0.0,3.0.1). Fixed in OpenSSL 1.1.1n (Affected 1.1.1-1.1.1m). Fixed in OpenSSL 1.0.2zd (Affected 1.0.2-1.0.2zc).
- **PoC References:**
  - [http://seclists.org/fulldisclosure/2022/May/33](http://seclists.org/fulldisclosure/2022/May/33)
  - [http://seclists.org/fulldisclosure/2022/May/35](http://seclists.org/fulldisclosure/2022/May/35)
  - [http://seclists.org/fulldisclosure/2022/May/38](http://seclists.org/fulldisclosure/2022/May/38)
  - [http://packetstormsecurity.com/files/167344/OpenSSL-1.0.2-1.1.1-3.0-BN_mod_sqrt-Infinite-Loop.html](http://packetstormsecurity.com/files/167344/OpenSSL-1.0.2-1.1.1-3.0-BN_mod_sqrt-Infinite-Loop.html)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Palo Alto Networks (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-109618](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 100.0% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-10-21T14:17:09.357000+00:00
- **Last Modified:** 2026-10-29T17:30:09.610000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-26
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** PHP uses longjmp() for out-of-memory (OOM) errors to exit the current context and abort handling of the request. Some contexts may not properly account for this scenario and leave request memory in an uninitialized state before performing an allocation. The subsequent request cleanup procedure may read or branch on this memory. Multiple OOM strategies can consistently trigger this condition and lead to remote code execution (RCE).
- **PoC References:**
  - [https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w)
  - [http://seclists.org/fulldisclosure/2026/Oct/51](http://seclists.org/fulldisclosure/2026/Oct/51)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-109618](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-109618)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: VMware (Total 7 | New 4 | Modified 3 | Unscored 0)

### [CVE-2026-59387](https://nvd.nist.gov/vuln/detail/CVE-2026-59387)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-10-30T09:17:14.913000+00:00
- **Last Modified:** 2026-10-30T09:17:14.913000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The Nginx routing configuration for Cloud Controller omits a deny rule for /internal/v3/, allowing unauthenticated access to staging callback endpoints. An attacker can submit a forged staging callback, transition a droplet to STAGED, and persist arbitrary process metadata and sidecar data.
- **Affected:** N/A

### [CVE-2026-59386](https://nvd.nist.gov/vuln/detail/CVE-2026-59386)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-10-30T09:17:14.790000+00:00
- **Last Modified:** 2026-10-30T09:17:14.790000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A privilege escalation vulnerability in VMware products allows unauthorized retrieval of service credentials.
- **Affected:** N/A

### [CVE-2026-59396](https://nvd.nist.gov/vuln/detail/CVE-2026-59396)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-30T09:17:15.197000+00:00
- **Last Modified:** 2026-10-30T09:17:15.197000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A denial-of-service vulnerability exists in UAA's private_key_jwt client-authentication mechanism.
- **Affected:** N/A

### [CVE-2026-59385](https://nvd.nist.gov/vuln/detail/CVE-2026-59385)
- **CVSS Base Score:** 2.7
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-10-30T09:17:14.643000+00:00
- **Last Modified:** 2026-10-30T09:17:14.643000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A user with SpaceDeveloper privileges could modify the URL of a space-scoped broker without altering its credentials, enabling extraction of existing broker credentials by redirecting them to a broker under their control.
- **Affected:** N/A

### [CVE-2024-53177](https://nvd.nist.gov/vuln/detail/CVE-2024-53177) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.6% chance of exploitation in 30 days (46th percentile)
- **Published:** 2024-12-27T14:15:25.067000+00:00
- **Last Modified:** 2026-10-30T13:17:44.180000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability in the Linux kernel's SMB implementation allows an attacker to cause a denial of service.
- **Affected:** linux_kernel version all versions

### [CVE-2024-53178](https://nvd.nist.gov/vuln/detail/CVE-2024-53178) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (46th percentile)
- **Published:** 2024-12-27T14:15:25.183000+00:00
- **Last Modified:** 2026-10-30T13:17:44.463000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The Linux kernel has a vulnerability that has been resolved. It affects the SMB filesystem and can cause memory leaks and BUG splats when unmounting the filesystem.
- **Affected:** linux_kernel version 6.12.0-rc4-g850925a8133c-dirty

### [CVE-2026-59388](https://nvd.nist.gov/vuln/detail/CVE-2026-59388) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-30T09:17:15.063000+00:00
- **Last Modified:** 2026-10-30T10:16:54.983000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Cloud Controller (CAPI) leaks sensitive data into audit logs in multiple instances: custom buildpack credentials are exposed in audit events for app manifest application, creation, and updates; syslog drain URL credentials are exposed in user-provided service instance audit events; and service binding parameters are leaked in app manifest and service binding audit events.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Veeam (Total 1 | New 1 | Modified 0 | Unscored 0)

### [CVE-2023-22793](https://nvd.nist.gov/vuln/detail/CVE-2023-22793)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-10-29T23:16:54.270000+00:00
- **Last Modified:** 2026-10-29T23:16:54.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability allowing an unauthenticated attacker to perform remote code execution (RCE) on servers running the Veeam Virtualization Extensions service of Veeam Management Pack for Microsoft System Center.
- **Affected:** Veeam Management Pack for Microsoft System Center version Veeam Virtualization Extensions service


[[PAGE_BREAK]]

## Vendor: canonical (Total 19 | New 2 | Modified 17 | Unscored 4)

### [CVE-2026-106069](https://nvd.nist.gov/vuln/detail/CVE-2026-106069)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-23T16:15:05.850000+00:00
- **Last Modified:** 2026-10-23T16:15:05.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw in Node.js TLS hostname verification can cause a server certificate to be validated against a different IP address than the one the client connected to, when the host is a non-canonical IPv4 literal with a leading zero, such as `0127.0.0.1`.

`tls.checkServerIdentity()` normalizes the host following the WHATWG URL rules, which read a leading-zero octet as octal (`0127.0.0.1` becomes `87.0.0.1`), while the connection is made through the operating system resolver, which on some platforms such as macOS reads it as decimal (`127.0.0.1`). A server at the connected address can then be authenticated with a certificate issued for another IP address.

This vulnerability affects Node.js **26.x**, **24.x**, and **22.x**.
- **Affected:** N/A

### [CVE-2026-106072](https://nvd.nist.gov/vuln/detail/CVE-2026-106072)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (50th percentile)
- **Published:** 2026-10-23T16:15:05.783000+00:00
- **Last Modified:** 2026-10-23T16:15:05.783000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw in Node.js TLS hostname verification allows a certificate with only a DNS SAN to authenticate an IP endpoint when the client connects using a non-canonical IPv4 spelling, such as `0177.0.0.1`, `0x7f.0.0.1`, `2130706433` or `127.1`.

`tls.checkServerIdentity()` did not classify these hosts as IP addresses, but normalized them to their canonical form and matched the result against the certificate DNS names. A certificate containing `DNS:127.0.0.1` and no `IP Address:127.0.0.1` SAN was therefore accepted, while the same certificate is correctly rejected for `127.0.0.1`. Exploitation requires a certificate with a numeric DNS SAN issued by a CA trusted by the client, and a platform resolver that accepts these spellings, such as glibc.

This vulnerability affects Node.js **26.x**, **24.x**, and **22.x**.
- **Affected:** N/A

### [CVE-2026-64320](https://nvd.nist.gov/vuln/detail/CVE-2026-64320) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.7% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-07-25T10:17:13.407000+00:00
- **Last Modified:** 2026-10-30T13:19:34.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the nvmet: fix pre-auth out-of-bounds heap read in Discovery Get Log Page vulnerability has been resolved.
- **Affected:** linux_kernel version linux

### [CVE-2026-43249](https://nvd.nist.gov/vuln/detail/CVE-2026-43249) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-05-06T12:16:45.493000+00:00
- **Last Modified:** 2026-10-30T13:18:49.177000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A double-free vulnerability in the Linux kernel's 9p/xen module can cause a general protection fault.
- **Affected:** linux_kernel version 6.18.0-02087-g51ab33fc0a8b-dirty

### [CVE-2026-98454](https://nvd.nist.gov/vuln/detail/CVE-2026-98454) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-10-18T16:16:55.757000+00:00
- **Last Modified:** 2026-10-30T13:21:14.370000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved:

smb: client: fix create context out-of-bounds reads

smb2_parse_contexts() validates the complete create-context area but
does not limit each record to its Next field before dispatching it.  A
malformed chain can therefore expose bytes beyond the current context to
a handler.  The QFid handler also used a full response-structure cast
although it only reads DiskFileId.

The SMB2/SMB3 lease parsers made the same layout assumption: they read
LeaseState and LeaseFlags at canonical offsets rather than at
DataOffset.  A valid non-canonical DataOffset could therefore yield
unrelated in-bounds data, while a short DataLength was still accepted.

Limit each context to its Next value, reject offsets before the context
header, and reject malformed chains.  Bound the name range by the current
context and do not dispatch a known handler when DataLength is zero.  Read
the QFid DiskFileId only when the context data covers that field.  Parse the
lease context from DataOffset and require DataLength to match the v1 or v2
lease_context size used by ksmbd.  A size mismatch skips lease parsing
without failing the open.
- **Affected:** N/A

### [CVE-2026-74715](https://nvd.nist.gov/vuln/detail/CVE-2026-74715) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-08-22T16:16:46.313000+00:00
- **Last Modified:** 2026-10-30T13:20:04.647000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The Linux kernel has a vulnerability in the BPF conntrack kfuncs, which can lead to a reference imbalance and crash the kernel.
- **Affected:** Linux kernel version all versions

### [CVE-2026-23171](https://nvd.nist.gov/vuln/detail/CVE-2026-23171) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-02-14T16:15:57.353000+00:00
- **Last Modified:** 2026-10-30T13:18:34.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free vulnerability in the Linux kernel's bonding module allows an attacker to crash the system.
- **Affected:** linux_kernel version 6.19

### [CVE-2025-38127](https://nvd.nist.gov/vuln/detail/CVE-2025-38127) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2025-07-03T09:15:26.923000+00:00
- **Last Modified:** 2026-10-30T13:18:01.010000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel has been resolved by fixing Tx scheduler error handling in XDP callback.
- **Affected:** linux_kernel version 6.14.0-net-next-mar-31+

### [CVE-2024-50226](https://nvd.nist.gov/vuln/detail/CVE-2024-50226) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2024-11-09T11:15:08.117000+00:00
- **Last Modified:** 2026-10-30T13:17:40.710000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use-after-free bug in the Linux kernel's cxl/port module has been resolved. The fix involves recognizing that the CXL specification does not mandate in-order shutdown of switch-decoders, and instead always removing them.
- **Affected:** linux_kernel version 6.12

### [CVE-2024-27062](https://nvd.nist.gov/vuln/detail/CVE-2024-27062) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2024-05-01T13:15:50.660000+00:00
- **Last Modified:** 2026-10-30T13:17:25.630000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved: nouveau: lock the client object tree. It appears the client object tree has no locking unless I've missed something else. Fix races around adding/removing client objects, mostly vram bar mappings.
- **Affected:** linux_kernel version 6.8

### [CVE-2026-110680](https://nvd.nist.gov/vuln/detail/CVE-2026-110680) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-10-19T19:17:21.657000+00:00
- **Last Modified:** 2026-10-30T11:17:31.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Cpanel::JSON::XS versions from 4.20 before 4.80 for Perl write out of bounds when a tied or shared hash grows during canonical encoding in encode_hv.

With canonical, the keys of a tied or threads::shared hash are counted before a second pass collects them for sorting. The encoder uses a fixed 64-entry stack array or, for larger counts, a heap array sized from the first pass. If the second pass exceeds that capacity, entries are written out of bounds before the counts are compared.

This corrupts stack or heap memory and can crash the process.
- **PoC References:**
  - [https://github.com/rurban/Cpanel-JSON-XS/commit/44c4591cc62ea7f453a0ed931abf24394e1560a1.patch](https://github.com/rurban/Cpanel-JSON-XS/commit/44c4591cc62ea7f453a0ed931abf24394e1560a1.patch)
- **Affected:** N/A

### [CVE-2026-110687](https://nvd.nist.gov/vuln/detail/CVE-2026-110687) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-10-19T19:17:22.307000+00:00
- **Last Modified:** 2026-10-29T18:17:22.573000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Cpanel::JSON::XS versions from 4.43 before 4.80 for Perl misorder byte-string keys during canonical encoding in utf16_cmp.

canonical sorts keys by UTF-16 code units. When any key in a hash is UTF-8 flagged, every key is decoded as UTF-8 for the comparison, including byte-string keys that the encoder writes out as Latin-1 characters. A byte-string key whose bytes are valid UTF-8 is sorted out of order, and two keys that encode differently can compare equal and are left in hash order.

The same data can encode to different canonical documents across processes.
- **PoC References:**
  - [https://github.com/rurban/Cpanel-JSON-XS/commit/bb9da30b67f637f4d57922f0e043376363f28f0c.patch](https://github.com/rurban/Cpanel-JSON-XS/commit/bb9da30b67f637f4d57922f0e043376363f28f0c.patch)
- **Affected:** N/A

### [CVE-2026-31592](https://nvd.nist.gov/vuln/detail/CVE-2026-31592) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-04-24T15:16:36.667000+00:00
- **Last Modified:** 2026-10-30T13:18:41.383000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel has been resolved by protecting all of sev_mem_enc_register_region() with kvm->lock.
- **Affected:** linux_kernel version all

### [CVE-2024-56611](https://nvd.nist.gov/vuln/detail/CVE-2024-56611) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2024-12-27T15:15:20.587000+00:00
- **Last Modified:** 2026-10-30T13:17:47.500000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel has been resolved. The fix properly handles find_vma() returning NULL, preventing a null-pointer dereference.
- **Affected:** linux_kernel version 6.13

### [CVE-2023-53447](https://nvd.nist.gov/vuln/detail/CVE-2023-53447) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2025-09-18T16:15:49.067000+00:00
- **Last Modified:** 2026-10-30T13:17:18.473000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, a race condition vulnerability has been resolved in the f2fs_remount function.
- **Affected:** linux_kernel

### [CVE-2026-99153](https://nvd.nist.gov/vuln/detail/CVE-2026-99153) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-10-28T11:17:35.443000+00:00
- **Last Modified:** 2026-10-30T13:21:49.007000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved:

scsi: libiscsi: Validate the ITT reflected in a Reject PDU

A Reject PDU carries a copy of the header it rejects, and
iscsi_handle_reject() takes the ITT out of that copy to find the task to
clean up:

      memcpy(&rejected_pdu, data, sizeof(struct iscsi_hdr));
      ...
      task = iscsi_itt_to_task(conn, rejected_pdu.itt);

That value is whatever the target put there. iscsi_itt_to_task() bounds
the index against cmds_max and checks nothing else, so any task in the
pool can be named, and iscsi_nop_out_rsp() then completes it.

An index that has never been used gives a NULL task->conn: the pool is
zeroed at session setup and conn is assigned only when a task is
allocated. If the task was used and returned, iscsi_complete_task() hits
its WARN_ON_ONCE(task->state == ISCSI_TASK_FREE) and the refcount
underflows. An in-flight SCSI command is completed as successful - a 1
MiB read returned 1048576 with none of its buffer written and no
warning.

Validate the reflected ITT the way iscsi_itt_to_ctask() validates a
command ITT, and require the task to be in flight and not a SCSI
command.

[    6.248477] Oops: general protection fault, probably for non-canonical address 0xdffffc000000000c: 0000 [#1] SMP KASAN NOPTI
[    6.249357] KASAN: null-ptr-deref in range [0x0000000000000060-0x0000000000000067]
[    6.249951] CPU: 1 UID: 0 PID: 0 Comm: swapper/1 Not tainted 7.2.0-rc5-ISCSI1-gf5098b6bae76 #1 PREEMPT(lazy)
[    6.250718] Hardware name: QEMU Ubuntu 24.04 PC v2 (i440FX + PIIX, arch_caps fix, 1996), BIOS 1.16.3-debian-1.16.3-2 04/01/2014
[    6.251616] RIP: 0010:iscsi_nop_out_rsp.constprop.0+0x46/0x160
[    6.252043] Code: c1 ea 03 48 83 ec 08 80 3c 02 00 0f 85 f5 00 00 00 48 b8 00 00 00 00 00 fc ff df 48 8b 6b 58 48 8d 7d 60 48 89 fa 48 c1 ea 03 <80> 3c 02 00 0f 85 c0 00 00 00 48 8b 45 60 48 39 c3 74 50 48 b8 00
[    6.252813] RSP: 0018:ffff88806c907b80 EFLAGS: 00010206
[    6.253042] RAX: dffffc0000000000 RBX: ffff88800607e000 RCX: ffffffff8d571a25
[    6.253345] RDX: 000000000000000c RSI: ffff88806c907c38 RDI: 0000000000000060
[    6.253642] RBP: 0000000000000000 R08: 0000000000000000 R09: fffffbfff235a504
[    6.253947] R10: 0000000000000003 R11: 7463656e6e6f6320 R12: 0000000000000000
[    6.254251] R13: 0000000000000000 R14: ffff88806c907c38 R15: 0000000000000000
[    6.254549] FS:  0000000000000000(0000) GS:ffff8880d95bc000(0000) knlGS:0000000000000000
[    6.254887] CS:  0010 DS: 0000 ES: 0000 CR0: 0000000080050033
[    6.255140] CR2: 00007fc393e8ffc0 CR3: 0000000005252006 CR4: 0000000000770ef0
[    6.255439] PKRU: 55555554
[    6.255564] Call Trace:
[    6.255674]  <IRQ>
[    6.255768]  __iscsi_complete_pdu+0x18bf/0x22a0
[    6.256733]  iscsi_complete_pdu+0x54/0xa0
[    6.256905]  iscsi_tcp_data_recv_done+0xf4/0x250
[    6.257103]  iscsi_tcp_recv_skb+0x31e/0xec0
[    6.257680]  iscsi_sw_tcp_recv+0x12f/0x390
[    6.258061]  __tcp_read_sock+0x1ab/0x810
[    6.258853]  iscsi_sw_tcp_data_ready+0x18b/0x510
[    6.259808]  tcp_data_queue+0x1f13/0x4cd0
[    6.260567]  tcp_rcv_established+0x8a5/0x3a00
[    6.261931]  tcp_v4_do_rcv+0x449/0x960
[    6.262269]  tcp_v4_rcv+0x2245/0x3bc0
- **Affected:** N/A

### [CVE-2026-99152](https://nvd.nist.gov/vuln/detail/CVE-2026-99152) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-10-28T11:17:35.317000+00:00
- **Last Modified:** 2026-10-30T13:21:48.860000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved:

scsi: libiscsi: Validate the task named by a management response

__iscsi_complete_pdu() fetches the task for five response types from one
place and checks only that the index resolved:

      case ISCSI_OP_LOGOUT_RSP:
      case ISCSI_OP_LOGIN_RSP:
      case ISCSI_OP_TEXT_RSP:
      case ISCSI_OP_SCSI_TMFUNC_RSP:
      case ISCSI_OP_NOOP_IN:
              task = iscsi_itt_to_task(conn, hdr->itt);
              if (!task)
                      return ISCSI_ERR_BAD_ITT;

iscsi_itt_to_task() bounds the index against cmds_max and looks at
nothing else, so a target can name any slot in the pool, including one
that has never been used. task->conn is then NULL, and both
iscsi_nop_out_rsp() and iscsi_complete_task() dereference it. One
unsolicited NOP-In is enough; a Text Response carrying the same ITT
crashes in iscsi_complete_task() instead.

Require the task to be in flight and not a SCSI command, the way
iscsi_itt_to_ctask() does for the command opcodes.

[    6.298634] Oops: general protection fault, probably for non-canonical address 0xdffffc000000000c: 0000 [#1] SMP KASAN NOPTI
[    6.298642] KASAN: null-ptr-deref in range [0x0000000000000060-0x0000000000000067]
[    6.298652] CPU: 1 UID: 0 PID: 111 Comm: iscsistart Not tainted 7.2.0-rc5-ISCSI1-gf5098b6bae76 #1 PREEMPT(lazy)
[    6.298654] Hardware name: QEMU Ubuntu 24.04 PC v2 (i440FX + PIIX, arch_caps fix, 1996), BIOS 1.16.3-debian-1.16.3-2 04/01/2014
[    6.298656] RIP: 0010:iscsi_nop_out_rsp.constprop.0+0x46/0x160
[    6.298691] Code: c1 ea 03 48 83 ec 08 80 3c 02 00 0f 85 f5 00 00 00 48 b8 00 00 00 00 00 fc ff df 48 8b 6b 58 48 8d 7d 60 48 89 fa 48 c1 ea 03 <80> 3c 02 00 0f 85 c0 00 00 00 48 8b 45 60 48 39 c3 74 50 48 b8 00
[    6.298698] RSP: 0018:ffff88806c907be8 EFLAGS: 00010206
[    6.298701] RAX: dffffc0000000000 RBX: ffff888006116800 RCX: 0000000000000020
[    6.298702] RDX: 000000000000000c RSI: ffff88800525d578 RDI: 0000000000000060
[    6.298703] RBP: 0000000000000000 R08: 0000000000000000 R09: 0000000000000000
[    6.298706] R10: 0000000000000020 R11: 0000000000000000 R12: 0000000000000000
[    6.298706] R13: 000000000000002e R14: ffff8880056eb440 R15: ffff888006116800
[    6.298707] FS:  00007fc02d1c2740(0000) GS:ffff8880b29bc000(0000) knlGS:0000000000000000
[    6.298710] CS:  0010 DS: 0000 ES: 0000 CR0: 0000000080050033
[    6.298711] CR2: 000055fe3b56ddf8 CR3: 00000000053b9004 CR4: 0000000000770ef0
[    6.298712] PKRU: 55555554
[    6.298713] Call Trace:
[    6.298714]  <IRQ>
[    6.298714]  __iscsi_complete_pdu+0x13a8/0x22a0
[    6.298758]  iscsi_complete_pdu+0x54/0xa0
[    6.298759]  iscsi_tcp_hdr_recv_done+0x870/0x2c80
[    6.298778]  iscsi_tcp_recv_skb+0x31e/0xec0
[    6.298800]  iscsi_sw_tcp_recv+0x12f/0x390
[    6.298804]  __tcp_read_sock+0x1ab/0x810
[    6.298812]  iscsi_sw_tcp_data_ready+0x18b/0x510
[    6.298814]  tcp_rcv_established+0x1f56/0x3a00
[    6.298842]  tcp_v4_do_rcv+0x449/0x960
[    6.298847]  tcp_v4_rcv+0x2245/0x3bc0
- **Affected:** N/A

### [CVE-2026-99008](https://nvd.nist.gov/vuln/detail/CVE-2026-99008) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-10-23T13:17:23.290000+00:00
- **Last Modified:** 2026-10-30T13:21:35.450000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved:

Bluetooth: RFCOMM: Fix NULL tty_dev dereference in rfcomm_dev_shutdown

syzbot hit a NULL pointer dereference in rfcomm_dev_shutdown() when an
RFCOMM tty is closed.

rfcomm_dev_add() puts the new device on rfcomm_dev_list first and only
then registers the tty device and saves it in dev->tty_dev. If that
registration fails, dev->tty_dev is never set at all. The device can be
looked up in the meantime, so an open() of /dev/rfcommN gets through
rfcomm_tty_install() and attaches to it. When that tty is closed again,
rfcomm_dev_shutdown() uses dev->tty_dev without checking it:

  Oops: general protection fault, probably for non-canonical address
  KASAN: null-ptr-deref in range [0x0000000000000040-0x0000000000000047]
  RIP: 0010:rfcomm_dev_shutdown+0x48/0xb0 net/bluetooth/rfcomm/tty.c:131
  Call Trace:
   tty_port_shutdown+0x1bf/0x220 drivers/tty/tty_port.c:372
   tty_port_close+0x4e/0x150 drivers/tty/tty_port.c:705
   tty_release+0x359/0x1670 drivers/tty/tty_io.c:1718
   __fput+0x418/0xa50 fs/file_table.c:512

rfcomm_dev_destruct() already copes with a NULL dev->tty_dev. Add the
same check to rfcomm_dev_shutdown(), so the tty device is only moved
when it was actually registered.
- **Affected:** N/A

### [CVE-2026-80851](https://nvd.nist.gov/vuln/detail/CVE-2026-80851) (Modified)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-09-04T16:18:13.950000+00:00
- **Last Modified:** 2026-10-30T13:20:12.387000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel's GTP implementation allows PDP contexts to be deleted concurrently, leading to a general protection fault.
- **Affected:** Linux kernel version all versions


[[PAGE_BREAK]]

## Vendor: cloudflare (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2025-38246](https://nvd.nist.gov/vuln/detail/CVE-2025-38246) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2025-07-09T11:15:26.720000+00:00
- **Last Modified:** 2026-10-30T13:18:02.347000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved: bnxt: properly flush XDP redirect lists. A crash was encountered when testing a XDP_REDIRECT feature in production.
- **Affected:** linux_kernel version 6.16


[[PAGE_BREAK]]

## Vendor: docker (Total 9 | New 1 | Modified 8 | Unscored 0)

### [CVE-2026-118763](https://nvd.nist.gov/vuln/detail/CVE-2026-118763)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-29T17:18:07.230000+00:00
- **Last Modified:** 2026-10-29T17:18:07.230000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** sigstore-js provides JavaScript libraries for interacting with Sigstore services. Prior to 0.7.2, packages/oci/src/registry.ts contains a RegistryClient.signIn() method that stores registry Authorization and Docker configuration headers as defaults on a shared HTTP client, while RegistryClient.uploadBlob() sends a fresh PUT to an absolute blob-upload Location supplied by the registry without checking that its origin or scheme matches the registry.
- **PoC References:**
  - [https://github.com/sigstore/sigstore-js/commit/b855f46cfe81f26481c6d3f4b333dfd00f2fd1b1](https://github.com/sigstore/sigstore-js/commit/b855f46cfe81f26481c6d3f4b333dfd00f2fd1b1)
  - [https://github.com/sigstore/sigstore-js/commit/e4ca65c3ab3c675456ab9b0bd04217ceccad3558](https://github.com/sigstore/sigstore-js/commit/e4ca65c3ab3c675456ab9b0bd04217ceccad3558)
  - [https://github.com/sigstore/sigstore-js/pull/1762](https://github.com/sigstore/sigstore-js/pull/1762)
  - [https://github.com/sigstore/sigstore-js/releases/tag/@sigstore/oci@0.7.2](https://github.com/sigstore/sigstore-js/releases/tag/@sigstore/oci@0.7.2)
  - [https://github.com/sigstore/sigstore-js/security/advisories/GHSA-j63v-mwhm-56jx](https://github.com/sigstore/sigstore-js/security/advisories/GHSA-j63v-mwhm-56jx)
- **Affected:** sigstore-js version prior to 0.7.2

### [CVE-2026-63190](https://nvd.nist.gov/vuln/detail/CVE-2026-63190) (Modified)
- **CVSS Base Score:** 9.4
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-10-28T20:18:37.470000+00:00
- **Last Modified:** 2026-10-29T19:17:25.440000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** FearlessCMS is a flat-file `content` management system centered on simplicity and open source. Prior to version 0.1.4, five debug/test PHP scripts under `admin/` perform privileged operations without `isLoggedIn()` authentication checks, CSRF protection or adequate `path` validation. On PHP's built-in development server, including the default Docker deployment, `router.php` checks an unnormalized admin URI prefix while the filesystem resolves dot segments, so `/./admin/` bypasses the admin login gate and executes those scripts directly. In `admin/debug_save_flow.php`, attacker-controlled `path` and `content` reach `file_put_contents` for arbitrary `.md` writes under `content`/ or outside it through `path` traversal, enabling site defacement and stored JavaScript in public pages; `print_r($_POST)` output without `htmlspecialchars` escaping also causes reflected cross-site scripting. The `admin/debug_content.php` `path` parameter reaches `scandir()`, `file_get_contents()` and `posix_getpwuid()`, permitting arbitrary directory enumeration and `.md` file reads that expose absolute paths, ownership, permissions, hashes and `content` previews. The `admin/preview-handler.php` endpoint accepts JSON `content` and `title` and writes enumerable files under `content/_preview/`, enabling stored cross-site scripting and disk exhaustion. The `admin/testdebug.php` endpoint appends to `admin/testdebug.log` without authentication, also enabling disk exhaustion. The `admin/test_redirect.php` script exposes a test artifact but escapes its inputs and is not itself an XSS sink. Stored script execution can steal sessions and compromise administrators when they view affected `content`. Reads and writes execute with PHP's privileges; the tested deployment runs PHP as root, amplifying filesystem impact. This issue is fixed in version 0.1.4.
- **PoC References:**
  - [https://github.com/fearlessgeekmedia/FearlessCMS/commit/59fb22cf989b5ba14c387c3212e15b146e02cf9a](https://github.com/fearlessgeekmedia/FearlessCMS/commit/59fb22cf989b5ba14c387c3212e15b146e02cf9a)
  - [https://github.com/fearlessgeekmedia/FearlessCMS/security/advisories/GHSA-3mq8-hrhf-7hv6](https://github.com/fearlessgeekmedia/FearlessCMS/security/advisories/GHSA-3mq8-hrhf-7hv6)
  - [https://github.com/fearlessgeekmedia/FearlessCMS/tree/0.1.4](https://github.com/fearlessgeekmedia/FearlessCMS/tree/0.1.4)
- **Affected:** N/A

### [CVE-2026-59179](https://nvd.nist.gov/vuln/detail/CVE-2026-59179) (Modified)
- **CVSS Base Score:** 8.3
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-28T14:17:04.907000+00:00
- **Last Modified:** 2026-10-29T19:17:24.583000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** OpenHop is a tool for creating interactive data-flow diagrams. Prior to 0.3.7, `@openhop/server` passes unauthenticated flow route parameters from `GET /api/flows/:id` and `DELETE /api/flows/:id` in `packages/server/src/routes.ts` to `FlowStore.filePath()` in `packages/server/src/store.ts` without an identifier allow-list. The router applies `decodeURIComponent` to the id, and `path.join()` then normalizes traversal outside the configured flow directory after appending the .yaml extension. An attacker can read accessible YAML files as YAML-parsed JSON or permanently delete accessible .yaml files outside that directory, exposing configuration or secrets and disrupting dependent services. In `packages/server/src/index.ts`, CORS `origin: true` permits any browser origin, enabling a malicious webpage to target a loopback-bound instance. Docker deployments default to `HOST=0.0.0.0` and permit direct unauthenticated network access. This issue is fixed in repository release 0.3.7.
- **PoC References:**
  - [https://github.com/naorsabag/openhop/commit/c8190fbefa3a50e7b0c16c001d2e05b0e920cfb4](https://github.com/naorsabag/openhop/commit/c8190fbefa3a50e7b0c16c001d2e05b0e920cfb4)
  - [https://github.com/naorsabag/openhop/pull/190](https://github.com/naorsabag/openhop/pull/190)
  - [https://github.com/naorsabag/openhop/releases/tag/v0.3.7](https://github.com/naorsabag/openhop/releases/tag/v0.3.7)
  - [https://github.com/naorsabag/openhop/security/advisories/GHSA-g72f-jw3w-mgh7](https://github.com/naorsabag/openhop/security/advisories/GHSA-g72f-jw3w-mgh7)
- **Affected:** N/A

### [CVE-2026-119120](https://nvd.nist.gov/vuln/detail/CVE-2026-119120) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-10-29T16:18:04.370000+00:00
- **Last Modified:** 2026-10-29T16:18:04.477000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Crawl4AI from 0.9.0 before 0.9.5 fails to filter the CosineStrategy model_name field in untrusted Docker API request bodies, allowing authenticated clients to choose which HuggingFace model the server loads.
- **PoC References:**
  - [https://github.com/unclecode/crawl4ai/security/advisories/GHSA-f856-7xp9-w3cc](https://github.com/unclecode/crawl4ai/security/advisories/GHSA-f856-7xp9-w3cc)
- **Affected:** Crawl4AI version 0.9.0 through 0.9.5

### [CVE-2026-119119](https://nvd.nist.gov/vuln/detail/CVE-2026-119119) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-29T16:18:04.207000+00:00
- **Last Modified:** 2026-10-29T16:18:04.327000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Crawl4AI before 0.9.5 contains a denial of service vulnerability in the Docker API server where _clamp_untrusted() fails to cap the delay_before_return_html, mean_delay, and max_range fields of untrusted CrawlerRunConfig bodies.
- **PoC References:**
  - [https://github.com/unclecode/crawl4ai/security/advisories/GHSA-rhjm-7hj7-75fx](https://github.com/unclecode/crawl4ai/security/advisories/GHSA-rhjm-7hj7-75fx)
- **Affected:** Docker API server version before 0.9.5

### [CVE-2026-116070](https://nvd.nist.gov/vuln/detail/CVE-2026-116070) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-10-25T12:16:29.480000+00:00
- **Last Modified:** 2026-10-29T20:17:26.950000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Docker-Proxy through 5.1.9 contains a missing authentication vulnerability in the hubcmdui routes/config.js that allows unauthenticated attackers to read and overwrite configuration via /api/config. Attackers can retrieve the WeChat webhook URL and Telegram bot token, and overwrite menuItems links, proxyDomain, and the monitoring webhook destination receiving alerts.
- **PoC References:**
  - [https://github.com/dqzboy/Docker-Proxy](https://github.com/dqzboy/Docker-Proxy)
  - [https://github.com/dqzboy/Docker-Proxy/blob/4fa5a4baaeb73a9a4e317b6c7fc5db7283380136/hubcmdui/routes/config.js#L22-L103](https://github.com/dqzboy/Docker-Proxy/blob/4fa5a4baaeb73a9a4e317b6c7fc5db7283380136/hubcmdui/routes/config.js#L22-L103)
  - [https://github.com/dqzboy/Docker-Proxy/commit/a173befc5d163b1206b40298871153026fee9474](https://github.com/dqzboy/Docker-Proxy/commit/a173befc5d163b1206b40298871153026fee9474)
  - [https://github.com/dqzboy/Docker-Proxy/issues/109](https://github.com/dqzboy/Docker-Proxy/issues/109)
- **Affected:** N/A

### [CVE-2026-119122](https://nvd.nist.gov/vuln/detail/CVE-2026-119122) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-29T16:18:04.683000+00:00
- **Last Modified:** 2026-10-29T21:17:17.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Crawl4AI before 0.9.5 contains a blind server-side request forgery vulnerability in the Docker server.
- **PoC References:**
  - [https://github.com/unclecode/crawl4ai/security/advisories/GHSA-w4xc-px5p-c32w](https://github.com/unclecode/crawl4ai/security/advisories/GHSA-w4xc-px5p-c32w)
- **Affected:** Docker server version before 0.9.5

### [CVE-2026-107444](https://nvd.nist.gov/vuln/detail/CVE-2026-107444) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-10-08T04:17:14.237000+00:00
- **Last Modified:** 2026-10-29T23:16:55.017000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw was found in Katello where the Docker Tags repositories API does not properly enforce organization scoping when listing repositories for a Docker meta tag.
- **Affected:** Docker version all

### [CVE-2026-119121](https://nvd.nist.gov/vuln/detail/CVE-2026-119121) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-29T16:18:04.530000+00:00
- **Last Modified:** 2026-10-29T18:17:30.010000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Crawl4AI contains a JavaScript injection vulnerability in the Docker API server.
- **PoC References:**
  - [https://github.com/unclecode/crawl4ai/security/advisories/GHSA-qj46-wp7m-rgj8](https://github.com/unclecode/crawl4ai/security/advisories/GHSA-qj46-wp7m-rgj8)
- **Affected:** Crawl4AI version 0.9.0 through 0.9.5


[[PAGE_BREAK]]

## Vendor: elastic (Total 7 | New 0 | Modified 7 | Unscored 0)

### [CVE-2026-115709](https://nvd.nist.gov/vuln/detail/CVE-2026-115709) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-10-29T15:17:18.100000+00:00
- **Last Modified:** 2026-10-30T15:11:35.487000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper Link Resolution Before File Access ('Link Following') (CWE-59) in Elastic Cloud Enterprise (ECE) can lead to unauthorized disclosure and loss of data belonging to other deployments on the same host via Symlink Attack (CAPEC-132).
- **Affected:** N/A

### [CVE-2026-115713](https://nvd.nist.gov/vuln/detail/CVE-2026-115713) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-10-29T15:17:18.460000+00:00
- **Last Modified:** 2026-10-30T15:07:50.060000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper Link Resolution Before File Access ('Link Following') (CWE-59) in Elastic Cloud Enterprise (ECE) can lead to unauthorized read and write access to data of other deployments on the same host via Symlink Attack (CAPEC-132).
- **Affected:** N/A

### [CVE-2026-115708](https://nvd.nist.gov/vuln/detail/CVE-2026-115708) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-10-29T15:17:17.977000+00:00
- **Last Modified:** 2026-10-30T15:12:55.613000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper Link Resolution Before File Access ('Link Following') (CWE-59) in Elastic Cloud Enterprise (ECE) can lead to authentication bypass and unauthorized changes to the configuration of other deployments on the same host via Symlink Attack (CAPEC-132).
- **Affected:** N/A

### [CVE-2026-115706](https://nvd.nist.gov/vuln/detail/CVE-2026-115706) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-10-29T15:17:17.707000+00:00
- **Last Modified:** 2026-10-30T15:14:43.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Authorization Bypass Through User-Controlled Key (CWE-639) in Elastic Cloud Enterprise (ECE) can lead to privilege escalation via Privilege Abuse (CAPEC-122). An attacker who controls any host in an ECE installation can obtain credentials that are reserved for other platform roles. These credentials can give the attacker full control of the ECE control plane and of the deployments that it manages.
- **Affected:** N/A

### [CVE-2026-115707](https://nvd.nist.gov/vuln/detail/CVE-2026-115707) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-10-29T15:17:17.850000+00:00
- **Last Modified:** 2026-10-30T15:14:19.913000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insertion of Sensitive Information into Externally-Accessible File or Directory (CWE-538) in Elastic Cloud Enterprise (ECE) can lead to privilege escalation via Retrieve Embedded Sensitive Data (CAPEC-37). After the ECE certificate rotation procedure runs, data that it retains contains platform credentials and certificate authority private keys, and lower-privileged platform components can read this data. An attacker who controls any host in the installation can use this data to get full control of the ECE control plane and of the deployments that it manages.
- **Affected:** N/A

### [CVE-2026-115711](https://nvd.nist.gov/vuln/detail/CVE-2026-115711) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-10-29T15:17:18.220000+00:00
- **Last Modified:** 2026-10-30T15:11:02.007000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insertion of Sensitive Information into Externally-Accessible File or Directory (CWE-538) in Elastic Cloud Enterprise (ECE) can lead to credential disclosure via Retrieve Embedded Sensitive Data (CAPEC-37). ECE stores runtime information about platform service containers in a location that lower-privileged platform components can read, and this information includes secrets from the container configuration. An attacker with access to the internal ECE platform services can obtain these secrets, which include role tokens. A role token can let the attacker add an unauthorized host to the installation with the roles of that token.
- **Affected:** N/A

### [CVE-2026-115712](https://nvd.nist.gov/vuln/detail/CVE-2026-115712) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-10-29T15:17:18.337000+00:00
- **Last Modified:** 2026-10-30T15:08:16.533000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect Authorization (CWE-863) in Elastic Cloud Enterprise (ECE) can lead to unauthorized modification of platform-level settings via Accessing Functionality Not Properly Constrained by ACLs (CAPEC-1). An authenticated user with read-only access to the platform can change an installation-wide account setting that only platform administrators are permitted to change.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: instagram (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-118081](https://nvd.nist.gov/vuln/detail/CVE-2026-118081) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-29T16:18:02.917000+00:00
- **Last Modified:** 2026-10-29T20:17:29.287000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Contributor PHP Object Injection in 10Web Social Photo Feed <= 1.5.6 versions.
- **Affected:** 10Web Social Photo Feed version <= 1.5.6


[[PAGE_BREAK]]

## Vendor: vmware (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-41709](https://nvd.nist.gov/vuln/detail/CVE-2026-41709) (Modified)
- **CVSS Base Score:** 2.7
- **Severity:** LOW
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-07-30T14:16:57.420000+00:00
- **Last Modified:** 2026-10-29T17:29:11.590000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-28
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** VMware ESX contains an insufficient logging vulnerability. A malicious administrator could exploit this issue to perform certain operations without them being logged.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-41709](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-41709)
- **Affected:** esxi version 8.0


# Structured CVE Intelligence Report

**Generated:** 2026-10-27 08:51 UTC  
**Window:** Last 24 hours
**New CVEs:** 5
**Top Vendor by Count:** Microsoft (321)
**Modified CVEs:** 645
**Known Exploited (KEV):** 14 (2 newly added)

---

## Vendor: Atlassian (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-21571](https://nvd.nist.gov/vuln/detail/CVE-2026-21571) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (71st percentile)
- **Published:** 2026-04-21T17:16:22.950000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** This Critical severity OS Command Injection vulnerability was introduced in versions 9.6.0, 10.0.0, 10.1.0, 10.2.0,
11.0.0, 11.1.0, 12.0.0, and 12.1.0 of Bamboo Data Center.
 
This RCE (Remote Code Execution) vulnerability, with a CVSS Score of 9.4 and a CVSS Vector of
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H allows an authenticated attacker to execute commands
on the remote system, which has high impact to confidentiality, high impact to integrity, high impact to availability,
and requires no user interaction.
 
Atlassian recommends that Bamboo Data Center customers upgrade to latest version, if you are unable to do so, upgrade
your instance to one of the specified supported fixed versions:
 Bamboo Data Center 9.6.0: Upgrade to a release greater than or equal to 9.6.25
 Bamboo Data Center 10.2: Upgrade to a release greater than or equal to 10.2.18 
 Bamboo Data Center 12.1: Upgrade to a release greater than or equal to 12.1.6

See the release notes ([https://confluence.atlassian.com/bambooreleases/bamboo-release-notes-1189793869.html]). You can download the latest version of Bamboo Data Center from the download center ([https://www.atlassian.com/software/bamboo/download-archives]).
- **Affected:** N/A

### [CVE-2026-21589](https://nvd.nist.gov/vuln/detail/CVE-2026-21589) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 99.5% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-10-05T22:16:58.423000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-15
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** This is a vulnerability in Bitbucket Data Center, Confluence Data Center, Jira Service Management Data Center, Jira Software Data Center, Bamboo Data Center. Crowd Data Center, Crucible and Fisheye. This Arbitrary File Access vulnerability allows an unauthenticated attacker to access specific files within the web application root directory in affected versions. Exploitation requires prior knowledge of the target file's exact name and path; this vulnerability does not allow attackers to enumerate or list directory contents. In some configurations, there may be some sensitive files that make this highly severe. This vulnerability allows an unauthenticated remote attacker to access specific files within the web application root directory in affected versions. The vulnerability must be addressed for affected versions of: -- Bitbucket Data Center, introduced in version >= 4.6.0, fix versions: 9.4.26, 10.2.8, 10.5.1 -- Confluence Data Center, introduced in version >= 5.10.0, fix versions 9.2.26, 10.2.19 -- Crowd Data Center, introduced in version >= 2.11.0, fix versions 6.3.7, 7.0.3, 7.1.7, 7.2.4 -- Jira Software Data Center, introduced in version >= 7.1.0, fix versions 9.12.40, 10.3.26, 11.3.12 -- Jira Service Management Data Center, introduced in version >= 3.1.0, fix versions 5.12.40, 10.3.26, 11.3.12 -- Bamboo Data Center >= 7.0.1, fix versions 10.2.24, 12.1.12 -- Crucible, fix versions 4.9.15 -- Fisheye, fix version 4.9.15 -- Exploitation requires prior knowledge of the target file's exact name and path. The vulnerability does not include the capability to enumerate or list directory contents.
- **PoC References:**
  - [https://github.com/watchtowrlabs/watchTowr-vs-Atlassian-CVE-2026-21589](https://github.com/watchtowrlabs/watchTowr-vs-Atlassian-CVE-2026-21589)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21589](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-21589)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Canon (Total 3 | New 0 | Modified 3 | Unscored 0)

### [CVE-2026-32661](https://nvd.nist.gov/vuln/detail/CVE-2026-32661) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-05-13T06:16:14.253000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow vulnerability exists in GUARDIANWALL MailSuite and GUARDIANWALL Mail Security Cloud (SaaS version). If a remote attacker sends a specially crafted request to the product's web service, arbitrary code may be executed when the product is configured to run pop3wallpasswd with grdnwww user privilege.
- **Affected:** N/A

### [CVE-2026-32679](https://nvd.nist.gov/vuln/detail/CVE-2026-32679) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-04-23T00:16:45.157000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The installers of LiveOn Meet Client for Windows (Downloader5Installer.exe and Downloader5InstallerForAdmin.exe) and the installers of Canon Network Camera Plugin (CanonNWCamPlugin.exe and CanonNWCamPluginForAdmin.exe) insecurely load Dynamic Link Libraries (DLLs). If a malicious DLL is placed at the same directory, the affected installer may load that DLL and execute its code with the privilege of the user invoking the installer.
- **Affected:** N/A

### [CVE-2026-1789](https://nvd.nist.gov/vuln/detail/CVE-2026-1789) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-24T00:16:26.400000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the browser-based remote management interface may allow an administrator to access sensitive information on the device via crafted requests, affecting certain production printers and office/small office multifunction printers.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Cisco (Total 75 | New 0 | Modified 75 | Unscored 0)

### [CVE-2026-20182](https://nvd.nist.gov/vuln/detail/CVE-2026-20182) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 91.8% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-05-14T17:16:19.387000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-05-14
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** May 2026: This security advisory provides the details and fix information for a vulnerability that was discovered and fixed after the  was disclosed in February 2026. This new advisory is for a new vulnerability in the control connection handshaking. The  section of this advisory includes Show Control Connections guidance to help with system checks.&nbsp;

A vulnerability in the peering authentication in Cisco Catalyst SD-WAN Controller, formerly SD-WAN vSmart, Cisco Catalyst SD-WAN Manager, formerly SD-WAN vManage, and Cisco Catalyst SD-WAN Validator, formerly SD-WAN vBond, could allow an unauthenticated, remote attacker to bypass authentication and obtain administrative privileges on an affected system.
This vulnerability exists because the peering authentication mechanism in an affected system is not working properly. An attacker could exploit this vulnerability by sending crafted requests to the affected system. A successful exploit could allow the attacker to log in to an affected Cisco Catalyst SD-WAN Controller as an internal, high-privileged, non-root user account. Using this account, the attacker could access NETCONF, which would then allow the attacker to manipulate network configuration for the SD-WAN fabric.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20182](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20182)
- **Affected:** N/A

### [CVE-2026-20147](https://nvd.nist.gov/vuln/detail/CVE-2026-20147) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 10.4% chance of exploitation in 30 days (96th percentile)
- **Published:** 2026-04-15T17:17:02.410000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco ISE and Cisco ISE-PIC could allow an authenticated, remote attacker to execute arbitrary commands on the underlying operating system of an affected device. To exploit this vulnerability, the attacker must have valid administrative credentials.

This vulnerability is due to insufficient validation of user-supplied input. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected device. A successful exploit could allow the attacker to obtain user-level access to the underlying operating system and then elevate privileges to root. In single-node ISE deployments, successful exploitation of this vulnerability could cause the affected ISE node to become unavailable, resulting in a denial of service (DoS) condition. In that condition, endpoints that have not already authenticated would be unable to access the network until the node is restored.
- **Affected:** N/A

### [CVE-2026-20180](https://nvd.nist.gov/vuln/detail/CVE-2026-20180) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 6.0% chance of exploitation in 30 days (93rd percentile)
- **Published:** 2026-04-15T17:17:03.460000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco Identity Services Engine (ISE) could allow an authenticated, remote attacker to execute arbitrary commands on the underlying operating system of an affected device. To exploit this vulnerability, the attacker must have at least Read Only Admin credentials.

This vulnerability is due to insufficient validation of user-supplied input. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected device. A successful exploit could allow the attacker to obtain user-level access to the underlying operating system and then elevate privileges to&nbsp;root. In single-node ISE deployments, successful exploitation of these vulnerabilities could cause the affected ISE node to become unavailable, resulting in a denial of service (DoS) condition. In that condition, endpoints that have not already authenticated would be unable to access the network until the node is restored.
- **Affected:** N/A

### [CVE-2026-20186](https://nvd.nist.gov/vuln/detail/CVE-2026-20186) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 5.6% chance of exploitation in 30 days (93rd percentile)
- **Published:** 2026-04-15T17:17:03.933000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco Identity Services Engine (ISE) could allow an authenticated, remote attacker to execute arbitrary commands on the underlying operating system of an affected device. To exploit this vulnerability, the attacker must have at least Read Only Admin credentials.

This vulnerability is due to insufficient validation of user-supplied input. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected device. A successful exploit could allow the attacker to obtain user-level access to the underlying operating system and then elevate privileges to&nbsp;root. In single-node ISE deployments, successful exploitation of these vulnerabilities could cause the affected ISE node to become unavailable, resulting in a denial of service (DoS) condition. In that condition, endpoints that have not already authenticated would be unable to access the network until the node is restored.
- **Affected:** N/A

### [CVE-2026-20184](https://nvd.nist.gov/vuln/detail/CVE-2026-20184) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-04-15T17:17:03.677000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the integration of single sign-on (SSO) with Control Hub in Cisco Webex Services could have allowed an unauthenticated, remote attacker to impersonate any user within the service.

This vulnerability existed because of improper certificate validation. Prior to this vulnerability being addressed, an attacker could have exploited this vulnerability by connecting to a service endpoint and supplying a crafted token. A successful exploit could have allowed the attacker to gain unauthorized access to legitimate Cisco Webex services.
- **Affected:** N/A

### [CVE-2026-20093](https://nvd.nist.gov/vuln/detail/CVE-2026-20093) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.0% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-04-01T17:28:29.027000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the change password functionality of Cisco Integrated Management Controller (IMC) could allow an unauthenticated, remote attacker to bypass authentication and gain access to the system as Admin.
- **Affected:** Cisco Integrated Management Controller (IMC) version no clear version information

### [CVE-2026-20242](https://nvd.nist.gov/vuln/detail/CVE-2026-20242) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (59th percentile)
- **Published:** 2026-09-16T20:08:27.904000+00:00
- **Last Modified:** 2026-09-18T03:55:57.449000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the External Database Access feature of Cisco Secure Firewall Management Center (FMC) Software could allow an unauthenticated, remote attacker to execute arbitrary commands as&nbsp;root on an affected device.

This vulnerability is due to insecure deserialization of a user-supplied Java byte stream from a host that is configured in the external database access list. An attacker could exploit this vulnerability by sending a crafted, serialized Java byte stream to a specific TCP port of an affected device. A successful exploit could allow the attacker to execute arbitrary commands on the device and elevate privileges to root.
Notes:

This vulnerability can be exploited only by an attacker who has control of a host in the external database access list.
If the FMC management interface does not have public internet access, the attack surface that is associated with this vulnerability is reduced.
- **Affected:** N/A

### [CVE-2026-20266](https://nvd.nist.gov/vuln/detail/CVE-2026-20266) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.6% chance of exploitation in 30 days (50th percentile)
- **Published:** 2026-06-17T18:17:40.900000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk AI Toolkit versions below 5.7.4, a user who holds the "admin" Splunk role could execute arbitrary OS commands on the host running the Splunk Enterprise instance.  

The vulnerability is possible because of an unsafe shell execution pattern in the btool configuration helper, which constructs OS command strings from dynamic parameters without disabling shell interpretation.
- **Affected:** N/A

### [CVE-2026-20211](https://nvd.nist.gov/vuln/detail/CVE-2026-20211) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.8% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-09-16T20:04:10.340000+00:00
- **Last Modified:** 2026-09-17T11:39:23.586000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco ISE could allow an authenticated, remote attacker to execute arbitrary commands on the underlying operating system of an affected device. To exploit this vulnerability, the attacker must have valid high-privileged administrative credentials.

This vulnerability is due to insecure deserialization of Java objects by the affected software. An attacker could exploit this vulnerability by sending a crafted serialized Java object to an affected device. A successful exploit could allow the attacker to obtain user-level access to the underlying operating system and then elevate privileges to&nbsp;root. In single-node deployments, successful exploitation of this vulnerability could cause the affected ISE node to become unavailable, resulting in a DoS condition. In that condition, endpoints that have not already authenticated would be unable to access the network until the node is restored.
- **Affected:** N/A

### [CVE-2026-20176](https://nvd.nist.gov/vuln/detail/CVE-2026-20176) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-09-16T20:08:36.161000+00:00
- **Last Modified:** 2026-09-17T11:39:23.283000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco ISE could allow an authenticated, remote attacker to execute arbitrary commands on the underlying operating system of an affected device. To exploit this vulnerability, the attacker must have valid high-privileged administrative credentials.

This vulnerability is due to insufficient validation of user-supplied input. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected device. A successful exploit could allow the attacker to obtain system-level access to the underlying operating system and then elevate privileges to root. In single-node deployments, successful exploitation of this vulnerability could cause the affected ISE node to become unavailable, resulting in a DoS condition. In that condition, endpoints that have not already authenticated would be unable to access the network until the node is restored.
- **Affected:** N/A

### [CVE-2026-20043](https://nvd.nist.gov/vuln/detail/CVE-2026-20043) (Modified)
- **CVSS Base Score:** 9.0
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-21T17:18:27.087000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, the Cisco owned Open Source Snort 3 Software engineering team has conducted a comprehensive internal security review. This review resulted in software hardening releases that address multiple internally discovered vulnerabilities.

The vulnerabilities tracked by CVE-2026-20043 are related to issues concerning out-of-bounds writes that are grouped under the Common Weakness Enumeration (CWE) Base CWE-787.
- **Affected:** N/A

### [CVE-2026-20094](https://nvd.nist.gov/vuln/detail/CVE-2026-20094) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-04-01T17:28:29.230000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with read-only privileges to perform command injection attacks on an affected system and execute arbitrary commands as the root user.
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 4.15.2

### [CVE-2026-20034](https://nvd.nist.gov/vuln/detail/CVE-2026-20034) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-05-06T17:16:20.093000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Unity Connection could allow an authenticated, remote attacker to execute arbitrary code on an affected device.

This vulnerability is due to insufficient validation of user-supplied input. An attacker could exploit this vulnerability by submitting a crafted API request. A successful exploit could allow the attacker to execute arbitrary code as root, possibly resulting in the complete compromise of a targeted device.&nbsp;To exploit this vulnerability, the attacker must have valid user credentials on the affected device.
- **Affected:** N/A

### [CVE-2026-76526](https://nvd.nist.gov/vuln/detail/CVE-2026-76526) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-10-21T23:17:29.543000+00:00
- **Last Modified:** 2026-10-26T16:17:22.180000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, Cisco has conducted a comprehensive internal security review. This review resulted in a software hardening release that addresses multiple internally discovered vulnerabilities. The vulnerabilities tracked by CVE-2026-76526 are related to improper neutralization and are grouped under the Common Weakness Enumeration (CWE) CWE-707.
- **Affected:** N/A

### [CVE-2026-76300](https://nvd.nist.gov/vuln/detail/CVE-2026-76300) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-10-21T23:17:28.050000+00:00
- **Last Modified:** 2026-10-26T16:17:22.013000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, Cisco has conducted a comprehensive internal security review. This review resulted in a software hardening release that addresses multiple internally discovered vulnerabilities. The vulnerabilities tracked by CVE-2026-76300 are related to improper control of a resource through its lifetime and are grouped under the Common Weakness Enumeration (CWE) CWE-664.
- **Affected:** N/A

### [CVE-2026-20224](https://nvd.nist.gov/vuln/detail/CVE-2026-20224) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-05-14T17:16:20.353000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web UI of Cisco Catalyst SD-WAN Manager, formerly SD-WAN vManage, could allow an unauthenticated, remote attacker to read arbitrary files that are stored in an affected system. The attacker does not need to have valid user credentials.

This vulnerability is due to improper handling of XML External Entity (XXE) entries when parsing an XML file. An attacker could exploit this vulnerability by sending a crafted request to an affected system. A successful exploit could allow the attacker to read arbitrary files that are stored in the affected system.
- **Affected:** N/A

### [CVE-2026-20349](https://nvd.nist.gov/vuln/detail/CVE-2026-20349) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-08-11T17:17:48.833000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-08-11
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability in the Remote Access SSL VPN service for Cisco Secure Firewall Adaptive Security Appliance (ASA) Software and Cisco Secure Firewall Threat Defense (FTD) Software could allow an unauthenticated, remote attacker to cause the device to reload unexpectedly, resulting in a denial of service (DoS) condition.&nbsp;

This vulnerability is due to insufficient error checking when processing HTTP requests. An attacker could exploit this vulnerability by sending a crafted HTTP request to the Remote Access SSL VPN service on an affected device. A successful exploit could allow the attacker to cause the affected device to reload, resulting in a DoS condition.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20349](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-20349)
- **Affected:** N/A

### [CVE-2026-5944](https://nvd.nist.gov/vuln/detail/CVE-2026-5944) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-04-28T14:16:13.853000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper access control vulnerability exists in the Cisco Intersight Device Connector for Nutanix Prism Central. The service exposes an API passthrough endpoint on TCP port 7373 that is accessible within the network scope of the deployment environment without authentication.



An unauthenticated attacker with network access can exploit this vulnerability by sending crafted requests to the exposed endpoint to enumerate cluster metadata, including virtual machine information and cluster configuration details. While the API primarily supports read-only operations, it also allows certain cluster maintenance workflows to be invoked.



Although this vulnerability does not allow persistent modification of system configurations or access to credentials or sensitive user data, successful exploitation may result in disruption of active workloads, leading to loss of service availability within the affected environment.
- **Affected:** N/A

### [CVE-2026-20155](https://nvd.nist.gov/vuln/detail/CVE-2026-20155) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-04-01T17:28:31.430000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Evolved Programmable Network Manager (EPNM) could allow an authenticated, remote attacker with low privileges to access sensitive information that they are not authorized to access. An attacker could exploit this vulnerability by querying the affected endpoint.
- **Affected:** evolved_programmable_network_manager version all versions

### [CVE-2026-20167](https://nvd.nist.gov/vuln/detail/CVE-2026-20167) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-05-06T17:16:20.433000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IoT Field Network Director could allow an authenticated, remote attacker with low privileges to cause a DoS condition on a remotely managed router.

This vulnerability is due to improper error handling. An attacker could exploit this vulnerability by submitting crafted input to the web-based management interface. A successful exploit could allow the attacker to request unauthorized files from a remote router, causing the router to reload and resulting in a DoS condition.
- **Affected:** N/A

### [CVE-2026-20185](https://nvd.nist.gov/vuln/detail/CVE-2026-20185) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-05-06T17:16:21.050000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Simple Network Management Protocol (SNMP) subsystem of&nbsp;Cisco 350 Series Managed Switches (SG350) and Cisco 350X Series Stackable Managed Switches (SG350X)&nbsp;firmware could allow an authenticated, remote attacker to cause a denial of service (DoS) condition on an affected device.&nbsp;

This vulnerability is due to improper error handling when parsing response data for a specific SNMP request. An attacker could exploit this vulnerability by sending a specific SNMP request to an affected device. A successful exploit could allow the attacker to cause the device to reload unexpectedly, resulting in a DoS condition.
This vulnerability affects SNMP versions 1, 2c, and 3. To exploit this vulnerability through SNMPv2c or earlier, the attacker must know a valid read-write or read-only SNMP community string for the affected system. To exploit this vulnerability through SNMPv3, the attacker must have valid SNMP user credentials for the affected system.
- **Affected:** N/A

### [CVE-2026-20236](https://nvd.nist.gov/vuln/detail/CVE-2026-20236) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-10-21T17:18:28.247000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** As part of Cisco's ongoing commitment to proactive security and product quality, the Cisco owned Open Source Snort 3 Software engineering team has conducted a comprehensive internal security review. This review resulted in software hardening releases that address multiple internally discovered vulnerabilities.

The vulnerabilities tracked by CVE-2026-20236 are related to issues concerning incorrect calculation that are grouped under the Common Weakness Enumeration (CWE) Base CWE-682.
- **Affected:** N/A

### [CVE-2026-20205](https://nvd.nist.gov/vuln/detail/CVE-2026-20205) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-04-15T16:16:34.653000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk MCP Server app versions below 1.0.3 , a user who holds a role with access to the Splunk `_internal` index or possesses the high-privilege capability `mcp_tool_admin` could view users session and authorization tokens in clear text.<br><br>The vulnerability would require either local access to the log files or administrative access to internal indexes, which by default only the admin role receives. <br><br>Review roles and capabilities on your instance and restrict internal index access to administrator-level roles. See [Define roles on the Splunk platform with capabilities](https://docs.splunk.com/Documentation/Splunk/latest/Security/Rolesandcapabilities) and [Connecting to MCP Server and Admin settings](https://help.splunk.com/en/splunk-enterprise/mcp-server-for-splunk-platform/connecting-to-mcp-server-and-admin-settings) in the Splunk documentation for more information.
- **Affected:** N/A

### [CVE-2026-20035](https://nvd.nist.gov/vuln/detail/CVE-2026-20035) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-05-06T17:16:20.280000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web UI of Cisco Unity Connection Web Inbox could allow an unauthenticated, remote attacker to conduct SSRF attacks through an affected device.

This vulnerability is due to improper input validation for specific HTTP requests. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected device. A successful exploit could allow the attacker to send arbitrary network requests that are sourced from the affected device.
- **Affected:** N/A

### [CVE-2026-20204](https://nvd.nist.gov/vuln/detail/CVE-2026-20204) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 3.1% chance of exploitation in 30 days (88th percentile)
- **Published:** 2026-04-15T16:16:34.490000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.2.1, 10.0.5, 9.4.10, and 9.3.11, and Splunk Cloud Platform versions below 10.4.2603.0, 10.3.2512.5, 10.2.2510.9, 10.1.2507.19, 10.0.2503.13, and 9.3.2411.127, a low-privileged user that does not hold the `admin` or `power` Splunk roles could potentially perform a Remote Code Execution (RCE) by uploading a malicious file to the `$SPLUNK_HOME/var/run/splunk/apptemp` directory due to improper handling and insufficient isolation of temporary files within the `apptemp` directory.
- **Affected:** N/A

### [CVE-2026-20293](https://nvd.nist.gov/vuln/detail/CVE-2026-20293) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-09-08T17:17:34.047000+00:00
- **Last Modified:** 2026-10-26T20:22:25.747000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Unified Extensible Firmware Interface (UEFI) Shell implementation of Cisco UCS Servers and UCS-based appliances could allow an authenticated attacker with valid credentials for a user account with the role of user or admin&nbsp;or an unauthenticated attacker with physical access to an affected device to bypass UEFI Secure Boot validation checks and execute unauthorized software.

This vulnerability is due to the availability of memory write commands in the UEFI Shell while UEFI Secure Boot is enabled on a device. An attacker could exploit this vulnerability by selecting the UEFI Shell boot option at boot time and using available shell commands to modify UEFI memory variables. A successful exploit could allow the attacker to manipulate the preboot environment, overwrite UEFI Secure Boot-related memory values, and execute unauthorized software on the affected device.
- **Affected:** N/A

### [CVE-2026-20202](https://nvd.nist.gov/vuln/detail/CVE-2026-20202) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-04-15T16:16:34.120000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.2.2, 10.0.5, 9.4.10, and 9.3.11, and Splunk Cloud Platform versions below 10.4.2603.0, 10.3.2512.6, 10.2.2510.10, 10.1.2507.20, 10.0.2503.13, and 9.3.2411.127, a user who holds a role that contains the high-privilege capability `edit_user`could create a specially crafted username that includes a null byte or a non-UTF-8 percent-encoded byte due to improper input validation.<br><br>This could lead to inconsistent conversion of usernames into a proper format for storage and account management inconsistencies, such as being unable to edit or delete affected users.
- **Affected:** N/A

### [CVE-2026-20042](https://nvd.nist.gov/vuln/detail/CVE-2026-20042) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-01T17:28:26.173000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the configuration backup feature of Cisco Nexus Dashboard could allow an attacker to access sensitive information. An attacker with a valid backup file and encryption password could decrypt the backup file and access internal-only APIs on the affected device.
- **Affected:** Nexus Dashboard version all

### [CVE-2026-20096](https://nvd.nist.gov/vuln/detail/CVE-2026-20096) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-04-01T17:28:30.203000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with admin-level privileges to perform command injection attacks on an affected system and execute arbitrary commands as the root user.
- **Affected:** enterprise_nfv_infrastructure_software version 3.3.1 through 4.18.2a
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 4.15.2

### [CVE-2026-20095](https://nvd.nist.gov/vuln/detail/CVE-2026-20095) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-04-01T17:28:29.670000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with admin-level privileges to perform command injection attacks on an affected system and execute arbitrary commands as the root user.
- **Affected:** enterprise_nfv_infrastructure_software version 3.3.1 through 4.18.2a
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 4.15.2

### [CVE-2026-20097](https://nvd.nist.gov/vuln/detail/CVE-2026-20097) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-04-01T17:28:30.733000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with admin-level privileges to execute arbitrary code as the root user. An attacker could exploit this vulnerability by sending crafted HTTP requests to an affected device.
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)

### [CVE-2026-20081](https://nvd.nist.gov/vuln/detail/CVE-2026-20081) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-04-15T17:17:01.783000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple vulnerabilities in Cisco Unity Connection could allow an authenticated, remote attacker&nbsp;to download arbitrary files from an affected system. To exploit these vulnerabilities, the attacker must have valid administrative credentials.&nbsp;

These vulnerabilities are due to improper sanitization of user input to the web-based management interface. An attacker could exploit these vulnerabilities by sending a crafted HTTPS request. A successful exploit could allow the attacker to download arbitrary files from an affected system.
- **Affected:** N/A

### [CVE-2026-20168](https://nvd.nist.gov/vuln/detail/CVE-2026-20168) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-05-06T17:16:20.590000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IoT Field Network Director could allow an authenticated, remote attacker with low privileges to retrieve files that they do not have permission to access.

This vulnerability is due to insufficient file access checks. An attacker could exploit this vulnerability by submitting crafted input in the web-based management interface. A successful exploit could allow the attacker to read files that they are not authorized to access.
- **Affected:** N/A

### [CVE-2026-76308](https://nvd.nist.gov/vuln/detail/CVE-2026-76308) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-10-21T23:17:29.017000+00:00
- **Last Modified:** 2026-10-26T17:17:29.490000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk SOAR versions below 8.7.0, an authenticated user could change the Enterprise Security edition through the Representational State Transfer (REST) API and cause Splunk SOAR to apply the license change.
The vulnerability is possible because Splunk SOAR authenticates requests to manage the Enterprise Security edition but does not authorize the caller before it applies the license change.
For more information see Using the REST API reference for Splunk SOAR (On-premises) (https://help.splunk.com/en/splunk-soar/soar-on-premises/rest-api-reference/8.7.0/using-the-splunk-soar-rest-api/using-the-rest-api-reference-for-splunk-soar-on-premises), Obtain and configure a Splunk SOAR (On-premises) license (https://help.splunk.com/en/splunk-soar/soar-on-premises/administer-soar-on-premises/8.7.0/configure-your-companys-settings-in-splunk-soar-on-premises/obtain-and-configure-a-splunk-soar-on-premises-license), and Integration of Splunk SOAR with Splunk Enterprise Security (https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.7/automation-with-playbooks/integration-of-splunk-soar-with-splunk-enterprise-security) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-76257](https://nvd.nist.gov/vuln/detail/CVE-2026-76257) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-08-19T22:17:13.670000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.2, 10.2.6, 10.0.9, and 9.4.14, and Splunk Secure Gateway versions below 3.10.10, 3.9.24, and 3.8.71, a user who holds a Splunk role with permissions to list storage passwords but does not hold Splunk Secure Gateway administration privileges could access Mobile Device Management signing secrets that compromise all affected mobile-device enrollment trust through Splunk Secure Gateway. The vulnerability is possible because Splunk Secure Gateway Representational State Transfer (REST) API endpoints for deployment bundle, Security Assertion Markup Language setup, and companion app workflows do not require Splunk Secure Gateway administration privileges before processing requests.
- **Affected:** N/A

### [CVE-2026-76258](https://nvd.nist.gov/vuln/detail/CVE-2026-76258) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-08-19T22:17:13.793000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.2, 10.2.6, 10.0.9, and 9.4.14, and Splunk Secure Gateway versions below 3.10.10, 3.9.24, and 3.8.71, a user who does not hold the "admin" or "power" Splunk roles could register an arbitrary companion app and cause Splunk Secure Gateway to forward mobile user requests, including tokens that compromise all relevant data available to the affected mobile user, to an attacker-controlled Uniform Resource Locator (URL). The vulnerability is possible because a hard-coded cryptographic key in the Splunk Secure Gateway companion app registration handler allows for arbitrary callback URL registration without restriction. For more information see Define roles on the Splunk platform with capabilities (https://help.splunk.com/en/splunk-enterprise/administer/manage-users-and-security/10.2/manage-splunk-platform-users-and-roles/define-roles-on-the-splunk-platform-with-capabilities) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-20169](https://nvd.nist.gov/vuln/detail/CVE-2026-20169) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-05-06T17:16:20.743000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IoT Field Network Director could allow an authenticated, remote attacker with low privileges to access files and execute commands on a remote router.

This vulnerability is due to insufficient input validation of user-supplied data. An attacker could exploit this vulnerability by submitting crafted input in the web-based management interface. A successful exploit could allow the attacker to create, read, or delete files and execute limited commands in&nbsp;user EXEC mode on a remote router.
- **Affected:** N/A

### [CVE-2026-20220](https://nvd.nist.gov/vuln/detail/CVE-2026-20220) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-06-17T17:16:43.253000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Crosswork Network Controller could allow an&nbsp;authenticated, remote attacker to execute arbitrary commands on an affected device.

This vulnerability is due to insufficient input validation in the configuration&nbsp;template engine of the web-based management interface. An attacker could exploit this vulnerability by sending a crafted request to the affected device. A successful exploit could allow the attacker to execute arbitrary commands on the underlying operating system in limited areas of the file system. This vulnerability affects only areas of the operating system for which the template user has write permissions.&nbsp;
To exploit this vulnerability, the attacker must have valid template user credentials with write permissions. Template users with read permissions cannot exploit this vulnerability.&nbsp;
- **Affected:** N/A

### [CVE-2026-20059](https://nvd.nist.gov/vuln/detail/CVE-2026-20059) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-04-15T17:17:01.060000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Unity Connection could allow an unauthenticated, remote attacker to conduct a reflected XSS attack against a user of the interface.

This vulnerability exists because the web-based management interface does not properly validate user-supplied input. An attacker could exploit this vulnerability by persuading a user to click a crafted link. A successful exploit could allow the attacker to execute arbitrary script code in the context of the affected interface or access sensitive, browser-based information.
- **Affected:** N/A

### [CVE-2026-20170](https://nvd.nist.gov/vuln/detail/CVE-2026-20170) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-04-15T17:17:03.297000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Desktop Agent functionality of Cisco Webex Contact Center could have allowed an unauthenticated, remote attacker to conduct cross-site scripting attacks. Cisco has addressed this vulnerability in the Cisco Webex Contact Center service, and no customer action is needed.
 This vulnerability existed because HTML and script content was not properly handled. Prior to this vulnerability being addressed, an attacker could have exploited this vulnerability by persuading a user to follow a malicious link. A successful exploit could have allowed the attacker to steal sensitive information from the browser, including authentication and session information.
- **Affected:** N/A

### [CVE-2026-20041](https://nvd.nist.gov/vuln/detail/CVE-2026-20041) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-01T17:28:25.917000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco Nexus Dashboard and Cisco Nexus Dashboard Insights could allow an unauthenticated, remote attacker to conduct a server-side request forgery (SSRF) attack through an affected device. This vulnerability is due to improper input validation for specific HTTP requests.
- **Affected:** Nexus Dashboard
- **Affected:** Nexus Dashboard Insights

### [CVE-2026-20085](https://nvd.nist.gov/vuln/detail/CVE-2026-20085) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-04-01T17:28:26.337000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an unauthenticated, remote attacker to conduct a reflected XSS attack against a user of the interface. An attacker could exploit this vulnerability by persuading a user of an affected interface to click a crafted link.
- **Affected:** enterprise_nfv_infrastructure_software version 3.3.1 through 4.18.2a
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 4.15.2

### [CVE-2026-20136](https://nvd.nist.gov/vuln/detail/CVE-2026-20136) (Modified)
- **CVSS Base Score:** 6.0
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-04-15T17:17:02.150000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the&nbsp;CLI of Cisco Identity Services Engine (ISE) and Cisco ISE Passive Identity Connector (ISE-PIC) could allow an authenticated, local attacker with administrative privileges to perform a command injection attack on the underlying operating system and elevate privileges to root.

This vulnerability is due to insufficient validation of user supplied input. An attacker could exploit this vulnerability by providing crafted input to a specific CLI command. A successful exploit could allow the attacker to elevate their privileges to root on the underlying operating system.
- **Affected:** N/A

### [CVE-2026-20246](https://nvd.nist.gov/vuln/detail/CVE-2026-20246) (Modified)
- **CVSS Base Score:** 6.0
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-06-17T17:16:43.423000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the vmadmin CLI of Cisco Umbrella Virtual Appliance could allow an authenticated, local attacker to elevate privileges on an affected device.

This vulnerability is due to insufficient validation of user-supplied commands. An attacker with vmadmin privileges could exploit this vulnerability by using certain commands at the CLI. A successful exploit could allow the attacker to elevate privileges to root.
- **Affected:** N/A

### [CVE-2026-20026](https://nvd.nist.gov/vuln/detail/CVE-2026-20026) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (52nd percentile)
- **Published:** 2026-01-07T17:16:02.663000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the processing of DCE/RPC requests allows an attacker to leak sensitive information or restart the Snort 3 Detection Engine, causing a denial of service.
- **Affected:** Snort 3 Detection Engine version multiple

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

### [CVE-2026-20219](https://nvd.nist.gov/vuln/detail/CVE-2026-20219) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-05-06T17:16:21.760000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the REST API of Cisco Slido could have allowed an authenticated, remote attacker to access the social profile data of other users or affect quiz and poll results. Cisco has addressed this vulnerability in Cisco Slido and no customer action is needed.
 This vulnerability existed because of the presence of an insecure direct object reference. Prior to this vulnerability being addressed, an attacker could have exploited this vulnerability by sending a crafted request to the vulnerable API endpoint. A successful exploit could have allowed the attacker to view the social profiles of other users or affect quiz and poll results.
- **Affected:** N/A

### [CVE-2026-20209](https://nvd.nist.gov/vuln/detail/CVE-2026-20209) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-05-14T17:16:19.750000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web UI of Cisco Catalyst SD-WAN Manager, formerly SD-WAN vManage, could allow an authenticated, remote attacker with read-only permissions to elevate their privileges from low to high and perform actions as a high-privileged user.

This vulnerability exists because sensitive session information is recorded in audit logs. An attacker could exploit this vulnerability by elevating their read-only permissions in Cisco Catalyst SD-WAN Manager to those of a high-privileged user. A successful exploit could allow the attacker to perform actions as a high-privileged user.
- **Affected:** N/A

### [CVE-2026-20210](https://nvd.nist.gov/vuln/detail/CVE-2026-20210) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-05-14T17:16:20.057000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web UI of Cisco Catalyst SD-WAN Manager, formerly SD-WAN vManage, could allow an authenticated, remote attacker with read-only permissions to modify configurations and perform unauthorized actions on an affected system.

This vulnerability exists because of a failure to redact sensitive information within device configurations and templates. An attacker could exploit this vulnerability by elevating their read-only permissions to those of a high-privileged user. A successful exploit could allow the attacker to access or modify configuration settings within Cisco Catalyst SD-WAN Manager as a high-privileged user.
- **Affected:** N/A

### [CVE-2026-20027](https://nvd.nist.gov/vuln/detail/CVE-2026-20027) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-01-07T17:16:02.877000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the processing of DCE/RPC requests allows an attacker to leak sensitive information or restart the Snort 3 Detection Engine, causing an interruption of packet inspection.
- **Affected:** Snort 3 Detection Engine version multiple

### [CVE-2026-20152](https://nvd.nist.gov/vuln/detail/CVE-2026-20152) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-15T17:17:02.870000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the authentication service feature of Cisco AsyncOS Software for Cisco Secure Web Appliance could allow an unauthenticated, remote attacker to bypass authentication policy requirements.

This vulnerability is due to improper validation of user-supplied authentication input in HTTP requests. An attacker could exploit this vulnerability by sending HTTP requests that contain specific authentication requests to an affected device. A successful exploit could allow the attacker to bypass policy enforcement on the device. There is no direct impact to the Cisco Secure Web Appliance. However, as a result of exploiting this vulnerability, an attacker could send HTTP requests that should be restricted through the device.
- **Affected:** N/A

### [CVE-2026-20195](https://nvd.nist.gov/vuln/detail/CVE-2026-20195) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-05-06T17:16:21.630000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in an identity management API endpoint of Cisco ISE could allow an unauthenticated, remote attacker to enumerate valid user accounts on an affected device.

This vulnerability exists because error messages are observed when the affected API endpoint is called. An attacker could exploit this vulnerability by sending a series of crafted requests to the affected endpoint and analyzing the differentiated responses. A successful exploit could allow the attacker to compile a list of valid usernames on an affected system.
- **Affected:** N/A

### [CVE-2026-76261](https://nvd.nist.gov/vuln/detail/CVE-2026-76261) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-08-19T22:17:14.193000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.2, 10.2.6, 10.0.9, and 9.4.14, and Splunk Secure Gateway versions below 3.10.9, 3.9.23, and 3.8.70, a user who does not hold the "admin" or "power" Splunk roles could read Spacebridge asymmetric private keys, which are secrets that compromise affected Spacebridge private-key material stored in the app collection, through the Splunk Secure Gateway App Key Value Store Representational State Transfer (REST) API. The vulnerability is possible on instances upgraded from older Splunk Secure Gateway deployments when the private-key migration remains incomplete, leaving key material in a collection with an insecure default access control list.
- **Affected:** N/A

### [CVE-2026-20314](https://nvd.nist.gov/vuln/detail/CVE-2026-20314) (Modified)
- **CVSS Base Score:** 5.0
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-08-19T17:18:39.677000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco Packaged Contact Center Enterprise (Packaged CCE) and Cisco Unified Contact Center Enterprise (Unified CCE) could allow an authenticated, remote attacker to conduct server-side request forgery (SSRF) attacks through an affected device.

This vulnerability is due to improper input validation for specific HTTP requests. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected device. A successful exploit could allow the attacker to send arbitrary network requests that are sourced from the affected device. To exploit this vulnerability, the attacker must have valid user credentials on the affected device.&nbsp;
- **Affected:** N/A

### [CVE-2026-20029](https://nvd.nist.gov/vuln/detail/CVE-2026-20029) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **EPSS:** 6.1% chance of exploitation in 30 days (93rd percentile)
- **Published:** 2026-01-07T17:16:03.067000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the licensing features of Cisco Identity Services Engine (ISE) and Cisco ISE Passive Identity Connector (ISE-PIC) could allow an authenticated, remote attacker with administrative privileges to gain access to sensitive information.
- **Affected:** Cisco Identity Services Engine (ISE) version all
- **Affected:** Cisco ISE Passive Identity Connector (ISE-PIC) version all

### [CVE-2026-20174](https://nvd.nist.gov/vuln/detail/CVE-2026-20174) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-04-01T17:28:31.937000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Metadata update feature of Cisco Nexus Dashboard Insights could allow an authenticated, remote attacker to write arbitrary files to an affected system. An attacker could exploit this vulnerability by crafting a metadata update file and manually uploading it to an affected device.
- **Affected:** Nexus Dashboard Insights version all versions

### [CVE-2026-20148](https://nvd.nist.gov/vuln/detail/CVE-2026-20148) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **EPSS:** 6.5% chance of exploitation in 30 days (94th percentile)
- **Published:** 2026-04-15T17:17:02.637000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco ISE and Cisco ISE-PIC could allow an authenticated, remote attacker to perform path traversal attacks on the underlying operating system and read arbitrary files. To exploit this vulnerability, the attacker must have valid administrative credentials.

This vulnerability is due to improper validation of user-supplied input. An attacker could exploit this vulnerability by sending a crafted HTTP request to an affected system. A successful exploit could allow the attacker to access sensitive files on the affected system.
- **Affected:** N/A

### [CVE-2026-20235](https://nvd.nist.gov/vuln/detail/CVE-2026-20235) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-09-16T20:19:02.744000+00:00
- **Last Modified:** 2026-09-22T20:29:44.973000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the API of Cisco Identity Services Engine (ISE) could allow an authenticated, remote attacker to view sensitive information on an affected device. To exploit this vulnerability, the attacker must have valid administrative credentials.

This vulnerability is due to insufficient validation of user-supplied parameters in API requests. An attacker could exploit this vulnerability by sending a crafted API request to an affected device. A successful exploit could allow the attacker to gain access to sensitive information, including hashed credentials that could be used in future attacks.
- **Affected:** N/A

### [CVE-2026-20088](https://nvd.nist.gov/vuln/detail/CVE-2026-20088) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-04-01T17:28:27.457000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with administrative privileges to conduct a stored XSS attack against a user of the interface. An attacker could exploit this vulnerability by persuading a user of an affected interface to click a crafted link.
- **Affected:** enterprise_nfv_infrastructure_software version 3.3.1 through 4.18.2a
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 3.2.16.1

### [CVE-2026-20090](https://nvd.nist.gov/vuln/detail/CVE-2026-20090) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-01T17:28:28.503000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with administrative privileges to conduct a stored XSS attack against a user of the interface. An attacker could exploit this vulnerability by persuading a user of an affected interface to click a crafted link.
- **Affected:** enterprise_nfv_infrastructure_software version 3.3.1 through 4.18.2a
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 4.15.2

### [CVE-2026-20132](https://nvd.nist.gov/vuln/detail/CVE-2026-20132) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-15T17:17:01.967000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple vulnerabilities in the web-based management interface of Cisco Identity Services Engine (ISE) could allow an authenticated, remote attacker with administrative&nbsp;write privileges to conduct a stored cross-site scripting (XSS) attack or a reflected XSS attack against a user of the web-based management interface of an affected device.

These vulnerabilities are due to insufficient sanitization of user-supplied data that is stored in the web page. An attacker could exploit these vulnerabilities by convincing a user of the interface to click a specific link or view an affected web page. The injected script code may be executed in the context of the web-based management interface or allow the attacker to access sensitive browser-based information.
- **Affected:** N/A

### [CVE-2026-20087](https://nvd.nist.gov/vuln/detail/CVE-2026-20087) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-01T17:28:26.863000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with administrative privileges to conduct a stored XSS attack against a user of the interface. An attacker could exploit this vulnerability by persuading a user of an affected interface to click a crafted link.
- **Affected:** enterprise_nfv_infrastructure_software version 3.3.1 through 4.18.2a
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 4.15.2

### [CVE-2026-20089](https://nvd.nist.gov/vuln/detail/CVE-2026-20089) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-01T17:28:27.977000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco IMC could allow an authenticated, remote attacker with administrative privileges to conduct a stored XSS attack against a user of the interface. An attacker could exploit this vulnerability by persuading a user of an affected interface to click a crafted link.
- **Affected:** enterprise_nfv_infrastructure_software version 3.3.1 through 4.18.2a
- **Affected:** unified_computing_system version 3.1(1d) through 6.0(1.250194)
- **Affected:** unified_computing_system_e-series_software version 2.0.0 through 4.15.2

### [CVE-2026-20060](https://nvd.nist.gov/vuln/detail/CVE-2026-20060) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-15T17:17:01.250000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Unity Connection could allow an unauthenticated, remote attacker to redirect a user to a malicious web page.

This vulnerability is due to improper input validation of HTTP request parameters. An attacker could exploit this vulnerability by persuading a user to click a crafted link. A successful exploit could allow the attacker to redirect a user to a malicious web page.
- **Affected:** N/A

### [CVE-2026-20350](https://nvd.nist.gov/vuln/detail/CVE-2026-20350) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-09-16T20:10:16.925000+00:00
- **Last Modified:** 2026-09-21T12:50:01.504000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco ThousandEyes Virtual Appliance could allow an authenticated, remote attacker to inject arbitrary operating system commands.

This vulnerability is due to improper validation of user-supplied input to the web-based management interface. An attacker could exploit this vulnerability by saving configuration details that contain malicious values. A successful exploit could allow the attacker to execute arbitrary operating system commands with root privileges. To exploit this vulnerability, the attacker must have valid administrative credentials.
- **Affected:** N/A

### [CVE-2026-20203](https://nvd.nist.gov/vuln/detail/CVE-2026-20203) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-04-15T16:16:34.310000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.2.2, 10.0.5, 9.4.10, and 9.3.11, and Splunk Cloud Platform versions below 10.4.2603.0, 10.3.2512.6, 10.2.2510.10, 10.1.2507.19, 10.0.2503.13, and 9.3.2411.127, a low-privileged user that does not hold the `admin` or `power` Splunk roles, has write permission on the app, and does not hold the high-privilege capability `accelerate_datamodel`, could turn on or off Data Model Acceleration due to improper access control.
- **Affected:** N/A

### [CVE-2026-20061](https://nvd.nist.gov/vuln/detail/CVE-2026-20061) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-15T17:17:01.433000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web-based management interface of Cisco Unity Connection could allow an authenticated, remote attacker to perform an SQL injection attack against an affected device. To exploit this vulnerability, the attacker must have valid user credentials on the affected device.

This vulnerability is due to insufficient validation of user-supplied input. An attacker could exploit this vulnerability by sending a crafted HTTP(S) request to the web-based management interface of an affected device. A successful exploit could allow the attacker to view data on the affected device.
- **Affected:** N/A

### [CVE-2026-20172](https://nvd.nist.gov/vuln/detail/CVE-2026-20172) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-05-06T17:16:20.880000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Lite Agent feature of Cisco Enterprise Chat and Email (ECE) could allow an authenticated, remote attacker to conduct browser-based attacks. To exploit this vulnerability, the attacker must have valid credentials for a user account with at least the role of Agent.

This vulnerability is due to inadequate validation of file contents during file upload operations. An attacker could exploit this vulnerability by uploading a file that contains malicious scripts or HTML code, which the application could make available to other users to access. A successful exploit could allow the attacker to execute the contents of that file in the browser of a user and conduct browser-based attacks.&nbsp;
- **Affected:** N/A

### [CVE-2026-20193](https://nvd.nist.gov/vuln/detail/CVE-2026-20193) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-05-06T17:16:21.500000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the RADIUS Policy API endpoints of Cisco ISE could allow an&nbsp;authenticated, remote attacker with read-only Administrator privileges to gain unauthorized access to sensitive information on an affected device.

This vulnerability is due to improper role-based access control (RBAC) permissions on the RADIUS Policy API endpoints. An attacker could exploit this vulnerability by bypassing the web-based management interface and directly calling an affected endpoint. A successful exploit could allow the attacker to gain unauthorized&nbsp;read access to sensitive RADIUS Policy details that are restricted for their role.
- **Affected:** N/A

### [CVE-2026-76304](https://nvd.nist.gov/vuln/detail/CVE-2026-76304) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-10-21T23:17:28.517000+00:00
- **Last Modified:** 2026-10-26T17:17:29.373000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk SOAR versions below 8.7.0, an authenticated user who does not hold a role with permission to edit Automation Brokers could download the Splunk SOAR Automation Broker Docker Compose configuration file. The file contains the Uniform Resource Locator (URL) of the Splunk SOAR instance, the container image location, and the Splunk SOAR Automation Broker version.
The vulnerability is possible because Splunk SOAR returns the configuration file without enforcing the Automation Broker edit permission.
For more information see Install Splunk Automation Broker on a Docker host (https://help.splunk.com/en/splunk-soar/splunk-automation-broker/install-and-create-classic-splunk-soar-automation-brokers/install-splunk-automation-broker-on-a-docker-host) and Manage roles and permissions in Splunk SOAR (On-premises) (https://help.splunk.com/en/splunk-soar/soar-on-premises/administer-soar-on-premises/8.5.0/manage-your-splunk-soar-on-premises-users-and-accounts/manage-roles-and-permissions-in-splunk-soar-on-premises) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-76296](https://nvd.nist.gov/vuln/detail/CVE-2026-76296) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-10-21T23:17:27.570000+00:00
- **Last Modified:** 2026-10-26T17:17:29.253000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.4, 10.2.8, 10.0.11, and 9.4.16, a user who does not hold the "admin" or "power" Splunk roles could create, move, edit, or delete sourcetype renaming configurations that they own in apps that they do not have permission to access.
The vulnerability is possible when Splunk Web is turned on because Splunk Web does not verify the required app permissions before it performs sourcetype renaming operations.
For more information see Rename source types at search time (https://help.splunk.com/en/splunk-enterprise/get-started/get-data-in/10.6/configure-source-types/rename-source-types-at-search-time) in the Splunk documentation.
- **Affected:** N/A

### [CVE-2026-20178](https://nvd.nist.gov/vuln/detail/CVE-2026-20178) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-06-17T18:17:35.587000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the browser-based version of Cisco Webex App could have allowed an unauthenticated, remote attacker to redirect users to a malicious webpage. Cisco has addressed this vulnerability in the Cisco Webex App, and no customer action is needed.
 This vulnerability existed due to improper input validation of URL parameters in an HTTP request. Prior to this vulnerability being addressed, an attacker could have exploited this vulnerability by persuading a user to click a crafted URL. A successful exploit could have allowed the attacker to redirect a user to a malicious website.
- **Affected:** N/A

### [CVE-2026-20265](https://nvd.nist.gov/vuln/detail/CVE-2026-20265) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-06-17T18:17:40.600000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk AI Toolkit versions below 5.7.4, a low-privileged user that does not hold the "admin" or "power" Splunk roles could cause the Splunk AI Toolkit to make outbound requests over HTTP to a server that an attacker controls, which could allow for data exfiltration.  

The vulnerability exists because of an insecure default domain allowlist in the Splunk AI Toolkit, which does not restrict outbound AI agent  requests to approved external domains.
- **Affected:** N/A

### [CVE-2026-76256](https://nvd.nist.gov/vuln/detail/CVE-2026-76256) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-08-19T22:17:13.543000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Splunk Enterprise versions below 10.4.2, 10.2.6, 10.0.9, and 9.4.14, and Splunk Secure Gateway versions below 3.10.9, 3.9.23, and 3.8.70, a user who does not hold the "admin" or "power" Splunk roles could read sensitive Security Assertion Markup Language setup and instance settings information through Splunk Secure Gateway Representational State Transfer (REST) API endpoints. The vulnerability is possible because the affected Security Assertion Markup Language setup and instance settings REST API endpoints do not enforce authorization requirements before returning configuration information.
- **Affected:** N/A

### [CVE-2026-20188](https://nvd.nist.gov/vuln/detail/CVE-2026-20188) (Modified)
- **CVSS Base Score:** 0.0
- **Severity:** NONE
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-05-06T17:16:21.190000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Following the initial publication of the Security Advisory about a denial of service (DoS) condition in Cisco Crosswork Network Controller and Cisco Network Services Orchestrator (NSO), additional information has been made available to the Cisco Product Security Incident Response Team (PSIRT).

Upon further analysis, the Cisco PSIRT has reclassified this issue as a customer-configurable, resource management issue rather than a security vulnerability.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Citrix (Total 1 | New 0 | Modified 1 | Unscored 0)

### [CVE-2026-19490](https://nvd.nist.gov/vuln/detail/CVE-2026-19490) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 32.7% chance of exploitation in 30 days (98th percentile)
- **Published:** 2026-08-19T13:17:45+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-09-09
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Vulnerability in NetScaler ADC and NetScaler Gateway.

This issue affects ADC: from 14.1 through 73.32 and from 13.1 through 63.21; Gateway: from 14.1 through 73.32 and from 13.1 through 63.21.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-19490](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-19490)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Dell (Total 43 | New 0 | Modified 43 | Unscored 0)

### [CVE-2026-40636](https://nvd.nist.gov/vuln/detail/CVE-2026-40636) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-05-11T10:16:13.623000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell ECS versions 3.8.1.0 through 3.8.1.7 and Dell ObjectScale versions prior to 4.3.0.0, contains a use of hard-coded credentials vulnerability. An unauthenticated attacker with local access could potentially exploit this vulnerability, leading to filesystem access for attacker.
- **Affected:** N/A

### [CVE-2026-26944](https://nvd.nist.gov/vuln/detail/CVE-2026-26944) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-04-20T16:16:42.223000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain a missing authentication for critical function vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges. Exploitation requires an authenticated user to perform a specific action.
- **Affected:** N/A

### [CVE-2026-35071](https://nvd.nist.gov/vuln/detail/CVE-2026-35071) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-05-12T14:17:02.240000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerScale InsightIQ, versions 6.0.0 through 6.2.0, contains an improper neutralization of special elements used in an OS command ('OS Command Injection') vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to Command execution.
- **Affected:** N/A

### [CVE-2026-26354](https://nvd.nist.gov/vuln/detail/CVE-2026-26354) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-04-22T19:17:00.677000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain with Domain Operating System (DD OS) of Feature Release versions 7.7.1.0 through 8.6, LTS2025 release version 8.3.1.0 through 8.3.1.10, LTS2024 release versions 7.13.1.0 through 7.13.1.60, contain a stack-based Buffer Overflow vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution.
- **Affected:** N/A

### [CVE-2026-32804](https://nvd.nist.gov/vuln/detail/CVE-2026-32804) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-06-17T15:16:45.663000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Improper Authentication vulnerability. An unauthenticated attacker with adjacent network access could potentially exploit this vulnerability, leading to Unauthorized access.
- **Affected:** N/A

### [CVE-2026-32658](https://nvd.nist.gov/vuln/detail/CVE-2026-32658) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-05-11T10:16:13.370000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Automation Platform versions prior to 2.0.0.0, contains a missing authorization vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to Elevation of privileges.
- **Affected:** N/A

### [CVE-2026-32652](https://nvd.nist.gov/vuln/detail/CVE-2026-32652) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-06-17T17:16:45.103000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell AIOps Collector versions prior to 1.18.3 contain a "Use of Default Credentials" vulnerability. A low privileged attacker with console access could potentially exploit this vulnerability to gain Filesystem access. This vulnerability only affects fresh installations of Collector versions earlier than 1.18.3. Systems that have been upgraded (either manually or automatically) to version 1.18.3 or later are not impacted, even if they were originally installed on an earlier version.
- **Affected:** N/A

### [CVE-2026-46461](https://nvd.nist.gov/vuln/detail/CVE-2026-46461) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-06-19T08:16:16.840000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Server Hardware Manager, versions prior to 3.2.2, contains an Improper Access Control vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Elevation of privileges.
- **Affected:** N/A

### [CVE-2026-23775](https://nvd.nist.gov/vuln/detail/CVE-2026-23775) (Modified)
- **CVSS Base Score:** 7.6
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-04-17T09:16:05.153000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain appliances with Data Domain Operating System (DD OS) of Feature Release versions 8.0 through 8.5, LTS2025 release version 8.3.1.0 through 8.3.1.10 contain an insertion of sensitive information into log file vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to credential exposures. Authentication attempts as the compromised user would need to be authorized by a high privileged DD user. This vulnerability only affects systems with retention lock enabled.
- **Affected:** N/A

### [CVE-2026-22283](https://nvd.nist.gov/vuln/detail/CVE-2026-22283) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-06-17T15:16:44.513000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Inclusion of Functionality from Untrusted Control Sphere vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to Information disclosure.
- **Affected:** N/A

### [CVE-2026-49502](https://nvd.nist.gov/vuln/detail/CVE-2026-49502) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-06-17T15:16:59.850000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Improper Authentication vulnerability. An unauthenticated attacker with adjacent network access could potentially exploit this vulnerability, leading to Information disclosure, Information tampering, and Unauthorized access.
- **Affected:** N/A

### [CVE-2026-22767](https://nvd.nist.gov/vuln/detail/CVE-2026-22767) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-01T13:16:33.150000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell AppSync contains an UNIX Symbolic Link (Symlink) Following vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Information tampering.
- **Affected:** appsync version 4.6.0

### [CVE-2026-22768](https://nvd.nist.gov/vuln/detail/CVE-2026-22768) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-04-01T13:16:33.950000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell AppSync contains an Incorrect Permission Assignment for Critical Resource vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Elevation of privileges.
- **Affected:** AppSync version 4.6.0

### [CVE-2026-23778](https://nvd.nist.gov/vuln/detail/CVE-2026-23778) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-04-17T09:16:05.300000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain with Data Domain Operating System (DD OS) of Feature Release versions 7.7.1.0 through 8.5, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.50, contain a command injection vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability to gain root-level access.
- **Affected:** N/A

### [CVE-2026-23776](https://nvd.nist.gov/vuln/detail/CVE-2026-23776) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-04-17T10:16:04.020000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain with Data Domain Operating System (DD OS) of Feature Release versions 7.7.1.0 through 8.5, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60, contain(s) an Improper Certificate Validation vulnerability in certificate-based login. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to Elevation of privileges.
- **Affected:** N/A

### [CVE-2026-23774](https://nvd.nist.gov/vuln/detail/CVE-2026-23774) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.5% chance of exploitation in 30 days (74th percentile)
- **Published:** 2026-04-20T16:16:41.213000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain with Data Domain Operating System (DD OS) of Feature Release versions 7.7.1.0 through 8.5, LTS2025 release version 8.3.1.0 through 8.3.1.10, LTS2024 release versions 7.13.1.0 through 7.13.1.40, contain an OS command injection vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution.
- **Affected:** N/A

### [CVE-2026-24504](https://nvd.nist.gov/vuln/detail/CVE-2026-24504) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-04-20T17:16:31.777000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain an improper input validation vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges.
- **Affected:** N/A

### [CVE-2026-24506](https://nvd.nist.gov/vuln/detail/CVE-2026-24506) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (68th percentile)
- **Published:** 2026-04-20T17:16:32.050000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain an OS command injection vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution as root.
- **Affected:** N/A

### [CVE-2026-26943](https://nvd.nist.gov/vuln/detail/CVE-2026-26943) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (68th percentile)
- **Published:** 2026-04-20T17:16:32.793000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain an OS command injection vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges.
- **Affected:** N/A

### [CVE-2026-35155](https://nvd.nist.gov/vuln/detail/CVE-2026-35155) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-04-29T05:16:04.523000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell iDRAC10, versions 1.20.70.50 and 1.30.05.10, contains an Insufficiently Protected Credentials vulnerability. A race condition vulnerability exists that could allow an authenticated low‑privileged attacker to gain elevated access.
- **Affected:** N/A

### [CVE-2026-35066](https://nvd.nist.gov/vuln/detail/CVE-2026-35066) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-06-17T15:16:46.020000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Improper Access Control vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to denial of service.
- **Affected:** N/A

### [CVE-2026-41119](https://nvd.nist.gov/vuln/detail/CVE-2026-41119) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-05-18T11:16:16.937000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Live Optics Windows and Personal Edition collectors contain an improper certificate validation vulnerability. A remote unauthenticated attacker could potentially exploit this vulnerability leading to loss of confidentiality and integrity.
- **Affected:** N/A

### [CVE-2026-35073](https://nvd.nist.gov/vuln/detail/CVE-2026-35073) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-04-17T11:16:10.610000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6.0.0 and version 8.7.0.0, LTS2025 release versions 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain an improper neutralization
 of special elements used in an OS command injection vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges.
- **Affected:** N/A

### [CVE-2026-35074](https://nvd.nist.gov/vuln/detail/CVE-2026-35074) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-04-17T11:16:10.737000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6.0.0 and version 8.7.0.0, LTS2025 release versions 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain an improper neutralization
 of special elements used in an OS Command Injection vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges.
- **Affected:** N/A

### [CVE-2026-35153](https://nvd.nist.gov/vuln/detail/CVE-2026-35153) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-04-17T11:16:10.870000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6.0.0 and version 8.7.0.0, LTS2025 release versions 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain an improper neutralization
 of argument delimiters in a command ('argument injection') vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges.
- **Affected:** N/A

### [CVE-2026-23779](https://nvd.nist.gov/vuln/detail/CVE-2026-23779) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-04-17T10:16:05.017000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain with Data Domain Operating System (DD OS) of Feature Release versions 7.7.1.0 through 8.5, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.50, contain a command injection vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability to gain root-level access.
- **Affected:** N/A

### [CVE-2026-26942](https://nvd.nist.gov/vuln/detail/CVE-2026-26942) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (59th percentile)
- **Published:** 2026-04-20T17:16:32.657000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 8.5 through 8.6 contain(s) an Improper Neutralization of Special Elements used in an OS Command ('OS command injection vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges.
- **Affected:** N/A

### [CVE-2026-26951](https://nvd.nist.gov/vuln/detail/CVE-2026-26951) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-04-20T17:16:32.950000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain, versions 7.7.1.0 through 8.6, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain a stack-based buffer overflow vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to arbitrary command execution with root privileges.
- **Affected:** N/A

### [CVE-2026-26946](https://nvd.nist.gov/vuln/detail/CVE-2026-26946) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-11T10:16:13.247000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell ECS versions 3.8.1.0 through 3.8.1.7 and Dell ObjectScale versions prior to 4.3.0.0, contains an improper privilege management vulnerability in the OS. A high privileged attacker with local access could potentially exploit this vulnerability, leading to elevation of privileges.
- **Affected:** N/A

### [CVE-2026-40638](https://nvd.nist.gov/vuln/detail/CVE-2026-40638) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-05-12T14:17:04.270000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerScale InsightIQ, versions 5.0.0 through 6.2.0, contains an execution with unnecessary privileges vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to elevation of privileges.
- **Affected:** N/A

### [CVE-2026-35154](https://nvd.nist.gov/vuln/detail/CVE-2026-35154) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-04-20T17:16:34.263000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain appliances, versions 7.7.1.0 through 8.6.0.0 and version 8.7.0.0, LTS2025 release versions 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.60 contain an improper privilege
 management vulnerability. A high privileged attacker with local access could potentially exploit this vulnerability, leading to elevation of privileges to access unauthorized delete operation.
- **Affected:** N/A

### [CVE-2026-28263](https://nvd.nist.gov/vuln/detail/CVE-2026-28263) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-17T12:16:32.473000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain with Data Domain Operating System (DD OS) of Feature Release versions 7.7.1.0 through 8.5, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.50, contain a cross-site Scripting vulnerability. A high privileged attacker with remote access could potentially exploit this vulnerability, leading to Script injection.
- **Affected:** N/A

### [CVE-2026-35157](https://nvd.nist.gov/vuln/detail/CVE-2026-35157) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-05-11T10:16:13.490000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell ECS versions 3.8.1.0 through 3.8.1.7 and Dell ObjectScale versions prior to 4.3.0.0, contains an improper neutralization of formula elements in a CSV File vulnerability in the UI. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to remote execution.
- **Affected:** N/A

### [CVE-2026-35067](https://nvd.nist.gov/vuln/detail/CVE-2026-35067) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-06-17T15:16:46.400000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Improper Access Control vulnerability. A low privileged attacker with adjacent network access could potentially exploit this vulnerability, leading to Elevation of privileges and Unauthorized access.
- **Affected:** N/A

### [CVE-2026-35069](https://nvd.nist.gov/vuln/detail/CVE-2026-35069) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-06-17T17:16:46.163000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability. A low privileged attacker with adjacent network access could potentially exploit this vulnerability, leading to Script injection.
- **Affected:** N/A

### [CVE-2026-32655](https://nvd.nist.gov/vuln/detail/CVE-2026-32655) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-04-27T19:16:47.387000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Alienware Command Center (AWCC), versions prior to 6.13.8.0, contain a Least Privilege Violation vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Elevation of Privileges.
- **Affected:** N/A

### [CVE-2026-40641](https://nvd.nist.gov/vuln/detail/CVE-2026-40641) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-06-17T15:16:49.640000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Use of a Broken or Risky Cryptographic Algorithm vulnerability. An unauthenticated attacker with remote access could potentially exploit this vulnerability, leading to Information disclosure and Information tampering.
- **Affected:** N/A

### [CVE-2026-27101](https://nvd.nist.gov/vuln/detail/CVE-2026-27101) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-04-01T08:16:05.270000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Secure Connect Gateway (SCG) contains an Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') vulnerability.
- **Affected:** Secure Connect Gateway version 5.28.00.xx through 5.32.00.xx

### [CVE-2026-28265](https://nvd.nist.gov/vuln/detail/CVE-2026-28265) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-04-01T08:16:05.490000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** PowerStore contains a Path Traversal vulnerability in the Service user. A low privileged attacker with local access could potentially exploit this vulnerability, leading to modification of arbitrary system files.
- **Affected:** PowerStoreOS

### [CVE-2026-23777](https://nvd.nist.gov/vuln/detail/CVE-2026-23777) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-17T12:16:32.343000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerProtect Data Domain with Data Domain Operating System (DD OS) of Feature Release versions 7.7.1.0 through 8.5, LTS2025 release version 8.3.1.0 through 8.3.1.20, LTS2024 release versions 7.13.1.0 through 7.13.1.50, contain an exposure of sensitive information to an unauthorized actor vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to information exposure.
- **Affected:** N/A

### [CVE-2026-35162](https://nvd.nist.gov/vuln/detail/CVE-2026-35162) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-06-17T15:16:46.590000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Improper Access Control vulnerability. A low privileged attacker with remote access could potentially exploit this vulnerability, leading to denial of service.
- **Affected:** N/A

### [CVE-2026-35068](https://nvd.nist.gov/vuln/detail/CVE-2026-35068) (Modified)
- **CVSS Base Score:** 3.5
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-06-17T17:16:46.047000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerFlex Manager, version(s) prior to 5.1.0.1, contain(s) an Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') vulnerability. A low privileged attacker with adjacent network access could potentially exploit this vulnerability, leading to information disclosure.
- **Affected:** N/A

### [CVE-2026-32803](https://nvd.nist.gov/vuln/detail/CVE-2026-32803) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-05-08T14:16:31.787000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell PowerScale OneFS versions 9.5.0.0 through 9.5.1.6, 9.6.0.0 through 9.7.1.13, 9.8.0.0 through 9.10.1.5 and 9.11.0.0 through 9.12.0.1 contains an Insufficient Logging vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Information tampering.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Fortinet (Total 29 | New 1 | Modified 28 | Unscored 0)

### [CVE-2026-106174](https://nvd.nist.gov/vuln/detail/CVE-2026-106174)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **Published:** 2026-10-27T07:16:32.040000+00:00
- **Last Modified:** 2026-10-27T07:16:32.040000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A improper locking vulnerability in Fortinet FortiOS may allow an unauthenticated attacker to cause a denial of service of the HTTPS management interface.
- **Affected:** FortiOS version 8.0.0, 7.6.4 through 7.6.6

### [CVE-2026-107656](https://nvd.nist.gov/vuln/detail/CVE-2026-107656) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **Published:** 2026-10-26T14:16:24.147000+00:00
- **Last Modified:** 2026-10-27T04:17:40.280000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An authentication bypass using an alternate path or channel vulnerability in Fortinet FortiSandbox may allow attacker to execute unauthorized code or commands via crafted HTTP requests
- **Affected:** FortiSandbox version 5.0.0 through 5.0.6, 4.4.0 through 4.4.9, 4.2 all versions
- **Affected:** FortiSandbox PaaS version 5.0.0 through 5.0.6, 4.4 all versions, 4.2 all versions

### [CVE-2026-39808](https://nvd.nist.gov/vuln/detail/CVE-2026-39808) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 93.2% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-04-14T16:16:44.860000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-07-16
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A improper neutralization of special elements used in an os command ('os command injection') vulnerability in Fortinet FortiSandbox 4.4.0 through 4.4.8 may allow attacker to execute unauthorized code or commands.
- **PoC References:**
  - [https://github.com/samu-delucas/CVE-2026-39808](https://github.com/samu-delucas/CVE-2026-39808)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-39808](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-39808)
- **Affected:** FortiSandbox version 4.4.0 through 4.4.8

### [CVE-2026-39813](https://nvd.nist.gov/vuln/detail/CVE-2026-39813) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 22.2% chance of exploitation in 30 days (98th percentile)
- **Published:** 2026-04-14T16:16:45.680000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A path traversal vulnerability in Fortinet FortiSandbox may allow attacker to escalation of privilege via specially crafted HTTP requests.
- **Affected:** FortiSandbox version 5.0.0 through 5.0.5, 4.4.0 through 4.4.8

### [CVE-2026-26083](https://nvd.nist.gov/vuln/detail/CVE-2026-26083) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-05-12T18:16:39.817000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A missing authorization vulnerability in Fortinet FortiSandbox 5.0.0 through 5.0.1, FortiSandbox 4.4.0 through 4.4.8, FortiSandbox Cloud 5.0.2 through 5.0.5, FortiSandbox PaaS 23.4 all versions, FortiSandbox PaaS 23.3 all versions, FortiSandbox PaaS 23.1 all versions, FortiSandbox PaaS 22.2 all versions, FortiSandbox PaaS 22.1 all versions, FortiSandbox PaaS 21.4 all versions, FortiSandbox PaaS 21.3 all versions, FortiSandbox PaaS 5.0.0 through 5.0.1, FortiSandbox PaaS 4.4.5 through 4.4.8 may allow an unauthenticated attacker to execute unauthorized code or commands via HTTP requests.
- **Affected:** N/A

### [CVE-2026-44277](https://nvd.nist.gov/vuln/detail/CVE-2026-44277) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.6% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-05-12T18:17:30.040000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A improper access control vulnerability in Fortinet FortiAuthenticator 8.0.2, FortiAuthenticator 8.0.0, FortiAuthenticator 6.6.0 through 6.6.8, FortiAuthenticator 6.5.0 through 6.5.6 may allow attacker to execute unauthorized code or commands via crafted requests.
- **Affected:** N/A

### [CVE-2026-39815](https://nvd.nist.gov/vuln/detail/CVE-2026-39815) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-04-14T16:16:46.383000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Fortinet FortiDDoS-F may allow an attacker to execute unauthorized code or commands via sending crafted HTTP requests.
- **Affected:** FortiDDoS-F version 7.2.1 through 7.2.2

### [CVE-2026-40489](https://nvd.nist.gov/vuln/detail/CVE-2026-40489) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-04-18T02:16:11.827000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** editorconfig-core-c  is an EditorConfig core library for use by plugins supporting EditorConfig parsing. Versions up to and including 0.12.10 have a stack-based buffer overflow in ec_glob() that allows an attacker to crash any application using libeditorconfig by providing a specially crafted directory structure and .editorconfig file. This is an incomplete fix for CVE-2023-0341. The pcre_str buffer was protected in 0.12.6 but the adjacent l_pattern[8194] stack buffer received no equivalent protection. On Ubuntu 24.04, FORTIFY_SOURCE converts the overflow to SIGABRT (DoS). Version 0.12.11 contains an updated fix.
- **PoC References:**
  - [https://github.com/editorconfig/editorconfig-core-c/commit/5159be88ad50641d9843289adda791ba300421ff](https://github.com/editorconfig/editorconfig-core-c/commit/5159be88ad50641d9843289adda791ba300421ff)
  - [https://github.com/editorconfig/editorconfig-core-c/releases/tag/v0.12.11](https://github.com/editorconfig/editorconfig-core-c/releases/tag/v0.12.11)
  - [https://github.com/editorconfig/editorconfig-core-c/security/advisories/GHSA-97xg-vrcq-254h](https://github.com/editorconfig/editorconfig-core-c/security/advisories/GHSA-97xg-vrcq-254h)
- **Affected:** N/A

### [CVE-2026-22828](https://nvd.nist.gov/vuln/detail/CVE-2026-22828) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (59th percentile)
- **Published:** 2026-04-14T16:16:37.110000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A heap-based buffer overflow vulnerability in Fortinet FortiAnalyzer Cloud 7.6.2 through 7.6.4, FortiManager Cloud 7.6.2 through 7.6.4 may allow a remote unauthenticated attacker to execute arbitrary code or commands via specifically crafted requests.
- **Affected:** FortiAnalyzer Cloud version 7.6.2 through 7.6.4
- **Affected:** FortiManager Cloud version 7.6.2 through 7.6.4

### [CVE-2026-23708](https://nvd.nist.gov/vuln/detail/CVE-2026-23708) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-04-14T16:16:37.277000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A improper authentication vulnerability in Fortinet FortiSOAR PaaS and on-premise versions may allow an unauthenticated attacker to bypass authentication via replaying captured 2FA request.
- **Affected:** FortiSOAR PaaS version 7.6.0 through 7.6.3, 7.5.0 through 7.5.2
- **Affected:** FortiSOAR on-premise version 7.6.0 through 7.6.3, 7.5.0 through 7.5.2

### [CVE-2026-25691](https://nvd.nist.gov/vuln/detail/CVE-2026-25691) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-04-14T16:16:37.623000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A path traversal vulnerability in Fortinet FortiSandbox versions 5.0.0 through 5.0.5, 4.4.0 through 4.4.8, 4.2 all versions, FortiSandbox Cloud 5.0.4, and FortiSandbox PaaS 5.0.4 may allow a privileged attacker to delete an arbitrary directory via HTTP crafted requests.
- **Affected:** FortiSandbox version 5.0.0 through 5.0.5, 4.4.0 through 4.4.8, 4.2 all versions
- **Affected:** FortiSandbox Cloud version 5.0.4
- **Affected:** FortiSandbox PaaS version 5.0.4

### [CVE-2026-39809](https://nvd.nist.gov/vuln/detail/CVE-2026-39809) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-04-14T16:16:45.017000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Fortinet FortiClientEMS allows an attacker to execute unauthorized code or commands via sending crafted requests.
- **Affected:** FortiClientEMS version 7.4.0 through 7.4.5, 7.2.0 through 7.2.12, 7.0 all versions

### [CVE-2026-39814](https://nvd.nist.gov/vuln/detail/CVE-2026-39814) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-04-14T16:16:45.850000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A relative path traversal vulnerability in Fortinet FortiWeb may allow attacker to execute unauthorized code or commands.
- **Affected:** FortiWeb version 8.0.0 through 8.0.2, 7.6.0 through 7.6.6, 7.4.1 through 7.4.12, 7.2.7 through 7.2.12, 7.0.10 through 7.0.12

### [CVE-2026-22155](https://nvd.nist.gov/vuln/detail/CVE-2026-22155) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-14T16:16:36.267000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A cleartext transmission of sensitive information vulnerability in Fortinet FortiSOAR PaaS and on-premise versions may allow attacker to information disclosure.
- **Affected:** FortiSOAR PaaS version 7.6.0 through 7.6.3, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions
- **Affected:** FortiSOAR on-premise version 7.6.0 through 7.6.2, 7.5.0 through 7.5.1, 7.4 all versions, 7.3 all versions

### [CVE-2026-22573](https://nvd.nist.gov/vuln/detail/CVE-2026-22573) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-14T16:16:36.550000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper limitation of a pathname to a restricted directory ('path traversal') vulnerability in Fortinet FortiSOAR PaaS and on-premise versions may allow an authenticated remote attacker to perform path traversal attack via File Content Extraction actions.
- **Affected:** FortiSOAR PaaS version 7.6.0 through 7.6.3, 7.5 all versions, 7.4 all versions, 7.3 all versions
- **Affected:** FortiSOAR on-premise version 7.6.0 through 7.6.3, 7.5 all versions, 7.4 all versions, 7.3 all versions

### [CVE-2026-39810](https://nvd.nist.gov/vuln/detail/CVE-2026-39810) (Modified)
- **CVSS Base Score:** 6.0
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-04-14T16:16:45.173000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use of hard-coded cryptographic key vulnerability in Fortinet FortiClientEMS may allow attacker to information disclosure via decrypting database dump.
- **Affected:** FortiClientEMS version 7.4.0 through 7.4.5

### [CVE-2026-21742](https://nvd.nist.gov/vuln/detail/CVE-2026-21742) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-04-14T16:16:35.930000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A cleartext transmission of sensitive information vulnerability in Fortinet FortiSOAR PaaS and on-premise versions may allow an authenticated attacker to view cleartext password in response for Secure Message Exchange and Radius queries, if configured.
- **Affected:** FortiSOAR PaaS version 7.6.0 through 7.6.3, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions
- **Affected:** FortiSOAR on-premise version 7.6.0 through 7.6.2, 7.5.0 through 7.5.1, 7.4 all versions, 7.3 all versions

### [CVE-2026-44279](https://nvd.nist.gov/vuln/detail/CVE-2026-44279) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-12T18:17:30.330000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper export of android application components vulnerability in Fortinet FortiTokenAndroid 6.2 all versions, FortiTokenAndroid 6.1 all versions, FortiTokenAndroid 5.2 all versions may allow attacker to disclose information via an exported Content Provider URI.
- **Affected:** N/A

### [CVE-2026-25088](https://nvd.nist.gov/vuln/detail/CVE-2026-25088) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-05-12T18:16:39.327000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper neutralization of special elements used in an sql command ('sql injection') vulnerability in Fortinet FortiNDR 7.6.0 through 7.6.2, FortiNDR 7.4.0 through 7.4.9, FortiNDR 7.2 all versions, FortiNDR 7.1 all versions, FortiNDR 7.0 all versions may allow an authenticated attacker to execute unauthorized code or commands via  specifically crafted HTTP requests.
- **Affected:** N/A

### [CVE-2026-39811](https://nvd.nist.gov/vuln/detail/CVE-2026-39811) (Modified)
- **CVSS Base Score:** 4.9
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-04-14T16:16:45.310000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A integer overflow or wraparound vulnerability in Fortinet FortiWeb may allow attacker to denial of service.
- **Affected:** FortiWeb version 8.0.0 through 8.0.3, 7.6.0 through 7.6.6, 7.4 all versions, 7.2 all versions, 7.0 all versions

### [CVE-2026-39812](https://nvd.nist.gov/vuln/detail/CVE-2026-39812) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-04-14T16:16:45.490000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A improper neutralization of input during web page generation ('cross-site scripting') vulnerability in Fortinet FortiSandbox versions may allow attacker to execute unauthorized code or commands via <insert attack vector here>
- **Affected:** FortiSandbox version 5.0.0 through 5.0.5, 4.4.0 through 4.4.8, 4.2 all versions
- **Affected:** FortiSandbox PaaS version 5.0.0 through 5.0.5, 4.4.0 through 4.4.8, 4.2 all versions
- **Affected:** FortiSandbox Cloud version 5.0.4, 5.0.5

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

### [CVE-2026-22154](https://nvd.nist.gov/vuln/detail/CVE-2026-22154) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-04-14T16:16:36.077000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper neutralization of input during web page generation ('cross-site scripting') vulnerability in Fortinet FortiSOAR PaaS and on-premise versions may allow an authenticated remote attacker to perform a stored cross site scripting (XSS) attack via crafted HTTP Requests.
- **Affected:** FortiSOAR PaaS version 7.6.0 through 7.6.3, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions
- **Affected:** FortiSOAR on-premise version 7.6.0 through 7.6.3, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions

### [CVE-2026-22576](https://nvd.nist.gov/vuln/detail/CVE-2026-22576) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-04-14T16:16:36.937000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A storing passwords in a recoverable format vulnerability in Fortinet FortiSOAR PaaS and on-premise versions may allow an authenticated remote attacker to retrieve passwords for multiple installed connectors via server address modification in connector configuration.
- **Affected:** FortiSOAR PaaS version 7.6.0 through 7.6.4, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions
- **Affected:** FortiSOAR on-premise version 7.6.0 through 7.6.4, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions

### [CVE-2026-25690](https://nvd.nist.gov/vuln/detail/CVE-2026-25690) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-05-12T18:16:39.540000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper neutralization of argument delimiters in a command ('argument injection') vulnerability in Fortinet FortiDeceptor 6.0.0 through 6.0.2, FortiDeceptor 5.3.0 through 5.3.3, FortiDeceptor 5.2.0 through 5.2.1, FortiDeceptor 5.1 all versions, FortiDeceptor 5.0 all versions may allow an authenticated attacker with at least read-only admin permission to read log files via HTTP crafted requests.
- **Affected:** N/A

### [CVE-2026-22574](https://nvd.nist.gov/vuln/detail/CVE-2026-22574) (Modified)
- **CVSS Base Score:** 4.1
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-04-14T16:16:36.760000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A storing passwords in a recoverable format vulnerability in Fortinet FortiSOAR PaaS and on-premise versions may allow an authenticated remote attacker to retrieve Service account password via server address modification in LDAP configuration.
- **Affected:** FortiSOAR PaaS version 7.6.0 through 7.6.4, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions
- **Affected:** FortiSOAR on-premise version 7.6.0 through 7.6.4, 7.5.0 through 7.5.2, 7.4 all versions, 7.3 all versions

### [CVE-2026-27316](https://nvd.nist.gov/vuln/detail/CVE-2026-27316) (Modified)
- **CVSS Base Score:** 2.7
- **Severity:** LOW
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-04-14T16:16:37.863000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A insufficiently protected credentials vulnerability in Fortinet FortiSandbox may allow an authenticathed administrator to read LDAP server credentials via client-side inspection.
- **Affected:** FortiSandbox version 5.0.0 through 5.0.5, 4.4 all versions
- **Affected:** FortiSandbox PaaS version 5.0.1 through 5.0.5
- **Affected:** FortiSandbox Cloud version 5.0.4, 5.0.5

### [CVE-2026-21741](https://nvd.nist.gov/vuln/detail/CVE-2026-21741) (Modified)
- **CVSS Base Score:** 2.4
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-04-14T16:16:35.777000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An URL Redirection to Untrusted Site ('Open Redirect') vulnerability in Fortinet FortiNAC-F versions 7.6.0 through 7.6.5, 7.4 all versions, 7.2 all versions.
- **Affected:** FortiNAC-F version 7.6.0 through 7.6.5, 7.4 all versions, 7.2 all versions

### [CVE-2026-44278](https://nvd.nist.gov/vuln/detail/CVE-2026-44278) (Modified)
- **CVSS Base Score:** 2.3
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-12T18:17:30.177000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A use of hard-coded cryptographic key vulnerability in Fortinet FortiClientWindows 7.4.0 through 7.4.2, FortiClientWindows 7.2 all versions may allow attacker to information disclosure via <insert attack vector here>
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Fortra (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-1089](https://nvd.nist.gov/vuln/detail/CVE-2026-1089) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-21T15:16:35.943000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** User‑Controlled HTTP Header in Fortra's GoAnywhere MFT prior to version 7.10.0 allows attackers to trigger a DNS lookup, as well as DNS Rebinding and Information Disclosure.
- **Affected:** N/A

### [CVE-2026-0972](https://nvd.nist.gov/vuln/detail/CVE-2026-0972) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-04-21T15:16:35.830000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** HTML injection is possible in system generated emails in Fortra's GoAnywhere MFT prior to 7.10.0.


Note: The title, details, and description of this CVE were corrected post-publishing.
- **PoC References:**
  - [http://seclists.org/fulldisclosure/2026/Apr/8](http://seclists.org/fulldisclosure/2026/Apr/8)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: HP (Total 4 | New 0 | Modified 4 | Unscored 0)

### [CVE-2026-4682](https://nvd.nist.gov/vuln/detail/CVE-2026-4682) (Modified)
- **CVSS Base Score:** 8.7
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-04-15T15:16:42.800000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Certain HP DeskJet All in One devices
may be vulnerable to remote code execution caused by a buffer overflow when
specially crafted Web Services for Devices (WSD) scan requests are improperly
validated and handled by the MFP.



WSD
Scan is a Microsoft Windows–based network scanning protocol that allows a PC to
discover scanners (and MFPs) on a network and send scan jobs to them without
requiring vendor specific drivers or utilities.
- **Affected:** N/A

### [CVE-2026-6180](https://nvd.nist.gov/vuln/detail/CVE-2026-6180) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-05-05T07:16:00.793000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition exists in PaperCut MF when processing badge-swipe data from certain HP multifunction devices. Under specific network conditions involving dropped packets and out-of-order sequence counters, the server may incorrectly process fragmented data chunks. If a sequence reset notification fails to reach the server, the server may reject the initial data chunk while erroneously accepting subsequent chunks before a connection reset completes.



This leads to the registration of a truncated badge ID string. While this typically results in an authentication failure, the vulnerability is compounded in environments utilizing custom badge-ID post-processing scripts. In such configurations, the truncated string may be transformed into a valid ID belonging to a different user, leading to unauthorized session establishment (Incorrect User Login) on the device.
- **Affected:** N/A

### [CVE-2026-4667](https://nvd.nist.gov/vuln/detail/CVE-2026-4667) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-04-15T15:16:42.650000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** HP System Optimizer might potentially be vulnerable to escalation of privilege. HP is releasing an update to mitigate this potential vulnerability.
- **Affected:** N/A

### [CVE-2026-3291](https://nvd.nist.gov/vuln/detail/CVE-2026-3291) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-06T22:16:25.367000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Samsung Print Service Plugin for Android is potentially vulnerable to information disclosure when using an outdated version of the application via mobile devices. HP is releasing updates to mitigate these potential vulnerabilities.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Microsoft (Total 321 | New 0 | Modified 321 | Unscored 0)

### [CVE-2026-110063](https://nvd.nist.gov/vuln/detail/CVE-2026-110063) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (59th percentile)
- **Published:** 2026-10-22T22:18:00.750000+00:00
- **Last Modified:** 2026-10-27T04:17:42.433000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in VM Inspector for Azure Virtual Machines allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-33819](https://nvd.nist.gov/vuln/detail/CVE-2026-33819) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.8% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-04-23T22:16:37.817000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Bing allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-35431](https://nvd.nist.gov/vuln/detail/CVE-2026-35431) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-04-23T22:16:38.510000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Server-side request forgery (ssrf) in Microsoft Entra ID Entitlement Management allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-42826](https://nvd.nist.gov/vuln/detail/CVE-2026-42826) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.8% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-05-07T22:16:35.587000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Azure DevOps allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-97785](https://nvd.nist.gov/vuln/detail/CVE-2026-97785) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-22T22:20:13.483000+00:00
- **Last Modified:** 2026-10-26T11:16:39.473000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authentication in AAD App Proxy allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-83938](https://nvd.nist.gov/vuln/detail/CVE-2026-83938) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-10-22T22:19:18.540000+00:00
- **Last Modified:** 2026-10-26T11:16:38.430000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Azure Kubernetes Configuration Service allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-21515](https://nvd.nist.gov/vuln/detail/CVE-2026-21515) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-04-24T13:16:03.610000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Azure IOT Central allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-33109](https://nvd.nist.gov/vuln/detail/CVE-2026-33109) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-05-07T22:16:34.030000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Azure Managed Instance for Apache Cassandra allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-42823](https://nvd.nist.gov/vuln/detail/CVE-2026-42823) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-05-12T18:17:25.170000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Azure Logic Apps allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-42898](https://nvd.nist.gov/vuln/detail/CVE-2026-42898) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 1.2% chance of exploitation in 30 days (68th percentile)
- **Published:** 2026-05-12T18:17:26.610000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Dynamics 365 (on-premises) allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-47647](https://nvd.nist.gov/vuln/detail/CVE-2026-47647) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-06-18T22:16:31.747000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Microsoft Dynamics 365 allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-41089](https://nvd.nist.gov/vuln/detail/CVE-2026-41089) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 79.6% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-05-12T18:17:20.720000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Netlogon allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69634](https://nvd.nist.gov/vuln/detail/CVE-2026-69634) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.0% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-10-13T19:18:56.343000+00:00
- **Last Modified:** 2026-10-26T16:34:14.707000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows iSCSI allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69639](https://nvd.nist.gov/vuln/detail/CVE-2026-69639) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.0% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-10-13T19:18:56.713000+00:00
- **Last Modified:** 2026-10-26T16:33:30.447000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Libarchive allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-105010](https://nvd.nist.gov/vuln/detail/CVE-2026-105010) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-10-13T19:17:57.433000+00:00
- **Last Modified:** 2026-10-26T15:30:09.657000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Windows Search Component allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-54130](https://nvd.nist.gov/vuln/detail/CVE-2026-54130) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (65th percentile)
- **Published:** 2026-06-18T22:16:32.223000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in M365 Copilot allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-24303](https://nvd.nist.gov/vuln/detail/CVE-2026-24303) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-04-23T22:16:22.483000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper certificate validation in Microsoft Partner Center allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-35428](https://nvd.nist.gov/vuln/detail/CVE-2026-35428) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-05-07T22:16:34.667000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in Azure Cloud Shell allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-41615](https://nvd.nist.gov/vuln/detail/CVE-2026-41615) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.6% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-05-14T18:16:47.243000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Microsoft Authenticator allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-33102](https://nvd.nist.gov/vuln/detail/CVE-2026-33102) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-04-23T22:16:37.093000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Url redirection to untrusted site ('open redirect') in M365 Copilot allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-40379](https://nvd.nist.gov/vuln/detail/CVE-2026-40379) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-05-12T18:17:16.663000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Azure Entra ID allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-40372](https://nvd.nist.gov/vuln/detail/CVE-2026-40372) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 11.2% chance of exploitation in 30 days (96th percentile)
- **Published:** 2026-04-21T20:16:59.133000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper verification of cryptographic signature in ASP.NET Core allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-33117](https://nvd.nist.gov/vuln/detail/CVE-2026-33117) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-05-12T18:17:04.033000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The Java Key Vault Keys library in the Azure SDK for Java contains an issue in the local cryptographic verification path where authentication tag comparison was implemented incorrectly. In affected applications that use the vulnerable local cryptography path, specially crafted encrypted input may bypass integrity verification checks. Operations delegated to the Key Vault service are not affected. The issue is addressed in version 4.10.6.
- **Affected:** N/A

### [CVE-2026-41103](https://nvd.nist.gov/vuln/detail/CVE-2026-41103) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 5.4% chance of exploitation in 30 days (93rd percentile)
- **Published:** 2026-05-12T18:17:21.887000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect implementation of authentication algorithm in Microsoft SSO Plugin for Jira &amp; Confluence allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-42833](https://nvd.nist.gov/vuln/detail/CVE-2026-42833) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.7% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-05-12T18:17:25.933000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Dynamics 365 (on-premises) allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-26149](https://nvd.nist.gov/vuln/detail/CVE-2026-26149) (Modified)
- **CVSS Base Score:** 9.0
- **Severity:** CRITICAL
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-04-14T18:16:45.790000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of escape, meta, or control sequences in Microsoft Power Apps allows an authorized attacker to perform spoofing over a network.
- **Affected:** Power Apps

### [CVE-2026-33844](https://nvd.nist.gov/vuln/detail/CVE-2026-33844) (Modified)
- **CVSS Base Score:** 9.0
- **Severity:** CRITICAL
- **EPSS:** 1.0% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-05-07T22:16:34.420000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Azure Managed Instance for Apache Cassandra allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-32157](https://nvd.nist.gov/vuln/detail/CVE-2026-32157) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-04-14T18:17:17.033000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-26167](https://nvd.nist.gov/vuln/detail/CVE-2026-26167) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-04-14T18:16:50.297000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26178](https://nvd.nist.gov/vuln/detail/CVE-2026-26178) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-14T18:16:53.690000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer size truncation in Windows Advanced Rasterization Platform (WARP) allows an unauthorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-69765](https://nvd.nist.gov/vuln/detail/CVE-2026-69765) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-10-13T19:18:58.897000+00:00
- **Last Modified:** 2026-10-26T20:22:10.387000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Storport Miniport Driver allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-108463](https://nvd.nist.gov/vuln/detail/CVE-2026-108463) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-10-13T19:18:06.310000+00:00
- **Last Modified:** 2026-10-26T20:13:57.253000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper resolution of path equivalence in Windows SmartScreen allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-108471](https://nvd.nist.gov/vuln/detail/CVE-2026-108471) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-13T19:18:07.377000+00:00
- **Last Modified:** 2026-10-26T20:11:38.867000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Virtualization-Based Security (VBS) Enclave allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32207](https://nvd.nist.gov/vuln/detail/CVE-2026-32207) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-05-07T22:16:33.900000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of input during web page generation ('cross-site scripting') in Azure Machine Learning allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-33110](https://nvd.nist.gov/vuln/detail/CVE-2026-33110) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 2.0% chance of exploitation in 30 days (80th percentile)
- **Published:** 2026-05-12T18:17:03.497000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-33112](https://nvd.nist.gov/vuln/detail/CVE-2026-33112) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 31.1% chance of exploitation in 30 days (98th percentile)
- **Published:** 2026-05-12T18:17:03.687000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-35436](https://nvd.nist.gov/vuln/detail/CVE-2026-35436) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-05-12T18:17:13.903000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-35439](https://nvd.nist.gov/vuln/detail/CVE-2026-35439) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 2.0% chance of exploitation in 30 days (81st percentile)
- **Published:** 2026-05-12T18:17:14.153000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-40357](https://nvd.nist.gov/vuln/detail/CVE-2026-40357) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.7% chance of exploitation in 30 days (77th percentile)
- **Published:** 2026-05-12T18:17:14.413000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-40365](https://nvd.nist.gov/vuln/detail/CVE-2026-40365) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (61st percentile)
- **Published:** 2026-05-12T18:17:15.483000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-40370](https://nvd.nist.gov/vuln/detail/CVE-2026-40370) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-05-12T18:17:16.147000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External control of file name or path in SQL Server allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-40420](https://nvd.nist.gov/vuln/detail/CVE-2026-40420) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-05-12T18:17:20.190000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-41094](https://nvd.nist.gov/vuln/detail/CVE-2026-41094) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-05-12T18:17:20.890000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Data Formulator allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-41109](https://nvd.nist.gov/vuln/detail/CVE-2026-41109) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-05-12T18:17:22.210000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements in output used by a downstream component ('injection') in GitHub Copilot and Visual Studio allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-41613](https://nvd.nist.gov/vuln/detail/CVE-2026-41613) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-05-12T18:17:23.237000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Session fixation in Visual Studio Code allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-69985](https://nvd.nist.gov/vuln/detail/CVE-2026-69985) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-10-13T19:19:09.217000+00:00
- **Last Modified:** 2026-10-26T17:24:28.470000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Libarchive allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-102225](https://nvd.nist.gov/vuln/detail/CVE-2026-102225) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:17:48.117000+00:00
- **Last Modified:** 2026-10-26T14:47:19.623000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Text Shaping allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83928](https://nvd.nist.gov/vuln/detail/CVE-2026-83928) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-10-13T19:20:49.227000+00:00
- **Last Modified:** 2026-10-26T13:28:29.360000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Windows Local Security Authority Subsystem Service (LSASS) allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-83929](https://nvd.nist.gov/vuln/detail/CVE-2026-83929) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (49th percentile)
- **Published:** 2026-10-13T19:20:49.403000+00:00
- **Last Modified:** 2026-10-26T13:28:05.117000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Windows GDI allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-65660](https://nvd.nist.gov/vuln/detail/CVE-2026-65660) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 8.2% chance of exploitation in 30 days (95th percentile)
- **Published:** 2026-08-11T17:18:54.080000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-09-25
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper control of generation of code ('code injection') in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **PoC References:**
  - [https://blog.previdian.com/cve-2026-65660-previdian-observes-two-stage-sharepoint-exploitation-attempts/](https://blog.previdian.com/cve-2026-65660-previdian-observes-two-stage-sharepoint-exploitation-attempts/)
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-65660](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-65660)
- **Affected:** N/A

### [CVE-2026-46414](https://nvd.nist.gov/vuln/detail/CVE-2026-46414) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-05-27T23:16:47.833000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft UFO open-source framework for intelligent automation across devices and platforms. In 3.0.1-4-ge2626659, Microsoft UFO's WebSocket control plane trusts client-supplied identity and role fields in task messages. A client connection can register as a normal device, but later send a TASK message claiming client_type="constellation" and target_id=<victim-device-id>. The server trusts the role and target values from the wire message rather than enforcing the role registered for that WebSocket connection. As a result, any authenticated WebSocket client with the shared server token can spoof the higher-privilege constellation role and dispatch attacker-controlled tasks to another connected device. The same client registry also allows duplicate client_id registration, overwriting an existing live client's stored websocket, role, and task protocol. This is an authenticated WebSocket role/identity spoofing issue leading to peer task hijacking.
- **PoC References:**
  - [https://github.com/microsoft/UFO/security/advisories/GHSA-qgx6-cvhg-jw7p](https://github.com/microsoft/UFO/security/advisories/GHSA-qgx6-cvhg-jw7p)
- **Affected:** N/A

### [CVE-2026-27928](https://nvd.nist.gov/vuln/detail/CVE-2026-27928) (Modified)
- **CVSS Base Score:** 8.7
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-04-14T18:17:04.170000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Windows Hello allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** windows_server_2016 version all
- **Affected:** windows_server_2019 version all
- **Affected:** windows_server_2022 version all
- **Affected:** windows_server_2022_23h2 version all
- **Affected:** windows_server_2025 version all

### [CVE-2026-26150](https://nvd.nist.gov/vuln/detail/CVE-2026-26150) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-04-23T22:16:23.177000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Server-side request forgery (ssrf) in Microsoft Purview allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-35435](https://nvd.nist.gov/vuln/detail/CVE-2026-35435) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (67th percentile)
- **Published:** 2026-05-07T22:16:34.787000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Azure AI Foundry M365 published agents allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-32091](https://nvd.nist.gov/vuln/detail/CVE-2026-32091) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-04-14T18:17:14.080000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Microsoft Brokering File System allows an unauthorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32162](https://nvd.nist.gov/vuln/detail/CVE-2026-32162) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 1.9% chance of exploitation in 30 days (80th percentile)
- **Published:** 2026-04-14T18:17:18.223000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Acceptance of extraneous untrusted data with trusted data in Windows COM allows an unauthorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32190](https://nvd.nist.gov/vuln/detail/CVE-2026-32190) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-04-14T18:17:25.490000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-40358](https://nvd.nist.gov/vuln/detail/CVE-2026-40358) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-05-12T18:17:14.543000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Office allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-40361](https://nvd.nist.gov/vuln/detail/CVE-2026-40361) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (49th percentile)
- **Published:** 2026-05-12T18:17:14.950000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-40363](https://nvd.nist.gov/vuln/detail/CVE-2026-40363) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-05-12T18:17:15.217000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Office allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-40364](https://nvd.nist.gov/vuln/detail/CVE-2026-40364) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 4.4% chance of exploitation in 30 days (91st percentile)
- **Published:** 2026-05-12T18:17:15.350000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Microsoft Office Word allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-40366](https://nvd.nist.gov/vuln/detail/CVE-2026-40366) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-05-12T18:17:15.610000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Microsoft Office Word allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-40367](https://nvd.nist.gov/vuln/detail/CVE-2026-40367) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-05-12T18:17:15.760000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Microsoft Office Word allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-45108](https://nvd.nist.gov/vuln/detail/CVE-2026-45108) (Modified)
- **CVSS Base Score:** 8.4
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-05-27T20:16:38.550000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Himmelblau is an interoperability suite for Microsoft Azure Entra ID and Intune. From 2.0.0 to before 3.1.5 and 2.3.11, Himmelblau contained an authentication bypass vulnerability in the Device Authorization Grant (DAG) flow that allowed a user within the same Entra ID domain to obtain a local Unix session as another user by providing their own valid credentials. The vulnerability existed in the token_validate function, which validated domain aliases for legitimate multi-domain scenarios but failed to verify that the local part (username) of the authenticated user's UPN matched the requested account username. The function only compared domains, not the complete usernames. This vulnerability is fixed in 3.1.5 and 2.3.11.
- **PoC References:**
  - [https://github.com/himmelblau-idm/himmelblau/security/advisories/GHSA-pmxh-j4r6-88mv](https://github.com/himmelblau-idm/himmelblau/security/advisories/GHSA-pmxh-j4r6-88mv)
- **Affected:** N/A

### [CVE-2026-35438](https://nvd.nist.gov/vuln/detail/CVE-2026-35438) (Modified)
- **CVSS Base Score:** 8.3
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-05-12T18:17:14.030000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authorization in Windows Admin Center allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-34327](https://nvd.nist.gov/vuln/detail/CVE-2026-34327) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (50th percentile)
- **Published:** 2026-05-07T22:16:34.540000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Externally controlled reference to a resource in another sphere in Microsoft Partner Center allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-33833](https://nvd.nist.gov/vuln/detail/CVE-2026-33833) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-05-12T18:17:05.160000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements in output used by a downstream component ('injection') in Azure Machine Learning allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-69830](https://nvd.nist.gov/vuln/detail/CVE-2026-69830) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-10-13T19:18:59.943000+00:00
- **Last Modified:** 2026-10-26T20:19:25.267000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows DHCP Server allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-108457](https://nvd.nist.gov/vuln/detail/CVE-2026-108457) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-10-13T19:18:05.437000+00:00
- **Last Modified:** 2026-10-26T20:15:54.850000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Microsoft Windows PDF allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-108460](https://nvd.nist.gov/vuln/detail/CVE-2026-108460) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-10-13T19:18:05.767000+00:00
- **Last Modified:** 2026-10-26T20:15:19.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Message Queuing allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-41105](https://nvd.nist.gov/vuln/detail/CVE-2026-41105) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-05-07T22:16:35.183000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Server-side request forgery (ssrf) in Azure Notification Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-105005](https://nvd.nist.gov/vuln/detail/CVE-2026-105005) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-10-13T19:17:56.567000+00:00
- **Last Modified:** 2026-10-26T14:53:15.767000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds write in Windows Schannel allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-42897](https://nvd.nist.gov/vuln/detail/CVE-2026-42897) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 70.7% chance of exploitation in 30 days (99th percentile)
- **Published:** 2026-05-14T18:16:49.360000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-05-15
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Exchange Server allows an unauthorized attacker to perform spoofing over a network.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-42897](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-42897)
- **Affected:** N/A

### [CVE-2026-46402](https://nvd.nist.gov/vuln/detail/CVE-2026-46402) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (52nd percentile)
- **Published:** 2026-05-27T23:16:47.700000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft UFO open-source framework for intelligent automation across devices and platforms. In 3.0.1-4-ge2626659, Microsoft UFO uses the user-controlled task_name value directly when constructing session log paths. An authenticated client can supply path traversal sequences in task_name and cause UFO to create log directories and log files outside the intended logs/ directory.
- **PoC References:**
  - [https://github.com/microsoft/UFO/security/advisories/GHSA-whcg-fgpx-76f2](https://github.com/microsoft/UFO/security/advisories/GHSA-whcg-fgpx-76f2)
- **Affected:** N/A

### [CVE-2026-40321](https://nvd.nist.gov/vuln/detail/CVE-2026-40321) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 6.4% chance of exploitation in 30 days (94th percentile)
- **Published:** 2026-04-17T22:16:32.653000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** DNN (formerly DotNetNuke) is an open-source web content management platform (CMS) in the Microsoft ecosystem. Prior to version 10.2.2, a user could upload a specially crafted SVG file that could include scripts that can target both authenticated and unauthenticated DNN users. The impact is increased if the scripts are run by a power user. Version 10.2.2 patches the issue.
- **PoC References:**
  - [https://github.com/dnnsoftware/Dnn.Platform/releases/tag/v10.2.2](https://github.com/dnnsoftware/Dnn.Platform/releases/tag/v10.2.2)
  - [https://github.com/dnnsoftware/Dnn.Platform/security/advisories/GHSA-ffq7-898w-9jc4](https://github.com/dnnsoftware/Dnn.Platform/security/advisories/GHSA-ffq7-898w-9jc4)
- **Affected:** N/A

### [CVE-2026-27912](https://nvd.nist.gov/vuln/detail/CVE-2026-27912) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-04-14T18:16:58.600000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authorization in Windows Kerberos allows an authorized attacker to elevate privileges over an adjacent network.
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-32172](https://nvd.nist.gov/vuln/detail/CVE-2026-32172) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-04-23T22:16:33.720000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled search path element in Microsoft Power Apps allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-34332](https://nvd.nist.gov/vuln/detail/CVE-2026-34332) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-05-12T18:17:07.127000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel-Mode Drivers allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-40368](https://nvd.nist.gov/vuln/detail/CVE-2026-40368) (Modified)
- **CVSS Base Score:** 8.0
- **Severity:** HIGH
- **EPSS:** 1.8% chance of exploitation in 30 days (79th percentile)
- **Published:** 2026-05-12T18:17:15.900000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft Office SharePoint allows an authorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-26159](https://nvd.nist.gov/vuln/detail/CVE-2026-26159) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-14T18:16:48.123000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Remote Desktop Licensing Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26179](https://nvd.nist.gov/vuln/detail/CVE-2026-26179) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-04-14T18:16:54.013000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26180](https://nvd.nist.gov/vuln/detail/CVE-2026-26180) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:16:54.240000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-27907](https://nvd.nist.gov/vuln/detail/CVE-2026-27907) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:16:57.037000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer underflow (wrap or wraparound) in Windows Storage Spaces Controller allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27909](https://nvd.nist.gov/vuln/detail/CVE-2026-27909) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 1.8% chance of exploitation in 30 days (78th percentile)
- **Published:** 2026-04-14T18:16:57.613000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Windows Search Component allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27918](https://nvd.nist.gov/vuln/detail/CVE-2026-27918) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-04-14T18:17:00.720000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Shell allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27927](https://nvd.nist.gov/vuln/detail/CVE-2026-27927) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-04-14T18:17:03.880000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Projected File System allows an authorized attacker to elevate privileges locally.
- **Affected:** Windows 10 1809 version all
- **Affected:** Windows 10 21h2 version all
- **Affected:** Windows 10 22h2 version all
- **Affected:** Windows 11 23h2 version all
- **Affected:** Windows 11 24h2 version all
- **Affected:** Windows 11 25h2 version all
- **Affected:** Windows 11 26h1 version all
- **Affected:** Windows Server 2019 version all
- **Affected:** Windows Server 2022 version all
- **Affected:** Windows Server 2022 23h2 version all
- **Affected:** Windows Server 2025 version all

### [CVE-2026-32077](https://nvd.nist.gov/vuln/detail/CVE-2026-32077) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-04-14T18:17:09.690000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32078](https://nvd.nist.gov/vuln/detail/CVE-2026-32078) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-14T18:17:10.033000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Projected File System allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-32152](https://nvd.nist.gov/vuln/detail/CVE-2026-32152) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-04-14T18:17:15.710000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-41134](https://nvd.nist.gov/vuln/detail/CVE-2026-41134) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-22T21:17:09.027000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Kiota is an OpenAPI based HTTP Client code generator. Versions prior to 1.29.1 and 1.31.1 are affected by a code-generation literal injection vulnerability in multiple writer sinks (for example: serialization/deserialization keys, path/query parameter mappings, URL template metadata, enum/property metadata, and default value emission). When malicious values from an OpenAPI description are emitted into generated source without context-appropriate escaping, an attacker can break out of string literals and inject additional code into generated clients. This issue is only practically exploitable when the OpenAPI description used for generation is from an untrusted source, or a normally trusted OpenAPI description has been compromised/tampered with. Only generating from trusted, integrity-protected API descriptions significantly reduces the risk. To remediate the issue, upgrade Kiota to 1.29.1, 1.31.1, or later and regenerate/refresh existing generated clients as a precaution. Refreshing generated clients ensures previously generated vulnerable code is replaced with hardened output.
- **PoC References:**
  - [https://github.com/microsoft/kiota/security/advisories/GHSA-2hx3-vp6r-mg3f](https://github.com/microsoft/kiota/security/advisories/GHSA-2hx3-vp6r-mg3f)
- **Affected:** N/A

### [CVE-2026-20930](https://nvd.nist.gov/vuln/detail/CVE-2026-20930) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-04-14T18:16:43.393000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Management Services allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all
- **Affected:** windows_10_21h2 version all
- **Affected:** windows_10_22h2 version all
- **Affected:** windows_11_23h2 version all
- **Affected:** windows_11_24h2 version all
- **Affected:** windows_11_25h2 version all
- **Affected:** windows_server_2019 version all
- **Affected:** windows_server_2022 version all
- **Affected:** windows_server_2022_23h2 version all
- **Affected:** windows_server_2025 version all

### [CVE-2026-23657](https://nvd.nist.gov/vuln/detail/CVE-2026-23657) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-04-14T18:16:44.327000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Word allows an unauthorized attacker to execute code locally.
- **Affected:** 365_apps
- **Affected:** office_long_term_servicing_channel version 2024

### [CVE-2026-26143](https://nvd.nist.gov/vuln/detail/CVE-2026-26143) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-04-14T18:16:45.620000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Microsoft PowerShell allows an unauthorized attacker to bypass a security feature locally.
- **Affected:** powershell version all

### [CVE-2026-26153](https://nvd.nist.gov/vuln/detail/CVE-2026-26153) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-04-14T18:16:46.670000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Encrypting File System (EFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26156](https://nvd.nist.gov/vuln/detail/CVE-2026-26156) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-04-14T18:16:47.810000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Hyper-V allows an unauthorized attacker to execute code locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-26160](https://nvd.nist.gov/vuln/detail/CVE-2026-26160) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-04-14T18:16:48.463000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows Remote Desktop Licensing Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26161](https://nvd.nist.gov/vuln/detail/CVE-2026-26161) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:16:48.840000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Sensor Data Service allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-26162](https://nvd.nist.gov/vuln/detail/CVE-2026-26162) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:16:49.133000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Access of resource using incompatible type ('type confusion') in Windows OLE allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-26168](https://nvd.nist.gov/vuln/detail/CVE-2026-26168) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-14T18:16:50.607000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26170](https://nvd.nist.gov/vuln/detail/CVE-2026-26170) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-14T18:16:51.263000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Microsoft PowerShell allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-26172](https://nvd.nist.gov/vuln/detail/CVE-2026-26172) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-04-14T18:16:51.757000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_server_2022 version 2022
- **Affected:** windows_server_2022_23h2 version 2022 23h2
- **Affected:** windows_server_2025 version 2025

### [CVE-2026-26181](https://nvd.nist.gov/vuln/detail/CVE-2026-26181) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-04-14T18:16:54.590000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Brokering File System allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26183](https://nvd.nist.gov/vuln/detail/CVE-2026-26183) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-14T18:16:55.187000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Windows RPC API allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26184](https://nvd.nist.gov/vuln/detail/CVE-2026-26184) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-14T18:16:55.440000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Projected File System allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-27910](https://nvd.nist.gov/vuln/detail/CVE-2026-27910) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-04-14T18:16:57.953000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper handling of insufficient permissions or privileges in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27911](https://nvd.nist.gov/vuln/detail/CVE-2026-27911) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-04-14T18:16:58.297000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows User Interface Core allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27914](https://nvd.nist.gov/vuln/detail/CVE-2026-27914) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 2.4% chance of exploitation in 30 days (84th percentile)
- **Published:** 2026-04-14T18:16:59.180000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Microsoft Management Console allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27915](https://nvd.nist.gov/vuln/detail/CVE-2026-27915) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:16:59.520000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-27919](https://nvd.nist.gov/vuln/detail/CVE-2026-27919) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:17:01.037000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-27920](https://nvd.nist.gov/vuln/detail/CVE-2026-27920) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-14T18:17:01.603000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-27923](https://nvd.nist.gov/vuln/detail/CVE-2026-27923) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-14T18:17:02.670000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-27924](https://nvd.nist.gov/vuln/detail/CVE-2026-27924) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-04-14T18:17:03.020000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions

### [CVE-2026-32069](https://nvd.nist.gov/vuln/detail/CVE-2026-32069) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-14T18:17:06.930000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Projected File System allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-32074](https://nvd.nist.gov/vuln/detail/CVE-2026-32074) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-14T18:17:08.480000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Projected File System allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-32076](https://nvd.nist.gov/vuln/detail/CVE-2026-32076) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-14T18:17:09.120000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Storage Spaces Controller allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-32089](https://nvd.nist.gov/vuln/detail/CVE-2026-32089) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-04-14T18:17:13.473000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Speech Brokered Api allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32090](https://nvd.nist.gov/vuln/detail/CVE-2026-32090) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:17:13.777000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Speech Brokered Api allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32154](https://nvd.nist.gov/vuln/detail/CVE-2026-32154) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-04-14T18:17:16.163000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32155](https://nvd.nist.gov/vuln/detail/CVE-2026-32155) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-14T18:17:16.463000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Desktop Window Manager allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32158](https://nvd.nist.gov/vuln/detail/CVE-2026-32158) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:17:17.383000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32159](https://nvd.nist.gov/vuln/detail/CVE-2026-32159) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:17:17.673000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32160](https://nvd.nist.gov/vuln/detail/CVE-2026-32160) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-04-14T18:17:17.953000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Push Notifications allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32163](https://nvd.nist.gov/vuln/detail/CVE-2026-32163) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-14T18:17:18.507000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows User Interface Core allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32164](https://nvd.nist.gov/vuln/detail/CVE-2026-32164) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-14T18:17:18.777000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows User Interface Core allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32165](https://nvd.nist.gov/vuln/detail/CVE-2026-32165) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:17:19.077000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows User Interface Core allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32168](https://nvd.nist.gov/vuln/detail/CVE-2026-32168) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-04-14T18:17:19.687000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Azure Monitor Agent allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32183](https://nvd.nist.gov/vuln/detail/CVE-2026-32183) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (49th percentile)
- **Published:** 2026-04-14T18:17:20.703000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in Windows Snipping Tool allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-32184](https://nvd.nist.gov/vuln/detail/CVE-2026-32184) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 1.9% chance of exploitation in 30 days (80th percentile)
- **Published:** 2026-04-14T18:17:21.777000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deserialization of untrusted data in Microsoft High Performance Compute Pack (HPC) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32189](https://nvd.nist.gov/vuln/detail/CVE-2026-32189) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-04-14T18:17:24.950000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-32198](https://nvd.nist.gov/vuln/detail/CVE-2026-32198) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:17:26.473000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-32199](https://nvd.nist.gov/vuln/detail/CVE-2026-32199) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-04-14T18:17:26.710000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-32200](https://nvd.nist.gov/vuln/detail/CVE-2026-32200) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-04-14T18:17:26.957000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office PowerPoint allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-42171](https://nvd.nist.gov/vuln/detail/CVE-2026-42171) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-04-24T22:16:01.540000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** NSIS (Nullsoft Scriptable Install System) 3.06.1 before 3.12 sometimes uses the Low IL temp directory when executing as SYSTEM, allowing local attackers to gain privileges (if they can cause my_GetTempFileName to return 0, as shown in the references).
- **PoC References:**
  - [https://github.com/NSIS-Dev/nsis/blob/7359413009afd4f0fff472d841fc2f2cc0e0a5f8/Source/exehead/util.c#L475-L484](https://github.com/NSIS-Dev/nsis/blob/7359413009afd4f0fff472d841fc2f2cc0e0a5f8/Source/exehead/util.c#L475-L484)
  - [https://github.com/NSIS-Dev/nsis/commit/8e6f02205d5f22da6c7855dbfe59b2af667330ca](https://github.com/NSIS-Dev/nsis/commit/8e6f02205d5f22da6c7855dbfe59b2af667330ca)
- **Affected:** N/A

### [CVE-2026-85911](https://nvd.nist.gov/vuln/detail/CVE-2026-85911) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:21:17.200000+00:00
- **Last Modified:** 2026-10-26T20:43:22.023000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows StateRepository API allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70112](https://nvd.nist.gov/vuln/detail/CVE-2026-70112) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:19:23.140000+00:00
- **Last Modified:** 2026-10-26T20:24:55.497000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Spaceport.sys allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-70113](https://nvd.nist.gov/vuln/detail/CVE-2026-70113) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:19:23.287000+00:00
- **Last Modified:** 2026-10-26T20:24:31.313000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows Client for NFS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70008](https://nvd.nist.gov/vuln/detail/CVE-2026-70008) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:19:11.903000+00:00
- **Last Modified:** 2026-10-26T20:24:14.610000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Integer overflow or wraparound in Windows IP Over USB Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-70010](https://nvd.nist.gov/vuln/detail/CVE-2026-70010) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:19:12.043000+00:00
- **Last Modified:** 2026-10-26T20:23:22.790000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows NTFS allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69783](https://nvd.nist.gov/vuln/detail/CVE-2026-69783) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-10-13T19:18:59.167000+00:00
- **Last Modified:** 2026-10-26T20:21:18.437000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External control of file name or path in Windows Update allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69798](https://nvd.nist.gov/vuln/detail/CVE-2026-69798) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:18:59.620000+00:00
- **Last Modified:** 2026-10-26T20:19:45.627000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Wired AutoConfig Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69850](https://nvd.nist.gov/vuln/detail/CVE-2026-69850) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:19:00.257000+00:00
- **Last Modified:** 2026-10-26T20:17:28.053000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Certificates allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69884](https://nvd.nist.gov/vuln/detail/CVE-2026-69884) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:19:01.327000+00:00
- **Last Modified:** 2026-10-26T20:16:15.520000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows GDI allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-49785](https://nvd.nist.gov/vuln/detail/CVE-2026-49785) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:18:52.167000+00:00
- **Last Modified:** 2026-10-26T20:11:07.743000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper resource shutdown or release in Windows UEFI allows an authorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-32204](https://nvd.nist.gov/vuln/detail/CVE-2026-32204) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-05-12T18:17:00.620000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External control of file name or path in Azure Monitor Agent allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-35420](https://nvd.nist.gov/vuln/detail/CVE-2026-35420) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-05-12T18:17:12.557000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-40362](https://nvd.nist.gov/vuln/detail/CVE-2026-40362) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-05-12T18:17:15.077000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office Excel allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-40381](https://nvd.nist.gov/vuln/detail/CVE-2026-40381) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-05-12T18:17:16.970000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Azure Connected Machine Agent allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-40418](https://nvd.nist.gov/vuln/detail/CVE-2026-40418) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-05-12T18:17:19.940000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-40419](https://nvd.nist.gov/vuln/detail/CVE-2026-40419) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-05-12T18:17:20.070000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Microsoft Office allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-41095](https://nvd.nist.gov/vuln/detail/CVE-2026-41095) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-05-12T18:17:21.020000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Data Deduplication allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-41611](https://nvd.nist.gov/vuln/detail/CVE-2026-41611) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-05-12T18:17:22.980000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of script-related html tags in a web page (basic xss) in Visual Studio Code allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-61931](https://nvd.nist.gov/vuln/detail/CVE-2026-61931) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:18:53.153000+00:00
- **Last Modified:** 2026-10-26T16:46:22.947000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Perception Simulation Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69633](https://nvd.nist.gov/vuln/detail/CVE-2026-69633) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:18:56.173000+00:00
- **Last Modified:** 2026-10-26T16:38:22.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Update allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-103553](https://nvd.nist.gov/vuln/detail/CVE-2026-103553) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:17:51.737000+00:00
- **Last Modified:** 2026-10-26T16:32:07.973000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Partition Management Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-96867](https://nvd.nist.gov/vuln/detail/CVE-2026-96867) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-10-13T19:22:01.200000+00:00
- **Last Modified:** 2026-10-26T15:37:41.573000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows NTFS allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-103568](https://nvd.nist.gov/vuln/detail/CVE-2026-103568) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-10-13T19:17:52.943000+00:00
- **Last Modified:** 2026-10-26T15:10:08.077000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Credential Providers allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-105004](https://nvd.nist.gov/vuln/detail/CVE-2026-105004) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:17:56.343000+00:00
- **Last Modified:** 2026-10-26T15:08:03.017000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Overlay Filter allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-102218](https://nvd.nist.gov/vuln/detail/CVE-2026-102218) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-13T19:17:47.583000+00:00
- **Last Modified:** 2026-10-26T14:50:15.897000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-102220](https://nvd.nist.gov/vuln/detail/CVE-2026-102220) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-13T19:17:47.763000+00:00
- **Last Modified:** 2026-10-26T14:49:28.337000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows VHD miniport driver allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-102227](https://nvd.nist.gov/vuln/detail/CVE-2026-102227) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:17:48.417000+00:00
- **Last Modified:** 2026-10-26T14:42:25.180000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Resilient File System (ReFS) allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83927](https://nvd.nist.gov/vuln/detail/CVE-2026-83927) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:20:49.087000+00:00
- **Last Modified:** 2026-10-26T13:39:09.797000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Windows Registry allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83931](https://nvd.nist.gov/vuln/detail/CVE-2026-83931) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:49.703000+00:00
- **Last Modified:** 2026-10-26T13:17:30.813000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Hyper-V allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-83932](https://nvd.nist.gov/vuln/detail/CVE-2026-83932) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-10-13T19:20:49.833000+00:00
- **Last Modified:** 2026-10-26T13:13:36.970000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Group Policy allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-45322](https://nvd.nist.gov/vuln/detail/CVE-2026-45322) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 1.7% chance of exploitation in 30 days (77th percentile)
- **Published:** 2026-05-27T23:16:47.313000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft UFO open-source framework for intelligent automation across devices and platforms. Microsoft UFO tagged releases up to and including v3.0.0 contain an OS command injection vulnerability in the shell action replay path. In affected releases, ShellReceiver.run_shell() passes a command string from action parameters directly to subprocess.Popen() with shell=True and executable=powershell.exe. The same shell-execution behavior is also reachable through ShellReceiver.execute_command(). The shell receiver is invoked by action classes such as RunShellCommand.execute() and ExecuteCommand.execute(), which forward stored action parameters to the shell receiver. Because UFO stores planned and executed actions in per-session JSON records, an attacker who can write or modify a session/action JSON file can plant a shell action. When the session is resumed or replayed, UFO executes the attacker's command as the UFO process user.
- **PoC References:**
  - [https://github.com/microsoft/UFO/security/advisories/GHSA-wj72-7w8h-695f](https://github.com/microsoft/UFO/security/advisories/GHSA-wj72-7w8h-695f)
- **Affected:** N/A

### [CVE-2026-27913](https://nvd.nist.gov/vuln/detail/CVE-2026-27913) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-04-14T18:16:58.860000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Windows BitLocker allows an unauthorized attacker to bypass a security feature locally.
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions

### [CVE-2026-33821](https://nvd.nist.gov/vuln/detail/CVE-2026-33821) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-05-12T18:17:04.410000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper privilege management in Microsoft Dynamics 365 Customer Insights allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-42832](https://nvd.nist.gov/vuln/detail/CVE-2026-42832) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-05-12T18:17:25.800000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Microsoft Office allows an unauthorized attacker to perform spoofing locally.
- **Affected:** N/A

### [CVE-2026-108456](https://nvd.nist.gov/vuln/detail/CVE-2026-108456) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-10-22T22:17:58.473000+00:00
- **Last Modified:** 2026-10-26T14:16:24.323000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Server-side request forgery (ssrf) in Azure AI Foundry allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-32174](https://nvd.nist.gov/vuln/detail/CVE-2026-32174) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-06-18T22:16:30.290000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authentication in Azure Bot Service allows an authorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-26154](https://nvd.nist.gov/vuln/detail/CVE-2026-26154) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (64th percentile)
- **Published:** 2026-04-14T18:16:46.950000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Windows Server Update Service allows an unauthorized attacker to perform tampering over a network.
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26171](https://nvd.nist.gov/vuln/detail/CVE-2026-26171) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.8% chance of exploitation in 30 days (78th percentile)
- **Published:** 2026-04-14T18:16:51.577000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Uncontrolled resource consumption in .NET allows an unauthorized attacker to deny service over a network.
- **Affected:** .NET version all versions
- **Affected:** PowerShell version all versions

### [CVE-2026-32178](https://nvd.nist.gov/vuln/detail/CVE-2026-32178) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 2.3% chance of exploitation in 30 days (83rd percentile)
- **Published:** 2026-04-14T18:17:20.260000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements in .NET allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-32071](https://nvd.nist.gov/vuln/detail/CVE-2026-32071) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (64th percentile)
- **Published:** 2026-04-14T18:17:07.533000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Local Security Authority Subsystem Service (LSASS) allows an unauthorized attacker to deny service over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32203](https://nvd.nist.gov/vuln/detail/CVE-2026-32203) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.9% chance of exploitation in 30 days (79th percentile)
- **Published:** 2026-04-14T18:17:27.700000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in .NET and Visual Studio allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-26129](https://nvd.nist.gov/vuln/detail/CVE-2026-26129) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-05-07T22:16:33.607000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in M365 Copilot allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-26164](https://nvd.nist.gov/vuln/detail/CVE-2026-26164) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-05-07T22:16:33.773000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in M365 Copilot allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-33111](https://nvd.nist.gov/vuln/detail/CVE-2026-33111) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-05-07T22:16:34.157000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in Copilot Chat (Microsoft Edge) allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-42899](https://nvd.nist.gov/vuln/detail/CVE-2026-42899) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 2.4% chance of exploitation in 30 days (84th percentile)
- **Published:** 2026-05-12T18:17:26.733000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Loop with unreachable exit condition ('infinite loop') in ASP.NET Core allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-69976](https://nvd.nist.gov/vuln/detail/CVE-2026-69976) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-13T19:19:08.240000+00:00
- **Last Modified:** 2026-10-26T17:33:52.667000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-69984](https://nvd.nist.gov/vuln/detail/CVE-2026-69984) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-13T19:19:09.030000+00:00
- **Last Modified:** 2026-10-26T17:25:37.933000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Remote Desktop Client allows an unauthorized attacker to execute code over a network.
- **Affected:** N/A

### [CVE-2026-105723](https://nvd.nist.gov/vuln/detail/CVE-2026-105723) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (70th percentile)
- **Published:** 2026-10-13T19:18:00.303000+00:00
- **Last Modified:** 2026-10-26T17:22:37.913000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Distributed File System (DFS) allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-103558](https://nvd.nist.gov/vuln/detail/CVE-2026-103558) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-10-13T19:17:52.210000+00:00
- **Last Modified:** 2026-10-26T16:31:32.020000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Deadlock in Windows Routing and Remote Access Service (RRAS) allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-105009](https://nvd.nist.gov/vuln/detail/CVE-2026-105009) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-10-13T19:17:57.277000+00:00
- **Last Modified:** 2026-10-26T15:29:00.777000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect default permissions in Windows Server Update Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-103569](https://nvd.nist.gov/vuln/detail/CVE-2026-103569) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-10-13T19:17:53.123000+00:00
- **Last Modified:** 2026-10-26T15:09:40.573000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows IKE Extension allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-24899](https://nvd.nist.gov/vuln/detail/CVE-2026-24899) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-05-14T20:17:01.873000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Fleet is open source device management software. Prior to version 4.82.0, a vulnerability in Fleet's Windows MDM enrollment flow allows authentication tokens from any Azure AD tenant to be accepted. Because Fleet validates JWT signatures using Microsoft's multi-tenant JWKS endpoint but does not enforce the `aud` (audience) or `iss` (issuer) claims, any Microsoft-signed Azure AD access token containing the expected scopes can be used to authenticate to Fleet's MDM endpoints. If Windows MDM is enabled, an attacker with access to any Azure AD tenant can obtain a valid Microsoft-signed token and use it to enroll unauthorized devices and interact with Fleet's MDM management APIs. During device management, Fleet may expose sensitive enrollment secrets embedded in MDM command payloads, enabling further unauthorized access. Version 4.82.0 contains a patch. If an immediate upgrade is not possible, affected Fleet users should temporarily disable Windows MDM.
- **PoC References:**
  - [https://github.com/fleetdm/fleet/releases/tag/fleet-v4.82.0](https://github.com/fleetdm/fleet/releases/tag/fleet-v4.82.0)
  - [https://github.com/fleetdm/fleet/security/advisories/GHSA-ffg9-j72f-j6xm](https://github.com/fleetdm/fleet/security/advisories/GHSA-ffg9-j72f-j6xm)
- **Affected:** N/A

### [CVE-2026-47633](https://nvd.nist.gov/vuln/detail/CVE-2026-47633) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-06-18T22:16:31.613000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Cost Management Interactive Experiences allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-32156](https://nvd.nist.gov/vuln/detail/CVE-2026-32156) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-04-14T18:17:16.700000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Universal Plug and Play (UPnP) Device Host allows an unauthorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-42893](https://nvd.nist.gov/vuln/detail/CVE-2026-42893) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-05-12T18:17:26.343000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in M365 Copilot allows an unauthorized attacker to perform tampering over a network.
- **Affected:** N/A

### [CVE-2026-45539](https://nvd.nist.gov/vuln/detail/CVE-2026-45539) (Modified)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.7% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-05-15T17:16:48.887000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft APM is an open-source, community-driven dependency manager for AI agents. From 0.5.4 to 0.12.4, two primitive integrators in apm-cli enumerate package files with bare Path.glob() / Path.rglob() calls and read each match with Path.read_text(), transparently following symbolic links. A symlink committed inside a remote APM dependency under .apm/prompts/<x>.prompt.md or .apm/agents/<x>.agent.md is preserved verbatim into apm_modules/ on clone and then dereferenced during integration, with the resolved content written as a regular file into the project's deploy directories. The package content_hash, the pre-deploy SecurityGate scan, and apm audit do not flag this. The deploy roots are not added to the auto-generated .gitignore, so the resulting files are staged by git add by default. This vulnerability is fixed in 0.13.0.
- **PoC References:**
  - [https://github.com/microsoft/apm/security/advisories/GHSA-q5pp-gvjg-h7v4](https://github.com/microsoft/apm/security/advisories/GHSA-q5pp-gvjg-h7v4)
- **Affected:** N/A

### [CVE-2026-32149](https://nvd.nist.gov/vuln/detail/CVE-2026-32149) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-04-14T18:17:14.733000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Windows Hyper-V allows an authorized attacker to execute code locally.
- **Affected:** N/A

### [CVE-2026-23772](https://nvd.nist.gov/vuln/detail/CVE-2026-23772) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-04-16T09:16:35.280000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Dell Storage Manager - Replay Manager for Microsoft Servers, version(s) 8.0, contain(s) an Improper Privilege Management vulnerability. A low privileged attacker with local access could potentially exploit this vulnerability, leading to Elevation of privileges.
- **Affected:** N/A

### [CVE-2026-35433](https://nvd.nist.gov/vuln/detail/CVE-2026-35433) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-05-12T18:17:13.710000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in .NET allows an unauthorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32996](https://nvd.nist.gov/vuln/detail/CVE-2026-32996) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-05-28T05:16:35.637000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** This vulnerability in Veeam Agent for Microsoft Windows allows for Local Privilege Escalation.
- **Affected:** N/A

### [CVE-2026-1078](https://nvd.nist.gov/vuln/detail/CVE-2026-1078) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-04-07T16:16:23.200000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An arbitrary file-write vulnerability in Pega Browser Extension (PBE) affects Pega Robotic Automation version 22.1 or R25 users who are running automations that work with Google Chrome or Microsoft Edge.
- **Affected:** Pega Robotic Automation version 22.1 through R25

### [CVE-2026-26151](https://nvd.nist.gov/vuln/detail/CVE-2026-26151) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-04-14T18:16:45.973000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insufficient ui warning of dangerous operations in Windows Remote Desktop allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32188](https://nvd.nist.gov/vuln/detail/CVE-2026-32188) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-04-14T18:17:23.410000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Microsoft Office Excel allows an unauthorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-41101](https://nvd.nist.gov/vuln/detail/CVE-2026-41101) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-05-12T18:17:21.630000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Microsoft Office Word allows an authorized attacker to perform spoofing locally.
- **Affected:** N/A

### [CVE-2026-41102](https://nvd.nist.gov/vuln/detail/CVE-2026-41102) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-05-12T18:17:21.760000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Microsoft Office PowerPoint allows an authorized attacker to perform spoofing locally.
- **Affected:** N/A

### [CVE-2026-44641](https://nvd.nist.gov/vuln/detail/CVE-2026-44641) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-05-15T17:16:47.633000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft APM is an open-source, community-driven dependency manager for AI agents. Prior to 0.8.12, Microsoft APM normalizes marketplace plugins by copying plugin components referenced in plugin.json into .apm/. The manifest fields agents, skills, commands, and hooks are attacker-controlled, but the implementation does not enforce that those paths remain inside the plugin directory. A malicious plugin can therefore use absolute paths or ../ traversal paths to copy arbitrary readable host files or directories from the installer's machine during apm install. This vulnerability is fixed in 0.8.12.
- **PoC References:**
  - [https://github.com/microsoft/apm/security/advisories/GHSA-xhrw-5qxx-jpwr](https://github.com/microsoft/apm/security/advisories/GHSA-xhrw-5qxx-jpwr)
- **Affected:** N/A

### [CVE-2026-25184](https://nvd.nist.gov/vuln/detail/CVE-2026-25184) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-04-14T18:16:45.390000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Applocker Filter Driver (applockerfltr.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26173](https://nvd.nist.gov/vuln/detail/CVE-2026-26173) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-04-14T18:16:52.013000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26177](https://nvd.nist.gov/vuln/detail/CVE-2026-26177) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:16:53.350000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32075](https://nvd.nist.gov/vuln/detail/CVE-2026-32075) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-04-14T18:17:08.780000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Universal Plug and Play (UPnP) Device Host allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32219](https://nvd.nist.gov/vuln/detail/CVE-2026-32219) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-14T18:17:29.650000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Microsoft Brokering File System allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-26152](https://nvd.nist.gov/vuln/detail/CVE-2026-26152) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-14T18:16:46.310000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insecure storage of sensitive information in Windows Cryptographic Services allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26166](https://nvd.nist.gov/vuln/detail/CVE-2026-26166) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-14T18:16:50.060000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Double free in Windows Shell allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-26182](https://nvd.nist.gov/vuln/detail/CVE-2026-26182) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:16:54.850000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27908](https://nvd.nist.gov/vuln/detail/CVE-2026-27908) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 1.6% chance of exploitation in 30 days (75th percentile)
- **Published:** 2026-04-14T18:16:57.270000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows TDI Translation Driver (tdx.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27917](https://nvd.nist.gov/vuln/detail/CVE-2026-27917) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-14T18:17:00.233000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows WFP NDIS Lightweight Filter Driver (wfplwfs.sys) allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27921](https://nvd.nist.gov/vuln/detail/CVE-2026-27921) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 1.2% chance of exploitation in 30 days (68th percentile)
- **Published:** 2026-04-14T18:17:01.980000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows TCP/IP allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27922](https://nvd.nist.gov/vuln/detail/CVE-2026-27922) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:17:02.317000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607 version all versions
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2012 - r2 version all versions
- **Affected:** windows_server_2016 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27926](https://nvd.nist.gov/vuln/detail/CVE-2026-27926) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-14T18:17:03.587000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Cloud Files Mini Filter Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1809 version all versions
- **Affected:** windows_10_21h2 version all versions
- **Affected:** windows_10_22h2 version all versions
- **Affected:** windows_11_23h2 version all versions
- **Affected:** windows_11_24h2 version all versions
- **Affected:** windows_11_25h2 version all versions
- **Affected:** windows_11_26h1 version all versions
- **Affected:** windows_server_2019 version all versions
- **Affected:** windows_server_2022 version all versions
- **Affected:** windows_server_2022_23h2 version all versions
- **Affected:** windows_server_2025 version all versions

### [CVE-2026-27929](https://nvd.nist.gov/vuln/detail/CVE-2026-27929) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-04-14T18:17:04.400000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Time-of-check time-of-use (toctou) race condition in Windows LUAFV allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32070](https://nvd.nist.gov/vuln/detail/CVE-2026-32070) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-04-14T18:17:07.203000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Common Log File System Driver allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32073](https://nvd.nist.gov/vuln/detail/CVE-2026-32073) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-04-14T18:17:08.143000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32080](https://nvd.nist.gov/vuln/detail/CVE-2026-32080) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-04-14T18:17:10.630000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows WalletService allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32082](https://nvd.nist.gov/vuln/detail/CVE-2026-32082) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:17:11.153000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows SSDP Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32083](https://nvd.nist.gov/vuln/detail/CVE-2026-32083) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-14T18:17:11.493000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows SSDP Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32087](https://nvd.nist.gov/vuln/detail/CVE-2026-32087) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-04-14T18:17:12.860000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Function Discovery Service (fdwsd.dll) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32093](https://nvd.nist.gov/vuln/detail/CVE-2026-32093) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-04-14T18:17:14.387000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Function Discovery Service (fdwsd.dll) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32150](https://nvd.nist.gov/vuln/detail/CVE-2026-32150) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-04-14T18:17:15.037000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Function Discovery Service (fdwsd.dll) allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32195](https://nvd.nist.gov/vuln/detail/CVE-2026-32195) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-14T18:17:25.890000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Stack-based buffer overflow in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-85912](https://nvd.nist.gov/vuln/detail/CVE-2026-85912) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-10-13T19:21:17.353000+00:00
- **Last Modified:** 2026-10-26T20:42:39.590000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Clipboard User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69766](https://nvd.nist.gov/vuln/detail/CVE-2026-69766) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-10-13T19:18:59.017000+00:00
- **Last Modified:** 2026-10-26T20:21:53.063000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Storage allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69795](https://nvd.nist.gov/vuln/detail/CVE-2026-69795) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:18:59.467000+00:00
- **Last Modified:** 2026-10-26T20:20:16.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Clipboard Server allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69840](https://nvd.nist.gov/vuln/detail/CVE-2026-69840) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:19:00.093000+00:00
- **Last Modified:** 2026-10-26T20:18:56.120000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Certificates allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69856](https://nvd.nist.gov/vuln/detail/CVE-2026-69856) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-10-13T19:19:00.433000+00:00
- **Last Modified:** 2026-10-26T20:16:46.733000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Storage allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-108461](https://nvd.nist.gov/vuln/detail/CVE-2026-108461) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:18:05.960000+00:00
- **Last Modified:** 2026-10-26T20:14:48.650000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Broadcast DVR User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-108465](https://nvd.nist.gov/vuln/detail/CVE-2026-108465) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:18:06.620000+00:00
- **Last Modified:** 2026-10-26T20:13:14.550000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Update Delivery Optimization allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-108468](https://nvd.nist.gov/vuln/detail/CVE-2026-108468) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:18:07.180000+00:00
- **Last Modified:** 2026-10-26T20:12:05.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Installer allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69970](https://nvd.nist.gov/vuln/detail/CVE-2026-69970) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:19:07.653000+00:00
- **Last Modified:** 2026-10-26T17:57:56.813000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Microsoft Streaming Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69977](https://nvd.nist.gov/vuln/detail/CVE-2026-69977) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:19:08.420000+00:00
- **Last Modified:** 2026-10-26T17:31:35.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Quality Windows Audio/Video Experience (QWAVE) service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-105722](https://nvd.nist.gov/vuln/detail/CVE-2026-105722) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:18:00.150000+00:00
- **Last Modified:** 2026-10-26T17:20:56.967000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Broadcast DVR User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69596](https://nvd.nist.gov/vuln/detail/CVE-2026-69596) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:18:56.003000+00:00
- **Last Modified:** 2026-10-26T16:38:50.687000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Program Compatibility Assistant Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-103554](https://nvd.nist.gov/vuln/detail/CVE-2026-103554) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:17:51.903000+00:00
- **Last Modified:** 2026-10-26T16:31:52.127000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Broadcast DVR User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-103565](https://nvd.nist.gov/vuln/detail/CVE-2026-103565) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-10-13T19:17:52.523000+00:00
- **Last Modified:** 2026-10-26T16:31:07.307000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Broadcast DVR User Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-96868](https://nvd.nist.gov/vuln/detail/CVE-2026-96868) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-10-13T19:22:01.383000+00:00
- **Last Modified:** 2026-10-26T15:29:30.107000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-44503](https://nvd.nist.gov/vuln/detail/CVE-2026-44503) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-05-14T16:16:24.223000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The RedirectHandler middleware in microsoft/kiota-java (com.microsoft.kiota:microsoft-kiota-http-okHttp v1.9.0) and other Kiota libraries fails to strip sensitive HTTP headers when following 3xx redirects to a different host or scheme. Only the Authorization header is removed; Cookie, Proxy-Authorization, and all custom headers are forwarded to the redirect target.
- **PoC References:**
  - [https://github.com/microsoft/kiota-java/security/advisories/GHSA-7j59-v9qr-6fq9](https://github.com/microsoft/kiota-java/security/advisories/GHSA-7j59-v9qr-6fq9)
- **Affected:** N/A

### [CVE-2026-83924](https://nvd.nist.gov/vuln/detail/CVE-2026-83924) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-10-13T19:20:48.570000+00:00
- **Last Modified:** 2026-10-26T13:50:49.493000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Kernel allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-83930](https://nvd.nist.gov/vuln/detail/CVE-2026-83930) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-10-13T19:20:49.570000+00:00
- **Last Modified:** 2026-10-26T13:27:44.830000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Update Orchestrator Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-68820](https://nvd.nist.gov/vuln/detail/CVE-2026-68820) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-08-11T17:19:06.357000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-08-11
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Use after free in Windows Ancillary Function Driver for WinSock allows an authorized attacker to elevate privileges locally.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-68820](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-68820)
- **Affected:** N/A

### [CVE-2026-62727](https://nvd.nist.gov/vuln/detail/CVE-2026-62727) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-08-19T21:17:08.730000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Telephony Service allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-59116](https://nvd.nist.gov/vuln/detail/CVE-2026-59116) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-10-13T19:18:52.970000+00:00
- **Last Modified:** 2026-10-26T16:48:09.683000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of a broken or risky cryptographic algorithm in Windows Remote Desktop allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-103578](https://nvd.nist.gov/vuln/detail/CVE-2026-103578) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-10-13T19:17:53.870000+00:00
- **Last Modified:** 2026-10-26T15:08:33.483000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Kernel allows an unauthorized attacker to elevate privileges with a physical attack.
- **Affected:** N/A

### [CVE-2026-32176](https://nvd.nist.gov/vuln/detail/CVE-2026-32176) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-04-14T18:17:20.013000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in an sql command ('sql injection') in SQL Server allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-69635](https://nvd.nist.gov/vuln/detail/CVE-2026-69635) (Modified)
- **CVSS Base Score:** 6.6
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:18:56.527000+00:00
- **Last Modified:** 2026-10-26T16:33:57.410000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows Installer allows an authorized attacker to elevate privileges with a physical attack.
- **Affected:** N/A

### [CVE-2026-27925](https://nvd.nist.gov/vuln/detail/CVE-2026-27925) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-04-14T18:17:03.220000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use after free in Windows Universal Plug and Play (UPnP) Device Host allows an unauthorized attacker to disclose information over an adjacent network.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-32201](https://nvd.nist.gov/vuln/detail/CVE-2026-32201) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 43.4% chance of exploitation in 30 days (99th percentile)
- **Published:** 2026-04-14T18:17:27.160000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-04-14
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper input validation in Microsoft Office SharePoint allows an unauthorized attacker to perform spoofing over a network.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-32201](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-32201)
- **Affected:** N/A

### [CVE-2026-32151](https://nvd.nist.gov/vuln/detail/CVE-2026-32151) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (55th percentile)
- **Published:** 2026-04-14T18:17:15.373000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Windows Shell allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-40306](https://nvd.nist.gov/vuln/detail/CVE-2026-40306) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-17T22:16:32.517000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** DNN (formerly DotNetNuke) is an open-source web content management platform (CMS) in the Microsoft ecosystem. All new installations of DNN 10.x.x - 10.2.1 have the same Host GUID. This does not affect upgrades from 9.x.x. Version 10.2.2 patches the issue.
- **PoC References:**
  - [https://github.com/dnnsoftware/Dnn.Platform/releases/tag/v10.2.2](https://github.com/dnnsoftware/Dnn.Platform/releases/tag/v10.2.2)
  - [https://github.com/dnnsoftware/Dnn.Platform/security/advisories/GHSA-2rhw-gw3f-477j](https://github.com/dnnsoftware/Dnn.Platform/security/advisories/GHSA-2rhw-gw3f-477j)
- **Affected:** N/A

### [CVE-2026-42316](https://nvd.nist.gov/vuln/detail/CVE-2026-42316) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-05-11T18:16:35.400000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** kafka-sink-azure-kusto Kafka Connect plugin is the official Microsoft sink for Azure Data Explorer (Kusto). Prior to 5.2.3, kafka-sink-azure-kusto did not sanitize user-controlled values inside the kusto.tables.topics.mapping configuration. The db, table, mapping, and format fields of each mapping entry were interpolated directly into KQL management/query commands via String.formatted(...) (e.g., FETCH_TABLE_COMMAND.formatted(table) → "<table> | count", FETCH_TABLE_MAPPING_COMMAND.formatted(table, format, mapping) → ".show table <table> ingestion <format> mapping '<mapping>'"). An actor able to influence the connector configuration (for example, someone with permissions to submit or edit Kafka Connect connector configs) could embed KQL metacharacters (;, |, ') to execute arbitrary management commands in the context of the connector's service principal — enabling schema enumeration/modification, ingestion-mapping tampering, or changes to streaming/retention policies on the target Azure Data Explorer database. This is a tampering vulnerability. Exploitation requires privileged access to the connector configuration; no end-user interaction or Kafka record payload is involved. This vulnerability is fixed in 5.2.3.
- **PoC References:**
  - [https://github.com/Azure/kafka-sink-azure-kusto/pull/155](https://github.com/Azure/kafka-sink-azure-kusto/pull/155)
  - [https://github.com/Azure/kafka-sink-azure-kusto/releases/tag/v5.2.3](https://github.com/Azure/kafka-sink-azure-kusto/releases/tag/v5.2.3)
  - [https://github.com/Azure/kafka-sink-azure-kusto/security/advisories/GHSA-c9mr-mqvh-6wgj](https://github.com/Azure/kafka-sink-azure-kusto/security/advisories/GHSA-c9mr-mqvh-6wgj)
- **Affected:** N/A

### [CVE-2026-40374](https://nvd.nist.gov/vuln/detail/CVE-2026-40374) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (58th percentile)
- **Published:** 2026-05-12T18:17:16.347000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Power Automate allows an authorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-42830](https://nvd.nist.gov/vuln/detail/CVE-2026-42830) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-05-12T18:17:25.540000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted search path in Azure Monitor Agent allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-42891](https://nvd.nist.gov/vuln/detail/CVE-2026-42891) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-05-12T18:17:26.207000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** User interface (ui) misrepresentation of critical information in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-69968](https://nvd.nist.gov/vuln/detail/CVE-2026-69968) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (59th percentile)
- **Published:** 2026-10-13T19:19:07.343000+00:00
- **Last Modified:** 2026-10-26T18:06:22.983000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Relative path traversal in Windows Libarchive allows an unauthorized attacker to perform tampering over a network.
- **Affected:** N/A

### [CVE-2026-69973](https://nvd.nist.gov/vuln/detail/CVE-2026-69973) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.8% chance of exploitation in 30 days (56th percentile)
- **Published:** 2026-10-13T19:19:07.930000+00:00
- **Last Modified:** 2026-10-26T17:56:08.120000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper limitation of a pathname to a restricted directory ('path traversal') in Windows Libarchive allows an unauthorized attacker to perform tampering over a network.
- **Affected:** N/A

### [CVE-2026-70105](https://nvd.nist.gov/vuln/detail/CVE-2026-70105) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 1.0% chance of exploitation in 30 days (62nd percentile)
- **Published:** 2026-08-20T22:18:01.723000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Microsoft Office Word allows an unauthorized attacker to disclose information over a network.
- **Affected:** N/A

### [CVE-2026-41610](https://nvd.nist.gov/vuln/detail/CVE-2026-41610) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (48th percentile)
- **Published:** 2026-05-12T18:17:22.847000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of input during web page generation ('cross-site scripting') in Visual Studio Code allows an unauthorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-46416](https://nvd.nist.gov/vuln/detail/CVE-2026-46416) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-05-27T23:16:47.973000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft UFO open-source framework for intelligent automation across devices and platforms. In 3.0.1-4-ge2626659, Microsoft UFO creates one shared UFOWebSocketHandler instance and reuses it for multiple authenticated WebSocket connections. The handler stores per-connection protocol objects in mutable instance fields. Each new WebSocket connection overwrites those fields. Later, message handlers send responses through the shared fields instead of through protocol objects bound to the originating connection. As a result, the most recently connected authenticated client can receive protocol responses that belong to another authenticated client.
- **PoC References:**
  - [https://github.com/microsoft/UFO/security/advisories/GHSA-cwwh-p9rv-4pj4](https://github.com/microsoft/UFO/security/advisories/GHSA-cwwh-p9rv-4pj4)
- **Affected:** N/A

### [CVE-2026-50375](https://nvd.nist.gov/vuln/detail/CVE-2026-50375) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-07-14T17:06:48.670000+00:00
- **Last Modified:** 2026-10-08T18:14:55.881000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Heap-based buffer overflow in Windows DirectX allows an authorized attacker to elevate privileges locally.
- **Affected:** N/A

### [CVE-2026-32072](https://nvd.nist.gov/vuln/detail/CVE-2026-32072) (Modified)
- **CVSS Base Score:** 6.2
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-04-14T18:17:07.840000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper authentication in Windows Active Directory allows an unauthorized attacker to perform spoofing locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-41614](https://nvd.nist.gov/vuln/detail/CVE-2026-41614) (Modified)
- **CVSS Base Score:** 6.2
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-05-12T18:17:23.363000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in M365 Copilot for Desktop allows an unauthorized attacker to perform spoofing locally.
- **Affected:** N/A

### [CVE-2026-32088](https://nvd.nist.gov/vuln/detail/CVE-2026-32088) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-04-14T18:17:13.200000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Concurrent execution using shared resource with improper synchronization ('race condition') in Windows Biometric Service allows an unauthorized attacker to bypass a security feature with a physical attack.
- **Affected:** N/A

### [CVE-2026-6093](https://nvd.nist.gov/vuln/detail/CVE-2026-6093) (Modified)
- **CVSS Base Score:** 6.0
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (21st percentile)
- **Published:** 2026-05-11T16:17:36.800000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Corteza contains a SQL injection vulnerability in its Microsoft SQL Server (MSSQL) backend when filtering Compose records by the meta field.This issue affects corteza: 2024.9.8.
- **PoC References:**
  - [https://github.com/cortezaproject/corteza](https://github.com/cortezaproject/corteza)
  - [https://github.com/cortezaproject/corteza/commit/64b58b9d7324e77248bacd183fb994ff338091ec](https://github.com/cortezaproject/corteza/commit/64b58b9d7324e77248bacd183fb994ff338091ec)
- **Affected:** N/A

### [CVE-2026-34294](https://nvd.nist.gov/vuln/detail/CVE-2026-34294) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-21T21:16:34.350000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in the Oracle Identity Manager Connector product of Oracle Fusion Middleware (component: Microsoft Active Directory).   The supported version that is affected is 12.2.1.4.0. Difficult to exploit vulnerability allows low privileged attacker with network access via LDAP to compromise Oracle Identity Manager Connector.  Successful attacks of this vulnerability can result in  unauthorized creation, deletion or modification access to critical data or all Oracle Identity Manager Connector accessible data as well as  unauthorized read access to a subset of Oracle Identity Manager Connector accessible data. CVSS 3.1 Base Score 5.9 (Confidentiality and Integrity impacts).  CVSS Vector: (CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:U/C:L/I:H/A:N).
- **Affected:** N/A

### [CVE-2026-69982](https://nvd.nist.gov/vuln/detail/CVE-2026-69982) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (51st percentile)
- **Published:** 2026-10-13T19:19:08.890000+00:00
- **Last Modified:** 2026-10-26T17:27:03.750000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Weak authentication in Active Directory Federation Services (AD FS) allows an unauthorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-46538](https://nvd.nist.gov/vuln/detail/CVE-2026-46538) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-05-27T23:16:48.107000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft UFO open-source framework for intelligent automation across devices and platforms. In 3.0.1-4-ge2626659, Microsoft UFO's constellation client tracks pending task responses by session_id only and does not verify that a TASK_END message came from the device that originally received the task. When the constellation sends a task to a target device, it records a pending Future under a session key. The pending task record stores the expected device ID, but the completion path ignores that binding. If another authenticated peer device sends a forged TASK_END with the same session_id, the constellation accepts the response and completes the victim device's pending Future with attacker-controlled result data. This is an authenticated cross-device task-result injection issue.
- **PoC References:**
  - [https://github.com/microsoft/UFO/security/advisories/GHSA-wmq2-74rj-7pjc](https://github.com/microsoft/UFO/security/advisories/GHSA-wmq2-74rj-7pjc)
- **Affected:** N/A

### [CVE-2026-23670](https://nvd.nist.gov/vuln/detail/CVE-2026-23670) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-04-14T18:16:44.750000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Windows Virtualization-Based Security (VBS) Enclave allows an authorized attacker to bypass a security feature locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-69978](https://nvd.nist.gov/vuln/detail/CVE-2026-69978) (Modified)
- **CVSS Base Score:** 5.6
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:19:08.600000+00:00
- **Last Modified:** 2026-10-26T17:30:15.290000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows VMSwitch allows an authorized attacker to deny service locally.
- **Affected:** N/A

### [CVE-2026-32084](https://nvd.nist.gov/vuln/detail/CVE-2026-32084) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-04-14T18:17:11.833000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Windows File Explorer allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32218](https://nvd.nist.gov/vuln/detail/CVE-2026-32218) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-04-14T18:17:29.393000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insertion of sensitive information into log file in Windows Kernel allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-27930](https://nvd.nist.gov/vuln/detail/CVE-2026-27930) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-04-14T18:17:04.747000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows GDI allows an unauthorized attacker to disclose information locally.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2012 - r2
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-27931](https://nvd.nist.gov/vuln/detail/CVE-2026-27931) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-04-14T18:17:06.280000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows GDI allows an unauthorized attacker to disclose information locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2 version 23h2
- **Affected:** windows_server_2025

### [CVE-2026-32079](https://nvd.nist.gov/vuln/detail/CVE-2026-32079) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-04-14T18:17:10.327000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Windows File Explorer allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32081](https://nvd.nist.gov/vuln/detail/CVE-2026-32081) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-14T18:17:10.850000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Windows File Explorer allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32085](https://nvd.nist.gov/vuln/detail/CVE-2026-32085) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-04-14T18:17:12.217000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive information to an unauthorized actor in Windows Remote Procedure Call allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32181](https://nvd.nist.gov/vuln/detail/CVE-2026-32181) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-14T18:17:20.453000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper privilege management in Microsoft Windows allows an authorized attacker to deny service locally.
- **Affected:** N/A

### [CVE-2026-32212](https://nvd.nist.gov/vuln/detail/CVE-2026-32212) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-04-14T18:17:27.900000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Universal Plug and Play (upnp.dll) allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32214](https://nvd.nist.gov/vuln/detail/CVE-2026-32214) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (13th percentile)
- **Published:** 2026-04-14T18:17:28.250000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in Universal Plug and Play (upnp.dll) allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32215](https://nvd.nist.gov/vuln/detail/CVE-2026-32215) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-14T18:17:28.597000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insertion of sensitive information into log file in Windows Kernel allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32216](https://nvd.nist.gov/vuln/detail/CVE-2026-32216) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-04-14T18:17:28.880000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Null pointer dereference in Windows Redirected Drive Buffering allows an authorized attacker to deny service locally.
- **Affected:** N/A

### [CVE-2026-32217](https://nvd.nist.gov/vuln/detail/CVE-2026-32217) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-14T18:17:29.050000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insertion of sensitive information into log file in Windows Kernel allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85909](https://nvd.nist.gov/vuln/detail/CVE-2026-85909) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-10-13T19:21:16.897000+00:00
- **Last Modified:** 2026-10-26T20:46:49.473000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Universal Disk Format File System Driver (UDFS) allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-85910](https://nvd.nist.gov/vuln/detail/CVE-2026-85910) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-10-13T19:21:17.077000+00:00
- **Last Modified:** 2026-10-26T20:46:38.397000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows StateRepository API allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-70011](https://nvd.nist.gov/vuln/detail/CVE-2026-70011) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-10-13T19:19:12.200000+00:00
- **Last Modified:** 2026-10-26T20:22:54.553000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows IP Over USB Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-108462](https://nvd.nist.gov/vuln/detail/CVE-2026-108462) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-13T19:18:06.117000+00:00
- **Last Modified:** 2026-10-26T20:14:19.080000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Exposure of sensitive system information to an unauthorized control sphere in Windows Kernel allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-32185](https://nvd.nist.gov/vuln/detail/CVE-2026-32185) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (40th percentile)
- **Published:** 2026-05-12T18:16:59.430000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Files or directories accessible to external parties in Microsoft Teams allows an unauthorized attacker to perform spoofing locally.
- **Affected:** N/A

### [CVE-2026-35440](https://nvd.nist.gov/vuln/detail/CVE-2026-35440) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-05-12T18:17:14.287000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Files or directories accessible to external parties in Microsoft Office Word allows an unauthorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-41612](https://nvd.nist.gov/vuln/detail/CVE-2026-41612) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-05-12T18:17:23.113000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Relative path traversal in Visual Studio Code allows an unauthorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69971](https://nvd.nist.gov/vuln/detail/CVE-2026-69971) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-10-13T19:19:07.813000+00:00
- **Last Modified:** 2026-10-26T17:56:50.853000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Windows Kernel-Mode Drivers allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69979](https://nvd.nist.gov/vuln/detail/CVE-2026-69979) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-10-13T19:19:08.750000+00:00
- **Last Modified:** 2026-10-26T17:28:21.440000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper protection of alternate path in Windows AppX Deployment Service allows an authorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-62687](https://nvd.nist.gov/vuln/detail/CVE-2026-62687) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-10-13T19:18:53.407000+00:00
- **Last Modified:** 2026-10-26T16:40:41.643000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Windows Backup Engine allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-62879](https://nvd.nist.gov/vuln/detail/CVE-2026-62879) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-10-13T19:18:53.537000+00:00
- **Last Modified:** 2026-10-26T16:40:10.133000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Missing authentication for critical function in Windows SmartScreen allows an authorized attacker to perform tampering locally.
- **Affected:** N/A

### [CVE-2026-96910](https://nvd.nist.gov/vuln/detail/CVE-2026-96910) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-10-13T19:22:01.677000+00:00
- **Last Modified:** 2026-10-26T15:28:04.393000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted pointer dereference in Microsoft Windows Search Component allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-103567](https://nvd.nist.gov/vuln/detail/CVE-2026-103567) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (39th percentile)
- **Published:** 2026-10-13T19:17:52.703000+00:00
- **Last Modified:** 2026-10-26T15:24:06.807000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Buffer over-read in Windows Broadcast DVR User Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-46383](https://nvd.nist.gov/vuln/detail/CVE-2026-46383) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (49th percentile)
- **Published:** 2026-05-15T17:16:49.090000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft APM is an open-source, community-driven dependency manager for AI agents. Prior to 0.13.0, Microsoft APM contains a Windows-specific archive extraction boundary failure in the legacy-bundle probe used by apm install <bundle> on supported Python 3.10 and 3.11 runtimes. When apm install is given a local .tar.gz that is not recognized as a plugin-format bundle, APM probes whether it is a legacy --format apm bundle. On Python versions earlier than 3.12, that probe extracts untrusted tar members with raw tar.extractall() without rejecting Windows absolute member names such as D:/.... This vulnerability is fixed in 0.13.0.
- **PoC References:**
  - [https://github.com/microsoft/apm/security/advisories/GHSA-mq5j-pw29-jcv3](https://github.com/microsoft/apm/security/advisories/GHSA-mq5j-pw29-jcv3)
- **Affected:** N/A

### [CVE-2026-33119](https://nvd.nist.gov/vuln/detail/CVE-2026-33119) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-04-10T22:16:21.287000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** User interface (ui) misrepresentation of critical information in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** edge version affected versions: unspecified

### [CVE-2026-42838](https://nvd.nist.gov/vuln/detail/CVE-2026-42838) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-05-12T18:17:26.077000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements in output used by a downstream component ('injection') in Microsoft Edge (Chromium-based) allows an unauthorized attacker to elevate privileges over a network.
- **Affected:** N/A

### [CVE-2026-54303](https://nvd.nist.gov/vuln/detail/CVE-2026-54303) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-06-23T16:17:01.700000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** n8n is an open source workflow automation platform. Prior to 2.24.0, an endpoint in the Meta and Microsoft Teams trigger nodes reflects a query parameter into the HTTP response without sanitization or Content-Security-Policy headers, enabling reflected XSS in the n8n origin when a logged-in user visits a crafted URL. This vulnerability is fixed in 2.24.0.
- **PoC References:**
  - [https://github.com/n8n-io/n8n/security/advisories/GHSA-h86q-fx34-gfjr](https://github.com/n8n-io/n8n/security/advisories/GHSA-h86q-fx34-gfjr)
- **Affected:** N/A

### [CVE-2026-32952](https://nvd.nist.gov/vuln/detail/CVE-2026-32952) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 1.0% chance of exploitation in 30 days (63rd percentile)
- **Published:** 2026-04-24T03:16:07.833000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** go-ntlmssp is a Go package that provides NTLM/Negotiate authentication over HTTP. Prior to version 0.1.1, a malicious NTLM challenge message can causes an slice out of bounds panic, which can crash any Go process using `ntlmssp.Negotiator` as an HTTP transport. Version 0.1.1 patches the issue.
- **PoC References:**
  - [https://github.com/Azure/go-ntlmssp/releases/tag/v0.1.1](https://github.com/Azure/go-ntlmssp/releases/tag/v0.1.1)
  - [https://github.com/Azure/go-ntlmssp/security/advisories/GHSA-pjcq-xvwq-hhpj](https://github.com/Azure/go-ntlmssp/security/advisories/GHSA-pjcq-xvwq-hhpj)
- **Affected:** N/A

### [CVE-2026-108466](https://nvd.nist.gov/vuln/detail/CVE-2026-108466) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-10-13T19:18:06.797000+00:00
- **Last Modified:** 2026-10-26T20:12:35.050000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Windows Kernel allows an unauthorized attacker to deny service over a network.
- **Affected:** N/A

### [CVE-2026-42177](https://nvd.nist.gov/vuln/detail/CVE-2026-42177) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-05-12T18:17:24.240000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** linux-entra-sso is a browser plugin for Linux to SSO on Microsoft Entra ID. Prior to 1.8.1, platform/chrome/js/platform-chrome.js:69-88 registers a single declarativeNetRequest rule whose urlFilter is Platform.SSO_URL + "/*", i.e. "https://login.microsoftonline.com/*". Chrome's urlFilter without a | or || anchor is substring-matched against the full request URL. The same applied rule action is modifyHeaders that attaches the Entra ID Primary Refresh Token cookie. The Firefox adapter in platform/firefox/js/platform-firefox.js:53 performs a belt-and-braces startsWith(Platform.SSO_URL) check before injecting the header; the Chrome adapter does not. When the extension holds broad host permissions through the optional_host_permissions: ["https://*/*"] declared in platform/chrome/manifest.json:34, a main-frame navigation to a URL whose path embeds https://login.microsoftonline.com/ causes Chrome to attach the PRT cookie to the request to the attacker-controlled host. This vulnerability is fixed in 1.8.1.
- **PoC References:**
  - [https://github.com/siemens/linux-entra-sso/security/advisories/GHSA-52rj-42vh-2rxc](https://github.com/siemens/linux-entra-sso/security/advisories/GHSA-52rj-42vh-2rxc)
- **Affected:** N/A

### [CVE-2026-69640](https://nvd.nist.gov/vuln/detail/CVE-2026-69640) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (53rd percentile)
- **Published:** 2026-10-13T19:18:56.867000+00:00
- **Last Modified:** 2026-10-26T16:32:55.813000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect authorization in Windows Key Distribution Center allows an authorized attacker to bypass a security feature over a network.
- **Affected:** N/A

### [CVE-2026-46544](https://nvd.nist.gov/vuln/detail/CVE-2026-46544) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-05-27T23:16:48.247000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Microsoft UFO open-source framework for intelligent automation across devices and platforms. In 3.0.1-4-ge2626659, Microsoft UFO accepts client-supplied session_id values in WebSocket task messages and reuses an existing in-memory session object if that session_id already exists. If a prior session has completed and remains in memory with populated results, a different authenticated client can send a new TASK message using the same session_id. The server re-enters the existing session object and sends the stale stored result to the new requester through the normal send_task_end() callback path. This is an authenticated cross-client stale result replay issue. The issue requires that the attacker knows or can predict a live or recently completed session_id.
- **PoC References:**
  - [https://github.com/microsoft/UFO/security/advisories/GHSA-29gc-vqjp-7fqf](https://github.com/microsoft/UFO/security/advisories/GHSA-29gc-vqjp-7fqf)
- **Affected:** N/A

### [CVE-2026-39424](https://nvd.nist.gov/vuln/detail/CVE-2026-39424) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-04-14T01:16:05.153000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** MaxKB is an open-source AI assistant for enterprise. In versions 2.7.1 and below, the chat export feature is vulnerable to Improper Neutralization of Formula Elements in a CSV File.
- **PoC References:**
  - [https://github.com/1Panel-dev/MaxKB/commit/24cd68acae5f726eed828e2ac801827a2a70536f](https://github.com/1Panel-dev/MaxKB/commit/24cd68acae5f726eed828e2ac801827a2a70536f)
  - [https://github.com/1Panel-dev/MaxKB/releases/tag/v2.8.0](https://github.com/1Panel-dev/MaxKB/releases/tag/v2.8.0)
  - [https://github.com/1Panel-dev/MaxKB/security/advisories/GHSA-rr4r-7cj2-29vp](https://github.com/1Panel-dev/MaxKB/security/advisories/GHSA-rr4r-7cj2-29vp)
- **Affected:** maxkb version 2.7.1 through 2.8.0

### [CVE-2026-69969](https://nvd.nist.gov/vuln/detail/CVE-2026-69969) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-10-13T19:19:07.500000+00:00
- **Last Modified:** 2026-10-26T17:59:05.977000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper link resolution before file access ('link following') in Windows AppX Deployment Service allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-69974](https://nvd.nist.gov/vuln/detail/CVE-2026-69974) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-10-13T19:19:08.083000+00:00
- **Last Modified:** 2026-10-26T17:54:41.677000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Out-of-bounds read in Desktop Window Manager allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-83925](https://nvd.nist.gov/vuln/detail/CVE-2026-83925) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-10-13T19:20:48.753000+00:00
- **Last Modified:** 2026-10-26T13:44:41.183000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Kernel allows an authorized attacker to disclose information locally.
- **Affected:** N/A

### [CVE-2026-26175](https://nvd.nist.gov/vuln/detail/CVE-2026-26175) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-04-14T18:16:52.700000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Use of uninitialized resource in Windows Boot Manager allows an unauthorized attacker to bypass a security feature with a physical attack.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-20928](https://nvd.nist.gov/vuln/detail/CVE-2026-20928) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (37th percentile)
- **Published:** 2026-04-14T18:16:42.870000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper removal of sensitive information before storage or transfer in Windows Recovery Environment Agent allows an unauthorized attacker to bypass a security feature with a physical attack.
- **Affected:** windows_10_1607
- **Affected:** windows_10_1809
- **Affected:** windows_10_21h2
- **Affected:** windows_10_22h2
- **Affected:** windows_11_23h2
- **Affected:** windows_11_24h2
- **Affected:** windows_11_25h2
- **Affected:** windows_11_26h1
- **Affected:** windows_server_2016
- **Affected:** windows_server_2019
- **Affected:** windows_server_2022
- **Affected:** windows_server_2022_23h2
- **Affected:** windows_server_2025

### [CVE-2026-20945](https://nvd.nist.gov/vuln/detail/CVE-2026-20945) (Modified)
- **CVSS Base Score:** 4.6
- **Severity:** MEDIUM
- **EPSS:** 19.1% chance of exploitation in 30 days (97th percentile)
- **Published:** 2026-04-14T18:16:43.737000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of input during web page generation ('cross-site scripting') in Microsoft Office SharePoint allows an authorized attacker to perform spoofing over a network.
- **Affected:** sharepoint_server version 2016, 2019

### [CVE-2026-27906](https://nvd.nist.gov/vuln/detail/CVE-2026-27906) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-04-14T18:16:56.797000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in Windows Hello allows an authorized attacker to bypass a security feature locally.
- **Affected:** windows_10_21h2 version 21h2
- **Affected:** windows_10_22h2 version 22h2
- **Affected:** windows_11_23h2 version 23h2
- **Affected:** windows_11_24h2 version 24h2
- **Affected:** windows_11_25h2 version 25h2
- **Affected:** windows_11_26h1 version 26h1

### [CVE-2026-41100](https://nvd.nist.gov/vuln/detail/CVE-2026-41100) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-05-12T18:17:21.507000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper access control in M365 Copilot allows an authorized attacker to perform spoofing locally.
- **Affected:** N/A

### [CVE-2026-112250](https://nvd.nist.gov/vuln/detail/CVE-2026-112250) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-10-26T10:16:51.337000+00:00
- **Last Modified:** 2026-10-26T17:11:35.487000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability has been identified in BRAIN2 versions up to and including version 3.09. Under specific installation conditions, the password of a Windows service account may be written in cleartext to a setup log file.
- **Affected:** BRAIN2 version up to and including version 3.09

### [CVE-2026-102221](https://nvd.nist.gov/vuln/detail/CVE-2026-102221) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-10-13T19:17:47.943000+00:00
- **Last Modified:** 2026-10-26T14:48:56.777000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** No cwe for this issue in Windows Secure Boot allows an authorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-83926](https://nvd.nist.gov/vuln/detail/CVE-2026-83926) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (34th percentile)
- **Published:** 2026-10-13T19:20:48.933000+00:00
- **Last Modified:** 2026-10-26T13:42:10.730000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper certificate validation in Windows Hello allows an authorized attacker to bypass a security feature locally.
- **Affected:** N/A

### [CVE-2026-32202](https://nvd.nist.gov/vuln/detail/CVE-2026-32202) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 70.9% chance of exploitation in 30 days (99th percentile)
- **Published:** 2026-04-14T18:17:27.360000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-04-28
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Protection mechanism failure in Windows Shell allows an unauthorized attacker to perform spoofing over a network.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-32202](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-32202)
- **Affected:** N/A

### [CVE-2026-40305](https://nvd.nist.gov/vuln/detail/CVE-2026-40305) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-04-17T22:16:32.370000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** DNN (formerly DotNetNuke) is an open-source web content management platform (CMS) in the Microsoft ecosystem. Starting in version 6.0.0 and prior to version 10.2.2, in the friends feature, a user could craft a request that would force the acceptance of a friend request on another user. Version 10.2.2 patches the issue.
- **PoC References:**
  - [https://github.com/dnnsoftware/Dnn.Platform/releases/tag/v10.2.2](https://github.com/dnnsoftware/Dnn.Platform/releases/tag/v10.2.2)
  - [https://github.com/dnnsoftware/Dnn.Platform/security/advisories/GHSA-fpj4-9qhx-5m6m](https://github.com/dnnsoftware/Dnn.Platform/security/advisories/GHSA-fpj4-9qhx-5m6m)
- **Affected:** N/A

### [CVE-2026-42525](https://nvd.nist.gov/vuln/detail/CVE-2026-42525) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-04-29T14:16:19.557000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Jenkins Microsoft Entra ID (previously Azure AD) Plugin 666.v6060de32f87d and earlier does not restrict the redirect URL after login, allowing attackers to perform phishing attacks.
- **Affected:** N/A

### [CVE-2026-35429](https://nvd.nist.gov/vuln/detail/CVE-2026-35429) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (42nd percentile)
- **Published:** 2026-05-12T18:17:13.510000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** User interface (ui) misrepresentation of critical information in Microsoft Edge (Chromium-based) allows an unauthorized attacker to perform spoofing over a network.
- **Affected:** N/A

### [CVE-2026-40421](https://nvd.nist.gov/vuln/detail/CVE-2026-40421) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.6% chance of exploitation in 30 days (49th percentile)
- **Published:** 2026-05-12T18:17:20.320000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Files or directories accessible to external parties in Microsoft Office Word allows an unauthorized attacker to disclose information locally.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: NetApp (Total 1 | New 0 | Modified 1 | Unscored 0)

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

## Vendor: Palo Alto Networks (Total 40 | New 0 | Modified 40 | Unscored 0)

### [CVE-2026-0300](https://nvd.nist.gov/vuln/detail/CVE-2026-0300) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 41.7% chance of exploitation in 30 days (99th percentile)
- **Published:** 2026-05-06T19:16:35.730000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-05-06
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A buffer overflow vulnerability in the User-ID™ Authentication Portal (aka Captive Portal) service of Palo Alto Networks PAN-OS software allows an unauthenticated attacker to execute arbitrary code with root privileges on the PA-Series and VM-Series firewalls by sending specially crafted packets. 

The risk of this issue is greatly reduced if you secure access to the User-ID™ Authentication Portal per the  best practice guidelines https://knowledgebase.paloaltonetworks.com/KCSArticleDetail  by restricting access to only trusted internal IP addresses.

Prisma Access, Cloud NGFW and Panorama appliances are not impacted by this vulnerability.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-0300](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-0300)
- **Affected:** N/A

### [CVE-2026-0263](https://nvd.nist.gov/vuln/detail/CVE-2026-0263) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (31st percentile)
- **Published:** 2026-05-13T18:16:14.003000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A buffer overflow vulnerability in the IKEv2 processing of Palo Alto Networks PAN-OS® software allows an unauthenticated network-based attacker to execute arbitrary code with elevated privileges on the firewall, or cause a denial of service (DoS) condition.


Panorama, Cloud NGFW, and Prisma® Access are not impacted by these vulnerabilities.
- **Affected:** N/A

### [CVE-2026-0264](https://nvd.nist.gov/vuln/detail/CVE-2026-0264) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-05-13T18:16:14.283000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A buffer overflow vulnerability in the DNS proxy and DNS Server features of Palo Alto Networks PAN-OS® Software allows an unauthenticated attacker with network access to cause a denial of service (DoS) condition (all PAN-OS platforms except Cloud NGFW and Prisma Access) or potentially execute arbitrary code by sending specially crafted network traffic (PA-Series hardware only).




Panorama, Cloud NGFW, and Prisma® Access are not impacted by this vulnerability.
- **Affected:** N/A

### [CVE-2026-109618](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 100.0% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-10-21T14:17:09.357000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-26 (new in this window)
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** PHP uses longjmp() for out-of-memory (OOM) errors to exit the current context and abort handling of the request. Some contexts may not properly account for this scenario and leave request memory in an uninitialized state before performing an allocation. The subsequent request cleanup procedure may read or branch on this memory. Multiple OOM strategies can consistently trigger this condition and lead to remote code execution (RCE).
- **PoC References:**
  - [https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w)
- **Affected:** N/A

### [CVE-2026-0234](https://nvd.nist.gov/vuln/detail/CVE-2026-0234) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-13T08:16:22.367000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper verification of cryptographic signature vulnerability exists in Cortex XSOAR and Cortex XSIAM platforms during integration of Microsoft Teams that enables an unauthenticated user to access and modify protected resources.
- **Affected:** Cortex XSIAM version all
- **Affected:** Cortex XSOAR version all

### [CVE-2026-40313](https://nvd.nist.gov/vuln/detail/CVE-2026-40313) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (23rd percentile)
- **Published:** 2026-04-14T04:17:13.890000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** PraisonAI is a multi-agent teams system vulnerable to credential leakage due to actions/checkout without persist-credentials: false. This allows attackers to push malicious code, steal repository secrets, and execute a full supply chain compromise.
- **PoC References:**
  - [https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-3959-6v5q-45q2](https://github.com/MervinPraison/PraisonAI/security/advisories/GHSA-3959-6v5q-45q2)
- **Affected:** praisonai version 4.5.139 through 4.5.139

### [CVE-2026-0257](https://nvd.nist.gov/vuln/detail/CVE-2026-0257) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 95.0% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-05-13T19:17:01.040000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-05-29
- **Ransomware Use:** Known
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Authentication bypass vulnerabilities in the GlobalProtect portal and gateway of Palo Alto Networks PAN-OS® software allows the attacker to bypass security restrictions and establish an unauthorized VPN connection.

Panorama and Cloud NGFW are not impacted by these issues.
- **PoC References:**
  - [https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-0257](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-0257)
- **Affected:** N/A

### [CVE-2026-0258](https://nvd.nist.gov/vuln/detail/CVE-2026-0258) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (26th percentile)
- **Published:** 2026-05-13T19:17:01.483000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A server-side request forgery (SSRF) vulnerability in the IKEv2 implementation of Palo Alto Networks PAN-OS® software allows an unauthenticated attacker to cause the firewall to send network requests to unintended destinations or cause a denial of service (DoS) condition.



Panorama, Cloud NGFW and Prisma® Access are not impacted by these vulnerabilities.
- **Affected:** N/A

### [CVE-2026-45177](https://nvd.nist.gov/vuln/detail/CVE-2026-45177) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-06-11T19:16:41.903000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Idira Secrets Manager SaaS Edge versions prior to 1.8 exhibit improper access control within its internal authentication components. A remote, unauthenticated attacker could exploit this by submitting a specially crafted request. Under specific circumstances, this could allow the attacker to manipulate internal validation mechanisms, potentially leading to a bypass of identity verification and the unauthorized acquisition of an access token. CyberArk Security Bulletin: CA26-20
- **Affected:** N/A

### [CVE-2026-0233](https://nvd.nist.gov/vuln/detail/CVE-2026-0233) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-13T08:16:22.150000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A certificate validation vulnerability in Palo Alto Networks Autonomous Digital Experience Manager on Windows allows an unauthenticated attacker with adjacent network access to execute arbitrary code with NT AUTHORITY\SYSTEM privileges.
- **Affected:** Autonomous Digital Experience Manager version on Windows

### [CVE-2026-0259](https://nvd.nist.gov/vuln/detail/CVE-2026-0259) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-05-13T19:17:01.873000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An arbitrary File Read and Delete Vulnerability in Palo Alto Networks WildFire® WF-500 and WF-500-B appliances enables users to read sensitive information and delete arbitrary files. This vulnerability affects WF-500 and WF-500-B appliances running in the default non-FIPS configuration mode.



The WildFire Appliance (WF-500, WF-500-B) software update is now available to customers that use the WildFire Appliance (WF-500, WF-500-B) for on-premise sandboxing.



Please note that customers using the WildFire Public cloud service are NOT impacted by this vulnerability.
- **Affected:** N/A

### [CVE-2026-45171](https://nvd.nist.gov/vuln/detail/CVE-2026-45171) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (45th percentile)
- **Published:** 2026-06-11T22:16:57.140000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incomplete input validation and improperly configured folder permissions within Idira Privileged Session Manager (PSM) versions prior to 15.0.3, 14.6.3, 14.2.5, and 14.0.5, an authenticated, low-privileged user could potentially execute arbitrary code. CyberArk Security Bulletin: CA26-17 and CA26-18
- **Affected:** N/A

### [CVE-2026-45172](https://nvd.nist.gov/vuln/detail/CVE-2026-45172) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-06-11T22:16:57.320000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Due to incomplete input validation in Idira Privileged Session Manager for SSH (PSMP) versions prior to 15.0.2, 14.6.3, 14.2.5, and 14.0.6, an authenticated, low-privileged user could potentially execute arbitrary commands on the PSMP host. CyberArk Security Bulletins: CA26-17 and CA26-18
- **Affected:** N/A

### [CVE-2026-45170](https://nvd.nist.gov/vuln/detail/CVE-2026-45170) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-06-12T02:16:42.233000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Idira Vendor PAM - Self-Hosted Connector versions prior 1.1.100504 under specific conditions and configuration scenarios, TLS certificate validation may not be fully enforced. CyberArk Security Bulletin: CA26-17
- **Affected:** N/A

### [CVE-2026-0240](https://nvd.nist.gov/vuln/detail/CVE-2026-0240) (Modified)
- **CVSS Base Score:** 8.7
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-05-13T19:16:57.767000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An information disclosure vulnerability in Trust Protection Foundation enables an authenticated attacker to obtain sensitive information from the server's vault. Successful exploitation of this issue allows the attacker to impersonate any user within the environment and arbitrarily modify configuration settings.
- **Affected:** N/A

### [CVE-2026-45169](https://nvd.nist.gov/vuln/detail/CVE-2026-45169) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-06-12T05:16:32.703000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Idira Privileged Access Manager (PAM) Self-Hosted Vault versions prior to 15.0.3, 14.6.5, 14.2.7, and 14.0.8 exhibit a validation vulnerability. Under specific circumstances and configuration scenarios, processing unexpected input could potentially lead to an unexpected service termination, resulting in a localized denial of service (DoS). CyberArk Security Bulletin: CA26-17
- **Affected:** N/A

### [CVE-2026-0265](https://nvd.nist.gov/vuln/detail/CVE-2026-0265) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 1.1% chance of exploitation in 30 days (64th percentile)
- **Published:** 2026-05-13T18:16:14.693000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An authentication bypass vulnerability in Palo Alto Networks PAN-OS® software enables an unauthenticated attacker with network access to bypass authentication controls when Cloud Authentication Service (CAS) is enabled.



The risk is higher if CAS is enabled on the management interface and lower when any other login interfaces are used.

The risk of this issue is greatly reduced if you secure access to the management web interface by restricting access to only trusted internal IP addresses according to our recommended  best practice deployment guidelines https://live.paloaltonetworks.com/t5/community-blogs/tips-amp-tricks-how-to-secure-the-management-access-of-your-palo/ba-p/464431 .

This issue is applicable to PAN-OS software on PA-Series and VM-Series firewalls and on Panorama (virtual and M-Series).

Cloud NGFW and Prisma Access® are not impacted by this vulnerability.
- **Affected:** N/A

### [CVE-2026-0244](https://nvd.nist.gov/vuln/detail/CVE-2026-0244) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-05-13T19:16:58.297000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper certificate validation vulnerability in the Palo Alto Networks Prisma SD-WAN ION enables man-in-the-middle (MitM) attacker to impersonate the controller.
- **Affected:** N/A

### [CVE-2026-45178](https://nvd.nist.gov/vuln/detail/CVE-2026-45178) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-06-11T19:16:42.040000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Idira Secrets Manager Self-Hosted versions 13.8.0 and lower exhibit improper access control within internal cluster endpoints. A remote, authenticated attacker possessing standard node-level credentials could leverage these endpoints to potentially retrieve unauthorized secrets or cause a denial of service (DoS). CyberArk Security Bulletin: CA26-20
- **Affected:** N/A

### [CVE-2026-109619](https://nvd.nist.gov/vuln/detail/CVE-2026-109619) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 100.0% chance of exploitation in 30 days (100th percentile)
- **Published:** 2026-10-21T14:17:09.823000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** Yes
- **Added to KEV:** 2026-10-26 (new in this window)
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** PHP has various global state that temporarily points into request memory. In some scenarios, global state may not be correctly reset, or may be repopulated after being reset. The global state may then refer to request memory even after it has been freed. Subsequent requests may read or branch on this stale state before it is fully initialized. Multiple strategies can trigger this condition and produce remote code execution (RCE).
- **PoC References:**
  - [https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp)
- **Affected:** N/A

### [CVE-2026-0237](https://nvd.nist.gov/vuln/detail/CVE-2026-0237) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-05-13T18:16:12.990000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper protection of alternate path vulnerability in Palo Alto Networks Prisma® Browser on macOS fails to properly restrict access to an internal automation bridge. This allows a locally authenticated non-admin user to leverage an exposed communication channel to send unauthorized commands to the browser, bypassing security controls.
- **Affected:** N/A

### [CVE-2026-0236](https://nvd.nist.gov/vuln/detail/CVE-2026-0236) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-05-13T19:16:57.183000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A code injection vulnerability in Palo Alto Networks Prisma® Browser on macOS fails to properly restrict access to its AppleScript interface allowing a locally authenticated non-admin user to leverage this exposed Apple Event handler to send unauthorized commands to the browser.
- **Affected:** N/A

### [CVE-2026-0246](https://nvd.nist.gov/vuln/detail/CVE-2026-0246) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-05-13T19:16:58.603000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability with a privilege management mechanism in the Palo Alto Networks Prisma Access Agent® enables a locally authenticated non-administrative user to escalate their privileges to root on macOS and Linux or NT AUTHORITY\SYSTEM on Windows. This allows the user to execute arbitrary code and read sensitive information otherwise accessible only to privileged accounts.



The Prisma Access Agent on iOS, Android and Chrome OS are not affected.
- **Affected:** N/A

### [CVE-2026-0247](https://nvd.nist.gov/vuln/detail/CVE-2026-0247) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-05-13T19:16:58.780000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple authorization bypass vulnerabilities in the Endpoint DLP component of Prisma Access Agent® allow a local attacker to bypass authentication controls and execute privileged operations.
- **Affected:** N/A

### [CVE-2026-0251](https://nvd.nist.gov/vuln/detail/CVE-2026-0251) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-05-13T19:16:59.470000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple local privilege escalation vulnerabilities in the Palo Alto Networks GlobalProtect™ app allow a local user to escalate their privileges to NT AUTHORITY\SYSTEM on Windows and root on macOS and Linux. This enables a non-administrative user to execute arbitrary commands with administrative privileges.

The GlobalProtect app on iOS, Android, Chrome OS and GlobalProtect UWP app are not affected.
- **Affected:** N/A

### [CVE-2026-45176](https://nvd.nist.gov/vuln/detail/CVE-2026-45176) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-06-11T19:16:41.757000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Idira Endpoint Privilege Manager Agent versions prior to 26.5 exhibit improper access control within high-privileged agent components. A local, low-privileged attacker could exploit this by manipulating an internal communication mechanism or file operation. Under specific circumstances, this could potentially allow the attacker to bypass permission restrictions and execute unauthorized local actions with elevated privileges. CyberArk Security Bulletin: CA26-19
- **Affected:** N/A

### [CVE-2026-45175](https://nvd.nist.gov/vuln/detail/CVE-2026-45175) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-06-11T20:16:22.653000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Idira Endpoint Privilege Manager Agent versions prior to 26.5 exhibit improper access control within internal agent validation processes. A local attacker could potentially bypass built-in security controls or cryptographic validations. Under specific circumstances, this could allow the attacker to circumvent agent self-defense mechanisms and execute unauthorized operations. CyberArk Security Bulletin: CA26-19
- **Affected:** N/A

### [CVE-2026-0262](https://nvd.nist.gov/vuln/detail/CVE-2026-0262) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-05-13T19:17:02.603000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple denial of service vulnerabilities in Palo Alto Networks PAN-OS® software allow an unauthenticated attacker with network access to cause a denial of service (DoS) condition by sending specially crafted network traffic. 

Panorama and Cloud NGFW are not impacted by these vulnerabilities.
- **Affected:** N/A

### [CVE-2026-0261](https://nvd.nist.gov/vuln/detail/CVE-2026-0261) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 1.4% chance of exploitation in 30 days (72nd percentile)
- **Published:** 2026-05-13T19:17:02.097000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple command injection vulnerabilities in Palo Alto Networks PAN-OS® software enable an authenticated administrator to bypass system restrictions and run arbitrary commands as a root user. To be able to exploit this issue, the user must have access to the PAN-OS CLI or Web UI.



The security risk posed by this issue is significantly minimized when CLI access is restricted to a limited group of administrators and by restricting access to the management web interface to only trusted internal IP addresses according to our recommended  best practice deployment guidelines https://live.paloaltonetworks.com/t5/community-blogs/tips-amp-tricks-how-to-secure-the-management-access-of-your-palo/ba-p/464431 .



This issue is applicable to PAN-OS software on PA-Series and VM-Series firewalls and on Panorama (virtual and M-Series).



Cloud NGFW and Prisma Access® are not impacted by these vulnerabilities.
- **Affected:** N/A

### [CVE-2026-0241](https://nvd.nist.gov/vuln/detail/CVE-2026-0241) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-05-13T19:16:57.973000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incorrect Authorization vulnerabilities in Trust Protection Foundation allow attackers to bypass access controls and perform unauthorized actions on restricted resources.
- **Affected:** N/A

### [CVE-2026-0239](https://nvd.nist.gov/vuln/detail/CVE-2026-0239) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-05-13T19:16:57.573000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An information disclosure vulnerability in the Chronosphere Chronocollector enables an unauthenticated attacker with network access to the collector service to retrieve sensitive information.
- **Affected:** N/A

### [CVE-2026-0249](https://nvd.nist.gov/vuln/detail/CVE-2026-0249) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-13T19:16:59.073000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple improper certificate validation vulnerabilities in the Palo Alto Networks GlobalProtect™ app enables an attacker to intercept encrypted communications and potentially compromise the endpoint. This can enable a local non-administrative operating system user or an attacker on the same subnet to redirect traffic to an unauthorized server and facilitate the installation of malicious software.

The GlobalProtect app on Linux, Windows, iOS and GlobalProtect UWP app are not affected.
- **Affected:** N/A

### [CVE-2026-45173](https://nvd.nist.gov/vuln/detail/CVE-2026-45173) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (5th percentile)
- **Published:** 2026-06-11T22:16:57.470000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Idira Identity Browser Extension (Chrome, Firefox, and Edge builds) versions prior to 26.8.1 exhibit an origin validation flaw within its internal web-page verification routines. If an authenticated user navigates to a specially crafted webpage, this interaction could potentially allow a remote attacker to trigger unauthorized application interaction or execution parameters within the context of that authenticated browser session. CyberArk Security Bulletin: CA26-21
- **Affected:** N/A

### [CVE-2026-0242](https://nvd.nist.gov/vuln/detail/CVE-2026-0242) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-05-13T19:16:58.130000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A SQL injection vulnerability in Trust Protection Foundation allows an authenticated attacker to execute arbitrary SQL commands against the product database. Successful exploitation could allow an attacker to read sensitive data, modify database contents, and escalate privileges to gain full administrative control of the platform.
- **Affected:** N/A

### [CVE-2026-0248](https://nvd.nist.gov/vuln/detail/CVE-2026-0248) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-05-13T19:16:58.920000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper certificate validation vulnerability in the Prisma Access Agent® for Android and Chrome OS enables an attacker to perform a man-in-the-middle (MitM) attack to intercept VPN traffic. By presenting a certificate for any domain issued by a trusted Certificate Authority, the attacker can capture sensitive device information.



The Prisma Access Agent on macOS, Windows, Linux and iOS are not affected.
- **Affected:** N/A

### [CVE-2026-0245](https://nvd.nist.gov/vuln/detail/CVE-2026-0245) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-05-13T19:16:58.450000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Multiple information disclosure vulnerabilities in Prisma Access Agent® allow a local user to access sensitive configuration data and credentials.



The Prisma Access Agent on Linux, ChromeOS, Android, and iOS are not affected.
- **Affected:** N/A

### [CVE-2026-0256](https://nvd.nist.gov/vuln/detail/CVE-2026-0256) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-05-13T19:17:00.603000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A stored cross-site scripting (XSS) vulnerability in Palo Alto Networks PAN-OS® software enables a malicious authenticated administrator to store a JavaScript payload using the web interface.


This issue is applicable to PAN-OS software on PA-Series and VM-Series firewalls and on Panorama (virtual and M-Series).

Cloud NGFW and Prisma® Access are not impacted by this vulnerability.
- **Affected:** N/A

### [CVE-2026-0235](https://nvd.nist.gov/vuln/detail/CVE-2026-0235) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-13T19:16:56.960000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A race condition vulnerability in Palo Alto Networks Prisma® Browser enables a locally authenticated non-admin user to bypass certain access and data control policies.
- **Affected:** N/A

### [CVE-2026-0232](https://nvd.nist.gov/vuln/detail/CVE-2026-0232) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-04-13T08:16:20.900000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A problem with a protection mechanism in the Palo Alto Networks Cortex XDR agent on Windows allows a local Windows administrator to disable the agent. This issue may be leveraged by malware to perform malicious activity without detection.
- **Affected:** cortex_xdr_agent version 7.9, 8.3, 8.9.0, 9.0.0

### [CVE-2026-0238](https://nvd.nist.gov/vuln/detail/CVE-2026-0238) (Modified)
- **CVSS Base Score:** 3.2
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-13T19:16:57.417000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Palo Alto Networks Broker VM allows an authenticated administrator to inject arbitrary content into certain Broker VM fields.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Swift (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-28909](https://nvd.nist.gov/vuln/detail/CVE-2026-28909) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-30T23:16:20.437000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Users who connect to malicious registries with hostnames matching the bypass patterns will have their registry credentials exposed in plaintext. This issue is fixed in container version 0.12.3.
- **PoC References:**
  - [https://github.com/apple/container/security/advisories/GHSA-m5rp-xcpf-r8m7](https://github.com/apple/container/security/advisories/GHSA-m5rp-xcpf-r8m7)
- **Affected:** N/A

### [CVE-2026-30867](https://nvd.nist.gov/vuln/detail/CVE-2026-30867) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-04-02T14:16:28.407000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability exists in the packet parsing logic of CocoaMQTT that allows an attacker to remotely crash the host iOS/macOS/tvOS application.
- **PoC References:**
  - [https://github.com/emqx/CocoaMQTT/commit/010bca6f61b97d726252f61641d331a2bf82b338](https://github.com/emqx/CocoaMQTT/commit/010bca6f61b97d726252f61641d331a2bf82b338)
  - [https://github.com/emqx/CocoaMQTT/pull/659](https://github.com/emqx/CocoaMQTT/pull/659)
  - [https://github.com/emqx/CocoaMQTT/releases/tag/2.2.2](https://github.com/emqx/CocoaMQTT/releases/tag/2.2.2)
  - [https://github.com/emqx/CocoaMQTT/security/advisories/GHSA-r3fr-7m74-q7g2](https://github.com/emqx/CocoaMQTT/security/advisories/GHSA-r3fr-7m74-q7g2)
- **Affected:** cocoamqtt version through 2.2.2


[[PAGE_BREAK]]

## Vendor: VMware (Total 29 | New 0 | Modified 29 | Unscored 0)

### [CVE-2026-47846](https://nvd.nist.gov/vuln/detail/CVE-2026-47846) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-06-18T20:16:13.630000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Bitnami Cassandra container images are affected by a retained default superuser vulnerability. When a custom administrator account is configured via the CASSANDRA_USER environment variable, the container initialization script creates the new superuser account but fails to drop the built-in cassandra account in certain scenarios. This leaves the default cassandra:cassandra superuser active as an unintended access path.

Affected versions — Container image: 4.0.x prior to 4.0.20-photon-5-r7; 4.1.x prior to 4.1.11-photon-5-r7; 5.0.x prior to 5.0.8-photon-5-r4 / 5.0.8-debian-12-r3.
- **PoC References:**
  - [https://github.com/bitnami/containers/security/advisories/GHSA-8q3j-37vg-8fc2](https://github.com/bitnami/containers/security/advisories/GHSA-8q3j-37vg-8fc2)
- **Affected:** N/A

### [CVE-2026-40982](https://nvd.nist.gov/vuln/detail/CVE-2026-40982) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-05-07T04:16:24.790000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spring Cloud Config allows applications to serve arbitrary text and binary files through the spring-cloud-config-server module. A malicious user, or attacker, can send a request using a specially crafted URL that can lead to a directory traversal attack.
Spring Cloud Config 3.1.x: affected from 3.1.0 through 3.1.13 (inclusive); upgrade to 3.1.14 or greater (Enterprise Support Only). Spring Cloud Config 4.1.x: affected from 4.1.0 through 4.1.9 (inclusive); upgrade to 4.1.10 or greater (Enterprise Support Only). Spring Cloud Config 4.2.x: affected from 4.2.0 through 4.2.6 (inclusive); upgrade to 4.2.7 or greater (Enterprise Support Only). Spring Cloud Config 4.3.x: affected from 4.3.0 through 4.3.2 (inclusive); upgrade to 4.3.3 or greater. Spring Cloud Config 5.0.x: affected from 5.0.0 through 5.0.2 (inclusive); upgrade to 5.0.3 or greater.
- **Affected:** N/A

### [CVE-2026-40978](https://nvd.nist.gov/vuln/detail/CVE-2026-40978) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-04-28T09:16:16.583000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** SQL injection vulnerability in Spring AI's `CosmosDBVectorStore` allows attackers to execute arbitrary SQL queries via crafted document IDs.

Affected versions:
Spring AI: 1.0.0 - 1.0.5 (fixed in 1.0.6), 1.1.0 - 1.1.4 (fixed in 1.1.5)
- **Affected:** N/A

### [CVE-2026-40967](https://nvd.nist.gov/vuln/detail/CVE-2026-40967) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (33rd percentile)
- **Published:** 2026-04-28T07:16:03.360000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Spring AI, various FilterExpressionConverter implementations accept a filter expression object and translate them to specific vector store query languages. In several cases, keys and values are not properly escaped, leading to the ability to alter the query.

Affected versions:
Spring AI: 1.0.0 - 1.0.5 (fixed in 1.0.6), 1.1.0 - 1.1.4 (fixed in 1.1.5)
- **Affected:** N/A

### [CVE-2026-22742](https://nvd.nist.gov/vuln/detail/CVE-2026-22742) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-03-27T06:16:37.833000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spring AI's spring-ai-bedrock-converse contains a Server-Side Request Forgery (SSRF) vulnerability in BedrockProxyChatModel when processing multimodal messages that include user-supplied media URLs.
- **Affected:** spring-ai-bedrock-converse version from 1.0.0 before 1.0.5, from 1.1.0 before 1.1.4

### [CVE-2026-41713](https://nvd.nist.gov/vuln/detail/CVE-2026-41713) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-05-12T11:16:19.517000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A malicious user could craft input that is stored in conversation memory and later interpreted by the model in an unintended way. Applications using the affected advisor with user-controlled input may be susceptible to manipulation of model behavior across conversation turns.
- **Affected:** N/A

### [CVE-2026-41702](https://nvd.nist.gov/vuln/detail/CVE-2026-41702) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-05-15T07:16:18.923000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** VMware Fusion contains a TOCTOU (Time-of-check Time-of-use) vulnerability that occurs during an operation performed by a SETUID binary. A malicious actor with local non-administrative user privileges may exploit this vulnerability to escalate privileges to root on the system where Fusion is installed.
- **Affected:** N/A

### [CVE-2026-22753](https://nvd.nist.gov/vuln/detail/CVE-2026-22753) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (16th percentile)
- **Published:** 2026-04-22T06:16:04.160000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in Spring Spring Security. If an application is using securityMatchers(String) and a PathPatternRequestMatcher.Builder bean to prepend a servlet path, matching requests to that filter chain may fail and its related security components will not be exercised as intended by the application. This can lead to the authentication, authorization, and other security controls being rendered inactive on intended requests.This issue affects Spring Security: from 7.0.0 through 7.0.4.
- **Affected:** N/A

### [CVE-2026-22754](https://nvd.nist.gov/vuln/detail/CVE-2026-22754) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-04-22T06:16:04.270000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in Spring Spring Security. If an application uses <sec:intercept-url servlet-path="/servlet-path" pattern="/endpoint/**"/> to define the servlet path for computing a path matcher, then the servlet path is not included and the related authorization rules are not exercised. This can lead to an authorization bypass.This issue affects Spring Security: from 7.0.0 through 7.0.4.
- **Affected:** N/A

### [CVE-2026-22744](https://nvd.nist.gov/vuln/detail/CVE-2026-22744) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-03-27T06:16:38.120000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In RedisFilterExpressionConverter of spring-ai-redis-store, when a user-controlled string is passed as a filter value for a TAG field, stringValue() inserts the value directly into the @field:{VALUE} RediSearch TAG block without escaping characters.
- **Affected:** spring_ai version 1.0.0 through 1.0.5, 1.1.0 through 1.1.4

### [CVE-2026-40981](https://nvd.nist.gov/vuln/detail/CVE-2026-40981) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-05-07T04:16:24.607000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When using Google Secrets Manager as a backend for the Spring Cloud Config server a client can craft a request to the config server potentially exposing secrets from unintended GCP projects.
Spring Cloud Config 3.1.x: affected from 3.1.0 through 3.1.13 (inclusive); upgrade to 3.1.14 or greater (Enterprise Support Only). Spring Cloud Config 4.1.x: affected from 4.1.0 through 4.1.9 (inclusive); upgrade to 4.1.10 or greater (Enterprise Support Only). Spring Cloud Config 4.2.x: affected from 4.2.0 through 4.2.6 (inclusive); upgrade to 4.2.7 or greater (Enterprise Support Only). Spring Cloud Config 4.3.x: affected from 4.3.0 through 4.3.2 (inclusive); upgrade to 4.3.3 or greater. Spring Cloud Config 5.0.x: affected from 5.0.0 through 5.0.2 (inclusive); upgrade to 5.0.3 or greater.
- **Affected:** N/A

### [CVE-2026-41712](https://nvd.nist.gov/vuln/detail/CVE-2026-41712) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (18th percentile)
- **Published:** 2026-05-12T11:16:19.403000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spring AI's chat memory component contained a problematic default that, when not explicitly overridden, could result in unintended data exposure between users.
- **Affected:** N/A

### [CVE-2026-41002](https://nvd.nist.gov/vuln/detail/CVE-2026-41002) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-05-07T04:16:25.707000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The base directory (`spring.cloud.config.server.git.basedir`) used by the Spring Cloud Config Server to clone Git repositories to is susceptible to time-of-check-time-of-use (TOCTOU) attacks.
Spring Cloud Config 3.1.x: affected from 3.1.0 through 3.1.13 (inclusive); upgrade to 3.1.14 or greater (Enterprise Support Only). Spring Cloud Config 4.1.x: affected from 4.1.0 through 4.1.9 (inclusive); upgrade to 4.1.10 or greater (Enterprise Support Only). Spring Cloud Config 4.2.x: affected from 4.2.0 through 4.2.6 (inclusive); upgrade to 4.2.7 or greater (Enterprise Support Only). Spring Cloud Config 4.3.x: affected from 4.3.0 through 4.3.2 (inclusive); upgrade to 4.3.3 or greater. Spring Cloud Config 5.0.x: affected from 5.0.0 through 5.0.2 (inclusive); upgrade to 5.0.3 or greater.
- **Affected:** N/A

### [CVE-2026-22747](https://nvd.nist.gov/vuln/detail/CVE-2026-22747) (Modified)
- **CVSS Base Score:** 6.8
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-22T06:16:03.933000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in Spring Spring Security. SubjectX500PrincipalExtractor does not correctly handle certain malformed X.509 certificate CN values, which can lead to reading the wrong value for the username. In a carefully crafted certificate, this can lead to an attacker impersonating another user.
This issue affects Spring Security: from 7.0.0 through 7.0.4.
- **Affected:** N/A

### [CVE-2026-40980](https://nvd.nist.gov/vuln/detail/CVE-2026-40980) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-28T09:16:16.890000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Spring AI, a malicious PDF file can be crafted that triggers the allocation of unreasonable amounts of memory when handled by `ForkPDFLayoutTextStripper`.

Affected versions:
Spring AI: 1.0.0 - 1.0.5 (fixed in 1.0.6), 1.1.0 - 1.1.4 (fixed in 1.1.5)
- **Affected:** N/A

### [CVE-2026-22740](https://nvd.nist.gov/vuln/detail/CVE-2026-22740) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-04-29T12:16:18.333000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A WebFlux server application that processes multipart requests creates temp files for parts larger than 10 K. Under some circumstances, temp files may remain not deleted after the request is fully processed. This allows an attacker to consume available disk space.

Older, unsupported versions are also affected.
- **Affected:** N/A

### [CVE-2026-47833](https://nvd.nist.gov/vuln/detail/CVE-2026-47833) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-06-18T19:16:23.253000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** setupBpmLogs follows symlink for bpm.log open and chown — container-to-host privilege escalation via /etc/shadow. A compromised process inside a bpm container can cause root to chown an arbitrary host file to vcap and append bpm JSON log lines to it. The chown alone lets the attacker take ownership of /etc/shadow and read every password hash on the host via the read-only /etc bind mount. This is a container-to-host confidentiality break affecting every bpm-managed job.

Affected versions: bpm-release, all versions prior to v1.4.30.
- **Affected:** N/A

### [CVE-2026-40966](https://nvd.nist.gov/vuln/detail/CVE-2026-40966) (Modified)
- **CVSS Base Score:** 5.9
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-28T08:16:01.283000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In Spring AI, an attacker can bypass conversation isolation and exfiltrate sensitive memory from other users’ chat histories, including secrets and credentials, by injecting filter logic through conversationId. Only applications that use VectorStoreChatMemoryAdvisor and pass user-supplied input as a conversationId are affected.
- **Affected:** N/A

### [CVE-2026-41009](https://nvd.nist.gov/vuln/detail/CVE-2026-41009) (Modified)
- **CVSS Base Score:** 5.8
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-27T08:16:43.647000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When the director sends a long-running request (e.g. compile_package), the agent's reply JSON is consumed by AgentClient. inject_compile_log (line 332-339) reads response['value']['result']['compile_log_id'] and format_exception (line 318-325) reads exception['blobstore_id']; both pass the agent-supplied string unmodified to download_and_delete_blob(blob_id) (line 344-349), which calls @resource_manager.get_resource(blob_id) and, in an ensure block, @resource_manager.delete_resource(blob_id). Api::ResourceManager forwards the id straight to blobstore.get(id) / blobstore.delete(id). When the director is configured with the local blobstore provider, Blobstore::LocalClient#object_file_path(oid) is File.join(@blobstore_path, oid) (local_client.rb:54-56) with no normalisation, so oid = "../../jobs/director/config/director.yml" resolves outside the blobstore root.

Affected versions:
BOSH Director: All versions prior to v282.1.12
- **Affected:** N/A

### [CVE-2026-22748](https://nvd.nist.gov/vuln/detail/CVE-2026-22748) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-22T06:16:04.040000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in Spring Spring Security. When an application configures JWT decoding with NimbusJwtDecoder  or NimbusReactiveJwtDecoder, it must configure an OAuth2TokenValidator<Jwt> separately, for example by calling setJwtValidator.This issue affects Spring Security: from 6.3.0 through 6.3.14, from 6.4.0 through 6.4.14, from 6.5.0 through 6.5.9, from 7.0.0 through 7.0.4.
- **Affected:** N/A

### [CVE-2026-22745](https://nvd.nist.gov/vuln/detail/CVE-2026-22745) (Modified)
- **CVSS Base Score:** 5.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-04-29T12:16:18.620000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spring MVC and WebFlux applications are vulnerable to Denial of Service attacks when resolving static resources.


More precisely, an application can be vulnerable when all the following are true:

  *  the application is using Spring MVC or Spring WebFlux
  *  the application is serving static resources from the file system
  *  the application is running on a Windows platform


When all the conditions above are met, the attacker can send malicious requests that are slow to resolve and that can keep HTTP connections in use. This can cause a Denial of Service on the application.
- **Affected:** N/A

### [CVE-2026-22726](https://nvd.nist.gov/vuln/detail/CVE-2026-22726) (Modified)
- **CVSS Base Score:** 5.0
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-05-01T00:16:23.650000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Route Services can be leveraged to send app traffic to network destinations outside of an app's configured egress rules. As a result, a malicious developer with access to Cloudfoundry could configure a route-service that would allow it to send requests to HTTP services on internal networks reachable by the Gorouter, which may not have previously had direct access from outside networks, or from the application.
Routing release: affected from v0.118.0 through v0.371.0 (inclusive); upgrade to v0.372.0 or greater. CF Deployment: affected from v0.0.2 through v54.14.0 (inclusive); upgrade to v55.0.0 or greater (includes routing_release v0.372.0).
- **Affected:** N/A

### [CVE-2026-40970](https://nvd.nist.gov/vuln/detail/CVE-2026-40970) (Modified)
- **CVSS Base Score:** 5.0
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-04-27T19:16:52.967000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When configured to use an SSL bundle, Spring Boot's Elasticsearch auto-configuration does not perform hostname verification when connecting to the Elasticsearch server.

Affected: Spring Boot 4.0.0–4.0.5; upgrade to 4.0.6 or later per vendor advisory.
- **Affected:** N/A

### [CVE-2026-41704](https://nvd.nist.gov/vuln/detail/CVE-2026-41704) (Modified)
- **CVSS Base Score:** 5.0
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-05-27T08:16:43.843000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** AgentClient#handle_method (lines 264-303) processes every NATS reply. It calls inject_compile_log (line 273) on every response, which reads response['value']['result']['compile_log_id'] (line 332-338) and passes it to download_and_delete_blob. Separately, any response containing 'exception' goes through format_exception (lines 308-325), which reads exception['blobstore_id'] and also calls download_and_delete_blob. That helper (lines 344-349) calls ResourceManager#get_resource(blob_id) and, in an ensure block, ResourceManager#delete_resource(blob_id). ResourceManager (resource_manager.rb:62-70) calls blobstore.delete(id) on the single shared Director blobstore with no UUID-format check, no ownership check, and no namespace prefix.

Affected versions:
BOSH Director: All versions prior to v282.1.12
- **Affected:** N/A

### [CVE-2026-22751](https://nvd.nist.gov/vuln/detail/CVE-2026-22751) (Modified)
- **CVSS Base Score:** 4.8
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-04-21T19:16:16.550000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in Spring Spring Security. Applications that explicitly configure One-Time Token login with JdbcOneTimeTokenService are vulnerable to a Time-of-check Time-of-use (TOCTOU) race condition. This issue affects Spring Security: from 6.4.0 through 6.4.15, from 6.5.0 through 6.5.9, from 7.0.0 through 7.0.4.
- **Affected:** N/A

### [CVE-2026-41004](https://nvd.nist.gov/vuln/detail/CVE-2026-41004) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-05-07T04:16:25.863000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When enabling trace logging in Spring Cloud Config Server sensitive information was placed in plain text in the logs.
Spring Cloud Config 3.1.x: affected from 3.1.0 through 3.1.13 (inclusive); upgrade to 3.1.14 or greater (Enterprise Support Only). Spring Cloud Config 4.1.x: affected from 4.1.0 through 4.1.9 (inclusive); upgrade to 4.1.10 or greater (Enterprise Support Only). Spring Cloud Config 4.2.x: affected from 4.2.0 through 4.2.6 (inclusive); upgrade to 4.2.7 or greater (Enterprise Support Only). Spring Cloud Config 4.3.x: affected from 4.3.0 through 4.3.2 (inclusive); upgrade to 4.3.3 or greater. Spring Cloud Config 5.0.x: affected from 5.0.0 through 5.0.2 (inclusive); upgrade to 5.0.3 or greater.
- **Affected:** N/A

### [CVE-2026-40968](https://nvd.nist.gov/vuln/detail/CVE-2026-40968) (Modified)
- **CVSS Base Score:** 4.2
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-28T15:16:30.400000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When an authenticated user is denied access to a gRPC method, their authenticated identity remains bound to the gRPC worker thread and can be inherited by a subsequent unauthenticated request on the same thread. This may allow the subsequent user to gain escalated permissions.

Affected versions:
Spring gRPC: 1.0.0 - 1.0.2 (fixed in 1.0.3). Older, unsupported versions are also affected.
- **Affected:** N/A

### [CVE-2026-22746](https://nvd.nist.gov/vuln/detail/CVE-2026-22746) (Modified)
- **CVSS Base Score:** 3.7
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-04-22T06:16:02.780000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Vulnerability in Spring Spring Security. If an application is using the UserDetails#isEnabled, #isAccountNonExpired, or #isAccountNonLocked user attributes, to enable, expire, or lock users, then DaoAuthenticationProvider's timing attack defense can be bypassed for users who are disabled, expired, or locked.This issue affects Spring Security: from 5.7.0 through 5.7.22, from 5.8.0 through 5.8.24, from 6.3.0 through 6.3.15, from 6.5.0 through 6.5.9, from 7.0.0 through 7.0.4.
- **Affected:** N/A

### [CVE-2026-22741](https://nvd.nist.gov/vuln/detail/CVE-2026-22741) (Modified)
- **CVSS Base Score:** 3.1
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-29T12:16:18.487000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spring MVC and WebFlux applications are vulnerable to cache poisoning when resolving static resources.


More precisely, an application can be vulnerable when all the following are true:

  *  the application is using Spring MVC or Spring WebFlux
  *  the application is configuring the  resource chain support https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-config/static-resources.html#page-title  with caching enabled
  *  the application adds support for encoded resources resolution
  *  the resource cache must be empty when the attacker has access to the application


When all the conditions above are met, the attacker can send malicious requests and poison the resource cache with resources using the wrong encoding. This can cause a denial of service by breaking the front-end application for clients.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: Zoom (Total 7 | New 0 | Modified 7 | Unscored 0)

### [CVE-2026-53408](https://nvd.nist.gov/vuln/detail/CVE-2026-53408) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (11th percentile)
- **Published:** 2026-06-12T19:16:30.093000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper Authorization in Handler for Custom URL Scheme in Zoom Workplace before version 7.0.4 for Android and before 7.0.3 for iOS may allow an unauthenticated user to conduct an escalation of privilege via network access.
- **Affected:** N/A

### [CVE-2026-30905](https://nvd.nist.gov/vuln/detail/CVE-2026-30905) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-05-13T19:17:05.367000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** External Control of File Name or Path in the Zoom Workplace VDI Plugin Windows Universal Installer before version 6.6.11 may allow an authenticated user to conduct an escalation of privilege via local access.
- **Affected:** N/A

### [CVE-2026-30906](https://nvd.nist.gov/vuln/detail/CVE-2026-30906) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-05-13T19:17:05.540000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Untrusted search path in the installer for Zoom Rooms for Windows before version 7.0.0 may allow an authenticated user to enable an escalation of privilege via local access.
- **Affected:** N/A

### [CVE-2026-53406](https://nvd.nist.gov/vuln/detail/CVE-2026-53406) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-06-12T18:16:35.457000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Insufficient Verification of Data Authenticity in Remote Control for Zoom Contact Center for Windows before version 7.0.0 may allow an authenticated user to enable an escalation of privilege via local access.
- **Affected:** N/A

### [CVE-2026-91792](https://nvd.nist.gov/vuln/detail/CVE-2026-91792) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-09-23T07:51:21.838000+00:00
- **Last Modified:** 2026-09-23T14:47:31.412000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** When processing a specially crafted PDF, Foxit PDF Editor/Reader may perform reentrant zoom and layout operations through page- and annotation-related JavaScript actions. This can cause the application to access page objects after they have been released, resulting in a use-after-free condition and an application crash.
- **Affected:** N/A

### [CVE-2026-116516](https://nvd.nist.gov/vuln/detail/CVE-2026-116516) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-10-26T14:16:37.813000+00:00
- **Last Modified:** 2026-10-26T16:50:49.857000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Mattermost versions <=11.9, 11.1.9, 11.5.8, 11.10.7.0 fail to validate Zoom chat line length before slicing, allowing an authenticated attacker to crash the Agents plugin via summarizing a Zoom chat transcription containing short continuation lines.
- **Affected:** Mattermost version <=11.9, 11.1.9, 11.5.8, 11.10.7.0

### [CVE-2026-30904](https://nvd.nist.gov/vuln/detail/CVE-2026-30904) (Modified)
- **CVSS Base Score:** 1.8
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (4th percentile)
- **Published:** 2026-05-13T19:17:05.210000+00:00
- **Last Modified:** 2026-10-26T17:10:03.270000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Protection Mechanism Failure in Zoom Workplace for iOS before version 7.0.0 may allow an authenticated user to conduct a disclosure of information via physical access.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: canonical (Total 30 | New 4 | Modified 26 | Unscored 1)

### [CVE-2026-106069](https://nvd.nist.gov/vuln/detail/CVE-2026-106069)
- **CVSS Base Score:** 7.4
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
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
- **EPSS:** 0.5% chance of exploitation in 30 days (46th percentile)
- **Published:** 2026-10-23T16:15:05.783000+00:00
- **Last Modified:** 2026-10-23T16:15:05.783000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw in Node.js TLS hostname verification allows a certificate with only a DNS SAN to authenticate an IP endpoint when the client connects using a non-canonical IPv4 spelling, such as `0177.0.0.1`, `0x7f.0.0.1`, `2130706433` or `127.1`.

`tls.checkServerIdentity()` did not classify these hosts as IP addresses, but normalized them to their canonical form and matched the result against the certificate DNS names. A certificate containing `DNS:127.0.0.1` and no `IP Address:127.0.0.1` SAN was therefore accepted, while the same certificate is correctly rejected for `127.0.0.1`. Exploitation requires a certificate with a numeric DNS SAN issued by a CA trusted by the client, and a platform resolver that accepts these spellings, such as glibc.

This vulnerability affects Node.js **26.x**, **24.x**, and **22.x**.
- **Affected:** N/A

### [CVE-2026-65632](https://nvd.nist.gov/vuln/detail/CVE-2026-65632)
- **CVSS Base Score:** 5.1
- **Severity:** MEDIUM
- **Published:** 2026-10-26T20:17:59.170000+00:00
- **Last Modified:** 2026-10-26T20:17:59.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The jose library accepts ECDSA JWS signatures of a non-canonical length, allowing an attacker to prepend leading zero bytes to each of the R and S halves, producing longer signatures that still verify against the same key.
- **PoC References:**
  - [https://github.com/potatosalad/erlang-jose/commit/72ce1866622b9329347dc52a94173ac0317bc9cf](https://github.com/potatosalad/erlang-jose/commit/72ce1866622b9329347dc52a94173ac0317bc9cf)
  - [https://github.com/potatosalad/erlang-jose/commit/a7746ecd4950f85a393136e449a91dac62b5c429](https://github.com/potatosalad/erlang-jose/commit/a7746ecd4950f85a393136e449a91dac62b5c429)
  - [https://github.com/potatosalad/erlang-jose/security/advisories/GHSA-44hw-rpw9-mwg4](https://github.com/potatosalad/erlang-jose/security/advisories/GHSA-44hw-rpw9-mwg4)
- **Affected:** jose version from 1.0.0 before 1.11.13

### [CVE-2026-99093](https://nvd.nist.gov/vuln/detail/CVE-2026-99093)
- **CVSS Base Score:** N/A
- **Severity:** N/A
- **Published:** 2026-10-26T15:16:48.253000+00:00
- **Last Modified:** 2026-10-26T15:16:48.253000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the Linux kernel has been resolved. The issue occurs when booting with a boot-time function tracer and a filter, causing a general protection fault.
- **Affected:** Linux kernel version 7.3-rc4

### [CVE-2026-4370](https://nvd.nist.gov/vuln/detail/CVE-2026-4370) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (32nd percentile)
- **Published:** 2026-04-01T09:16:17.717000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability was identified in Juju from version 3.2.0 until 3.6.19 and from version 4.0 until 4.0.4, where the internal Dqlite database cluster fails to perform proper TLS client and server authentication.
- **PoC References:**
  - [https://github.com/juju/juju/security/advisories/GHSA-gvrj-cjch-728p](https://github.com/juju/juju/security/advisories/GHSA-gvrj-cjch-728p)
- **Affected:** juju version 3.2.0 through 3.6.19, 4.0 through 4.0.4

### [CVE-2026-40453](https://nvd.nist.gov/vuln/detail/CVE-2026-40453) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 2.1% chance of exploitation in 30 days (82nd percentile)
- **Published:** 2026-04-27T09:16:01.493000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** The fix for CVE-2025-27636 added setLowerCase(true) to HttpHeaderFilterStrategy so that case-variant header names such as 'CAmelExecCommandExecutable' are filtered out alongside 'CamelExecCommandExecutable'. The same setLowerCase(true) call was not applied to five non-HTTP HeaderFilterStrategy implementations: JmsHeaderFilterStrategy and ClassicJmsHeaderFilterStrategy in camel-jms, SjmsHeaderFilterStrategy in camel-sjms, CoAPHeaderFilterStrategy in camel-coap, and GooglePubsubHeaderFilterStrategy in camel-google-pubsub. Because those strategies use case-sensitive String.startsWith('Camel'/'camel') filtering while the Camel Exchange stores headers in a case-insensitive map, an attacker with JMS (or equivalent) producer access to the broker consumed by a Camel route can inject case-variant Camel internal headers, which are then resolved by downstream components such as camel-exec and camel-file using their canonical casing. This enables remote code execution and arbitrary file write on routes that forward JMS messages to header-driven components.

This issue affects Apache Camel: from 3.0.0 before 4.14.6, from 4.15.0 before 4.18.2, from 4.19.0 before 4.20.0.

Users are recommended to upgrade to version 4.20.0, which fixes the issue. If users are on the 4.14.x LTS releases stream, then they are suggested to upgrade to 4.14.6. If users are on the 4.18.x releases stream, then they are suggested to upgrade to 4.18.2.
- **Affected:** N/A

### [CVE-2026-5412](https://nvd.nist.gov/vuln/detail/CVE-2026-5412) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-04-10T13:16:45.780000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An authorization issue exists in the Controller facade of Juju versions prior to 2.9.57 and 3.6.21, allowing a low-privileged user to access sensitive credentials.
- **PoC References:**
  - [https://github.com/juju/juju/pull/22205](https://github.com/juju/juju/pull/22205)
  - [https://github.com/juju/juju/pull/22206](https://github.com/juju/juju/pull/22206)
  - [https://github.com/juju/juju/security/advisories/GHSA-w5fq-8965-c969](https://github.com/juju/juju/security/advisories/GHSA-w5fq-8965-c969)
- **Affected:** juju version prior to 2.9.57 and 3.6.21

### [CVE-2026-44257](https://nvd.nist.gov/vuln/detail/CVE-2026-44257) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-05-12T22:16:35.840000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** efw4.X is an Enterprise Framework for Web. Prior to 4.08.010, efw.file.FileManager.unZip writes zip entries to disk using new File(baseDir, zipEntry.getName()) with no canonical-path check. An entry name such as ../../../pwned.jsp escapes the intended extraction directory and lands anywhere the Tomcat process can write — including the servlet context root. Combined with the framework's multipart /uploadServlet and an event that calls file.saveUploadFiles + FileManager.unZip, a remote attacker with no credentials drops a JSP webshell and executes arbitrary commands as the Tomcat user. This vulnerability is fixed in 4.08.010.
- **PoC References:**
  - [https://github.com/efwGrp/efw4.X/security/advisories/GHSA-q7jx-7x5r-r9f6](https://github.com/efwGrp/efw4.X/security/advisories/GHSA-q7jx-7x5r-r9f6)
- **Affected:** N/A

### [CVE-2026-34177](https://nvd.nist.gov/vuln/detail/CVE-2026-34177) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (30th percentile)
- **Published:** 2026-04-09T10:16:21.653000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD versions 4.12 through 6.7 contain an incomplete denylist in isVMLowLevelOptionForbidden (lxd/project/limits/permissions.go), which omits raw.apparmor and raw.qemu.conf from the set of keys blocked under the restricted.virtual-machines.lowlevel=block project restriction.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17909](https://github.com/canonical/lxd/pull/17909)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-fm2x-c5qw-4h6f](https://github.com/canonical/lxd/security/advisories/GHSA-fm2x-c5qw-4h6f)
- **Affected:** lxd version 4.12 through 6.7

### [CVE-2026-34178](https://nvd.nist.gov/vuln/detail/CVE-2026-34178) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-09T10:16:21.820000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical LXD before 6.8 allows an authenticated remote attacker to bypass project restriction enforcement and allow full host compromise.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17921](https://github.com/canonical/lxd/pull/17921)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-q96j-3fmm-7fv4](https://github.com/canonical/lxd/security/advisories/GHSA-q96j-3fmm-7fv4)
- **Affected:** lxd version before 6.8

### [CVE-2026-34179](https://nvd.nist.gov/vuln/detail/CVE-2026-34179) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-04-09T10:16:21.963000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** In Canonical LXD versions 4.12 through 6.7, the doCertificateUpdate function in lxd/certificates.go does not validate the Type field when handling PUT/PATCH requests to /1.0/certificates/{fingerprint} for restricted TLS certificate users, allowing a remote authenticated attacker to escalate privileges to cluster admin.
- **PoC References:**
  - [https://github.com/canonical/lxd/pull/17936](https://github.com/canonical/lxd/pull/17936)
  - [https://github.com/canonical/lxd/security/advisories/GHSA-c3h3-89qf-jqm5](https://github.com/canonical/lxd/security/advisories/GHSA-c3h3-89qf-jqm5)
- **Affected:** lxd version 4.12 through 6.7

### [CVE-2026-41583](https://nvd.nist.gov/vuln/detail/CVE-2026-41583) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-05-08T15:16:41.070000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** ZEBRA is a Zcash node written entirely in Rust. Prior to zebrad version 4.3.1 and prior to zebra-script version 5.0.2, after a refactoring, Zebra failed to validate a consensus rule that restricted the possible values of sighash hash types for V5 transactions which were enabled in the NU5 network upgrade. Zebra nodes could thus accept and eventually mine a block that would be considered invalid by zcashd nodes, creating a consensus split between Zebra and zcashd nodes. In a similar vein, for V4 transactions, Zebra mistakenly used the "canonical" hash type when computing the sighash while zcashd (correctly per the spec) uses the raw value, which could also crate a consensus split. This issue has been patched in zebrad version 4.3.1 and zebra-script version 5.0.2.
- **PoC References:**
  - [https://github.com/ZcashFoundation/zebra/security/advisories/GHSA-8m29-fpq5-89jj](https://github.com/ZcashFoundation/zebra/security/advisories/GHSA-8m29-fpq5-89jj)
- **Affected:** N/A

### [CVE-2026-42790](https://nvd.nist.gov/vuln/detail/CVE-2026-42790) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-05-27T17:16:36.030000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper Certificate Validation vulnerability in Erlang OTP public_key (pubkey_cert and public_key modules) allows a DNS nameConstraints bypass via subject CommonName fallback in TLS hostname verification.

Two flaws combine to allow a subordinate CA whose DNS nameConstraints are restricted (e.g. permitted;DNS:allowed.example.com) to issue a leaf certificate that an OTP TLS client accepts as a valid identity for an out-of-scope hostname (e.g. victim.example.com):

First, pubkey_cert:validate_names/6 in lib/public_key/src/pubkey_cert.erl only checks SAN DNS entries against nameConstraints. Per RFC 5280, a permitted DNS subtree only restricts certificates that contain a DNS-typed name. A leaf with no subjectAltName therefore trivially satisfies any permitted;DNS:... constraint regardless of its subject commonName.

Second, public_key:pkix_verify_hostname/3 in lib/public_key/src/public_key.erl falls back to the subject commonName when no subjectAltName is present, extracting id-at-commonName attributes as presented IDs and matching them against the reference hostname. The strict pkix_verify_hostname_match_fun(https) matcher does not suppress this fallback.

The result is that path validation accepts a CN-only leaf under a DNS-constrained intermediate (no SAN means the nameConstraints are not triggered), and hostname verification then accepts it via the CN fallback. The bypass is reachable from stock ssl:connect with verify_peer, a trusted CA, SNI, and the canonical strict https hostname matcher.

This issue affects OTP from OTP 19.3 before OTP 29.0.1, OTP 28.5.0.1, OTP 27.3.4.12 and OTP 26.2.5.21, corresponding to public_key from 1.4 before 1.21.1, 1.20.3.1, 1.17.1.3 and 1.15.1.7.
- **PoC References:**
  - [https://github.com/erlang/otp/commit/0769050c69d73762672b0db1347b6993a5b31759](https://github.com/erlang/otp/commit/0769050c69d73762672b0db1347b6993a5b31759)
  - [https://github.com/erlang/otp/commit/21abed64eb2026b5f82f432709e4e932f9be389a](https://github.com/erlang/otp/commit/21abed64eb2026b5f82f432709e4e932f9be389a)
  - [https://github.com/erlang/otp/commit/fb67c6d1836f51105a96d8b769e71e4215a79457](https://github.com/erlang/otp/commit/fb67c6d1836f51105a96d8b769e71e4215a79457)
  - [https://github.com/erlang/otp/security/advisories/GHSA-22cw-4ph4-6447](https://github.com/erlang/otp/security/advisories/GHSA-22cw-4ph4-6447)
- **Affected:** N/A

### [CVE-2026-63884](https://nvd.nist.gov/vuln/detail/CVE-2026-63884) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-07-19T16:17:05.463000+00:00
- **Last Modified:** 2026-10-26T20:14:08.547000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** In the Linux kernel, the following vulnerability has been resolved:

drm/i915: Fix potential UAF in TTM object purge

TLDR: The bo->ttm object might be changed by calling ttm_bo_validate(),
      move casting it to an i915_tt object later to actually get the right
      pointer.

A user reported hitting the following bug under heavy use on DG2:

[26620.095550] Oops: general protection fault, probably for non-canonical address 0xa56b6b6b6b6b6b8b: 0000 1 SMP NOPTI
[26620.095556] CPU: 2 UID: 0 PID: 631 Comm: Xorg Not tainted 6.18.8 #1 PREEMPT(lazy)
[26620.095558] Hardware name: ASRock B850M Steel Legend WiFi/B850M Steel Legend WiFi, BIOS 3.50 09/18/2025
[26620.095559] RIP: 0010:i915_ttm_purge+0x84/0x100 [i915]
[26620.095604] Code: 00 00 00 48 8d 54 24 10 48 89 e6 48 89 fb e8 83 aa ae ff 85 c0 75 6f 48 83 bb a8 01 00 00 00 74 2c 48 8b 45 78 48 85 c0 74 23 <48> 8b 78 20 48 c7 c2 ff ff ff ff 31 f6 e8 7a 73 e3 e0 48 8b 7d 78
[26620.095605] RSP: 0018:ffffc90005fd7430 EFLAGS: 00010282
[26620.095607] RAX: a56b6b6b6b6b6b6b RBX: ffff8881f46c3dc0 RCX: 0000000000000000
[26620.095608] RDX: 0000000000000000 RSI: 0000000000000246 RDI: 00000000ffffffff
[26620.095609] RBP: ffff888289610f00 R08: 0000000000000001 R09: ffff88823b022000
[26620.095609] R10: ffff888103029b28 R11: ffff8881fc7f3800 R12: ffff88810b6150d0
[26620.095609] R13: ffff888289610f00 R14: 0000000000000000 R15: ffff8881f46c3dc0
[26620.095610] FS: 00007f1004d86900(0000) GS:ffff88901c858000(0000) knlGS:0000000000000000
[26620.095611] CS: 0010 DS: 0000 ES: 0000 CR0: 0000000080050033
[26620.095611] CR2: 00007f0fdf489000 CR3: 000000035b0c1000 CR4: 0000000000750ef0
[26620.095612] PKRU: 55555554
[26620.095612] Call Trace:
[26620.095615] <TASK>
[26620.095615] i915_ttm_move+0x2b9/0x420 [i915]
[26620.095642] ? ttm_tt_init+0x65/0x80 [ttm]
[26620.095644] ? i915_ttm_tt_create+0xc6/0x150 [i915]
[26620.095667] ttm_bo_handle_move_mem+0xb6/0x160 [ttm]
[26620.095669] ttm_bo_evict+0x100/0x150 [ttm]
[26620.095671] ? preempt_count_add+0x64/0xa0
[26620.095673] ? _raw_spin_lock+0xe/0x30
[26620.095675] ? _raw_spin_unlock+0xd/0x30
[26620.095675] ? i915_gem_object_evictable+0xb7/0xd0 [i915]
[26620.095704] ttm_bo_evict_cb+0x6e/0xd0 [ttm]
[26620.095705] ttm_lru_walk_for_evict+0xa6/0x200 [ttm]
[26620.095708] ttm_bo_alloc_resource+0x185/0x4f0 [ttm]
[26620.095709] ? init_object+0x62/0xd0
[26620.095712] ttm_bo_validate+0x7a/0x180 [ttm]
[26620.095713] ? _raw_spin_unlock_irqrestore+0x16/0x30
[26620.095714] __i915_ttm_get_pages+0xb0/0x170 [i915]
[26620.095737] i915_ttm_get_pages+0x9f/0x150 [i915]
[26620.095759] ? i915_gem_do_execbuffer+0xedc/0x2b40 [i915]
[26620.095786] ? alloc_debug_processing+0xd0/0x100
[26620.095787] ? _raw_spin_unlock_irqrestore+0x16/0x30
[26620.095788] ? i915_vma_instance+0xa0/0x4e0 [i915]
[26620.095822] __i915_gem_object_get_pages+0x2f/0x40 [i915]
[26620.095848] i915_vma_pin_ww+0x706/0x980 [i915]
[26620.095875] ? i915_gem_do_execbuffer+0xedc/0x2b40 [i915]
[26620.095904] eb_validate_vmas+0x170/0xa00 [i915]
[26620.095930] i915_gem_do_execbuffer+0x1201/0x2b40 [i915]
[26620.095953] ? alloc_debug_processing+0xd0/0x100
[26620.095954] ? _raw_spin_unlock_irqrestore+0x16/0x30
[26620.095955] ? i915_gem_execbuffer2_ioctl+0xc9/0x240 [i915]
[26620.095977] ? __wake_up_sync_key+0x32/0x50
[26620.095979] ? i915_gem_execbuffer2_ioctl+0xc9/0x240 [i915]
[26620.096001] ? __slab_alloc.isra.0+0x67/0xc0
[26620.096003] i915_gem_execbuffer2_ioctl+0x11a/0x240 [i915]

Results from decode_stacktrace.sh pointed to dereference of a file pointer
field of a i915 TTM page vector container associated with an object being
purged on eviction.  That path is taken when the object is marked as no
longer needed.

Code analysis revealed a possibility of the i915 TTM page vector container
being replaced with a new instance inside a function that purges content
of the object, should it be still busy.  That function is called,
indirectly via a more general function that changes the object's placement
and caching policy,
---truncated---
- **Affected:** N/A

### [CVE-2026-47331](https://nvd.nist.gov/vuln/detail/CVE-2026-47331) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-28T19:16:41.757000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8 contains AppArmor SAUCE patches which fail to acquire a lock when modifying a linked list. An unprivileged local user could trigger the race condition that can lead to a use-after-free (UAF) and, theoretically, arbitrary code execution.
- **Affected:** N/A

### [CVE-2026-47333](https://nvd.nist.gov/vuln/detail/CVE-2026-47333) (Modified)
- **CVSS Base Score:** 7.8
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-28T19:16:42.073000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8, 6.17 and 7.0 contain AppArmor SAUCE patches which can potentially incorrectly compute the size of an internal buffer, leading to a heap memory out-of-bounds read in notification handling code. The bug can be triggered by an unprivileged local user and can result in invalid data being processed by the AppArmor DFA policy engine.
- **Affected:** N/A

### [CVE-2026-33895](https://nvd.nist.gov/vuln/detail/CVE-2026-33895) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-03-27T21:17:26.157000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to version 1.4.0, Ed25519 signature verification accepts forged non-canonical signatures where the scalar S is not reduced modulo the group order. This class of signature malleability has been exploited in practice to bypass authentication and authorization logic.
- **PoC References:**
  - [https://github.com/digitalbazaar/forge/commit/bdecf11571c9f1a487cc0fe72fe78ff6dfa96b85](https://github.com/digitalbazaar/forge/commit/bdecf11571c9f1a487cc0fe72fe78ff6dfa96b85)
  - [https://github.com/digitalbazaar/forge/security/advisories/GHSA-q67f-28xg-22rw](https://github.com/digitalbazaar/forge/security/advisories/GHSA-q67f-28xg-22rw)
- **Affected:** forge version prior to 1.4.0

### [CVE-2026-46366](https://nvd.nist.gov/vuln/detail/CVE-2026-46366) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-05-15T19:17:03.973000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** phpMyFAQ before 4.1.2 contains an information disclosure vulnerability in the getIdFromSolutionId() method that lacks permission filtering, allowing unauthenticated attackers to enumerate restricted FAQ entries and read their titles via the /solution_id_{id}.html endpoint. Attackers can sequentially iterate solution IDs to discover all FAQs including those restricted to specific users or groups, leaking sensitive metadata through redirect Location headers and page canonical links.
- **PoC References:**
  - [https://github.com/thorsten/phpMyFAQ/security/advisories/GHSA-99qv-g4x9-mgc3](https://github.com/thorsten/phpMyFAQ/security/advisories/GHSA-99qv-g4x9-mgc3)
- **Affected:** N/A

### [CVE-2026-6970](https://nvd.nist.gov/vuln/detail/CVE-2026-6970) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-04-27T16:16:46.300000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** authd prior to version 0.6.4 contains a logic error in primary group ID assignment that can lead to local privilege escalation. When a user's primary group ID (GID) differs from their UID, either because the account was created with authd prior to version 0.5.4 or because the primary group was manually changed via the `authctl group set-gid` command, and the user's identity provider record is updated, authd incorrectly resets the user's primary group ID to their UID upon next login. This causes newly created files and directories to be owned by the wrong group, causing denial of service issues, and potentially granting unintended access to other local users and allowing local privilege escalation.
- **PoC References:**
  - [https://github.com/canonical/authd/commit/154b428305cb1a7a19c897626fefd09d6dde8b9f](https://github.com/canonical/authd/commit/154b428305cb1a7a19c897626fefd09d6dde8b9f)
  - [https://github.com/canonical/authd/security/advisories/GHSA-fg3j-5w9g-hmg7](https://github.com/canonical/authd/security/advisories/GHSA-fg3j-5w9g-hmg7)
- **Affected:** N/A

### [CVE-2026-42261](https://nvd.nist.gov/vuln/detail/CVE-2026-42261) (Modified)
- **CVSS Base Score:** 7.1
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-05-08T04:16:20.107000+00:00
- **Last Modified:** 2026-10-26T20:10:00.160000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** PromptHub is an all-in-one AI toolbox for prompt, skill, and agent management. From version 0.4.9 to before version 0.5.4, apps/web/src/routes/skills.ts exposes an authenticated endpoint POST /api/skills/fetch-remote that fetches a user-supplied URL server-side and reflects the response body (up to 5 MB) back to the caller. The SSRF protection in apps/web/src/utils/remote-http.ts (isPrivateIPv6) attempts to block private/loopback destinations, but multiple alternate-but-valid IPv6 representations bypass the check. The bypasses reach any IPv4 address (loopback, RFC1918, link-local) via IPv4-mapped IPv6 in hex form, and the canonical ::1 via any representation that isn't the literal string "::1". Any authenticated user (role: user or admin) can trigger the SSRF. On deployments configured with ALLOW_REGISTRATION=true — a supported and documented configuration — this means any internet user who can register. This issue has been patched in version 0.5.4.
- **PoC References:**
  - [https://github.com/legeling/PromptHub/releases/tag/v0.5.4](https://github.com/legeling/PromptHub/releases/tag/v0.5.4)
  - [https://github.com/legeling/PromptHub/security/advisories/GHSA-9fhh-fjfg-5mr6](https://github.com/legeling/PromptHub/security/advisories/GHSA-9fhh-fjfg-5mr6)
- **Affected:** N/A

### [CVE-2026-115923](https://nvd.nist.gov/vuln/detail/CVE-2026-115923) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **Published:** 2026-10-26T18:17:40.360000+00:00
- **Last Modified:** 2026-10-26T18:39:42.503000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An authenticated user with catalog.location.create permission can use percent-encoded path segments to make an untrusted URL match a trusted location pattern even though the canonical URL resolves outside that scope.
- **PoC References:**
  - [https://github.com/backstage/backstage/commit/3214dc8f15d4a08a2fd07a72a8fe4d00aeac0db4](https://github.com/backstage/backstage/commit/3214dc8f15d4a08a2fd07a72a8fe4d00aeac0db4)
  - [https://github.com/backstage/backstage/commit/737ff1c719dbd5a97f375b7f1db6d61416618419](https://github.com/backstage/backstage/commit/737ff1c719dbd5a97f375b7f1db6d61416618419)
  - [https://github.com/backstage/backstage/releases/tag/v1.54.10](https://github.com/backstage/backstage/releases/tag/v1.54.10)
  - [https://github.com/backstage/backstage/releases/tag/v1.56.1](https://github.com/backstage/backstage/releases/tag/v1.56.1)
  - [https://github.com/backstage/backstage/security/advisories/GHSA-w658-mh9p-ww8f](https://github.com/backstage/backstage/security/advisories/GHSA-w658-mh9p-ww8f)
- **Affected:** Backstage version prior to 3.9.2, 4.0.0 through 4.0.2

### [CVE-2026-5774](https://nvd.nist.gov/vuln/detail/CVE-2026-5774) (Modified)
- **CVSS Base Score:** 6.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (15th percentile)
- **Published:** 2026-04-10T13:16:46.070000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Improper synchronization of the userTokens map in the API server may allow an authenticated user to possibly cause a denial of service on the server or possibly reuse a single-use discharge token.
- **PoC References:**
  - [https://github.com/juju/juju/pull/22205](https://github.com/juju/juju/pull/22205)
  - [https://github.com/juju/juju/pull/22206](https://github.com/juju/juju/pull/22206)
  - [https://github.com/juju/juju/security/advisories/GHSA-7m55-2hr4-pw78](https://github.com/juju/juju/security/advisories/GHSA-7m55-2hr4-pw78)
- **Affected:** juju version 4.0.5, 3.6.20, 2.9.56

### [CVE-2026-47328](https://nvd.nist.gov/vuln/detail/CVE-2026-47328) (Modified)
- **CVSS Base Score:** 6.1
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-28T19:16:40.687000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8, 6.17 and 7.0 contain AppArmor SAUCE patches which incorrectly attempt to free a pointer which was not previously kmalloc()d, while at the same time leaking allocated memory. The bug can be triggered by an unprivileged local user and can result in the corruption of slab metadata and could lead to resource exhaustion.
- **Affected:** N/A

### [CVE-2026-6369](https://nvd.nist.gov/vuln/detail/CVE-2026-6369) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-04-20T14:16:22.380000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An improper access control vulnerability in the canonical-livepatch snap client prior to version 10.15.0 allows a local unprivileged user to obtain a sensitive, root-level authentication token by sending an unauthenticated request to the livepatchd.sock Unix domain socket. This vulnerability is exploitable on systems where an administrator has already enabled the Livepatch client with a valid Ubuntu Pro subscription. This token allows an attacker to access Livepatch services using the victim's credentials, as well as potentially cause issues to the Livepatch server.
- **Affected:** N/A

### [CVE-2026-47326](https://nvd.nist.gov/vuln/detail/CVE-2026-47326) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-28T19:16:40.110000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8, 6.17 and 7.0 contain SAUCE patches with a memory leak in the handling of big responses to AppArmor notifications. The bug can be triggered by an unprivileged local user. The memory leak could lead to resource exhaustion.
- **Affected:** N/A

### [CVE-2026-47332](https://nvd.nist.gov/vuln/detail/CVE-2026-47332) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-05-28T19:16:41.960000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8, 6.17 and 7.0 contain AppArmor SAUCE patches which incorrectly validate the size of an internal structure, leading to an out-of-bounds read in notification handling code. The bug can be triggered by an unprivileged local user and can result in information disclosure from adjacent slab objects.
- **Affected:** N/A

### [CVE-2026-47334](https://nvd.nist.gov/vuln/detail/CVE-2026-47334) (Modified)
- **CVSS Base Score:** 5.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-05-28T19:16:42.203000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8, 6.17 and 7.0 contain AppArmor SAUCE patches which incorrectly sleep while holding a spinlock in notification handling code. The bug can be triggered by an unprivileged local user and can result in kernel panic or deadlock.
- **Affected:** N/A

### [CVE-2026-10720](https://nvd.nist.gov/vuln/detail/CVE-2026-10720) (Modified)
- **CVSS Base Score:** 5.1
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (22nd percentile)
- **Published:** 2026-06-19T06:17:00.833000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Canonical MicroCeph versions from the squid and tentacle track are vulnerable to a path traversal issue in the remote-import API. Holders of a trusted cluster mTLS certificate (such as enrolled cluster members) or join token can manipulate files in an imported remote cluster within the /var/snap/microceph confinement. This would allow daemon disruption and pollution of the cluster state.
- **PoC References:**
  - [https://github.com/canonical/microceph/pull/758](https://github.com/canonical/microceph/pull/758)
- **Affected:** N/A

### [CVE-2026-47327](https://nvd.nist.gov/vuln/detail/CVE-2026-47327) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-05-28T19:16:40.420000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8, 6.17 and 7.0 contain SAUCE patches with a possible NULL pointer dereference in the handling of AppArmor notifications. The bug can be triggered by an unprivileged local user. This can lead to a kernel oops.
- **Affected:** N/A

### [CVE-2026-47330](https://nvd.nist.gov/vuln/detail/CVE-2026-47330) (Modified)
- **CVSS Base Score:** 3.3
- **Severity:** LOW
- **EPSS:** 0.1% chance of exploitation in 30 days (0th percentile)
- **Published:** 2026-05-28T19:16:41.530000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Ubuntu Linux 6.8, 7.17 and 7.0 contain AppArmor SAUCE patches which can, under certain circumstances, use an uninitialized variable in notification handling code. The bug can be triggered by an unprivileged local user and can result in the incorrect caching of AppArmor notification responses.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: cisco (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-20160](https://nvd.nist.gov/vuln/detail/CVE-2026-20160) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-04-01T17:28:31.760000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in Cisco Smart Software Manager On-Prem (SSM On-Prem) could allow an unauthenticated, remote attacker to execute arbitrary commands on the underlying operating system of an affected SSM On-Prem host. An attacker could exploit this vulnerability by sending a crafted request to the API of the exposed service. A successful exploit could allow the attacker to execute commands on the underlying operating system with root-level privileges.
- **Affected:** smart_software_manager_on-prem version all

### [CVE-2026-20151](https://nvd.nist.gov/vuln/detail/CVE-2026-20151) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-04-01T17:28:31.097000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability in the web interface of Cisco Smart Software Manager On-Prem (SSM On-Prem) could allow an authenticated, remote attacker to elevate privileges on an affected system. This vulnerability exposes information only about users who logged in to the Cisco SSM On-Prem host using the web interface and who are currently logged in.
- **Affected:** smart_software_manager_on-prem version all versions


[[PAGE_BREAK]]

## Vendor: cloudflare (Total 3 | New 0 | Modified 3 | Unscored 0)

### [CVE-2026-46356](https://nvd.nist.gov/vuln/detail/CVE-2026-46356) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-05-14T20:17:09.540000+00:00
- **Last Modified:** 2026-10-26T14:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Fleet is open source device management software. Prior to version 4.80.1, a vulnerability in Fleet's IP extraction logic allows unauthenticated attackers to bypass API rate limiting by spoofing client IP headers. This may allow brute-force login attempts or other abuse against Fleet instances exposed to the public internet. Fleet extracted client IP addresses from request headers (`True-Client-IP`, `X-Real-IP`, `X-Forwarded-For`) without validating that those headers originate from a trusted proxy. The extracted IP is used as the key for rate limiting and IP ban decisions. As a result, an attacker could rotate the value of these headers on each request, causing Fleet to treat each attempt as coming from a different client. This effectively bypasses per-IP rate limits on sensitive endpoints such as the login API, enabling unrestricted brute-force or credential stuffing attacks. This issue primarily affects Fleet instances that are directly exposed to the internet without a reverse proxy that overwrites forwarded-IP headers. Instances behind a properly configured proxy or WAF are less affected. Version 4.80.1 contains a patch. If an immediate upgrade is not possible, administrators should ensure Fleet is deployed behind a reverse proxy (e.g., nginx, Cloudflare, AWS ALB) that overwrites `X-Forwarded-For` with the true client IP, and apply rate limiting at the proxy or WAF layer.
- **PoC References:**
  - [https://github.com/fleetdm/fleet/releases/tag/fleet-v4.80.1](https://github.com/fleetdm/fleet/releases/tag/fleet-v4.80.1)
  - [https://github.com/fleetdm/fleet/security/advisories/GHSA-mxmp-wr3w-rvqx](https://github.com/fleetdm/fleet/security/advisories/GHSA-mxmp-wr3w-rvqx)
- **Affected:** N/A

### [CVE-2025-8556](https://nvd.nist.gov/vuln/detail/CVE-2025-8556) (Modified)
- **CVSS Base Score:** 3.7
- **Severity:** LOW
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2025-08-06T09:15:28.173000+00:00
- **Last Modified:** 2026-10-27T06:17:22.587000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A flaw was found in CIRCL's implementation of the FourQ elliptic curve. This vulnerability allows an attacker to compromise session security via low-order point injection and incorrect point validation during Diffie-Hellman key exchange.
- **PoC References:**
  - [https://github.com/cloudflare/circl](https://github.com/cloudflare/circl)
  - [https://github.com/cloudflare/circl/security/advisories/GHSA-2x5j-vhc8-9cwm](https://github.com/cloudflare/circl/security/advisories/GHSA-2x5j-vhc8-9cwm)
  - [https://github.com/cloudflare/circl/tree/v1.6.1](https://github.com/cloudflare/circl/tree/v1.6.1)
- **Affected:** N/A

### [CVE-2026-41321](https://nvd.nist.gov/vuln/detail/CVE-2026-41321) (Modified)
- **CVSS Base Score:** 2.2
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-24T18:16:28.783000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** @astrojs/cloudflare is an SSR adapter for use with Cloudflare Workers targets. Prior to 13.1.10, the fetch() call for remote images in packages/integrations/cloudflare/src/utils/image-binding-transform.ts uses the default redirect: 'follow' behavior. This allows the Cloudflare Worker to follow HTTP redirects to arbitrary URLs, bypassing the isRemoteAllowed() domain allowlist check which only validates the initial URL. This vulnerabiity is caused by an incomplete fix for CVE-2025-58179. This vulnerability is fixed in 13.1.10.
- **PoC References:**
  - [https://github.com/withastro/astro/security/advisories/GHSA-88gm-j2wx-58h6](https://github.com/withastro/astro/security/advisories/GHSA-88gm-j2wx-58h6)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: docker (Total 41 | New 0 | Modified 41 | Unscored 0)

### [CVE-2026-42869](https://nvd.nist.gov/vuln/detail/CVE-2026-42869) (Modified)
- **CVSS Base Score:** 10.0
- **Severity:** CRITICAL
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-05-11T20:25:43.347000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** SOCFortress CoPilot focuses on providing a single pane of glass for all your security operations needs. Prior to 0.1.57, SOCFortress CoPilot ships a hardcoded JWT signing secret as a fallback value in backend/app/auth/utils.py:28 and ships it verbatim in .env.example. Any deployment where JWT_SECRET is not explicitly set — including the default Docker Compose setup — signs all authentication tokens with this publicly known value. An unauthenticated attacker can forge arbitrary admin-scoped JWTs and gain full control of the application and every security tool it manages without any credentials. This vulnerability is fixed in 0.1.57.
- **PoC References:**
  - [https://github.com/socfortress/CoPilot/commit/4640511a0cf2e7b144a71375b5b349a8318cb186](https://github.com/socfortress/CoPilot/commit/4640511a0cf2e7b144a71375b5b349a8318cb186)
  - [https://github.com/socfortress/CoPilot/pull/814](https://github.com/socfortress/CoPilot/pull/814)
  - [https://github.com/socfortress/CoPilot/security/advisories/GHSA-4gxj-hw3c-3x2x](https://github.com/socfortress/CoPilot/security/advisories/GHSA-4gxj-hw3c-3x2x)
- **Affected:** N/A

### [CVE-2026-40089](https://nvd.nist.gov/vuln/detail/CVE-2026-40089) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-04-09T20:16:27.743000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Sonicverse Radio Audio Streaming Stack dashboard contains a Server-Side Request Forgery (SSRF) vulnerability in its API client.
- **PoC References:**
  - [https://github.com/sonicverse-eu/audiostreaming-stack/security/advisories/GHSA-8vvj-7f7r-7v48](https://github.com/sonicverse-eu/audiostreaming-stack/security/advisories/GHSA-8vvj-7f7r-7v48)
- **Affected:** radio_audio_streaming_stack version all versions

### [CVE-2026-115188](https://nvd.nist.gov/vuln/detail/CVE-2026-115188) (Modified)
- **CVSS Base Score:** 9.9
- **Severity:** CRITICAL
- **Published:** 2026-10-26T14:16:30.047000+00:00
- **Last Modified:** 2026-10-26T16:17:16.027000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An unrestricted file upload vulnerability exists in the campaign import feature of Mautic 7. An authenticated user can exploit this to place arbitrary files, including server-side scripts, in the web root, leading to remote code execution.
- **PoC References:**
  - [https://github.com/mautic/mautic/security/advisories/GHSA-mxjf-pghx-h299](https://github.com/mautic/mautic/security/advisories/GHSA-mxjf-pghx-h299)
- **Affected:** Mautic version 7

### [CVE-2026-32311](https://nvd.nist.gov/vuln/detail/CVE-2026-32311) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (43rd percentile)
- **Published:** 2026-04-20T20:16:48.653000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Flowsint is an open-source OSINT graph exploration tool designed for cybersecurity investigation, transparency, and verification. Flowsint allows a user to create investigations, which are used to manage sketches and analyses. Sketches have controllable graphs, which are comprised of nodes and relationships. The sketches contain information on an OSINT target (usernames, websites, etc) within these nodes and relationships. The nodes can have automated processes execute on them called 'transformers'. A remote attacker can create a sketch, then trigger the 'org_to_asn' transform on an organization node to execute arbitrary OS commands as root on the host machine via shell metacharacters and a docker container escape. Commit b52cbbb904c8013b74308d58af88bc7dbb1b055c appears to remove the code that causes this issue.
- **PoC References:**
  - [https://github.com/reconurge/flowsint/commit/b52cbbb904c8013b74308d58af88bc7dbb1b055c](https://github.com/reconurge/flowsint/commit/b52cbbb904c8013b74308d58af88bc7dbb1b055c)
  - [https://github.com/reconurge/flowsint/security/advisories/GHSA-9g44-8xv2-f2m9](https://github.com/reconurge/flowsint/security/advisories/GHSA-9g44-8xv2-f2m9)
- **Affected:** N/A

### [CVE-2026-41930](https://nvd.nist.gov/vuln/detail/CVE-2026-41930) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (28th percentile)
- **Published:** 2026-05-06T19:16:37.130000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Vvveb before version 1.0.8.2 contains a hard-coded credentials vulnerability in its docker-compose-apache.yaml configuration that allows unauthenticated attackers to access the bundled phpMyAdmin container with pre-configured database credentials. Attackers can connect to the phpMyAdmin port to gain unrestricted read and write access to the entire Vvveb database, including administrator password hashes, customer personally identifiable information, and order data, enabling account takeover and data manipulation.
- **PoC References:**
  - [https://github.com/givanz/Vvveb/commit/f85ca7c2bc389bda3cc2eca87b2514581a628c32](https://github.com/givanz/Vvveb/commit/f85ca7c2bc389bda3cc2eca87b2514581a628c32)
  - [https://github.com/givanz/Vvveb/releases/tag/1.0.8.2](https://github.com/givanz/Vvveb/releases/tag/1.0.8.2)
  - [https://github.com/givanz/Vvveb/security/advisories/GHSA-g38h-mr9p-fjmf](https://github.com/givanz/Vvveb/security/advisories/GHSA-g38h-mr9p-fjmf)
- **Affected:** N/A

### [CVE-2026-34205](https://nvd.nist.gov/vuln/detail/CVE-2026-34205) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-03-27T20:16:35.360000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Home Assistant apps configured with host network mode expose unauthenticated endpoints to the local network.
- **PoC References:**
  - [https://github.com/home-assistant/core/security/advisories/GHSA-gh5m-4m97-c95h](https://github.com/home-assistant/core/security/advisories/GHSA-gh5m-4m97-c95h)
- **Affected:** Home Assistant Supervisor version 2026.03.02

### [CVE-2026-42088](https://nvd.nist.gov/vuln/detail/CVE-2026-42088) (Modified)
- **CVSS Base Score:** 9.6
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (27th percentile)
- **Published:** 2026-05-04T18:16:31.007000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** OpenC3 COSMOS provides the functionality needed to send commands to and receive data from one or more embedded systems. Prior to version 7.0.0-rc3, the Script Runner widget allows users to execute Python and Ruby scripts directly from the openc3-COSMOS-script-runner-api container. Because all the docker containers share a network, users can execute specially crafted scripts to bypass the API permissions check and perform administrative actions, including reading and modifying data inside the Redis database, which can be used to read secrets and change COSMOS settings, as well as read and write to the buckets service, which holds configuration, log, and plugin files. These actions are normally only available from the Admin Console or with administrative privileges. Any user with permission to create and run scripts can connect to any service in the docker network. This issue has been patched in version 7.0.0-rc3.
- **PoC References:**
  - [https://github.com/OpenC3/cosmos/releases/tag/v7.0.0](https://github.com/OpenC3/cosmos/releases/tag/v7.0.0)
  - [https://github.com/OpenC3/cosmos/releases/tag/v7.0.0-rc3](https://github.com/OpenC3/cosmos/releases/tag/v7.0.0-rc3)
  - [https://github.com/OpenC3/cosmos/security/advisories/GHSA-2wvh-87g2-89hr](https://github.com/OpenC3/cosmos/security/advisories/GHSA-2wvh-87g2-89hr)
- **Affected:** N/A

### [CVE-2026-47174](https://nvd.nist.gov/vuln/detail/CVE-2026-47174) (Modified)
- **CVSS Base Score:** 9.5
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-06-11T19:16:45.557000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** In Duck Site before version 1.0.1, the repository has a deploy workflow that runs after the build workflow completes. The build workflow runs on pull requests, while the deploy workflow runs with package-write permissions and deployment secrets. If an attacker can make a pull request build satisfy the deploy workflow’s main branch condition, the deploy job checks out the triggering workflow commit, builds it into a Docker image, pushes it as latest, and triggers Dokploy deployment. This can allow attacker-controlled pull request code to become the deployed production site image without being merged. This issue has been patched in version 1.0.1.
- **PoC References:**
  - [https://github.com/duck-organization/duck-site/security/advisories/GHSA-qj93-7xrg-rvhw](https://github.com/duck-organization/duck-site/security/advisories/GHSA-qj93-7xrg-rvhw)
- **Affected:** N/A

### [CVE-2026-40872](https://nvd.nist.gov/vuln/detail/CVE-2026-40872) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (20th percentile)
- **Published:** 2026-04-21T20:17:00.673000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** mailcow: dockerized is an open source groupware/email suite based on docker. In versions prior to 2026-03b, the admin dashboard's Autodiscover logs render the EMailAddress value (logged as the "user" field) without HTML escaping. By submitting an unauthenticated Autodiscover request with a crafted EMailAddress containing HTML/JS, the payload is stored in Redis and executed when an admin views the Autodiscover logs. Version 2026-03b fixes the vulnerability.
- **PoC References:**
  - [https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-f9xf-vc72-rcgm](https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-f9xf-vc72-rcgm)
- **Affected:** N/A

### [CVE-2026-77055](https://nvd.nist.gov/vuln/detail/CVE-2026-77055) (Modified)
- **CVSS Base Score:** 9.3
- **Severity:** CRITICAL
- **Published:** 2026-10-26T15:16:43.123000+00:00
- **Last Modified:** 2026-10-26T17:11:35.487000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** boneIO black_debian_images gives the boneio service account excessive privileges, including full passwordless sudo access and membership in the docker group. A local attacker who compromises the boneio user can use these privileges to escalate to root. This issue was fixed in version 1.6.0.
- **Affected:** N/A

### [CVE-2026-41167](https://nvd.nist.gov/vuln/detail/CVE-2026-41167) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-04-22T21:17:09.303000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Jellystat is a free and open source Statistics App for Jellyfin. Prior to version 1.1.10, multiple API endpoints in Jellystat build SQL queries by interpolating unsanitized request-body fields directly into raw SQL strings. An authenticated user can inject arbitrary SQL via `POST /api/getUserDetails` and `POST /api/getLibrary`, enabling full read of any table in the database - including `app_config`, which stores the Jellystat admin credentials, the Jellyfin API key, and the Jellyfin host URL. Because the vulnerable call site dispatches via `node-postgres`'s simple query protocol (no parameter array is passed), stacked queries are allowed, which escalates the injection from data disclosure to arbitrary command execution on the PostgreSQL host via `COPY ... TO PROGRAM`. Under the role shipped by the project's `docker-compose.yml` (a PostgreSQL superuser), no additional privileges are required to reach the RCE primitive. Version 1.1.10 contains a fix.
- **PoC References:**
  - [https://github.com/CyferShepard/Jellystat/commit/735fe7c6eb0e3e34e92a8a82fd21914d76693665](https://github.com/CyferShepard/Jellystat/commit/735fe7c6eb0e3e34e92a8a82fd21914d76693665)
  - [https://github.com/CyferShepard/Jellystat/security/advisories/GHSA-fj7c-2p5q-g56m](https://github.com/CyferShepard/Jellystat/security/advisories/GHSA-fj7c-2p5q-g56m)
- **Affected:** N/A

### [CVE-2026-33990](https://nvd.nist.gov/vuln/detail/CVE-2026-33990) (Modified)
- **CVSS Base Score:** 9.1
- **Severity:** CRITICAL
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-04-01T17:28:39.823000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Docker Model Runner contains an SSRF vulnerability in its OCI registry token exchange flow, allowing a malicious registry to make arbitrary GET requests to internal services and relay data back to the attacker-controlled registry.
- **PoC References:**
  - [https://github.com/docker/model-runner/security/advisories/GHSA-x2f5-332j-9xwq](https://github.com/docker/model-runner/security/advisories/GHSA-x2f5-332j-9xwq)
- **Affected:** model_runner version prior to 1.1.25

### [CVE-2026-40873](https://nvd.nist.gov/vuln/detail/CVE-2026-40873) (Modified)
- **CVSS Base Score:** 8.9
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (25th percentile)
- **Published:** 2026-04-21T20:17:00.820000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** mailcow: dockerized is an open source groupware/email suite based on docker. In versions prior to 2026-03b, the Quarantine details modal injects attachment filenames into HTML without escaping, allowing arbitrary HTML/JS execution. An attacker can deliver an email with a crafted attachment name so that when an admin views the quarantine item, JavaScript executes in their browser, taking over their account. Version 2026-03b fixes the vulnerability.
- **PoC References:**
  - [https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-2xjc-rg88-jvpp](https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-2xjc-rg88-jvpp)
- **Affected:** N/A

### [CVE-2026-39386](https://nvd.nist.gov/vuln/detail/CVE-2026-39386) (Modified)
- **CVSS Base Score:** 8.8
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (38th percentile)
- **Published:** 2026-04-21T01:16:06.217000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Neko is a a self-hosted virtual browser that runs in Docker and uses WebRTC In versions 3.0.0 through 3.0.10 and 3.1.0 through 3.1.1, any authenticated user can immediately obtain full administrative control of the entire Neko instance (member management, room settings, broadcast control, session termination, etc.). This results in a complete compromise of the instance. The vulnerability has been patched in v3.0.11 and v3.1.2. If upgrading is not immediately possible, the following mitigations can reduce risk: Restrict access to trusted users only (avoid granting accounts to untrusted parties); ensure all user passwords are strong and only shared with trusted individuals; run the instance only when needed; avoid leaving it continuously exposed; place the instance behind authentication layers such as a reverse proxy with additional access controls; disable or restrict access to the /api/profile endpoint if feasible; and/or monitor for suspicious privilege changes or unexpected administrative actions. Note that these are temporary mitigations and do not fully eliminate the vulnerability. Upgrading is strongly recommended.
- **PoC References:**
  - [https://github.com/m1k1o/neko/releases/tag/v3.0.11](https://github.com/m1k1o/neko/releases/tag/v3.0.11)
  - [https://github.com/m1k1o/neko/releases/tag/v3.1.2](https://github.com/m1k1o/neko/releases/tag/v3.1.2)
  - [https://github.com/m1k1o/neko/security/advisories/GHSA-2gw9-c2r2-f5qf](https://github.com/m1k1o/neko/security/advisories/GHSA-2gw9-c2r2-f5qf)
- **Affected:** N/A

### [CVE-2026-44830](https://nvd.nist.gov/vuln/detail/CVE-2026-44830) (Modified)
- **CVSS Base Score:** 8.7
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-05-27T15:16:28.297000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Nocturne Memory is a lightweight, rollbackable, and visual Long-Term Memory Server for MCP Agents. Prior to 2.4.1, when API_TOKEN is unset or empty, the BearerTokenAuthMiddleware bypasses authentication for all HTTP requests. Combined with the default 0.0.0.0 host binding and CORS allow_origins=["*"], operators following the Docker setup without explicitly setting API_TOKEN expose the full Knowledge-Graph read/write API to any LAN-reachable client. An attacker on the same network can read, write, or delete all memory entries — including system://boot and core://* URIs that auto-load into downstream agent sessions, enabling persistent prompt-injection. This vulnerability is fixed in 2.4.1.
- **PoC References:**
  - [https://github.com/Dataojitori/nocturne_memory/security/advisories/GHSA-crr4-xrj9-ww8g](https://github.com/Dataojitori/nocturne_memory/security/advisories/GHSA-crr4-xrj9-ww8g)
- **Affected:** N/A

### [CVE-2026-45627](https://nvd.nist.gov/vuln/detail/CVE-2026-45627) (Modified)
- **CVSS Base Score:** 8.2
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-05-29T18:17:10.647000+00:00
- **Last Modified:** 2026-10-26T13:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Arcane is an interface for managing Docker containers, images, networks, and volumes. Prior to 1.19.0, the unauthenticated GET /api/app-images/logo endpoint reflects a user-supplied color query parameter into the body of an SVG document via strings.ReplaceAll with no escaping. The substitution lands inside a <style> element of the embedded logo.svg, allowing an attacker to close the style block and inject executable <script> content. Because the response is served as image/svg+xml and Arcane sets no Content-Security-Policy or X-Content-Type-Options headers, navigating a logged-in admin victim to a crafted URL executes attacker-controlled JavaScript in Arcane's origin and rides the victim's HttpOnly JWT cookie to fully compromise the admin account. This vulnerability is fixed in 1.19.0.
- **PoC References:**
  - [https://github.com/getarcaneapp/arcane/security/advisories/GHSA-q2pj-8v84-9mh5](https://github.com/getarcaneapp/arcane/security/advisories/GHSA-q2pj-8v84-9mh5)
- **Affected:** N/A

### [CVE-2026-11816](https://nvd.nist.gov/vuln/detail/CVE-2026-11816) (Modified)
- **CVSS Base Score:** 8.1
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (47th percentile)
- **Published:** 2026-06-11T14:16:26.557000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Keras versions prior to 3.14.0 are vulnerable to a path traversal issue in the archive extraction utilities located in `keras/src/utils/file_utils.py`. The functions `filter_safe_tarinfos()` and `filter_safe_zipinfos()` validate archive member paths against the process current working directory (CWD) instead of the actual extraction destination. When the process runs with CWD set to `/`, which is common in Docker containers, CI/CD runners, and Jupyter environments, the validation boundary becomes the filesystem root, allowing traversal paths to bypass the security check. Additionally, the zip filter contains a bug that causes an `AttributeError` when a blocked entry is encountered, leading to incomplete extraction. Furthermore, Python 3.11 installations lack the `filter="data"` safety net, leaving them entirely reliant on the flawed CWD-based filter. Exploitation of this vulnerability can result in arbitrary file writes outside the intended extraction directory, enabling attackers to overwrite configuration files, inject malicious code, or corrupt machine learning datasets and pipelines.
- **PoC References:**
  - [https://github.com/keras-team/keras/commit/2465b6657b02c8eed308759b7e800e295ae01888](https://github.com/keras-team/keras/commit/2465b6657b02c8eed308759b7e800e295ae01888)
  - [https://huntr.com/bounties/a07e3983-7158-4419-af2b-38f1dea01a4f](https://huntr.com/bounties/a07e3983-7158-4419-af2b-38f1dea01a4f)
- **Affected:** N/A

### [CVE-2026-54493](https://nvd.nist.gov/vuln/detail/CVE-2026-54493) (Modified)
- **CVSS Base Score:** 7.7
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-08-19T21:16:57.743000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Koel is a free, open-source music streaming solution. Prior to 9.7.0, the Subsonic-compatible createInternetRadioStation.view and updateInternetRadioStation.view routes accept an authenticated user's streamUrl without the SafeUrl and HasAudioContentType checks used by the regular radio API. app/Http/Requests/Subsonic/CreateInternetRadioStationRequest.php and app/Http/Requests/Subsonic/UpdateInternetRadioStationRequest.php pass the stored URL through app/Services/RadioService.php to app/Services/Radio/RadioStreamProxy.php, where RadioStreamProxy::openStream() calls fopen($url, 'r', false, $context). Streaming /radio/stream/{id} returns the upstream response body, allowing access to loopback, RFC1918, Docker bridge, metadata, or other internal HTTP services reachable from the Koel server. This issue is fixed in version 9.7.0.
- **PoC References:**
  - [https://github.com/koel/koel/commit/1331f335342b405e60ffabdd60f1f398508f996f](https://github.com/koel/koel/commit/1331f335342b405e60ffabdd60f1f398508f996f)
  - [https://github.com/koel/koel/pull/2545](https://github.com/koel/koel/pull/2545)
  - [https://github.com/koel/koel/releases/tag/v9.7.0](https://github.com/koel/koel/releases/tag/v9.7.0)
  - [https://github.com/koel/koel/security/advisories/GHSA-6p96-cfg5-4vhp](https://github.com/koel/koel/security/advisories/GHSA-6p96-cfg5-4vhp)
- **Affected:** N/A

### [CVE-2026-33748](https://nvd.nist.gov/vuln/detail/CVE-2026-33748) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-03-27T15:16:57.127000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to version 0.28.1, insufficient validation of Git URL fragment subdir components may allow access to files outside the checked-out Git repository root.
- **PoC References:**
  - [https://github.com/moby/buildkit/releases/tag/v0.28.1](https://github.com/moby/buildkit/releases/tag/v0.28.1)
  - [https://github.com/moby/buildkit/security/advisories/GHSA-4vrq-3vrq-g6gg](https://github.com/moby/buildkit/security/advisories/GHSA-4vrq-3vrq-g6gg)
- **Affected:** buildkit version 0.28.1 through 0.28.1

### [CVE-2026-41278](https://nvd.nist.gov/vuln/detail/CVE-2026-41278) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (36th percentile)
- **Published:** 2026-04-23T20:16:16.550000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Flowise is a drag & drop user interface to build a customized large language model flow. Prior to 3.1.0, the GET /api/v1/public-chatflows/:id endpoint returns the full chatflow object without sanitization for public chatflows. Docker validation revealed this is worse than initially assessed: the sanitizeFlowDataForPublicEndpoint function does NOT exist in the released v3.0.13 Docker image. Both public-chatflows AND public-chatbotConfig return completely raw flowData including credential IDs, plaintext API keys, and password-type fields. This vulnerability is fixed in 3.1.0.
- **PoC References:**
  - [https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-w47f-j8rh-wx87](https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-w47f-j8rh-wx87)
- **Affected:** N/A

### [CVE-2026-49217](https://nvd.nist.gov/vuln/detail/CVE-2026-49217) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.4% chance of exploitation in 30 days (29th percentile)
- **Published:** 2026-08-20T22:17:19.803000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Mailu is a mail server as a set of Docker images. Prior to version 2024.06.52, a missing authorization check in the Mailu admin REST API allows any unauthenticated attacker to remove any potential IP restriction or update the comment field from any existing user token provided the REST API is enabled. Upgrade to Mailu 2024.06.52 to receive a patch or, as a workaround, turn the REST API off.
- **PoC References:**
  - [https://github.com/Mailu/Mailu/security/advisories/GHSA-2w8v-6xr5-g9gh](https://github.com/Mailu/Mailu/security/advisories/GHSA-2w8v-6xr5-g9gh)
- **Affected:** N/A

### [CVE-2026-7061](https://nvd.nist.gov/vuln/detail/CVE-2026-7061) (Modified)
- **CVSS Base Score:** 7.3
- **Severity:** HIGH
- **EPSS:** 1.5% chance of exploitation in 30 days (74th percentile)
- **Published:** 2026-04-26T22:17:33.817000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A weakness has been identified in Toowiredd chatgpt-mcp-server up to 0.1.0. Affected by this issue is some unknown functionality of the file src/services/docker.service.ts of the component MCP/HTTP. This manipulation causes os command injection. Remote exploitation of the attack is possible. The exploit has been made available to the public and could be used for attacks. The project was informed of the problem early through an issue report but has not responded yet.
- **PoC References:**
  - [https://github.com/Toowiredd/chatgpt-mcp-server/](https://github.com/Toowiredd/chatgpt-mcp-server/)
  - [https://github.com/Toowiredd/chatgpt-mcp-server/issues/8](https://github.com/Toowiredd/chatgpt-mcp-server/issues/8)
  - [https://github.com/wing3e/public_exp/issues/28](https://github.com/wing3e/public_exp/issues/28)
- **Affected:** N/A

### [CVE-2026-40871](https://nvd.nist.gov/vuln/detail/CVE-2026-40871) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 9.3% chance of exploitation in 30 days (95th percentile)
- **Published:** 2026-04-21T20:17:00.527000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** mailcow: dockerized is an open source groupware/email suite based on docker. Versions prior to 2026-03b have a second-order SQL injection vulnerability in the quarantine_category field via the Mailcow API. The /api/v1/add/mailbox endpoint stores quarantine_category without validation or sanitization. This value is later used by quarantine_notify.py, which constructs SQL queries using unsafe % string formatting instead of parameterized queries. This results in a delayed (second-order) SQL injection when the quarantine notification job executes, allowing an attacker to inject arbitrary SQL. Using a UNION SELECT, sensitive data (e.g., admin credentials) can be exfiltrated and rendered inside quarantine notification emails. Version 2026-03b fixes the vulnerability.
- **PoC References:**
  - [https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-r8fq-wrfm-cj2q](https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-r8fq-wrfm-cj2q)
- **Affected:** N/A

### [CVE-2026-40242](https://nvd.nist.gov/vuln/detail/CVE-2026-40242) (Modified)
- **CVSS Base Score:** 7.2
- **Severity:** HIGH
- **EPSS:** 0.6% chance of exploitation in 30 days (49th percentile)
- **Published:** 2026-04-10T21:16:27.747000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Arcane is an interface for managing Docker containers, images, networks, and volumes. Prior to 1.17.3, the /api/templates/fetch endpoint accepts a caller-supplied url parameter and performs a server-side HTTP GET request to that URL without authentication and without URL scheme or host validation. The server's response is returned directly to the caller.
- **PoC References:**
  - [https://github.com/getarcaneapp/arcane/releases/tag/v1.17.3](https://github.com/getarcaneapp/arcane/releases/tag/v1.17.3)
  - [https://github.com/getarcaneapp/arcane/security/advisories/GHSA-ff24-4prj-gpmj](https://github.com/getarcaneapp/arcane/security/advisories/GHSA-ff24-4prj-gpmj)
- **Affected:** arcane version prior to 1.17.3

### [CVE-2026-40875](https://nvd.nist.gov/vuln/detail/CVE-2026-40875) (Modified)
- **CVSS Base Score:** 7.0
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-04-21T20:17:01.120000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** mailcow: dockerized is an open source groupware/email suite based on docker. In versions prior to 2026-03b, the user dashboard's "Seen successful connections" (login history) renders the client IP from login logs without HTML escaping. Because the server trusts the X-Real-IP header as the source IP for logging, an attacker can inject HTML/JS into this field. This Self-XSS can be exploited by a Login CSRF to force the victim into the attacker's account, and then read emails in a previous browser tab. Version 2026-03b fixes the vulnerability.
- **PoC References:**
  - [https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-jprq-w83q-q62h](https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-jprq-w83q-q62h)
- **Affected:** N/A

### [CVE-2026-39848](https://nvd.nist.gov/vuln/detail/CVE-2026-39848) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-04-09T22:16:34.407000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Prior to 1.1.0, Docker container start and stop operations are performed through GET requests without CSRF protection. A remote attacker can cause a logged-in administrator's browser to request /apps/action.php?action=stop&name=<container> or /apps/action.php?action=start&name=<container>, which starts or stops the target container.
- **PoC References:**
  - [https://github.com/10ij/dockyard/security/advisories/GHSA-jrf6-3j4j-q36g](https://github.com/10ij/dockyard/security/advisories/GHSA-jrf6-3j4j-q36g)
- **Affected:** dockyard version prior to 1.1.0

### [CVE-2026-116070](https://nvd.nist.gov/vuln/detail/CVE-2026-116070) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-10-25T12:16:29.480000+00:00
- **Last Modified:** 2026-10-26T18:41:21.450000+00:00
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

### [CVE-2026-116102](https://nvd.nist.gov/vuln/detail/CVE-2026-116102) (Modified)
- **CVSS Base Score:** 6.3
- **Severity:** MEDIUM
- **EPSS:** 0.9% chance of exploitation in 30 days (60th percentile)
- **Published:** 2026-10-26T01:17:15.377000+00:00
- **Last Modified:** 2026-10-26T17:17:20.310000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability was determined in QuantGeekDev docker-mcp 0.1.0/0.2.0. The impacted element is the function _build_windows_command of the file docker_executor.py. This manipulation of the argument project_name causes os command injection. It is possible to initiate the attack remotely.
- **Affected:** N/A

### [CVE-2026-40874](https://nvd.nist.gov/vuln/detail/CVE-2026-40874) (Modified)
- **CVSS Base Score:** 6.0
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-21T20:17:00.977000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** mailcow: dockerized is an open source groupware/email suite based on docker. In versions prior to 2026-03b, no administrator verification takes place when deleting Forwarding Hosts with `/api/v1/delete/fwdhost`. Any authenticated user can call this API. Checks are only applied for edit/add actions, but deletion can still significantly disrupt the mail service. Version 2026-03b fixes the vulnerability.
- **PoC References:**
  - [https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-jjxh-rm7p-hjc3](https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-jjxh-rm7p-hjc3)
- **Affected:** N/A

### [CVE-2026-12039](https://nvd.nist.gov/vuln/detail/CVE-2026-12039) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-06-18T14:17:20.780000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Docker Sandboxes (sbx) enforces an HTTP/S-only egress allowlist but does not apply it to DNS resolution: the per-network embedded DNS server forwards any queried name to the host resolver whenever the network is internet-connected, without consulting the policy. A workload inside a sandbox, which the threat model treats as untrusted, can therefore encode data into DNS labels for an attacker-controlled domain and exfiltrate it through a DNS covert channel, bypassing the configured allowlist.
- **PoC References:**
  - [https://github.com/docker/sbx-releases/releases/tag/v0.33.0](https://github.com/docker/sbx-releases/releases/tag/v0.33.0)
- **Affected:** N/A

### [CVE-2026-12539](https://nvd.nist.gov/vuln/detail/CVE-2026-12539) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (3rd percentile)
- **Published:** 2026-06-18T14:17:22.510000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Docker Sandboxes (sbx) blocks ICMP egress with an authorizer applied only at network-creation time, and does not re-apply it to networks rebuilt from disk when the Docker daemon restarts, so a restart-surviving sandbox forwards ICMP to arbitrary hosts. A workload inside a sandbox, which the threat model treats as untrusted, can therefore defeat the documented ICMP egress block to perform network reconnaissance and exfiltrate data over an ICMP covert channel, regardless of the configured allowlist.
- **PoC References:**
  - [https://github.com/docker/sbx-releases/releases/tag/v0.33.0](https://github.com/docker/sbx-releases/releases/tag/v0.33.0)
- **Affected:** N/A

### [CVE-2025-65200](https://nvd.nist.gov/vuln/detail/CVE-2025-65200) (Modified)
- **CVSS Base Score:** 5.4
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (8th percentile)
- **Published:** 2026-10-22T19:17:32.260000+00:00
- **Last Modified:** 2026-10-26T16:17:09.380000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An issue was discovered in localstack 4.9.2 allowing attackers to execute arbitrary code via crafted content hosted on a web-accessable URL and when passed said URL in the the templateURL to the _localstack/cloudformation/deploy endpoint, the hosted content can get executed in the context of the docker container.
- **PoC References:**
  - [https://github.com/localstack/localstack/blob/aba1ee84592d76f0a88dd286fcd83b65080e31ac/localstack-core/localstack/services/cloudformation/deploy_ui.py](https://github.com/localstack/localstack/blob/aba1ee84592d76f0a88dd286fcd83b65080e31ac/localstack-core/localstack/services/cloudformation/deploy_ui.py)
  - [https://github.com/localstack/localstack/pull/13293/](https://github.com/localstack/localstack/pull/13293/)
- **Affected:** N/A

### [CVE-2026-41686](https://nvd.nist.gov/vuln/detail/CVE-2026-41686) (Modified)
- **CVSS Base Score:** 4.4
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (2nd percentile)
- **Published:** 2026-05-04T19:16:03.883000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Claude SDK for TypeScript provides access to the Claude API from server-side TypeScript or JavaScript applications. From version 0.79.0 to before version 0.91.1, the BetaLocalFilesystemMemoryTool in the Anthropic TypeScript SDK created memory files and directories using the Node.js default modes (0o666 for files, 0o777 for directories), leaving them world-readable on systems with a standard umask and world-writable in environments with a permissive umask such as many Docker base images. A local attacker on a shared host could read persisted agent state, and in containerized deployments could modify memory files to influence subsequent model behavior. This issue has been patched in version 0.91.1.
- **PoC References:**
  - [https://github.com/anthropics/anthropic-sdk-typescript/security/advisories/GHSA-p7fg-763f-g4gf](https://github.com/anthropics/anthropic-sdk-typescript/security/advisories/GHSA-p7fg-763f-g4gf)
- **Affected:** N/A

### [CVE-2026-7086](https://nvd.nist.gov/vuln/detail/CVE-2026-7086) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-04-27T06:16:03.223000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A vulnerability was identified in HBAI-Ltd Toonflow-app up to 1.1.1. This issue affects the function updateStoryboardUrl of the file replaceUrl.ts of the component Storyboard Export. Such manipulation of the argument url leads to path traversal. It is possible to launch the attack remotely. The exploit is publicly available and might be used. It is still unclear if this vulnerability genuinely exists. The vendor explains in a reply to the issue report, that "[t]he URL of this interface is designed to only be a local address or a trusted domain address configured in docker, and will not contain malicious links, unless the user modifies the code causing unexpected situations."
- **PoC References:**
  - [https://github.com/HBAI-Ltd/Toonflow-app/](https://github.com/HBAI-Ltd/Toonflow-app/)
  - [https://github.com/HBAI-Ltd/Toonflow-app/issues/97](https://github.com/HBAI-Ltd/Toonflow-app/issues/97)
  - [https://github.com/HBAI-Ltd/Toonflow-app/issues/97#issuecomment-4208207717](https://github.com/HBAI-Ltd/Toonflow-app/issues/97#issuecomment-4208207717)
- **Affected:** N/A

### [CVE-2026-7309](https://nvd.nist.gov/vuln/detail/CVE-2026-7309) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (7th percentile)
- **Published:** 2026-04-28T13:19:24.847000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A flaw was found in the OpenShift Container Platform build system. A user with the `edit` ClusterRole can inject arbitrary environment variables, such as `LD_PRELOAD` or `http_proxy`, into `docker-build` containers through the `buildconfigs/instantiate` API. This incomplete fix for a previous vulnerability allows for information disclosure, specifically impacting the confidentiality of build traffic.
- **Affected:** N/A

### [CVE-2026-8349](https://nvd.nist.gov/vuln/detail/CVE-2026-8349) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (24th percentile)
- **Published:** 2026-05-12T00:17:03.600000+00:00
- **Last Modified:** 2026-10-26T18:10:00.173000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A flaw has been found in omec-project amf up to 2.1.1. This vulnerability affects unknown code of the component NGAP Message Handler. Executing a manipulation can lead to memory corruption. The attack can be launched remotely. The exploit has been published and may be used. This patch is called 8a4c33cdda866094f1989bdeff6d8642fce8de8435f89defd66831c97715f5aa. It is best practice to apply a patch to resolve this issue.
- **PoC References:**
  - [https://github.com/omec-project/amf/](https://github.com/omec-project/amf/)
  - [https://github.com/omec-project/amf/issues/672](https://github.com/omec-project/amf/issues/672)
  - [https://github.com/omec-project/amf/pull/666](https://github.com/omec-project/amf/pull/666)
- **Affected:** N/A

### [CVE-2026-54492](https://nvd.nist.gov/vuln/detail/CVE-2026-54492) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.4% chance of exploitation in 30 days (35th percentile)
- **Published:** 2026-08-19T21:16:57.600000+00:00
- **Last Modified:** 2026-10-26T10:10:00.140000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** Koel is a free, open-source music streaming solution. Prior to 9.7.0, the Subsonic-compatible createPodcastChannel.view route accepts an authenticated user's private URL because app/Http/Requests/Subsonic/CreatePodcastChannelRequest.php does not apply the SafeUrl validation used by the regular podcast API. app/Http/Controllers/Subsonic/CreatePodcastChannelController.php passes the URL to app/Services/Podcast/PodcastService.php, where PodcastService::addPodcast() and createParser() invoke Poddle::fromUrl() during channel creation, causing immediate server-side requests to loopback, Docker bridge, or RFC1918 HTTP destinations. The confirmed impact is blind internal request execution because generic response-body exfiltration was not demonstrated through this route. This issue is fixed in version 9.7.0.
- **PoC References:**
  - [https://github.com/koel/koel/commit/1331f335342b405e60ffabdd60f1f398508f996f](https://github.com/koel/koel/commit/1331f335342b405e60ffabdd60f1f398508f996f)
  - [https://github.com/koel/koel/pull/2545](https://github.com/koel/koel/pull/2545)
  - [https://github.com/koel/koel/releases/tag/v9.7.0](https://github.com/koel/koel/releases/tag/v9.7.0)
  - [https://github.com/koel/koel/security/advisories/GHSA-w79m-f3jx-779v](https://github.com/koel/koel/security/advisories/GHSA-w79m-f3jx-779v)
- **Affected:** N/A

### [CVE-2026-115885](https://nvd.nist.gov/vuln/detail/CVE-2026-115885) (Modified)
- **CVSS Base Score:** 4.1
- **Severity:** MEDIUM
- **EPSS:** 0.1% chance of exploitation in 30 days (1st percentile)
- **Published:** 2026-10-23T22:16:57.970000+00:00
- **Last Modified:** 2026-10-26T18:39:42.503000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The LangGraph CLI is the official command-line interface for LangGraph. From 0.4.15 until 0.4.32, langgraph deploy --verbose passes a temporary registry push token on standard input to docker login --password-stdin, but the CLI subprocess helper prints command input in verbose mode. Anyone who can read resulting CI logs or terminal recordings before the token's maximum 12-hour expiration can pull deployment images or push images to that deployment's image repository. Deployments without --verbose and remote image builds are not affected, and the token alone cannot update a deployment to execute a pushed image. This issue is fixed in version 0.4.32.
- **PoC References:**
  - [https://github.com/langchain-ai/langgraph/commit/1afaca35a0d4962fb0203a0e9133a07ffd6a553c](https://github.com/langchain-ai/langgraph/commit/1afaca35a0d4962fb0203a0e9133a07ffd6a553c)
  - [https://github.com/langchain-ai/langgraph/pull/8482](https://github.com/langchain-ai/langgraph/pull/8482)
  - [https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.4.32.dev0](https://github.com/langchain-ai/langgraph/releases/tag/cli%3D%3D0.4.32.dev0)
  - [https://github.com/langchain-ai/langgraph/security/advisories/GHSA-8prr-f582-jqq3](https://github.com/langchain-ai/langgraph/security/advisories/GHSA-8prr-f582-jqq3)
- **Affected:** N/A

### [CVE-2026-12566](https://nvd.nist.gov/vuln/detail/CVE-2026-12566) (Modified)
- **CVSS Base Score:** 3.1
- **Severity:** LOW
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-06-17T23:17:03.100000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** The docker_pull module uses the realm parameter from a Docker registry's WWW-Authenticate response header as the authentication endpoint without validation. An attacker in a man-in-the-middle position between bbot and a Docker registry could modify this header to redirect the authentication request to an arbitrary endpoint, potentially leaking authentication tokens.
- **PoC References:**
  - [https://github.com/blacklanternsecurity/bbot/commit/c2f4bc0f4](https://github.com/blacklanternsecurity/bbot/commit/c2f4bc0f4)
- **Affected:** N/A

### [CVE-2026-40878](https://nvd.nist.gov/vuln/detail/CVE-2026-40878) (Modified)
- **CVSS Base Score:** 2.1
- **Severity:** LOW
- **EPSS:** 0.8% chance of exploitation in 30 days (57th percentile)
- **Published:** 2026-04-21T20:17:01.403000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** mailcow: dockerized is an open source groupware/email suite based on docker. In versions prior to 2026-03b, the mailcow web interface passes the raw `$_SERVER['REQUEST_URI']` to Twig as a global template variable and renders it inside a JavaScript string literal in the `setLang()` helper of `base.twig`, relying on Twig's default HTML auto-escaping instead of the context-appropriate `js` escaping strategy. In addition, the `query_string()` Twig helper merges all current `$_GET` parameters into the language-switching links on the login page, so attacker-supplied parameters are reflected and preserved across navigation. Version 2026-03b fixes the vulnerability.
- **PoC References:**
  - [https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-xv9r-j862-5hqf](https://github.com/mailcow/mailcow-dockerized/security/advisories/GHSA-xv9r-j862-5hqf)
- **Affected:** N/A

### [CVE-2026-11859](https://nvd.nist.gov/vuln/detail/CVE-2026-11859) (Modified)
- **CVSS Base Score:** 2.0
- **Severity:** LOW
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-06-10T12:16:25.067000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** An HTML injection vulnerability in the "fetch links" email sent by Thinkst Applied Research Canarytokens, enabling Interface Manipulation, Cross-Site Scripting (XSS) in emails clients that render HTML emails.


This issue affects Canarytokens: from Docker tag sha-c0f3cf142 before sha-08c3f93d, from Git commit c0f3cf142 before 08c3f93d.
- **PoC References:**
  - [https://github.com/thinkst/canarytokens/security/advisories/GHSA-55jf-cqr9-r7p4](https://github.com/thinkst/canarytokens/security/advisories/GHSA-55jf-cqr9-r7p4)
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: facebook (Total 6 | New 0 | Modified 6 | Unscored 0)

### [CVE-2026-39328](https://nvd.nist.gov/vuln/detail/CVE-2026-39328) (Modified)
- **CVSS Base Score:** 8.9
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (10th percentile)
- **Published:** 2026-04-07T18:16:44.043000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A stored cross-site scripting vulnerability exists in ChurchCRM's person profile editing functionality, allowing attackers to inject malicious JavaScript and exfiltrate session cookies.
- **PoC References:**
  - [https://github.com/ChurchCRM/CRM/security/advisories/GHSA-fcp5-pwvj-v7xm](https://github.com/ChurchCRM/CRM/security/advisories/GHSA-fcp5-pwvj-v7xm)
- **Affected:** churchcrm version prior to 7.1.0

### [CVE-2026-35534](https://nvd.nist.gov/vuln/detail/CVE-2026-35534) (Modified)
- **CVSS Base Score:** 7.6
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-07T16:16:29.213000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A stored cross-site scripting vulnerability exists in PersonView.php due to incorrect use of sanitizeText() as an output sanitizer for HTML attribute context.
- **PoC References:**
  - [https://github.com/ChurchCRM/CRM/security/advisories/GHSA-pqp6-54p2-m66f](https://github.com/ChurchCRM/CRM/security/advisories/GHSA-pqp6-54p2-m66f)
- **Affected:** churchcrm version prior to 7.1.0

### [CVE-2026-23870](https://nvd.nist.gov/vuln/detail/CVE-2026-23870) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.5% chance of exploitation in 30 days (75th percentile)
- **Published:** 2026-05-06T17:16:22.043000+00:00
- **Last Modified:** 2026-10-26T19:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** A denial of service vulnerability could be triggered by sending specially crafted HTTP requests to server function endpoints, this could lead to server crashes, out-of-memory exceptions or excessive CPU usage; affecting the following packages: react-server-dom-webpack, react-server-dom-parcel, react-server-dom-turbopack (versions 19.0.0 through 19.0.5, 19.1.0 through 19.1.6, and 19.2.0 through 19.2.5).
- **PoC References:**
  - [https://github.com/facebook/react/security/advisories/GHSA-rv78-f8rc-xrxh](https://github.com/facebook/react/security/advisories/GHSA-rv78-f8rc-xrxh)
- **Affected:** N/A

### [CVE-2026-40907](https://nvd.nist.gov/vuln/detail/CVE-2026-40907) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.3% chance of exploitation in 30 days (19th percentile)
- **Published:** 2026-04-21T20:17:03.080000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** WWBN AVideo is an open source video platform. In versions 29.0 and prior, the endpoint `plugin/Live/view/Live_restreams/list.json.php` contains an Insecure Direct Object Reference (IDOR) vulnerability that allows any authenticated user with streaming permission to retrieve other users' live restream configurations, including third-party platform stream keys and OAuth tokens (access_token, refresh_token) for services like YouTube Live, Facebook Live, and Twitch. Commit d5992fff2811df4adad1d9fc7d0a5837b882aed7 fixes the issue.
- **PoC References:**
  - [https://github.com/WWBN/AVideo/commit/d5992fff2811df4adad1d9fc7d0a5837b882aed7](https://github.com/WWBN/AVideo/commit/d5992fff2811df4adad1d9fc7d0a5837b882aed7)
  - [https://github.com/WWBN/AVideo/security/advisories/GHSA-gpgp-w4x2-h3h7](https://github.com/WWBN/AVideo/security/advisories/GHSA-gpgp-w4x2-h3h7)
- **Affected:** N/A

### [CVE-2026-23863](https://nvd.nist.gov/vuln/detail/CVE-2026-23863) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-05-01T16:16:29.843000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** An attachment spoofing issue in WhatsApp for Windows prior to v2.3000.1032164386.258709 could have allowed maliciously formatted documents with embedded NUL bytes in the filename to be shown in the application as one type of file but run as an executable when opened. We have not seen evidence of exploitation in the wild.
- **Affected:** N/A

### [CVE-2026-49059](https://nvd.nist.gov/vuln/detail/CVE-2026-49059) (Modified)
- **CVSS Base Score:** 4.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (14th percentile)
- **Published:** 2026-05-27T15:16:33.847000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** URL Redirection to Untrusted Site ('Open Redirect') vulnerability in Facebook Facebook for WooCommerce allows Phishing.

This issue affects Facebook for WooCommerce: from n/a through 3.7.0.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: instagram (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-47157](https://nvd.nist.gov/vuln/detail/CVE-2026-47157) (Modified)
- **CVSS Base Score:** 6.5
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (9th percentile)
- **Published:** 2026-06-11T18:16:26.237000+00:00
- **Last Modified:** 2026-10-26T11:10:00.157000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** Yes
- **Source Verified:** Yes
- **Description:** aiograpi is an asynchronous Instagram API for Python. aiograpi versions before 0.9.10 accepted server-supplied signup challenge paths and used them to build request URLs before validating that the paths were relative Instagram API paths. If an attacker can influence a challenge response, for example through a local network, DNS, or proxy compromise, challenge handling requests could be sent outside the intended Instagram host with the client's existing session headers. Version 0.9.10 validates challenge paths before building URLs, solving captcha challenges, or submitting phone/SMS challenge forms.
- **PoC References:**
  - [https://github.com/subzeroid/aiograpi/commit/9c24151916beca622e588bfb3167c98711ff744f](https://github.com/subzeroid/aiograpi/commit/9c24151916beca622e588bfb3167c98711ff744f)
  - [https://github.com/subzeroid/aiograpi/pull/274](https://github.com/subzeroid/aiograpi/pull/274)
  - [https://github.com/subzeroid/aiograpi/releases/tag/0.9.10](https://github.com/subzeroid/aiograpi/releases/tag/0.9.10)
  - [https://github.com/subzeroid/aiograpi/security/advisories/GHSA-jh37-x3fv-4x72](https://github.com/subzeroid/aiograpi/security/advisories/GHSA-jh37-x3fv-4x72)
- **Affected:** N/A

### [CVE-2026-23866](https://nvd.nist.gov/vuln/detail/CVE-2026-23866) (Modified)
- **CVSS Base Score:** 4.3
- **Severity:** MEDIUM
- **EPSS:** 0.5% chance of exploitation in 30 days (41st percentile)
- **Published:** 2026-05-01T16:16:29.980000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Incomplete validation of AI rich response messages for Instagram Reels in WhatsApp for iOS v2.25.8.0 to v2.26.15.72 and WhatsApp for Android v2.25.8.0 to v2.26.7.10 could have allowed a user to trigger processing of media content from an arbitrary URL on another user’s device, including triggering OS-controlled custom URL scheme handlers. We have not seen evidence of exploitation in the wild.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: microsoft (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-23666](https://nvd.nist.gov/vuln/detail/CVE-2026-23666) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 1.3% chance of exploitation in 30 days (71st percentile)
- **Published:** 2026-04-14T18:16:44.507000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper input validation in .NET Framework allows an unauthorized attacker to deny service over a network.
- **Affected:** .net_framework version 3.5 through 4.8.1

### [CVE-2026-23653](https://nvd.nist.gov/vuln/detail/CVE-2026-23653) (Modified)
- **CVSS Base Score:** 5.7
- **Severity:** MEDIUM
- **EPSS:** 0.7% chance of exploitation in 30 days (54th percentile)
- **Published:** 2026-04-14T18:16:44.137000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Improper neutralization of special elements used in a command ('command injection') in GitHub Copilot and Visual Studio Code allows an authorized attacker to disclose information over a network.
- **Affected:** github_copilot_chat


[[PAGE_BREAK]]

## Vendor: veeam (Total 2 | New 0 | Modified 2 | Unscored 0)

### [CVE-2026-32997](https://nvd.nist.gov/vuln/detail/CVE-2026-32997) (Modified)
- **CVSS Base Score:** 8.6
- **Severity:** HIGH
- **EPSS:** 0.5% chance of exploitation in 30 days (44th percentile)
- **Published:** 2026-05-28T05:16:35.793000+00:00
- **Last Modified:** 2026-10-26T12:10:00.130000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability allowing an authenticated user with the Backup Administrator role to write arbitrary files on Linux-based Veeam Backup & Replication server.
- **Affected:** N/A

### [CVE-2026-21709](https://nvd.nist.gov/vuln/detail/CVE-2026-21709) (Modified)
- **CVSS Base Score:** 6.7
- **Severity:** MEDIUM
- **EPSS:** 0.2% chance of exploitation in 30 days (6th percentile)
- **Published:** 2026-04-17T16:16:36.413000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A vulnerability allowing a local attacker with administrator privileges to bypass Windows Driver Signature Enforcement.
- **Affected:** N/A


[[PAGE_BREAK]]

## Vendor: vmware (Total 3 | New 0 | Modified 3 | Unscored 0)

### [CVE-2026-22738](https://nvd.nist.gov/vuln/detail/CVE-2026-22738) (Modified)
- **CVSS Base Score:** 9.8
- **Severity:** CRITICAL
- **EPSS:** 1.1% chance of exploitation in 30 days (66th percentile)
- **Published:** 2026-03-27T06:16:37.663000+00:00
- **Last Modified:** 2026-10-26T21:10:00.170000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** A SpEL injection vulnerability exists in SimpleVectorStore when a user-supplied value is used as a filter expression key. A malicious actor could exploit this to execute arbitrary code.
- **Affected:** spring_ai version from 1.0.0 before 1.0.5, from 1.1.0 before 1.1.4

### [CVE-2026-22743](https://nvd.nist.gov/vuln/detail/CVE-2026-22743) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.3% chance of exploitation in 30 days (17th percentile)
- **Published:** 2026-03-27T06:16:37.977000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Spring AI's spring-ai-neo4j-store contains a Cypher injection vulnerability in Neo4jVectorFilterExpressionConverter.
- **Affected:** spring_ai version 1.0.0 through 1.0.5, 1.1.0 through 1.1.4

### [CVE-2026-22750](https://nvd.nist.gov/vuln/detail/CVE-2026-22750) (Modified)
- **CVSS Base Score:** 7.5
- **Severity:** HIGH
- **EPSS:** 0.2% chance of exploitation in 30 days (12th percentile)
- **Published:** 2026-04-10T08:16:24.787000+00:00
- **Last Modified:** 2026-10-26T22:10:00.163000+00:00
- **Known Exploited (KEV):** No
- **PoC Available:** No
- **Source Verified:** Yes
- **Description:** Silently ignored SSL configuration in Spring Cloud Gateway when using spring.ssl.bundle property.
- **Affected:** spring_cloud_gateway version 4.2.0


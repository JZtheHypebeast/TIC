# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-24 08:48 UTC
**Window:** Last 24 hours
**Collected:** 28 items

## 1. [Python Vulnerability Enables Out-of-Bounds Write on Windows](https://gbhackers.com/python-vulnerability-enables-out-of-bounds/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T07:15:11+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-3298) has been discovered in Python's asyncio module on Windows, allowing attackers to write data beyond allocated memory boundaries.
**Technical Analysis:** The vulnerability exists in the sock_recvfrom_into() method of asyncio.ProactorEventLoop due to a missing boundary check on the data buffer when using the nbytes parameter. This allows excess network response data to overwrite adjacent memory regions, potentially leading to memory corruption or arbitrary code execution.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-3298

**IOCs:**
- domain: cve.org

**Detection Artifacts:**
- Unusual network activity with asyncio-based networking: Monitor for unusual network activity involving asyncio-based networking, especially using sock_recvfrom_into() with the nbytes argument. [Network]
- Memory corruption or crashes in Python applications: Monitor for memory corruption or crashes in Python applications that rely on asyncio-based networking. [Endpoint]

[[PAGE_BREAK]]

## 2. [Hackers Exploit Ollama Model Uploads to Leak Server Data](https://gbhackers.com/hackers-exploit-ollama-model-uploads-to-leak-server-data/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T06:57:18+00:00_

**Summary:** Hackers are exploiting an unpatched vulnerability in Ollama's model quantization engine to steal sensitive server data by uploading malicious AI model files.
**Technical Analysis:** The exploit works by combining three factors: the engine trusting file metadata without checking its actual size, using unsafe memory operations in Go, and accidentally writing leaked memory to a new model layer. This allows attackers to silently read and extract sensitive data temporarily stored in the system's memory during normal operations.
**Financial Relevance:** 45/100 (moderate) [#########-----------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-5757

**Detection Artifacts:**
- Unauthorized AI Model Uploads: Monitor network traffic for suspicious AI model uploads and investigate any unusual activity related to Ollama deployments. [Network]
- Sensitive Data Exposure: Monitor system logs for signs of sensitive data exposure, such as API key theft or private user data extraction. [Endpoint]

[[PAGE_BREAK]]

## 3. [China-Linked Hackers Hide Behind Compromised Routers](https://gbhackers.com/compromised-routers/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T06:26:11+00:00_

**Summary:** China-linked hackers are using compromised routers to build covert networks for stealthy cyber operations, making it harder to detect and block.
**Technical Analysis:** Attackers use these networks to conduct reconnaissance, deliver malware, support C2 communications, and facilitate data exfiltration. The traffic originates from legitimate but compromised devices, making it difficult for defenders to distinguish between benign and malicious activity.
**Financial Relevance:** 39/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Anomalous IoT device traffic: Monitor for unusual access patterns from IoT devices and SOHO routers. [Network]
- Covert network indicators: Use dynamic threat intelligence feeds to identify known covert network indicators in real-time. [Dynamic Threat Intelligence]

[[PAGE_BREAK]]

## 4. [Hackers Track 900+ React2Shell Exploits via Telegram Bots](https://gbhackers.com/900-react2shell-exploited/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T05:36:43+00:00_

**Summary:** Hackers are using Telegram bots and AI tooling to exploit the React2Shell vulnerability (CVE-2025-55182) on a large scale, compromising over 900 companies.
**Technical Analysis:** The attackers use a dedicated module in the Bissa scanner platform to scan internet-facing targets for the CVE-2025-55182 vulnerability. Once exploited, they harvest sensitive data, including .env files, cloud metadata, and Kubernetes service accounts. The attackers also use AI-assisted exploitation workflow, with Claude Code and OpenClaw integrated into their operation.
**Financial Relevance:** 59/100 (high) [############--------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2025-55182, CVE-2025-9501

**IOCs:**
- domain: denemekulubum.com.tr
- domain: s3.filebase.com
- filetype: next.js
- domain: cs2.ip.thc.org

**Detection Artifacts:**
- Unpatched React2Shell vulnerability detection: Monitor for suspicious HTTP requests to internet-facing systems, particularly those with unpatched React Server Components or Next.js installations. [Network]
- Telegram bot activity detection: Monitor for unusual Telegram-related activity on endpoints, such as unexpected bot messages or login attempts. [Endpoint]

[[PAGE_BREAK]]

## 5. [Hackers Exploit SS7 and Diameter Flaws to Track Mobile Users Globally](https://gbhackers.com/hackers-exploit-ss7-and-diameter-flaws/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T05:14:54+00:00_

**Summary:** Hackers exploit SS7 and Diameter flaws to track mobile users globally without interacting directly with their devices.
**Technical Analysis:** The attackers use spoofed operator identities across multiple countries to evade firewalls. They then send malicious SMS with hidden SIM commands to extract location, bypassing Diameter firewalls and exploiting older SS7 flaws. This allows them to complete their location-tracking operations by simultaneously querying both 3G and 4G networks.
**Financial Relevance:** 38/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Anomalous signaling traffic across multiple networks: Monitor for suspicious signaling traffic between mobile operators, particularly if it involves spoofed operator identities or malicious queries. [Network]
- Malicious SMS with hidden SIM commands: Detect and block SMS messages containing hidden SIM commands that attempt to extract location information from devices. [Endpoint]

[[PAGE_BREAK]]

## 6. [Ransomware Gang Unveils Custom Data-Theft Tool](https://gbhackers.com/custom-data-theft-tool/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T04:51:31+00:00_

**Summary:** Ransomware gang Trigona has introduced a custom-built data exfiltration tool to steal sensitive data with greater precision and stealth. The tool uses parallel data transfer, connection rotation, selective data targeting, and built-in authentication.
**Technical Analysis:** The attackers use a proprietary tool called uploader_client.exe, which communicates with a hardcoded, attacker-controlled server. The tool has several features designed to improve speed, efficiency, and evasion during data theft operations. It uses up to five simultaneous connections per file, automatically rotates TCP connections after transferring approximately 2,048 MB of data, and allows attackers to skip large, low-value files such as video and audio formats. Observed supporting toolchain includes: uploader_client.exe, hrsword, pchunter, gmer, ydark, wktools, dumpguard, stpprocessmonitorbyovd, powerrun, anydesk, mimikatz, nirsoft.
**Financial Relevance:** 48/100 (moderate) [##########----------] | confidence=low
**Classification:** tooling_kit
**Threat Actor:** Trigona

**IOCs:**
- domain: uploader_client.exe
- executable: HRSword

**Detection Artifacts:**
- Parallel data transfer detection: Monitor for simultaneous connections per file, indicating parallel data transfer. [Network]
- Connection rotation detection: Detect automatic TCP connection rotation after transferring approximately 2,048 MB of data. [Network]

[[PAGE_BREAK]]

## 7. [Hackers Impersonate IT Helpdesk Staff to Breach Firms via Microsoft Teams](https://gbhackers.com/hackers-impersonate-it-helpdesk-staff-microsoft-teams/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T04:48:28+00:00_

**Summary:** Hackers impersonate IT helpdesk staff to breach firms via Microsoft Teams using social engineering and custom malware.
**Technical Analysis:** The attackers use a mix of social engineering and custom malware to infiltrate corporate networks. They send an email bombing campaign, followed by a Microsoft Teams message from an external account posing as IT support. The victim is tricked into downloading a sophisticated malware suite that steals sensitive company data. The malware includes an AutoHotkey script that sets up scheduled tasks in Windows for persistence and deploys a custom 'SNOW' malware ecosystem. This toolset operates as a coordinated pipeline to control the infected system, including a malicious Chromium browser extension, a Python network tunneler, and a Python-based bindshell.
**Financial Relevance:** 38/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** UNC6692
**MITRE Techniques:** T1204 (User Execution), T1053.005 (Scheduled Task), T1059.006 (Python)

**IOCs:**
- domain: us-west-2.amazonaws.com
- domain: sad4w7h913-b4a57f9c36eb.herokuapp.com
- domain: service-page-11369-28315-outlook.s3.us-west-2.amazonaws.com

**Detection Artifacts:**
- Phishing and credential abuse detection: Monitor for unusual Microsoft Teams activity, such as unexpected login attempts or data transfers. [Network]

[[PAGE_BREAK]]

## 8. [Bitwarden CLI Compromised After Malicious GitHub Actions Workflow](https://gbhackers.com/bitwarden-cli-compromised/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T04:31:19+00:00_

**Summary:** Bitwarden's CLI package was compromised by a malicious GitHub Actions workflow, allowing attackers to steal credentials and data. The breach is part of the Checkmarx supply chain campaign.
**Technical Analysis:** The attackers abused a GitHub Action in Bitwarden's CI/CD pipeline to inject malicious code into the npm package. The malware contains a Russian locale kill switch and steals GitHub tokens, cloud credentials, and SSH keys. It also creates public GitHub repositories under the victim's account and injects itself into shell profiles.
**Financial Relevance:** 42/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- url: https://audit.checkmarx
- ip: 94.154.172.43 (scope=public; details=https://audit)
- domain: audit.checkmarx.cx
- filetype: bw1.js
- filetype: tmp.987654321.lock

**Detection Artifacts:**
- Unauthorized repository creation: Monitor GitHub environments for unauthorized repository creation, especially those containing Dune-related keywords or unexpected workflow files. [Cloud]
- Outbound connections to unusual infrastructure: Monitor network logs for outbound connections to unusual infrastructure or unexpected access to cloud credential stores. [Network]

[[PAGE_BREAK]]

## 9. [Vercel Confirms Security Breach Affecting Customer Accounts](https://gbhackers.com/vercel-confirms-security-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T13:12:40+00:00_

**Summary:** Vercel confirms a security breach affecting customer accounts due to unauthorized access to internal systems. The attacker compromised an employee's Google Workspace account, which led to access to Vercel's environment and exposure of non-sensitive environment variables.
**Technical Analysis:** The attacker allegedly used the compromised Context.ai tool to gain access to the employee's Google Workspace account, which then gave them access to the Vercel account. From there, they moved deeper into Vercel's environment and accessed systems used to enumerate and decrypt non-sensitive environment variables.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: context.ai

**Detection Artifacts:**
- Unauthorized access to internal systems: Monitor employee activity logs for suspicious behavior, such as unauthorized access to internal systems. [Endpoint]
- Exposure of non-sensitive environment variables: Monitor network traffic for exposure of non-sensitive environment variables and investigate potential data breaches. [Network]

[[PAGE_BREAK]]

## 10. [GitLab Fixes Flaws That Could Allow Attackers to Hijack User Sessions](https://gbhackers.com/gitlab-fixes-flaws/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T11:34:14+00:00_

**Summary:** GitLab has released emergency patches to address 11 vulnerabilities across its Community Edition (CE) and Enterprise Edition (EE), including three high-severity flaws that could allow attackers to execute malicious code, forge requests, and steal user session tokens.
**Technical Analysis:** The high-severity vulnerabilities include a Cross-Site Request Forgery (CSRF) flaw in the GraphQL API, an improper path validation bug in the Web IDE asset, and a Cross-Site Scripting (XSS) flaw in the Storybook development environment. These flaws could allow attackers to execute malicious code, forge requests, and steal user session tokens.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-4922, CVE-2026-5816, CVE-2026-5262, CVE-2025-0186, CVE-2026-1660, CVE-2025-6016, CVE-2025-3922, CVE-2026-6515, CVE-2026-5377, CVE-2026-3254, CVE-2025-9957

**IOCs:**
- domain: gitlab.com

**Detection Artifacts:**
- GraphQL API CSRF detection: Monitor for suspicious GraphQL mutations on behalf of authenticated users, particularly those originating from untrusted sources. [Network]
- Web IDE asset path validation detection: Monitor for attempts to execute arbitrary JavaScript inside a victim’s browser session, particularly through unauthenticated user interactions with the Web IDE asset. [Endpoint]

[[PAGE_BREAK]]

## 11. [Hackers exploit file upload bug in Breeze Cache WordPress plugin](https://www.bleepingcomputer.com/news/security/hackers-exploit-file-upload-bug-in-breeze-cache-wordpress-plugin/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T21:33:45+00:00_

**Summary:** Hackers are exploiting a critical vulnerability in the Breeze Cache WordPress plugin, allowing arbitrary file uploads without authentication. This can lead to remote code execution (RCE) and website takeover.
**Technical Analysis:** The vulnerability stems from missing file-type validation in the 'fetch_gravatar_from_remote' function, which allows an unauthenticated attacker to upload arbitrary files to the server. Successful exploitation is possible only if the 'Host Files Locally - Gravatars' add-on is turned on, which is not the default state.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-3844

**IOCs:**
- domain: wordpress.org

**Detection Artifacts:**
- Unusual file upload attempts: Monitor for unusual file upload attempts to the server, especially if the 'Host Files Locally - Gravatars' add-on is turned on. [Network]
- General threat activity detection: Look for signs of RCE, such as suspicious process creation or network connections, on servers running the Breeze Cache plugin. [Endpoint]

[[PAGE_BREAK]]

## 12. [Bitwarden CLI npm package compromised to steal developer credentials](https://www.bleepingcomputer.com/news/security/bitwarden-cli-npm-package-compromised-to-steal-developer-credentials/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T19:21:01+00:00_

**Summary:** The Bitwarden CLI npm package was compromised to steal developer credentials. Attackers uploaded a malicious version (2026.4.0) to npm between April 22, 5:57 PM ET, and 7:30 PM ET, before it was removed.
**Technical Analysis:** The attackers used a compromised GitHub Action in Bitwarden's CI/CD pipeline to inject malicious code into the CLI npm package. The preinstall script and CLI entry point use a custom loader named bw_setup.js, which checks for the Bun runtime and downloads it if not present. The loader then uses the Bun runtime to launch an obfuscated JavaScript file (bw1.js), which acts as credential-stealing malware.
**Financial Relevance:** 60/100 (high) [############--------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**IOCs:**
- domain: audit.checkmarx.cx
- filetype: bw1.js
- filetype: bw_setup.js

**Detection Artifacts:**
- Malicious npm package installation: Monitor npm package installations and detect suspicious activity, such as the download of a malicious version (2026.4.0) of the Bitwarden CLI package. [Network]
- Credential-stealing malware execution: Detect and block the execution of credential-stealing malware, such as bw1.js, which collects a wide range of secrets from infected systems. [Endpoint]

[[PAGE_BREAK]]

## 13. [Trigona ransomware attacks use custom exfiltration tool to steal data](https://www.bleepingcomputer.com/news/security/trigona-ransomware-attacks-use-custom-exfiltration-tool-to-steal-data/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T18:59:39+00:00_

**Summary:** Trigona ransomware attacks use a custom exfiltration tool to steal data from compromised environments.
**Technical Analysis:** The Trigona ransomware uses a custom command-line tool named 'uploader_client.exe' to steal data. The tool connects to a hardcoded server address and has features such as parallel uploads, TCP connection rotation after 2GB of traffic, selective file type exfiltration, and authentication key for restricted access. The attackers also use Huorong Network Security Suite's HRSword kernel driver service, PowerRun for elevated privileges, AnyDesk for remote access, Mimikatz and Nirsoft utilities for credential theft. Observed supporting toolchain includes: uploader_client.exe, hrsword, pchunter, gmer, ydark, wktools, dumpguard, stpprocessmonitorbyovd, powerrun, anydesk, mimikatz, nirsoft.
**Financial Relevance:** 50/100 (high) [##########----------] | confidence=low
**Classification:** tooling_kit

**IOCs:**
- executable: uploader_client.exe

**Detection Artifacts:**
- General threat activity detection: Monitor for suspicious activity related to uploader_client.exe, such as network connections or file modifications. [Endpoint]
- Huorong Network Security Suite HRSword kernel driver service installation: Detect the installation of HRSword kernel driver service and investigate its connection with the hardcoded server address. [Endpoint]

[[PAGE_BREAK]]

## 14. [New Checkmarx supply-chain breach affects KICS analysis tool](https://www.bleepingcomputer.com/news/security/new-checkmarx-supply-chain-breach-affects-kics-analysis-tool/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T16:05:12+00:00_

**Summary:** Hackers compromised Docker images and VSCode extensions for Checkmarx KICS analysis tool to steal sensitive data from developer environments.
**Technical Analysis:** The attackers used a trojanized Docker image to download a hidden 'MCP addon' feature, which fetched secret-stealing malware. The malware targeted data processed by KICS, including GitHub tokens, cloud credentials, and environment variables, and exfiltrated it to a domain impersonating Checkmarx infrastructure.
**Financial Relevance:** 56/100 (high) [###########---------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- ip: 91.195.240.123 (scope=public; details=mapped domain checkmarx.cx)
- ip: 94.154.172.43 (scope=public; details=mapped domain audit.checkmarx.cx)
- domain: audit.checkmarx.cx
- filetype: mcpaddon.js
- domain: checkmarx.cx

**Detection Artifacts:**
- Unusual Docker image activity: Monitor Docker image downloads and look for unusual activity, such as multiple images being pulled in a short period of time. [Network]
- Suspicious VSCode extension behavior: Monitor VSCode extension activity and look for suspicious behavior, such as unexpected network connections or data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 15. [Cosmetics giant Rituals discloses data breach affecting customers](https://www.bleepingcomputer.com/news/security/cosmetics-giant-rituals-discloses-data-breach-affecting-customers/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T14:16:21+00:00_

**Summary:** Cosmetics giant Rituals discloses data breach affecting customers' personal information, including full name, email address, phone number, date of birth, gender, home address. No passwords or payment information were accessed.
**Financial Relevance:** 24/100 (low) [#####---------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- Unusual login attempts from unknown locations: Monitor for unusual login attempts from IP addresses not associated with the user's location. Investigate any suspicious activity. [Network]
- Unauthorized access to sensitive data: Monitor for unauthorized access to sensitive data, such as personal identifiable information (PII). Investigate any suspicious activity. [Endpoint]

[[PAGE_BREAK]]

## 16. [Regular Password Resets Aren’t as Safe as You Think](https://www.bleepingcomputer.com/news/security/regular-password-resets-arent-as-safe-as-you-think/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T14:10:20+00:00_

**Summary:** A recent attack on Marks & Spencer (M&S) demonstrates how attackers can use social engineering tactics, such as impersonating an employee, to gain initial access and then exploit Active Directory to extract password hashes. This allows them to crack the hashes offline and recover additional credentials.
**Technical Analysis:** The attackers exploited Active Directory to extract the NTDS.dit file, which stores password hashes for all domain users. They then cracked these hashes offline using standard tools and normal login activity, allowing them to recover additional credentials. The attackers used legitimate credentials to move laterally within the network, expanding access over several weeks before deploying ransomware.
**Financial Relevance:** 62/100 (high) [############--------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** Scattered Spider
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Unusual password reset activity: Monitor for frequent or repeated password reset requests, especially if they occur outside of normal business hours. Investigate any unusual patterns or anomalies in password reset activity. [Endpoint]
- Suspicious login activity: Monitor for suspicious login activity, such as multiple failed login attempts from the same IP address or unusual login times. Investigate any unusual patterns or anomalies in login activity. [Network]

[[PAGE_BREAK]]

## 17. [Microsoft: Some Teams users can’t join meetings after Edge update](https://www.bleepingcomputer.com/news/microsoft/microsoft-some-teams-users-cant-join-meetings-after-edge-update/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T13:18:10+00:00_

**Summary:** Microsoft Teams users are unable to join meetings due to a bug introduced by a recent Microsoft Edge browser update.
**Financial Relevance:** 18/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability

[[PAGE_BREAK]]

## 18. [UK warns of Chinese hackers using proxy networks to evade detection](https://www.bleepingcomputer.com/news/security/uk-warns-of-chinese-hackers-using-botnets-of-hijacked-consumer-devices-to-evade-detection/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T12:28:39+00:00_

**Summary:** The UK's National Cyber Security Centre warns of Chinese hackers using proxy networks of hijacked consumer devices to evade detection.
**Technical Analysis:** These massive botnets allow them to route traffic through chains of compromised devices, entering the network at one point, passing through multiple intermediate nodes, and exiting near the intended target to avoid geographic detection. The botnets are mainly made up of compromised Small Office Home Office (SOHO) routers, as well as Internet of Things (IoT) and smart devices.
**Financial Relevance:** 46/100 (moderate) [#########-----------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Botnet traffic detection: Monitor for unusual network activity, such as large-scale proxy networks or chains of compromised devices. [Network]
- Unpatched vulnerabilities detection: Scan for unpatched vulnerabilities in everyday internet-connected devices. [Endpoint]

[[PAGE_BREAK]]

## 19. [New GopherWhisper APT group abuses Outlook, Slack, Discord for comms](https://www.bleepingcomputer.com/news/security/new-gopherwhisper-apt-group-abuses-outlook-slack-discord-for-comms/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T12:06:18+00:00_

**Summary:** A previously undocumented state-backed threat actor named GopherWhisper is using a Go-based custom toolkit and legitimate services like Microsoft 365 Outlook, Slack, and Discord in attacks against government entities.
**Technical Analysis:** GopherWhisper uses a custom exfiltration tool to compress stolen data and upload it to the File.io file-sharing service. The threat actor also deployed multiple backdoors that use Slack, Discord, and the Microsoft Graph API for command-and-control (C2) communication. The malware can retrieve commands from a private Slack server, execute them using the Command Prompt, and download new payloads.
**Financial Relevance:** 42/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** GopherWhisper

**IOCs:**
- campaign_id: entified
- domain: file.io
- filetype: svchost.exe
- filetype: whisper.dll

**Detection Artifacts:**
- Unusual C2 traffic on Slack/Discord: Monitor for unusual C2 traffic on Slack and Discord, especially during working hours. [Network]
- Suspicious file uploads to File.io: Monitor for suspicious file uploads to known malicious domain, which may indicate data exfiltration. [Cloud]

[[PAGE_BREAK]]

## 20. [CISA orders feds to patch BlueHammer flaw exploited as zero-day](https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-patch-microsoft-defender-flaw-exploited-in-zero-day-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T11:05:57+00:00_

**Summary:** CISA orders federal agencies to patch Microsoft Defender flaw exploited as zero-day vulnerability CVE-2026-33825, which allows low-privileged local threat actors to gain SYSTEM permissions.
**Technical Analysis:** The BlueHammer vulnerability (CVE-2026-33825) is a privilege escalation weakness in Microsoft Defender that allows low-privileged local threat actors to gain SYSTEM permissions on unpatched devices. This is achieved by exploiting an insufficient granularity of access control, allowing attackers to bypass security controls and escalate privileges.
**Financial Relevance:** 28/100 (moderate) [######--------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-33825, CVE-2025-60710

**Detection Artifacts:**
- Unpatched Windows systems with BlueHammer vulnerability: Monitor for suspicious activity on unpatched Windows systems, particularly those with the BlueHammer vulnerability (relevant CVE). [Endpoint]

[[PAGE_BREAK]]

## 21. [LMDeploy CVE-2026-33626 Flaw Exploited Within 13 Hours of Disclosure](https://thehackernews.com/2026/04/lmdeploy-cve-2026-33626-flaw-exploited.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-24T07:24:00+00:00_

**Summary:** A high-severity SSRF vulnerability in LMDeploy, an open-source toolkit for compressing and serving LLMs, has been actively exploited within 13 hours of its public disclosure.
**Technical Analysis:** The vulnerability allows attackers to access sensitive data by exploiting a Server-Side Request Forgery (SSRF) flaw. This can be achieved through crafted HTTP requests that trick the server into making unauthorized requests on behalf of the attacker. The exact mechanics involve manipulating the server's request handling, potentially leading to data exposure.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-33626

**Detection Artifacts:**
- SSRF attempt detection: Monitor server logs for suspicious HTTP requests that may indicate a SSRF attack. Look for patterns such as unusual request headers or payloads. [Network]

[[PAGE_BREAK]]

## 22. [UNC6692 Impersonates IT Helpdesk via Microsoft Teams to Deploy SNOW Malware](https://thehackernews.com/2026/04/unc6692-impersonates-it-helpdesk-via.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T18:16:00+00:00_

**Summary:** UNC6692 threat activity cluster uses social engineering via Microsoft Teams to deploy custom malware.
**Technical Analysis:** The attackers impersonate IT helpdesk employees and convince victims to accept Microsoft Teams chat invitations, which leads to the deployment of a custom malware suite. The exact mechanism of how the malware is deployed is not described in the article.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** UNC6692, Social Engineering
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- General threat activity detection: Monitor for unsolicited Microsoft Teams chat invitations, especially those coming from unknown or suspicious accounts. [Network]

[[PAGE_BREAK]]

## 23. [Bitwarden CLI Compromised in Ongoing Checkmarx Supply Chain Campaign](https://thehackernews.com/2026/04/bitwarden-cli-compromised-in-ongoing.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T13:42:00+00:00_

**Summary:** Bitwarden CLI has been compromised as part of an ongoing supply chain campaign by Checkmarx, affecting version @bitwarden/cli@2026.4.0.
**Technical Analysis:** The attackers appear to have leveraged a malicious code in 'bw1.js' file included in the package contents to compromise Bitwarden CLI. The exact mechanism is not described in detail.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- package: @bitwarden/cli==2026.4.0
- filetype: bw1.js

**Detection Artifacts:**
- Unusual package version or file inclusion: Monitor for unusual package versions or files included in the package contents. [Endpoint]
- Malicious code execution: Detect and block malicious code execution, particularly in 'bw1.js' file. [Endpoint]

[[PAGE_BREAK]]

## 24. [ThreatsDay Bulletin: $290M DeFi Hack, macOS LotL Abuse, ProxySmart SIM Farms +25 New Stories](https://thehackernews.com/2026/04/threatsday-bulletin-290m-defi-hack.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T13:17:00+00:00_

**Summary:** A $290M DeFi hack and macOS LotL abuse are among the threats highlighted in this bulletin.
**Financial Relevance:** 41/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Unusual package installation on macOS devices: Monitor for suspicious package installations, especially those not checked by the user. [Endpoint]

[[PAGE_BREAK]]

## 25. [[Webinar] Mythos Reality Check: Beating Automated Exploitation at AI Speed](https://thehackernews.com/2026/04/webinar-mythos-reality-check-beating.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T12:03:00+00:00_

**Summary:** Hackers use AI to launch automated, large-scale exploits at an unprecedented speed, reducing the time to fix vulnerabilities to nearly zero.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Automated Exploitation Detection: Monitor for unusual traffic patterns and anomalies in network activity, particularly related to large-scale exploits. [Network]

[[PAGE_BREAK]]

## 26. [Project Glasswing Proved AI Can Find the Bugs. Who's Going to Fix Them?](https://thehackernews.com/2026/04/project-glasswing-proved-ai-can-find.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T11:30:00+00:00_

**Summary:** Project Glasswing AI model discovers software vulnerabilities, prompting postponement of public release to allow companies like Apple, Microsoft, and Google to patch bugs first.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** research

[[PAGE_BREAK]]

## 27. [China-Linked GopherWhisper Infects 12 Mongolian Government Systems with Go Backdoors](https://thehackernews.com/2026/04/china-linked-gopherwhisper-infects-12.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T09:04:00+00:00_

**Summary:** A China-linked APT group called GopherWhisper has infected 12 Mongolian government systems with Go backdoors.
**Technical Analysis:** GopherWhisper uses injectors and loaders written in Go to deploy and execute various backdoors. These tools are likely used for remote access, data exfiltration, or other malicious purposes.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** research
**Threat Actor:** GopherWhisper

**Detection Artifacts:**
- Go backdoor deployment via injector/loader: Monitor for suspicious Go executables or network traffic indicative of backdoor communication. [Endpoint]

[[PAGE_BREAK]]

## 28. [NCSC-2026-0128 [1.00] [M/H] Kwetsbaarheden verholpen in GitLab EE en CE](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0128)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-04-23T11:21:11+00:00_

**Summary:** GitLab has patched multiple vulnerabilities in their Community Edition and Enterprise Edition, affecting various components such as discussions endpoint, GraphQL API, and Virtual Registries. Authenticated users can cause Denial-of-Service due to insufficient resource limits or incorrect input validation.
**Technical Analysis:** The vulnerabilities allow authenticated users to cause Denial-of-Service by exhausting resources or executing malicious code through the GraphQL API. Additionally, unauthenticated users can execute GraphQL mutations and inject cross-site scripting (XSS) attacks. Some vulnerabilities also enable unauthorized access to Virtual Registries via misconfigured credentials.
**Financial Relevance:** 6/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability

**Detection Artifacts:**
- Suspicious Virtual Registry access: Detect and alert on suspicious access to Virtual Registries, particularly if credentials are misconfigured. [Network]

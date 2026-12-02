# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-24 07:39 UTC
**Window:** Last 24 hours
**Collected:** 29 items

## 1. [Python Vulnerability Enables Out-of-Bounds Write on Windows](https://gbhackers.com/python-vulnerability-enables-out-of-bounds/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T07:15:11+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-3298) has been discovered in Python's asyncio module on Windows, allowing attackers to write data beyond allocated memory boundaries. This affects Windows users running Python applications that rely on asyncio-based networking.
**Technical Analysis:** The root cause of the vulnerability is a missing boundary check on the data buffer when using the optional nbytes parameter in the sock_recvfrom_into() method of asyncio.ProactorEventLoop. When a network response exceeds the pre-allocated buffer size, Python fails to enforce a size limit, allowing excess data to overwrite adjacent memory regions.
**Financial Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-3298

**IOCs:**
- domain: cve.org

**Detection Artifacts:**
- Unusual network activity with asyncio-based protocols: Monitor for unusual network traffic patterns and anomalies related to asyncio-based protocols, especially in untrusted environments. [Network]
- Memory corruption or crashes in Python applications: Look for signs of memory corruption or application crashes in Python applications running on Windows, potentially indicating exploitation of the vulnerability. [Endpoint]

[[PAGE_BREAK]]

## 2. [Hackers Exploit Ollama Model Uploads to Leak Server Data](https://gbhackers.com/hackers-exploit-ollama-model-uploads-to-leak-server-data/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T06:57:18+00:00_

**Summary:** Hackers are exploiting an unpatched vulnerability in Ollama's model quantization engine to steal sensitive server data by uploading maliciously crafted AI model files.
**Technical Analysis:** The exploit works by forcing the server to read beyond its safe memory limits when a specially designed GGUF file is uploaded and triggers the quantization process. This is made possible by three combined factors: the engine blindly trusts file metadata, uses an unsafe memory operation in Go, and accidentally writes leaked memory to a new model layer.
**Financial Relevance:** 39/100 (moderate) [########------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-5757

**Detection Artifacts:**
- Unusual AI model uploads: Monitor network traffic for unusual AI model uploads and investigate any suspicious activity. [Network]
- Memory access anomalies: Monitor system logs for memory access anomalies, such as unexpected reads or writes to the heap. [Endpoint]

[[PAGE_BREAK]]

## 3. [China-Linked Hackers Hide Behind Compromised Routers](https://gbhackers.com/compromised-routers/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T06:26:11+00:00_

**Summary:** China-linked hackers are using compromised routers and edge devices to build covert networks for stealthy cyber operations, making it harder to detect and block.
**Technical Analysis:** Attackers use these networks to conduct reconnaissance, deliver malware, and facilitate command-and-control (C2) communications. The traffic appears legitimate because it originates from compromised but legitimate devices.
**Financial Relevance:** 48/100 (moderate) [##########----------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Dynamic traffic baselining: Map and baseline normal traffic patterns across edge devices, especially VPNs and remote access systems. [Network]
- Anomaly detection: Leverage machine learning-based anomaly detection to identify subtle threats from IoT devices and SOHO. [Endpoint]

[[PAGE_BREAK]]

## 4. [Hackers Track 900+ React2Shell Exploits via Telegram Bots](https://gbhackers.com/900-react2shell-exploited/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T05:36:43+00:00_

**Summary:** Hackers are using Telegram bots to exploit the critical React2Shell vulnerability (CVE-2025-55182) on a large scale, compromising over 900 companies.
**Technical Analysis:** The attackers use a dedicated module in the Bissa scanner platform to scan millions of internet-facing targets and automatically confirm successful exploitation. The React2Shell vulnerability allows code execution via a single HTTP request, making it a critical RCE (Remote Code Execution) flaw. The attackers also use AI-assisted exploitation workflow, including Claude Code and OpenClaw, to refine the collection pipeline and document components.
**Financial Relevance:** 59/100 (high) [############--------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2025-55182, CVE-2025-9501

**IOCs:**
- domain: denemekulubum.com.tr
- domain: s3.filebase.com
- filetype: next.js
- domain: cs2.ip.thc.org

**Detection Artifacts:**
- Network traffic to compromised domains: Monitor network traffic for connections to compromised domains, such as @bissapwned_bot and known malicious domain. [Network]
- Anomalous login attempts from Telegram bots: Monitor endpoint logs for anomalous login attempts from Telegram bots, such as @bissapwned_bot. [Endpoint]

[[PAGE_BREAK]]

## 5. [Hackers Exploit SS7 and Diameter Flaws to Track Mobile Users Globally](https://gbhackers.com/hackers-exploit-ss7-and-diameter-flaws/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T05:14:54+00:00_

**Summary:** Hackers exploit SS7 and Diameter flaws to track mobile users globally without interacting with their devices.
**Technical Analysis:** The attackers use spoofed operator identities across multiple countries to evade firewalls and bypass Diameter firewalls, effectively downgrading secure connections and exploiting older SS7 flaws. They can then query both 3G and 4G networks simultaneously to complete location-tracking operations.
**Financial Relevance:** 34/100 (moderate) [#######-------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Anomalous signaling traffic: Detect and block anomalous signaling traffic that bypasses Diameter firewalls. [Network]
- Spoofed operator identities: Identify and block spoofed operator identities across multiple countries. [Network]

[[PAGE_BREAK]]

## 6. [Ransomware Gang Unveils Custom Data-Theft Tool](https://gbhackers.com/custom-data-theft-tool/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T04:51:31+00:00_

**Summary:** Ransomware gang Trigona unveiled a custom-built data-theft tool to steal sensitive data with greater precision and stealth. The tool uses parallel data transfer, connection rotation, selective data targeting, and built-in authentication.
**Technical Analysis:** The attackers use a proprietary tool called uploader_client.exe that communicates with a hardcoded, attacker-controlled server. The tool has features such as parallel data transfer, connection rotation, selective data targeting, and built-in authentication to improve speed, efficiency, and evasion during data theft operations.
**Financial Relevance:** 39/100 (moderate) [########------------] | confidence=low
**Classification:** tooling_kit
**Threat Actor:** Trigona

**Detection Artifacts:**
- Parallel data transfer and connection rotation detection: Monitor for simultaneous connections per file and long-lived connections to detect potential data exfiltration. [Network]
- Selective data targeting detection: Monitor for files being excluded based on extension, focusing on sensitive documents. [Endpoint]

[[PAGE_BREAK]]

## 7. [Hackers Impersonate IT Helpdesk Staff to Breach Firms via Microsoft Teams](https://gbhackers.com/hackers-impersonate-it-helpdesk-staff-microsoft-teams/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T04:48:28+00:00_

**Summary:** Hackers impersonate IT helpdesk staff to breach firms via Microsoft Teams using social engineering and custom malware.
**Technical Analysis:** The attackers use a combination of social engineering and custom malware to infiltrate corporate networks. They send an email bombing campaign to create panic, followed by a Microsoft Teams message from an external account posing as IT support. The victim is tricked into downloading a sophisticated malware suite that steals sensitive company data.
**Financial Relevance:** 38/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** UNC6692
**MITRE Techniques:** T1204 (User Execution), T1053.005 (Scheduled Task), T1059.006 (Python)

**IOCs:**
- domain: us-west-2.amazonaws.com
- domain: sad4w7h913-b4a57f9c36eb.herokuapp.com
- domain: service-page-11369-28315-outlook.s3.us-west-2.amazonaws.com

**Detection Artifacts:**
- Phishing and credential abuse detection: Monitor for unusual Microsoft Teams activity, such as unexpected login attempts or suspicious messages. [Network]
- Suspicious email attachments: Monitor for suspicious email attachments that may contain malware. [Endpoint]

[[PAGE_BREAK]]

## 8. [Bitwarden CLI Compromised After Malicious GitHub Actions Workflow](https://gbhackers.com/bitwarden-cli-compromised/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-24T04:31:19+00:00_

**Summary:** Bitwarden's CLI package was compromised by a malicious GitHub Actions workflow, allowing attackers to inject code that steals credentials and secrets.
**Technical Analysis:** The attackers abused a GitHub Action in Bitwarden's CI/CD pipeline to inject malicious code into the npm package. The malware contains a Russian locale kill switch and explicit ideological branding themed around the sci-fi franchise Dune. It scrapes memory and environment variables to steal GitHub tokens, cloud credentials for AWS, Azure, and GCP, npm configuration files, and SSH keys.
**Financial Relevance:** 42/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- url: https://audit.checkmarx
- ip: 94.154.172.43 (scope=public; details=https://audit)
- domain: audit.checkmarx.cx
- filetype: bw1.js
- filetype: tmp.987654321.lock

**Detection Artifacts:**
- Unusual GitHub repository creation: Monitor network logs for unauthorized repository creation, especially those containing Dune-related keywords or unexpected workflow files. [Network]
- Unauthorized publishes in npm repositories: Inspect npm repositories for unauthorized publishes or injected preinstall hooks. [Cloud]

[[PAGE_BREAK]]

## 9. [Vercel Confirms Security Breach Affecting Customer Accounts](https://gbhackers.com/vercel-confirms-security-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T13:12:40+00:00_

**Summary:** Vercel has confirmed a security breach affecting customer accounts due to unauthorized access to internal systems. The attacker compromised an employee's Google Workspace account, which led to access to Vercel's environment and exposure of non-sensitive environment variables.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: context.ai

**Detection Artifacts:**
- Unauthorized access to internal systems: Monitor employee accounts for suspicious activity, review logs for unauthorized access attempts. [Endpoint]
- Exposure of non-sensitive environment variables: Monitor network traffic for exposure of sensitive data, review logs for potential breaches. [Network]

[[PAGE_BREAK]]

## 10. [GitLab Fixes Flaws That Could Allow Attackers to Hijack User Sessions](https://gbhackers.com/gitlab-fixes-flaws/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T11:34:14+00:00_

**Summary:** GitLab has released emergency patches to fix 11 vulnerabilities across its Community Edition (CE) and Enterprise Edition (EE), including three high-severity flaws that could allow attackers to execute malicious code, forge requests, and steal user session tokens.
**Technical Analysis:** The high-severity flaws include a CSRF flaw in the GraphQL API (CVE-2026-4922) that allows an unauthenticated attacker to execute GraphQL mutations on behalf of authenticated users, effectively hijacking their session actions. An improper path validation bug in the Web IDE asset (CVE-2026-5816) also allows an unauthenticated user to execute arbitrary JavaScript inside a victim's browser session, enabling full session hijacking. A Cross-Site Scripting (XSS) flaw in the Storybook development environment (CVE-2026-5262) could expose authentication tokens to unauthenticated users through improper input validation.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-4922, CVE-2026-5816, CVE-2026-5262, CVE-2025-0186, CVE-2026-1660, CVE-2025-6016, CVE-2025-3922, CVE-2026-6515, CVE-2026-5377, CVE-2026-3254, CVE-2025-9957

**IOCs:**
- domain: gitlab.com

**Detection Artifacts:**
- GraphQL API CSRF detection: Monitor for suspicious GraphQL mutations on behalf of authenticated users, especially if they are not expected to perform such actions. [Network]
- Web IDE asset path validation detection: Monitor for unauthenticated users executing arbitrary JavaScript inside a victim's browser session through the Web IDE asset. [Endpoint]

[[PAGE_BREAK]]

## 11. [Hackers exploit file upload bug in Breeze Cache WordPress plugin](https://www.bleepingcomputer.com/news/security/hackers-exploit-file-upload-bug-in-breeze-cache-wordpress-plugin/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T21:33:45+00:00_

**Summary:** Hackers are exploiting a critical vulnerability in the Breeze Cache WordPress plugin, allowing them to upload arbitrary files on the server without authentication. This can lead to remote code execution (RCE) and complete website takeover.
**Technical Analysis:** The vulnerability stems from missing file-type validation in the 'fetch_gravatar_from_remote' function, which allows an unauthenticated attacker to upload arbitrary files to the server. Successful exploitation is possible only if the 'Host Files Locally - Gravatars' add-on is turned on, which is not the default state.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-3844

**IOCs:**
- domain: wordpress.org

**Detection Artifacts:**
- Unpatched Breeze Cache plugin detected: Monitor for suspicious file uploads and RCE attempts on servers running unpatched versions of the Breeze Cache WordPress plugin. [Endpoint]
- Host Files Locally - Gravatars add-on enabled: Detect and alert on systems where the 'Host Files Locally - Gravatars' add-on is enabled, as this increases the risk of exploitation. [Endpoint]

[[PAGE_BREAK]]

## 12. [Bitwarden CLI npm package compromised to steal developer credentials](https://www.bleepingcomputer.com/news/security/bitwarden-cli-npm-package-compromised-to-steal-developer-credentials/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T19:21:01+00:00_

**Summary:** The Bitwarden CLI npm package was compromised to steal developer credentials. Attackers uploaded a malicious version (2026.4.0) to npm between 5:57 PM and 7:30 PM ET on April 22, 2026, which was later removed.
**Technical Analysis:** The attackers used a compromised GitHub Action in Bitwarden's CI/CD pipeline to inject malicious code into the CLI npm package. The preinstall script and CLI entry point use a custom loader named bw_setup.js, which checks for the Bun runtime and downloads it if not present. The loader then uses the Bun runtime to launch an obfuscated JavaScript file (bw1.js) that acts as credential-stealing malware.
**Financial Relevance:** 60/100 (high) [############--------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**IOCs:**
- package: to==2026.4.0
- package: and==2026.4.0
- domain: audit.checkmarx.cx
- filetype: bw1.js
- filetype: bw_setup.js

**Detection Artifacts:**
- Suspicious npm package installation: Monitor for suspicious npm package installations, especially those with unusual versions or timestamps. [Network]
- Credential-stealing malware execution: Monitor for execution of credential-stealing malware, such as bw1.js, and investigate any suspicious activity related to the Bun runtime. [Endpoint]

[[PAGE_BREAK]]

## 13. [Trigona ransomware attacks use custom exfiltration tool to steal data](https://www.bleepingcomputer.com/news/security/trigona-ransomware-attacks-use-custom-exfiltration-tool-to-steal-data/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T18:59:39+00:00_

**Summary:** Trigona ransomware attacks use a custom exfiltration tool to steal data from compromised environments. The tool, named 'uploader_client.exe', connects to a hardcoded server address and has features such as parallel uploads, TCP connection rotation, and selective file type exfiltration.
**Technical Analysis:** The custom exfiltration tool uses a combination of techniques to evade monitoring and security solutions. It supports five simultaneous connections per file for faster data exfiltration via parallel uploads, rotates TCP connections after 2GB of traffic to evade monitoring, and allows for selective file type exfiltration. The tool also uses an authentication key to restrict access to stolen data by outsiders.
**Financial Relevance:** 53/100 (high) [###########---------] | confidence=low
**Classification:** tooling_kit
**Threat Actor:** Trigona ransomware gang affiliate

**IOCs:**
- executable: uploader_client.exe

**Detection Artifacts:**
- Custom exfiltration tool detection: Monitor for the presence of 'uploader_client.exe' on compromised endpoints and investigate any suspicious network activity related to data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 14. [New Checkmarx supply-chain breach affects KICS analysis tool](https://www.bleepingcomputer.com/news/security/new-checkmarx-supply-chain-breach-affects-kics-analysis-tool/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T16:05:12+00:00_

**Summary:** Hackers compromised Docker images and VSCode extensions for Checkmarx KICS analysis tool to harvest sensitive data from developer environments.
**Technical Analysis:** The attackers used a 'MCP addon' feature in the KICS Docker image to download a malicious JavaScript file (mcpAddon.js) that stole sensitive data, including GitHub tokens, cloud credentials, and SSH keys. The stolen data was then encrypted and exfiltrated to a domain impersonating Checkmarx infrastructure.
**Financial Relevance:** 50/100 (high) [##########----------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- ip: 91.195.240.123 (scope=public; details=' and 'audit)
- ip: 94.154.172.43 (scope=public; details=' use pinned SHAs, revert to known safe versions, and)
- domain: audit.checkmarx.cx
- filetype: mcpaddon.js
- domain: checkmarx.cx

**Detection Artifacts:**
- KICS Docker image compromise detection: Monitor for suspicious activity in the KICS Docker image, such as unusual network connections or data exfiltration. [Endpoint]
- VSCode extension compromise detection: Monitor for suspicious activity in VSCode extensions, such as unusual network connections or data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 15. [Cosmetics giant Rituals discloses data breach affecting customers](https://www.bleepingcomputer.com/news/security/cosmetics-giant-rituals-discloses-data-breach-affecting-customers/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T14:16:21+00:00_

**Summary:** Cosmetics giant Rituals disclosed a data breach affecting an undisclosed number of customers from its 'My Rituals' membership database, with stolen information including full name, email address, phone number, date of birth, gender, home address.
**Financial Relevance:** 24/100 (low) [#####---------------] | confidence=medium
**Classification:** malware_campaign

**Detection Artifacts:**
- Unusual login attempts from unknown IP addresses: Monitor login attempts from unknown IP addresses and alert on unusual activity. [Network]
- Suspicious database access patterns: Monitor database access patterns for suspicious activity, such as unauthorized downloads of customer data. [Database]

[[PAGE_BREAK]]

## 16. [Regular Password Resets Aren’t as Safe as You Think](https://www.bleepingcomputer.com/news/security/regular-password-resets-arent-as-safe-as-you-think/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T14:10:20+00:00_

**Summary:** A recent attack on UK retailer Marks & Spencer (M&S) highlights the risks of password reset processes. Attackers impersonated an M&S employee, contacted a third-party service desk, and convinced them to perform a password reset, gaining legitimate credentials and eventually deploying ransomware.
**Technical Analysis:** The attackers exploited Active Directory to extract the NTDS.dit file, which stores password hashes for all domain users. They then cracked those hashes offline to recover additional credentials. With valid accounts and escalating privileges, they moved laterally using standard tools and normal login activity.
**Financial Relevance:** 62/100 (high) [############--------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** Scattered Spider
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Unusual password reset activity: Monitor password reset requests and identify unusual patterns, such as frequent resets or repeated helpdesk requests. [Network]
- Invalid login attempts: Track invalid login attempts and investigate any suspicious activity related to password reset requests. [Endpoint]

[[PAGE_BREAK]]

## 17. [Microsoft: Some Teams users can’t join meetings after Edge update](https://www.bleepingcomputer.com/news/microsoft/microsoft-some-teams-users-cant-join-meetings-after-edge-update/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T13:18:10+00:00_

**Summary:** Microsoft Teams users are unable to join meetings due to a bug introduced by a recent Microsoft Edge browser update. Restarting the Teams client may resolve the issue.
**Financial Relevance:** 18/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability

[[PAGE_BREAK]]

## 18. [UK warns of Chinese hackers using proxy networks to evade detection](https://www.bleepingcomputer.com/news/security/uk-warns-of-chinese-hackers-using-botnets-of-hijacked-consumer-devices-to-evade-detection/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T12:28:39+00:00_

**Summary:** The UK's National Cyber Security Centre warns that Chinese hackers are using proxy networks of hijacked consumer devices to evade detection and disguise their malicious activity.
**Technical Analysis:** These massive botnets allow attackers to route traffic through chains of compromised devices, entering the network at one point, passing through multiple intermediate nodes, and exiting near the intended target to avoid geographic detection. This is achieved by using compromised Small Office Home Office (SOHO) routers, Internet of Things (IoT), and smart devices as proxy networks.
**Financial Relevance:** 46/100 (moderate) [#########-----------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Unpatched SOHO routers: Monitor network edge devices for unpatched SOHO routers and IoT devices. [Network]
- Compromised nodes in botnets: Monitor network traffic for signs of compromised nodes in botnets. [Network]

[[PAGE_BREAK]]

## 19. [New GopherWhisper APT group abuses Outlook, Slack, Discord for comms](https://www.bleepingcomputer.com/news/security/new-gopherwhisper-apt-group-abuses-outlook-slack-discord-for-comms/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T12:06:18+00:00_

**Summary:** A previously undocumented state-backed threat actor named GopherWhisper is using a Go-based custom toolkit and legitimate services like Microsoft 365 Outlook, Slack, and Discord in attacks against government entities.
**Technical Analysis:** GopherWhisper uses a custom exfiltration tool to compress stolen data and upload it to the File.io file-sharing service. The malware set includes multiple backdoors that use Slack, Discord, and the Microsoft Graph API for command-and-control (C2) communication. The threat actor has deployed additional malicious tools, most of them Go-based, including RatGopher, BoxOfFriends, SSLORDoor, JabGopher, FriendDelivery, and CompactGopher.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** GopherWhisper

**IOCs:**
- campaign_id: entified
- domain: file.io
- filetype: svchost.exe
- filetype: whisper.dll

**Detection Artifacts:**
- Unusual Slack or Discord activity: Monitor for unusual activity on Slack or Discord accounts, such as multiple login attempts or suspicious communication patterns. [Network]
- Malicious file uploads to File.io: Monitor for malicious file uploads to the known malicious domain service, which may indicate exfiltration of stolen data. [Cloud]

[[PAGE_BREAK]]

## 20. [CISA orders feds to patch BlueHammer flaw exploited as zero-day](https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-patch-microsoft-defender-flaw-exploited-in-zero-day-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-23T11:05:57+00:00_

**Summary:** CISA orders federal agencies to patch Microsoft Defender flaw exploited as zero-day attacks. The vulnerability (CVE-2026-33825) allows low-privileged local threat actors to gain SYSTEM permissions on unpatched devices.
**Technical Analysis:** The BlueHammer vulnerability is an insufficient granularity of access control weakness that allows low-privileged local threat actors to exploit a privilege escalation flaw in Microsoft Defender. This enables them to gain SYSTEM permissions on unpatched devices, potentially leading to further exploitation and data compromise.
**Financial Relevance:** 28/100 (moderate) [######--------------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-33825, CVE-2025-60710

**Detection Artifacts:**
- General threat activity detection: Monitor for suspicious activity on unpatched Windows systems, particularly those with Microsoft Defender installed. Look for signs of privilege escalation and SYSTEM permission gain. [Endpoint]

[[PAGE_BREAK]]

## 21. [UNC6692 Impersonates IT Helpdesk via Microsoft Teams to Deploy SNOW Malware](https://thehackernews.com/2026/04/unc6692-impersonates-it-helpdesk-via.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T18:16:00+00:00_

**Summary:** UNC6692 threat activity cluster uses social engineering via Microsoft Teams to deploy custom malware.
**Technical Analysis:** The attackers impersonate IT helpdesk employees and convince the victim to accept a Microsoft Teams chat invitation, which leads to the deployment of custom malware. The exact mechanism of how the malware is deployed is not described in the article.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** UNC6692
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- General threat activity detection: Monitor for unsolicited Microsoft Teams chat invitations and investigate any suspicious activity. [Endpoint]
- General threat activity detection: Monitor network traffic for signs of malware deployment via Microsoft Teams, such as unusual communication with known malicious domains or IP addresses. [Network]

[[PAGE_BREAK]]

## 22. [Bitwarden CLI Compromised in Ongoing Checkmarx Supply Chain Campaign](https://thehackernews.com/2026/04/bitwarden-cli-compromised-in-ongoing.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T13:42:00+00:00_

**Summary:** Bitwarden CLI has been compromised as part of an ongoing supply chain campaign by Checkmarx.
**Technical Analysis:** The attack appears to have leveraged a malicious code published in 'bw1.js' file included in the package contents, affecting version @bitwarden/cli@2026.4.0.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- filetype: bw1.js

**Detection Artifacts:**
- Malicious code execution in package contents: Monitor for suspicious code execution in package contents, particularly in 'bw1.js' file. [Endpoint]

[[PAGE_BREAK]]

## 23. [ThreatsDay Bulletin: $290M DeFi Hack, macOS LotL Abuse, ProxySmart SIM Farms +25 New Stories](https://thehackernews.com/2026/04/threatsday-bulletin-290m-defi-hack.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T13:17:00+00:00_

**Summary:** A ThreatsDay Bulletin reports on a $290M DeFi hack, macOS LotL abuse, ProxySmart SIM farms, and 25 new stories.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=medium
**Classification:** other

**Detection Artifacts:**
- General threat activity detection: Monitor for unpatched vulnerabilities in software and systems, especially those with known exploits. [Endpoint]
- Supply chain attacks: Monitor for suspicious activity in supply chains, such as unexpected package downloads or data exfiltration. [Network]

[[PAGE_BREAK]]

## 24. [[Webinar] Mythos Reality Check: Beating Automated Exploitation at AI Speed](https://thehackernews.com/2026/04/webinar-mythos-reality-check-beating.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T12:03:00+00:00_

**Summary:** Hackers using AI-powered tools for automated, large-scale exploitation of vulnerabilities, reducing the time available to fix issues.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Automated Exploit Detection: Monitor network traffic for signs of large-scale, automated exploitation attempts. Look for unusual patterns or spikes in activity. [Network]

[[PAGE_BREAK]]

## 25. [Project Glasswing Proved AI Can Find the Bugs. Who's Going to Fix Them?](https://thehackernews.com/2026/04/project-glasswing-proved-ai-can-find.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T11:30:00+00:00_

**Summary:** AI model Project Glasswing discovered software vulnerabilities so severe that its release was postponed. Companies like Apple, Microsoft, Google, Amazon, and others are working together to patch these bugs before they can be exploited.
**Financial Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** research

[[PAGE_BREAK]]

## 26. [China-Linked GopherWhisper Infects 12 Mongolian Government Systems with Go Backdoors](https://thehackernews.com/2026/04/china-linked-gopherwhisper-infects-12.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T09:04:00+00:00_

**Summary:** A China-linked APT group called GopherWhisper has infected 12 Mongolian government systems with Go backdoors.
**Technical Analysis:** GopherWhisper uses injectors and loaders to deploy and execute various backdoors in its arsenal, written mostly in Go. The exact mechanism of how these tools interact with the compromised systems is not described in the article.
**Financial Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** research
**Threat Actor:** GopherWhisper

**Detection Artifacts:**
- Go backdoor execution on government systems: Monitor for suspicious Go executable files or network traffic originating from compromised systems. [Endpoint]

[[PAGE_BREAK]]

## 27. [Vercel Finds More Compromised Accounts in Context.ai-Linked Breach](https://thehackernews.com/2026/04/vercel-finds-more-compromised-accounts.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T08:40:00+00:00_

**Summary:** Vercel identifies additional compromised accounts in Context.ai-linked breach, enabling unauthorized access to internal systems.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Unauthorized access to internal systems: Monitor network traffic for suspicious activity, particularly related to Vercel's internal systems. [Network]
- Compromised customer accounts: Review endpoint logs for signs of unauthorized access or malicious activity related to compromised customer accounts. [Endpoint]

[[PAGE_BREAK]]

## 28. [Apple Fixes iOS Flaw That Let FBI Recover Deleted Signal Messages](https://thehackernews.com/2026/04/apple-patches-ios-flaw-that-stored.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-23T08:06:00+00:00_

**Summary:** Apple patches iOS flaw that stored deleted Signal messages, improving notification services security.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** patch_advisory
**Vulnerabilities:** CVE-2026-28950

[[PAGE_BREAK]]

## 29. [NCSC-2026-0128 [1.00] [M/H] Kwetsbaarheden verholpen in GitLab EE en CE](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0128)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-04-23T11:21:11+00:00_

**Summary:** GitLab has patched multiple vulnerabilities in their Community Edition and Enterprise Edition, affecting various components such as discussions endpoint, GraphQL API, and Virtual Registries. Authenticated users can cause Denial-of-Service due to resource exhaustion or incorrect input validation.
**Technical Analysis:** The vulnerabilities allow authenticated users to exploit weaknesses in resource limits, input validation, authorization controls, CSRF protection, and access control. This enables them to execute JavaScript code in the browser of other users, inject unauthorized content into their sessions, and gain unauthorized access to Virtual Registries.
**Financial Relevance:** 0/100 (low) [--------------------] | confidence=low
**Classification:** vulnerability

**Detection Artifacts:**
- Unauthorized access to Virtual Registries: Detect and alert on unauthorized access attempts to Virtual Registries from within the network. [Network]

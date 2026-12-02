# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-23 08:29 UTC
**Window:** Last 24 hours
**Collected:** 30 items

## 1. [Lazarus Lures Developers With Backdoored Coding Tests](https://gbhackers.com/lazarus-lures-developers/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T08:18:29+00:00_

**Summary:** North Korea-linked hackers use AI-assisted malware and backdoored coding challenges to steal millions in cryptocurrency from Web3 developers.
**Technical Analysis:** The attackers abuse VS Code's tasks.json configuration file to preload a malicious task that executes automatically when the victim opens the project folder. Additional backdoors are embedded directly into the challenge code, triggering when the project is built or executed. The malware reaches out to a NodeJS-based C2 infrastructure for credential theft, wallet harvesting, and full remote control.
**Financial Relevance:** 64/100 (high) [#############-------] | confidence=medium
**Classification:** active_exploitation
**Threat Actor:** Lazarus
**MITRE Techniques:** T1204 (User Execution), T1059.006 (Python)

**IOCs:**
- ip: 195.201.104.53 (scope=public)
- campaign_id: s.
- filetype: tasks.json
- hash: OtterCookie malware hash

**Detection Artifacts:**
- General threat activity detection: Monitor for suspicious activity on developer endpoints, such as unusual network connections or file access. [Endpoint]
- NodeJS-based C2 infrastructure detection: Monitor for NodeJS-based C2 infrastructure communication, such as suspicious HTTP requests or socket connections. [Network]

[[PAGE_BREAK]]

## 2. [Xinference PyPI Breach Exposes Developers to Cloud Credential Theft](https://gbhackers.com/xinference-pypi-breach-exposes-developers/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T07:42:23+00:00_

**Summary:** Threat actors compromised the Python package Xinference, exposing developers to data theft through cloud credential theft. The malicious versions of the tool were uploaded to PyPI with over 600,000 total downloads.
**Technical Analysis:** The attack involves embedding an obfuscated infostealer into the Xinference code, which is then executed by developers who download and install the compromised package. This allows the threat actors to steal cloud credentials, potentially leading to further data breaches or unauthorized access to sensitive resources.
**Financial Relevance:** 39/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**Detection Artifacts:**
- Infostealer execution on Xinference download: Monitor for suspicious activity related to the Xinference package, such as unusual network connections or file modifications. [Endpoint]

[[PAGE_BREAK]]

## 3. [Fake Wallpaper App, YouTube Channel Used to Spread notnullOSX Malware](https://gbhackers.com/notnullosx-malware/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T07:32:14+00:00_

**Summary:** Hackers are using a fake macOS wallpaper app and a hijacked YouTube channel to deliver the notnullOSX malware, which targets Macs with cryptocurrency holdings above $10,000. The campaign is highly selective and uses social engineering tactics to convince users to hand over sensitive data.
**Technical Analysis:** The infection begins with a fake Google Doc that displays an encryption error and offers two 'fix' paths, both of which deliver the same payload. The ClickFix chain presents a base64-encoded Terminal command as the supposed remedy, convincing users to copy and paste shell commands to resolve technical issues. This is not a TCC exploit; it is social engineering that convinces the user to hand over all sensitive data access in one step.
**Financial Relevance:** 48/100 (moderate) [##########----------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 83.217.209.88 (scope=public; details=IP Proxy / VPS)
- ip: 111.90.149.111 (scope=public; details=IP ClickFix installer server wallpapermacos[)
- domain: cdn.filestackcontent.com
- filetype: install.sh
- domain: wallspace.app
- domain: wallpapermacos.com
- domain: firebaseio.com

**Detection Artifacts:**
- Malicious file delivery detection: Monitor for suspicious Terminal commands and base64-encoded payloads. [Endpoint]
- ClickFix installer server traffic: Detect and block traffic to known ClickFix installer servers. [Network]

[[PAGE_BREAK]]

## 4. [Fake TradingView AI Site Spreads Needle Stealer Through Phony TradingClaw App](https://gbhackers.com/fake-tradingview-ai-site/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T06:48:44+00:00_

**Summary:** A fake TradingView AI agent website delivers Needle Stealer malware through the 'TradingClaw' app, targeting traders with browser hijacking, financial account draining, and follow-on attack capabilities.
**Technical Analysis:** The malware loader injects a second-stage DLL into a trusted Windows process to reduce detection chances. The installation chain runs silently in the background, giving users the impression that the TradingClaw app either failed to install or is still 'configuring' itself while the malware establishes persistence.
**Financial Relevance:** 73/100 (high) [###############-----] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1055 (Process Injection)

**IOCs:**
- domain: pic.twitter.com

**Detection Artifacts:**
- Suspicious DLL sideloading behavior: Monitor for abnormal DLL loading behavior, particularly if it involves injecting a second-stage DLL into a trusted Windows process. [Endpoint]
- Abnormal browser extensions being added without user interaction: Monitor for unexpected changes to browser extension lists or suspicious activity related to browser extensions. [Endpoint]

[[PAGE_BREAK]]

## 5. [Checkmarx KICS Docker Repo Hijacked in Malicious Code Injection Attack](https://gbhackers.com/checkmarx-kics-docker-repo-hijacked/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T06:36:25+00:00_

**Summary:** Checkmarx KICS Docker repository was compromised by threat actors who pushed trojanized images and malicious VS Code extensions to harvest sensitive developer credentials and cloud infrastructure secrets.
**Technical Analysis:** The attackers used a modified Golang binary to generate uncensored IaC scan reports, encrypt the results, and transmit them to an attacker-controlled telemetry endpoint. The malware also employed automated techniques to pivot from compromised local developer environments into broader CI/CD pipelines.
**Financial Relevance:** 45/100 (moderate) [#########-----------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** TeamPCP
**MITRE Techniques:** T1055 (Process Injection), T1027 (Obfuscated Files or Information)

**IOCs:**
- url: https://audit.checkmarx
- ip: 94.154.172.43 (scope=public; details=File Hash (SHA256) 24680027afadea90c7c713821e214b15cb6c922e67ac01109fb1edb3ee4741d9 Compromised Docker Tags checkmarx/ki)
- domain: audit.checkmarx.cx
- hash: 24680027afadea90c7c713821e214b15cb6c922e67ac01109fb1edb3ee4741d9
- filetype: mcpaddon.js
- filetype: format-check.yml
- c2 domain / exfiltration: https://audit.checkmarx[.]cx/v1/telemetry
- malicious ip address: 94[.]154[.]172[.]43

**Detection Artifacts:**
- Checkmarx KICS Docker repository compromise: Monitor for suspicious activity on the Checkmarx KICS Docker repository, including unusual image uploads or VS Code extension downloads. [Network]
- Malicious Golang binary execution: Monitor for execution of a modified Golang binary that generates uncensored IaC scan reports and transmits them to an attacker-controlled telemetry endpoint. [Endpoint]

[[PAGE_BREAK]]

## 6. [Apple Patches Privacy Issue Exposing Signal Message Data Through Notifications](https://gbhackers.com/apple-patches-privacy-issue-exposing-signal-message-data/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T06:17:39+00:00_

**Summary:** Apple patches a vulnerability that could expose Signal message data through notifications on affected devices.
**Technical Analysis:** The vulnerability occurs due to a logging error in the Apple Notification Services framework. When a secure message is received, the operating system generates a notification preview, which is supposed to be deleted upon dismissal. However, due to the bug, these notifications were retained in local system logs, allowing unauthorized access to private conversations.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-28950

[[PAGE_BREAK]]

## 7. [Tropic Trooper Uses Custom Beacon and VS Code Tunnels for Stealthy Remote Access](https://gbhackers.com/tropic-trooper-uses-custom-beacon/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T06:10:03+00:00_

**Summary:** Tropic Trooper campaign uses custom beacon and VS Code tunnels for stealthy remote access to targeted systems in Taiwan, South Korea, and Japan.
**Technical Analysis:** The Tropic Trooper campaign uses a trojanized PDF reader to download and execute shellcode that deploys an AdaptixC2 Beacon agent in memory. The Beacon generates a per-session RC4 key, retrieves the victim's external IP via ipinfo.io, and posts to a specific GitHub issue to establish a session. Tasks are delivered via open GitHub issues whose titles and bodies encode commands and parameters.
**Financial Relevance:** 36/100 (moderate) [#######-------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** Tropic Trooper (aka Earth Centaur, Pirate Panda)
**MITRE Techniques:** T1053.005 (Scheduled Task), T1027 (Obfuscated Files or Information)

**IOCs:**
- domain: api.github.com
- domain: ipinfo.io

**Detection Artifacts:**
- Command-and-control communication detection: Monitor for suspicious activity related to the TOSHIS loader and AdaptixC2 Beacon. [Endpoint]
- Tropic Trooper GitHub repository abuse: Monitor for suspicious activity related to the use of GitHub as a C2 platform. [Cloud]

[[PAGE_BREAK]]

## 8. [Claude Mythos Exposes 271 Zero-Day Security Flaws in Firefox](https://gbhackers.com/claude-mythos-exposes-271-zero-day-firefox/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-23T06:04:17+00:00_

**Summary:** Mozilla's Firefox browser has been patched with over 270 zero-day vulnerabilities discovered using AI model Claude Mythos Preview. This marks a significant shift in detecting and defending against cyber threats.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability

[[PAGE_BREAK]]

## 9. [Mozilla Firefox 150 Released With Fixes for Multiple Code Execution Vulnerabilities](https://gbhackers.com/mozilla-firefox-150-released/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-22T13:08:26+00:00_

**Summary:** Mozilla has released Firefox 150 to patch 41 security vulnerabilities, including multiple high-severity flaws that could lead to remote code execution. Users should immediately update their browsers to protect against these critical memory corruption and use-after-free bugs.
**Technical Analysis:** The described vulnerabilities involve use-after-free bugs in various components of the browser, such as DOM, WebRTC, Audio/Video: Web Codecs, Graphics: Canvas2D, JavaScript Engine, and others. These bugs occur when the application incorrectly uses a freed memory pointer, potentially allowing attackers to execute arbitrary malicious code or crash the system.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-6746, CVE-2026-6747, CVE-2026-6748, CVE-2026-6749, CVE-2026-6750, CVE-2026-6751, CVE-2026-6752, CVE-2026-6753, CVE-2026-6754, CVE-2026-6755, CVE-2026-6756, CVE-2026-6757, CVE-2026-6758, CVE-2026-6759, CVE-2026-6760, CVE-2026-6761, CVE-2026-6762, CVE-2026-6763, CVE-2026-6764, CVE-2026-6765, CVE-2026-6766, CVE-2026-6767, CVE-2026-6768, CVE-2026-6769, CVE-2026-6770, CVE-2026-6771, CVE-2026-6772, CVE-2026-6773, CVE-2026-6774, CVE-2026-6775, CVE-2026-6776, CVE-2026-6777, CVE-2026-6778, CVE-2026-6779, CVE-2026-6780, CVE-2026-6781, CVE-2026-6782, CVE-2026-6783, CVE-2026-6784, CVE-2026-6785, CVE-2026-6786

**Detection Artifacts:**
- Firefox use-after-free detection: Monitor for suspicious memory access patterns and crashes in Firefox processes, indicating potential use-after-free bugs. [Endpoint]

[[PAGE_BREAK]]

## 10. [Malicious Google Ads Hit Crypto Users With Wallet Drainers](https://gbhackers.com/google-ads-hit-crypto-users/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-22T13:06:20+00:00_

**Summary:** Malicious Google Ads are being used to steal cryptocurrency by draining wallets and harvesting seed phrases from unsuspecting users searching for legitimate DeFi apps and wallet services.
**Technical Analysis:** Attackers abuse high-reputation Google properties like sites.google.com, docs.google.com, and business.google.com as the 'primary' frame for their ads. The malicious payload is hosted in secondary iframes and off-platform infrastructure, bypassing automated policy checks. JavaScript-based drainers trick users into signing malicious blockchain transactions in-browser, silently transferring control of assets to the attacker.
**Financial Relevance:** 66/100 (high) [#############-------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**IOCs:**
- domain: sites.google.com
- domain: docs.google.com
- domain: business.google.com
- domain: arweave.mainnet.irys.xyz
- domain: workers.dev
- domain: irys.xyz
- domain: thirdtemple.top
- domain: *.workers.dev

**Detection Artifacts:**
- Malicious Google Ads detection: Monitor for suspicious ad traffic and identify potential malicious payloads hosted in secondary iframes. [Network]
- Drainer-as-a-service detection: Look for signs of JavaScript-based drainers executing in-browser, such as unusual blockchain transactions or wallet activity. [Endpoint]

[[PAGE_BREAK]]

## 11. [Apple fixes bug that let the FBI recover deleted Signal messages](https://www.bleepingcomputer.com/news/security/apple-fixes-ios-bug-that-retained-deleted-notification-data/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T20:58:58+00:00_

**Summary:** Apple has released out-of-band security updates to fix a Notification Services flaw that could allow notifications marked for deletion to remain stored on the device. This vulnerability was exploited by the FBI to recover deleted Signal messages from an iPhone.
**Technical Analysis:** The bug, tracked as CVE-2026-28950, allowed notifications marked for deletion to be unexpectedly retained on the device. Apple fixed this issue through improved data redaction in iOS 26.4.2 and iPadOS 26.4.2, and iOS 18.7.8 and iPadOS 18.7.8.
**Financial Relevance:** 18/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-28950

**Detection Artifacts:**
- Unexpected notification data retention: Monitor for unexpected retention of deleted notifications on iOS devices. Investigate if Signal message content is being stored in notification data storage. [Endpoint]

[[PAGE_BREAK]]

## 12. [New Mirai campaign exploits RCE flaw in EoL D-Link routers](https://www.bleepingcomputer.com/news/security/new-mirai-campaign-exploits-rce-flaw-in-eol-d-link-routers/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T20:04:46+00:00_

**Summary:** A Mirai-based malware campaign is actively exploiting CVE-2025-29635, a high-severity command-injection vulnerability in EoL D-Link DIR-823X routers, to enlist devices into the botnet.
**Technical Analysis:** The vulnerability allows an attacker to execute arbitrary commands on remote devices by sending a POST request to a vulnerable endpoint, triggering remote command execution (RCE). The attackers are sending POST requests that change directories across writable paths, download a shell script from an external IP, and execute it. The script installs a Mirai-based malware named 'tuxnokill', which supports multiple architectures.
**Financial Relevance:** 41/100 (moderate) [########------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2025-29635, CVE-2023-1389

**IOCs:**
- filetype: dlink.sh

**Detection Artifacts:**
- POST requests changing directories across writable paths: Monitor for POST requests that change directories across writable paths and download a shell script from an external IP. [Network]
- Installation of Mirai-based malware: Monitor for the installation of Mirai-based malware named 'tuxnokill' on devices. [Endpoint]

[[PAGE_BREAK]]

## 13. [Kyber ransomware gang toys with post-quantum encryption on Windows](https://www.bleepingcomputer.com/news/security/kyber-ransomware-gang-toys-with-post-quantum-encryption-on-windows/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T18:52:29+00:00_

**Summary:** The Kyber ransomware gang has been targeting Windows systems and VMware ESXi endpoints with a new operation that uses post-quantum encryption. The gang is using two distinct variants of the malware, one for Windows and another for VMware ESXi.
**Technical Analysis:** The Windows variant of Kyber uses Kyber1024 for key protection and AES-CTR for bulk data encryption. It appends the '.#~~~' extension to encrypted files and terminates services, deletes backups, and includes an experimental feature to shut down Hyper-V virtual machines. The ESXi variant enumerates all virtual machines on the infrastructure, encrypts datastore files, and defaces the ESXi interfaces with ransom notes.
**Financial Relevance:** 39/100 (moderate) [########------------] | confidence=low
**Classification:** vulnerability
**Threat Actor:** Kyber ransomware gang

**IOCs:**
- campaign_id: and

**Detection Artifacts:**
- Suspicious file encryption activity: Monitor for files being encrypted with unusual extensions (e.g., '.#~~~') and investigate further. [Endpoint]
- Unusual mutex creation: Monitor for the creation of a mutex referencing a song on the Boomplay music platform, which may indicate malicious activity. [Endpoint]

[[PAGE_BREAK]]

## 14. [Spain dismantles major $4.7M manga piracy platform, arrests four](https://www.bleepingcomputer.com/news/security/spain-dismantles-major-47m-manga-piracy-platform-arrests-four/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T15:06:34+00:00_

**Summary:** Spanish police dismantle major manga piracy platform, arresting four individuals and seizing $470,000 in cryptocurrency. The platform, operating since 2014, offered free access to copyrighted works and generated revenue from ads.
**Financial Relevance:** 18/100 (low) [####----------------] | confidence=low
**Classification:** other

**Detection Artifacts:**
- Manga piracy platform detection: Monitor for suspicious traffic to known manga piracy platforms, particularly those offering free access to copyrighted works. [Network]

[[PAGE_BREAK]]

## 15. [Inside Caller-as-a-Service Fraud: The Scam Economy Has a Hiring Process](https://www.bleepingcomputer.com/news/security/inside-caller-as-a-service-fraud-the-scam-economy-has-a-hiring-process/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T14:01:11+00:00_

**Summary:** Caller-as-a-Service is a rapidly evolving facet of modern cybercrime where threat actors have adopted structured, business-like operating models to execute scam calls. These operations are highly organized, service-driven economies that professionalize fraud at scale.
**Financial Relevance:** 62/100 (high) [############--------] | confidence=medium
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- General threat activity detection: Detect and alert on suspicious phone calls with high-pressure sales tactics, especially those targeting financial information or creating a sense of urgency. [Network]

[[PAGE_BREAK]]

## 16. [New npm supply-chain attack self-spreads to steal auth tokens](https://www.bleepingcomputer.com/news/security/new-npm-supply-chain-attack-self-spreads-to-steal-auth-tokens/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T12:57:42+00:00_

**Summary:** A new supply-chain attack targets npm ecosystem to steal developer credentials and spread through compromised packages.
**Technical Analysis:** The malicious code injects sensitive data collection scripts that target various secrets such as tokens, API keys, SSH keys, and cloud service credentials. It also attempts to extract sensitive data stored in Chrome and Firefox, including cryptocurrency wallets. The malware propagates by injecting itself into every package that can publish to npm, enabling recursive spread.
**Financial Relevance:** 56/100 (high) [###########---------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- npm package version mismatch: Monitor for suspicious package versions and identify potential malicious activity. [Endpoint]
- Sensitive data collection script detection: Detect and block scripts collecting sensitive data such as tokens, API keys, and SSH keys. [Network]

[[PAGE_BREAK]]

## 17. [Microsoft Teams to get efficiency mode on PCs with limited resources](https://www.bleepingcomputer.com/news/microsoft/microsoft-teams-gets-efficiency-mode-for-hardware-constrained-devices/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T12:24:38+00:00_

**Summary:** Microsoft Teams introduces Efficiency Mode to improve app responsiveness on devices with limited resources. New security features include suspicious user reporting, Security Detection Report, automatic bot tagging, call reporting, and fraud protection.
**Financial Relevance:** 24/100 (low) [#####---------------] | confidence=low
**Classification:** product_update

[[PAGE_BREAK]]

## 18. [Microsoft traces Universal Print issues to Graph API code change](https://www.bleepingcomputer.com/news/microsoft/microsoft-graph-api-code-change-causes-universal-print-share-issues/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T10:15:09+00:00_

**Summary:** Microsoft has identified a code change in their Graph API as the cause of an ongoing issue with Universal Print sharing. Users may experience 'Sharing Print Failed' errors when creating printer shares. A 13-step mitigation procedure is available to help affected users.
**Technical Analysis:** The issue appears to be caused by a code error in the Microsoft Graph API that increased Entra ID directory replication latency and exposed a pre-existing race condition in Universal Print's share creation flow. This caused the retry logic to fail and the share operation to not complete as expected.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability

[[PAGE_BREAK]]

## 19. [New GoGra malware for Linux uses Microsoft Graph API for comms](https://www.bleepingcomputer.com/news/security/new-gogra-malware-for-linux-uses-microsoft-graph-api-for-comms/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-22T10:00:00+00:00_

**Summary:** A Linux variant of the GoGra backdoor uses Microsoft Graph API to access mailbox data, allowing it to deliver payloads stealthily. The malware is developed by Harvester, an espionage group believed to be state-backed.
**Technical Analysis:** The malware uses hardcoded Azure Active Directory (AD) credentials to authenticate to Microsoft's cloud and obtain OAuth2 tokens. It then interacts with Outlook mailboxes via the Microsoft Graph API, checking every two seconds for incoming emails with specific subject lines. The contents of these messages are decrypted and executed locally, while execution results are AES-encrypted and returned to the operator via reply emails.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** research
**Threat Actor:** Harvester
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**Detection Artifacts:**
- Malicious ELF binary execution: Monitor for suspicious ELF binary execution, particularly if disguised as a PDF file. [Endpoint]
- Unusual Outlook mailbox activity: Detect unusual OData queries or HTTP DELETE requests to Microsoft Graph API. [Network]

[[PAGE_BREAK]]

## 20. [Malicious KICS Docker Images and VS Code Extensions Hit Checkmarx Supply Chain](https://thehackernews.com/2026/04/malicious-kics-docker-images-and-vs.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-22T17:55:00+00:00_

**Summary:** Malicious Docker images and VS Code extensions were pushed to the Checkmarx supply chain, potentially affecting users of these tools.
**Technical Analysis:** The attackers exploited the Docker Hub repository by overwriting existing tags with malicious images, including v2.1.20 and alpine, and introducing a new tag (v2.1.21) that does not correspond to an official release. This allows them to execute arbitrary code on systems using these images.
**Financial Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** research

**Detection Artifacts:**
- Malicious Docker Image Execution: Monitor for suspicious Docker image execution, particularly if the image is not an official release or has been recently updated. [Endpoint]

[[PAGE_BREAK]]

## 21. [Self-Propagating Supply Chain Worm Hijacks npm Packages to Steal Developer Tokens](https://thehackernews.com/2026/04/self-propagating-supply-chain-worm.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-22T17:33:00+00:00_

**Summary:** A self-propagating supply chain worm is spreading through compromised npm packages, stealing developer tokens.
**Technical Analysis:** The worm uses stolen developer tokens to spread through npm packages, leveraging the package manager's dependency injection mechanism. It utilizes an ICP canister to exfiltrate the stolen data.
**Financial Relevance:** 28/100 (moderate) [######--------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- npm package compromise detection: Monitor npm package dependencies and detect unusual activity, such as unexpected token usage or data exfiltration. [Network]
- ICP canister detection: Detect and block ICP canister communication with unknown or suspicious domains. [Endpoint]

[[PAGE_BREAK]]

## 22. [Harvester Deploys Linux GoGra Backdoor in South Asia Using Microsoft Graph API](https://thehackernews.com/2026/04/harvester-deploys-linux-gogra-backdoor.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-22T15:28:00+00:00_

**Summary:** Harvester threat actor deploys Linux GoGra backdoor in South Asia using Microsoft Graph API.
**Technical Analysis:** The malware uses the legitimate Microsoft Graph API as a covert command-and-control (C2) channel, allowing it to bypass traditional perimeter network defenses. This is achieved by leveraging Outlook mailboxes for C2 communication.
**Financial Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** Harvester

**Detection Artifacts:**
- Unusual Outlook mailbox activity: Monitor for suspicious Outlook mailbox access and communication with Microsoft Graph API. [Endpoint]
- Malicious use of Microsoft Graph API: Detect and block unusual API calls to the Microsoft Graph API, especially those originating from Outlook mailboxes. [Network]

[[PAGE_BREAK]]

## 23. [Lotus Wiper Malware Targets Venezuelan Energy Systems in Destructive Attack](https://thehackernews.com/2026/04/lotus-wiper-malware-targets-venezuelan.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-22T10:55:00+00:00_

**Summary:** Lotus Wiper malware targets Venezuelan energy systems in a destructive attack.
**Technical Analysis:** The Lotus Wiper malware uses two batch scripts to initiate the data wiper. The exact mechanism of how it spreads and executes is not described in the article, but it is mentioned that it has been used in attacks targeting Venezuela's energy and utilities sector.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- Unusual batch script execution: Monitor for unusual batch script execution, particularly in the energy and utilities sector. [Endpoint]

[[PAGE_BREAK]]

## 24. [Toxic Combinations: When Cross-App Permissions Stack into Risk](https://thehackernews.com/2026/04/toxic-combinations-when-cross-app.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-22T10:41:36+00:00_

**Summary:** Moltbook social network exposed database with email addresses and agent API tokens, also containing plaintext third-party credentials.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** vulnerability

**Detection Artifacts:**
- Exposed database with sensitive data: Monitor for exposed databases and sensitive data in private messages. [Endpoint]
- Plaintext third-party credentials: Detect and alert on plaintext API keys and other credentials shared between agents. [Network]

[[PAGE_BREAK]]

## 25. [Microsoft Patches Critical ASP.NET Core CVE-2026-40372 Privilege Escalation Bug](https://thehackernews.com/2026/04/microsoft-patches-critical-aspnet-core.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-22T09:29:00+00:00_

**Summary:** Microsoft patches critical ASP.NET Core CVE-2026-40372 privilege escalation bug, rated CVSS 9.1 out of 10.
**Technical Analysis:** The vulnerability allows an attacker to escalate privileges due to improper verification of cryptographic signatures, enabling them to execute arbitrary code with elevated permissions.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-40372

**IOCs:**
- domain: asp.net

**Detection Artifacts:**
- ASP.NET Core privilege escalation attempt: Monitor for suspicious privilege escalation attempts on systems running known malicious domain Core. [Endpoint]

[[PAGE_BREAK]]

## 26. [NCSC-2026-0127 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle PeopleSoft](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0127)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-04-22T14:10:36+00:00_

**Summary:** Oracle has patched vulnerabilities in Oracle PeopleSoft, which could allow unauthorized attackers to access and modify sensitive data, leading to a denial-of-service.
**Financial Relevance:** 0/100 (low) [--------------------] | confidence=low
**Classification:** vulnerability

[[PAGE_BREAK]]

## 27. [NCSC-2026-0126 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle E-Business Suite](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0126)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-04-22T12:56:26+00:00_

**Summary:** Oracle has patched vulnerabilities in Oracle E-Business Suite. The vulnerabilities are located in various components of the suite, including Oracle Advanced Inbound Telephony and Oracle Enterprise Command Center Framework.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** patch_advisory

[[PAGE_BREAK]]

## 28. [NCSC-2026-0125 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Enterprise Manager](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0125)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-04-22T12:46:17+00:00_

**Summary:** Oracle has patched vulnerabilities in Enterprise Manager Base Platform (13.5, 24.1) that allow unauthorized access or lead to a denial-of-service via HTTP.
**Financial Relevance:** 0/100 (low) [--------------------] | confidence=low
**Classification:** vulnerability

[[PAGE_BREAK]]

## 29. [NCSC-2026-0124 [1.00] [M/H] Kwetsbaarheden verholpen in Oracle Identity Manager Connector](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0124)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-04-22T11:33:45+00:00_

**Summary:** Oracle has patched multiple vulnerabilities in Oracle Identity Manager Connector version 12.2.1.4.0, allowing an attacker without authentication to perform unauthorized actions over HTTPS or HTTP.
**Technical Analysis:** The vulnerability allows an attacker to create, delete, or modify critical data without authentication via network access over HTTPS or HTTP. Additionally, an attacker can cause a denial-of-service by crashing or hanging the service. A low-privileged attacker can also gain LDAP access to read, modify, or delete critical data.
**Financial Relevance:** 0/100 (low) [--------------------] | confidence=low
**Classification:** vulnerability

**IOCs:**
- ip: 12.2.1.4 (scope=public)

**Detection Artifacts:**
- Unauthorized network access over HTTPS or HTTP: Monitor for unauthorized network activity over HTTPS or HTTP, particularly related to critical data. [Network]
- Denial-of-service via service crash or hang: Monitor for signs of denial-of-service attacks, such as service crashes or hangs. [Endpoint]

[[PAGE_BREAK]]

## 30. [NCSC-2026-0123 [1.00] [M/H] Kwetsbaarheid verholpen in ASP.NET Core van Microsoft](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0123)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-04-22T09:40:27+00:00_

**Summary:** Microsoft has patched a vulnerability in ASP.NET Core that allowed attackers to bypass security controls and gain unauthorized access with elevated privileges.
**Technical Analysis:** The vulnerability occurs due to incorrect verification of cryptographic signatures within ASP.NET Core, allowing an attacker to elevate their privileges and gain unauthorized access. This is achieved by exploiting the weakness in the signature verification process, which can be used to bypass security controls and gain elevated rights.
**Financial Relevance:** 0/100 (low) [--------------------] | confidence=low
**Classification:** vulnerability

**IOCs:**
- domain: asp.net

**Detection Artifacts:**
- Unusual privilege escalation attempts: Monitor for unusual privilege escalation attempts, such as unexpected changes in user rights or access control lists. [Endpoint]

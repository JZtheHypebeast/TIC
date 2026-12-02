# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-01 11:39 UTC
**Window:** Last 24 hours
**Collected:** 31 items

## 1. [Cisco Faces Alleged Data Leak as ShinyHunters Claims Responsibility](https://gbhackers.com/cisco-data-leak-as-shinyhunters-claims-responsibility/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:36:08+00:00_

**Summary:** Cisco faces alleged data leak after ShinyHunters claims responsibility for breaching its internal development networks, stealing sensitive source code and customer data.
**Technical Analysis:** The attackers used a malicious GitHub Action plugin tied to the Trivy compromise to steal credentials, bypassing security and entering Cisco's internal build environments. They then compromised dozens of devices, including lab workstations and developer computers, gaining direct access to highly sensitive corporate and customer data.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, PyPi, LiteLLM

**Detection Artifacts:**
- Monitor for suspicious activity on developer: Monitor for suspicious activity on developer computers and lab workstations, particularly related to Trivy and GitHub Action plugins. [Endpoint]
- AWS key compromise: Monitor AWS account activity for unauthorized access or changes to security settings. [Cloud]

[[PAGE_BREAK]]

## 2. [Top 10 Best Dynamic Application Security Testing (DAST) Platforms in 2026](https://gbhackers.com/best-dynamic-application-security-testing-dast-platforms/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:25:33+00:00_

**Summary:** This article reviews the top 10 Dynamic Application Security Testing (DAST) platforms in 2026, highlighting their key features and ideal use cases. The reviewed platforms include Acunetix, Burp Suite, Rapid7 InsightAppSec, Invicti, AppCheck, Detectify, Intruder, Qualys, OWASP, and Checkmarx.
**Classification:** vulnerability
**Threat Actor:** AppSec, InsightAppSec, AppCheck, AcuSensor, DevOps, GraphQL

[[PAGE_BREAK]]

## 3. [Vim Modeline Vulnerability Opens Door to Arbitrary OS Command Execution](https://gbhackers.com/vim-modeline-vulnerability-arbitrary-os-command-execution/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:15:17+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-34982) in Vim versions prior to 9.2.0276 allows attackers to execute arbitrary OS commands by tricking a user into opening a maliciously crafted file.
**Technical Analysis:** The vulnerability stems from missing security flags in specific Vim options, allowing attackers to bypass security checks and accept arbitrary lambda expressions. This is an OS Command Injection flaw (CWE-78), which can lead to unauthorized data access, system modifications, or further local machine compromise.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-34982

**Detection Artifacts:**
- Vim modeline vulnerability detection: Monitor for suspicious file openings or execution of arbitrary OS commands in Vim, especially if the user is tricked into opening a maliciously crafted file. [Endpoint]

[[PAGE_BREAK]]

## 4. [CrystalX Malware-as-a-Service Spreads via Telegram With Stealer, RAT Tools](https://gbhackers.com/crystalx-malware-as-a-service/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:56:55+00:00_

**Summary:** CrystalX Malware-as-a-Service (MaaS) platform spreads via Telegram with stealer, RAT tools, offering a powerful toolkit for cybercriminals.
**Technical Analysis:** The malware uses WebSocket to connect to its command-and-control server, collects system data, and targets credentials from platforms like Steam, Discord, and Telegram. It includes multiple anti-analysis techniques such as proxy tool detection, virtual machine detection, and anti-debugging loops. The malware stores collected data in temporary directories before exfiltrating it in JSON format.
**Classification:** malware_campaign
**Threat Actor:** Telegram, WebRAT, YouTube, ChaCha20, WebSocket, ChromeElevator
**MITRE Techniques:** T1055 (Process Injection)

**Detection Artifacts:**
- Monitor for suspicious websocket connections and: Monitor for suspicious WebSocket connections and data exfiltration in JSON format. [Endpoint]

[[PAGE_BREAK]]

## 5. [Cybersecurity Firm TAC Security Hits 10,000 Clients, Enters Top 5 in Global VM & AppSec](https://gbhackers.com/tac-security-10000-clients-top-5/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:35:05+00:00_

**Summary:** Cybersecurity firm TAC Security has reached 10,000 clients and entered the top 5 in global vulnerability management and application security. The company's flagship product, ESOF, excels in cyber scoring, risk quantification, and AI-powered vulnerability assessment.
**Classification:** product_update
**Threat Actor:** AppSec, CyberNewswire, CyberScope, PayPal, SoftBank, BlackBerry, ZoomInfo, RocketReach, TransUnion, InfoSec

**IOCs:**
- url: https://tacsecurity.com
- domain: tacsecurity.com

[[PAGE_BREAK]]

## 6. [Hackers Exploit Hotel Booking Systems to Send Fake Payment Requests to Guests](https://gbhackers.com/hotel-booking-systems-exploited/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:26:37+00:00_

**Summary:** Hackers are exploiting hotel booking systems to send fake payment requests to guests, using real reservation details to build trust. This 'Reservation Hijack Scam' is a sophisticated attack that can lead to financial theft.
**Technical Analysis:** The attackers use phishing techniques to steal login credentials from hotel staff or partners, gaining access to real reservations and guest contact details. They then send personalized messages via various channels, including WhatsApp, SMS, email, or booking platform chats, pushing victims to fake payment pages or PDF links that demand urgent verification within 24-48 hours.
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: booking.com

**Detection Artifacts:**
- Suspicious messages in booking platform chats: Monitor guest messaging systems for suspicious activity, such as personalized messages or requests for urgent verification. [Endpoint]
- Phishing-resistant authentication: Implement phishing-resistant authentication methods to prevent attackers from stealing login credentials. [Technical]

[[PAGE_BREAK]]

## 7. [PoC Exploit Code Published for nginx-ui Backup Restore Security Flaw](https://gbhackers.com/poc-exploit-code-published-for-nginx-ui/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T08:46:12+00:00_

**Summary:** A critical security flaw (CVE-2026-33026) in nginx-ui's backup restore mechanism allows attackers to manipulate encrypted backups and execute arbitrary commands. Proof-of-concept exploit code has been publicly released.
**Technical Analysis:** The vulnerability stems from a circular trust model where the backup format lacks a secure integrity root. The application provides the AES encryption key and Initialization Vector (IV) directly to the client as a security token, which encrypts both the data and the integrity metadata. Attackers can use this token to decrypt the archive, alter configuration files, update the SHA-256 hashes, and re-encrypt the bundle for restoration.
**Classification:** vulnerability
**Threat Actor:** CVE, ZipFile
**Vulnerabilities:** CVE-2026-33026

**IOCs:**
- code_symbol: f.read
- filetype: nginx-ui.zip
- filetype: nginx.zip

**Detection Artifacts:**
- nginx-ui backup integrity bypass detection: Monitor for suspicious activity during the backup and restore process, such as modified configuration files or hash mismatches. [Endpoint]
- nginx-ui exploit attempt detection: Monitor for network traffic related to the exploitation of this vulnerability, such as communication with known malicious domains. [Network]

[[PAGE_BREAK]]

## 8. [North Korean Hackers Breach Axios Package, Target Windows, macOS, and Linux Systems](https://gbhackers.com/north-korean-hackers-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T07:45:03+00:00_

**Summary:** North Korean hackers have compromised the Axios NPM package, targeting Windows, macOS, and Linux systems. The attackers used a backdoored dependency to silently install a remote access trojan (RAT) on affected systems.
**Technical Analysis:** The attackers added a new dependency named plain-crypto-js version 4.2.1 to the Axios package. This dependency contains a postinstall script (setup.js) that executes before any developer code, including in CI/CD pipelines and production build jobs. The script uses custom XOR and Base64 obfuscation to hide its command-and-control (C2) URL and OS-specific commands.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, UNC6780, ProtonMail, JavaScript, PowerShell, AppleScript, MicrosoftUpdate, CurrentVersion, PyPI
**MITRE Techniques:** T1190 (Exploit Public-Facing Application), T1547.001 (Registry Run Keys / Startup Folder), T1059.001 (PowerShell), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 142.11.206.73 (scope=public; details=C2 WAVESHAPER)
- ip: 23.254.167.216 (scope=public)
- registry_key: HKCU\Software\Microsoft\Windows\CurrentVersion\Run
- filetype: setup.js
- filetype: package.json
- filetype: package.md
- filetype: powershell.exe
- filetype: wt.exe
- domain: packages.npm.org
- filetype: ld.py
- filetype: system.bat

**Detection Artifacts:**
- Axios package audit: Audit environments for installations of [email protected] and [email protected] during the March 31 exposure window. [Endpoint]
- Log review: Review logs for outbound connections to sfrclak[.]com:8000 and the distinctive User-Agent to identify potential beaconing hosts. [Network]

[[PAGE_BREAK]]

## 9. [CrewAI Hit by Critical Vulnerabilities Enabling Sandbox Escape and Host Compromise](https://gbhackers.com/crewai-hit-by-critical-vulnerabilities/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T07:13:08+00:00_

**Summary:** CrewAI, an AI tool for developers, has been hit by four critical vulnerabilities that allow attackers to escape secure sandboxes and compromise host machines. The vulnerabilities enable remote code execution, server-side request forgery, and arbitrary local file reads.
**Technical Analysis:** The primary threat stems from insecure fallback behaviors and configuration settings within the CrewAI agent and its Docker environments. Attackers can manipulate AI agents to escape secure sandboxes and compromise the host machine by using direct or indirect prompt injection. The Code Interpreter Tool is designed to safely execute Python code, but when exploited, it triggers remaining vulnerabilities to steal credentials or gain deeper network access.
**Classification:** vulnerability
**Threat Actor:** CrewAI, SandboxPython
**Vulnerabilities:** CVE-2026-2275, CVE-2026-2286, CVE-2026-2287, CVE-2026-2285

**Detection Artifacts:**
- Monitor Docker availability: Monitor Docker availability on all hosts and alert if it becomes unavailable or is not running as expected. This can help prevent the system from triggering vulnerable fallback modes. [Endpoint]
- Sanitize untrusted agent inputs: Sanitize all untrusted agent inputs to prevent attackers from manipulating AI agents and escaping secure sandboxes. [Endpoint]

[[PAGE_BREAK]]

## 10. [Windows 11 Update Fixes Critical Installation Loop Problem](https://gbhackers.com/windows-11-update-fixes-loop-problem/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T06:57:43+00:00_

**Summary:** Microsoft released an urgent update (KB5086672) to fix a critical installation loop problem on Windows 11 versions 24H2 and 25H2. The issue caused systems to fail with error code 0x80073712, preventing future security patches.
**Classification:** patch_advisory

[[PAGE_BREAK]]

## 11. [FBI warns against using Chinese mobile apps due to privacy risks](https://www.bleepingcomputer.com/news/security/fbi-warns-against-using-chinese-mobile-apps-over-to-data-security-risks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T11:39:10+00:00_

**Summary:** The FBI warns Americans against using Chinese-developed mobile apps due to privacy risks, citing potential access by the Chinese government to user data.
**Classification:** opinion_editorial
**Threat Actor:** ByteDance

[[PAGE_BREAK]]

## 12. [Google fixes fourth Chrome zero-day exploited in attacks in 2026](https://www.bleepingcomputer.com/news/security/google-fixes-fourth-chrome-zero-day-exploited-in-attacks-in-2026/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T10:25:36+00:00_

**Summary:** Google has released an emergency update to fix a fourth Chrome zero-day vulnerability exploited in attacks this year. The vulnerability affects the Dawn implementation of WebGPU and can cause web browser crashes or data corruption.
**Technical Analysis:** The vulnerability is a use-after-free weakness in the Dawn security flaw, which allows attackers to trigger abnormal behavior such as web browser crashes, data corruption, or rendering issues. This occurs when an attacker exploits the weakness by manipulating the underlying cross-platform implementation of WebGPU used by the Chromium project.
**Classification:** vulnerability
**Threat Actor:** WebGPU, JavaScript, WebAssembly
**Vulnerabilities:** CVE-2026-5281, CVE-2026-2441, CVE-2026-3909, CVE-2026-3910

**Detection Artifacts:**
- Dawn WebGPU vulnerability detection: Monitor for abnormal behavior such as web browser crashes or data corruption related to the Dawn implementation of WebGPU. [Network]

[[PAGE_BREAK]]

## 13. [Google Drive ransomware detection now on by default for paying users](https://www.bleepingcomputer.com/news/security/google-drive-ransomware-detection-now-on-by-default-for-paying-users/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T06:35:34+00:00_

**Summary:** Google has enabled AI-powered ransomware detection by default for all paying users of Google Drive, which will pause file syncing when a ransomware attack is detected and notify the user.
**Classification:** product_update
**Threat Actor:** Drive, When, AI-powered

[[PAGE_BREAK]]

## 14. [New Windows 11 emergency update fixes preview update install issues](https://www.bleepingcomputer.com/news/microsoft/new-windows-11-kb5086672-emergency-update-fixes-install-issues/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T05:33:43+00:00_

**Summary:** Microsoft released an emergency update (KB5086672) to fix installation issues with the March 2026 non-security preview update on Windows 11 24H2 and 25H2 systems.
**Classification:** patch_advisory
**Threat Actor:** OneDrive

[[PAGE_BREAK]]

## 15. [Claude Code source code accidentally leaked in NPM package](https://www.bleepingcomputer.com/news/artificial-intelligence/claude-code-source-code-accidentally-leaked-in-npm-package/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T00:32:25+00:00_

**Summary:** Anthropic accidentally leaked source code for its closed-source AI model Claude Code in an NPM package update. The leak includes approximately 1,900 files, 500,000 lines of code, and details of several exclusive features.
**Technical Analysis:** The source code was leaked due to a human error in the release packaging process, where a large .map file containing the original source code was included in the public package. This allowed developers to reconstruct the entire source code tree from the file.
**Classification:** vulnerability
**Threat Actor:** JavaScript

**IOCs:**
- package: by==2.1.88

**Detection Artifacts:**
- Source code leak detection: Monitor NPM package updates for suspicious activity, such as large .map files containing source code. [Network]

[[PAGE_BREAK]]

## 16. [Google now allows you to change your @gmail.com address](https://www.bleepingcomputer.com/news/google/google-now-allows-you-to-change-your-gmailcom-address/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T23:13:56+00:00_

**Summary:** Google has rolled out a new feature allowing users in the US to change their @gmail.com address or create a new alias.
**Classification:** product_update

**IOCs:**
- domain: gmail.com

[[PAGE_BREAK]]

## 17. [Proton launches new "Meet" privacy-focused conferencing platform](https://www.bleepingcomputer.com/news/security/proton-launches-new-meet-privacy-focused-conferencing-platform/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:42:07+00:00_

**Summary:** Proton launches Meet, a privacy-focused conferencing platform that uses end-to-end encryption (E2EE) to protect conversations. The service does not require a paid plan or Proton account and is free for one-hour meetings with up to 50 participants.
**Classification:** product_update
**Threat Actor:** WebRTC

[[PAGE_BREAK]]

## 18. [GIGABYTE Control Center vulnerable to arbitrary file write flaw](https://www.bleepingcomputer.com/news/security/gigabyte-control-center-vulnerable-to-arbitrary-file-write-flaw/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:28:02+00:00_

**Summary:** GIGABYTE Control Center has an arbitrary file-write flaw that allows remote attackers to access files on vulnerable hosts, potentially leading to code execution, privilege escalation, or denial-of-service.
**Technical Analysis:** The vulnerability occurs when the 'pairing' feature is enabled in Control Center versions 25.07.21.01 and earlier. Unauthenticated remote attackers can write arbitrary files to any location on the underlying operating system, allowing for arbitrary code execution or privilege escalation.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-4415

**IOCs:**
- ip: 25.07.21.01 (scope=invalid)
- ip: 25.12.10.01 (scope=invalid; details=which includes fixes for download path management, message processing, and)

**Detection Artifacts:**
- Control Center pairing feature enabled: Monitor for systems with the 'pairing' feature enabled on Control Center versions 25.07.21.01 and earlier, as these are exposed to attacks. [Endpoint]

[[PAGE_BREAK]]

## 19. [Claude AI finds Vim, Emacs RCE bugs that trigger on file open](https://www.bleepingcomputer.com/news/security/claude-ai-finds-vim-emacs-rce-bugs-that-trigger-on-file-open/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T21:45:14+00:00_

**Summary:** Claude AI discovers RCE bugs in Vim and GNU Emacs text editors that can be triggered by opening a file. The vulnerabilities affect all versions of Vim 9.2.0271 and earlier, while the issue remains unpatched in the latest version of GNU Emacs.
**Technical Analysis:** The vulnerability in Vim is caused by missing security checks and issues in modeline handling, allowing code embedded in a file to be executed upon opening. Even if the code was supposed to run in a sandbox, another problem allows it to bypass the restriction and execute commands in the context of the current user.
**Classification:** vulnerability
**Threat Actor:** DevOps

**Detection Artifacts:**
- File open with RCE payload: Monitor for files being opened with suspicious payloads, especially if they contain code embedded in the modeline or Git operations. [Endpoint]
- Untrusted directory access: Monitor for untrusted directories being accessed by the text editor, which can indicate an attempt to exploit the vulnerability. [Network]

[[PAGE_BREAK]]

## 20. [Cisco source code stolen in Trivy-linked dev environment breach](https://www.bleepingcomputer.com/news/security/cisco-source-code-stolen-in-trivy-linked-dev-environment-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T17:53:04+00:00_

**Summary:** Cisco's internal development environment was breached by threat actors who stole source code using credentials from a recent Trivy supply chain attack. The breach impacted dozens of devices and multiple AWS accounts.
**Technical Analysis:** The attackers used a malicious GitHub Action plugin to steal credentials and data from Cisco's build and development environment. This plugin was likely distributed through the compromised Trivy vulnerability scanner, which enabled the theft of CI/CD credentials from organizations using the tool.
**Classification:** active_exploitation
**Threat Actor:** LiteLLM, TeamPCP, PyPi

**Detection Artifacts:**
- GitHub Action plugin detection: Monitor for suspicious GitHub Actions and detect any malicious plugins being used to steal credentials. [Network]
- AWS account activity detection: Monitor AWS account activity for any unauthorized access or changes to security settings. [Cloud]

[[PAGE_BREAK]]

## 21. [How to Categorize AI Agents and Prioritize Risk](https://www.bleepingcomputer.com/news/security/how-to-categorize-ai-agents-and-prioritize-risk/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T14:00:10+00:00_

**Summary:** The article discusses the increasing use of AI agents in enterprises and their potential security risks. It categorizes AI agents into three types: agentic chatbots, local agents, and production agents, each with different levels of risk.
**Classification:** research
**Threat Actor:** DevOps

[[PAGE_BREAK]]

## 22. [Hackers compromise Axios npm package to drop cross-platform malware](https://www.bleepingcomputer.com/news/security/hackers-compromise-axios-npm-package-to-drop-cross-platform-malware/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T13:53:43+00:00_

**Summary:** Hackers compromised the Axios npm package to deliver cross-platform malware to Linux, Windows, and macOS systems. The attackers published two malicious versions of the package, axios@1.14.1 and axios@0.30.4, which were used to drop remote access trojans (RATs) on infected hosts.
**Technical Analysis:** The attackers injected a malicious dependency called plain-crypto-js into the package.json file, which executed a post-install script that contacted a command-and-control (C2) server to retrieve a next-stage payload based on the detected operating system. The malware used platform-specific attack chains to infect hosts with RATs, allowing attackers to execute commands and maintain persistence.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, JavaScript, StepSecurity, OpenID, OpenSourceMalware, DigitalBrainJS, PowerShell, AppleScript, APT38, SentinelOne, IoCs, DeSimone
**MITRE Techniques:** T1190 (Exploit Public-Facing Application), T1059.001 (PowerShell), T1059.006 (Python), T1027 (Obfuscated Files or Information)

**IOCs:**
- package: to==1.14.1
- package: to==1.14.0
- package: manager==1.14.1
- domain: proton.me
- filetype: node.js
- filetype: package.json
- filetype: setup.js
- filetype: wt.exe
- filetype: ld.py
- domain: sfrclak.com
- package: axios@1.14.1

**Detection Artifacts:**
- Axios package compromise detection: Check for the presence of axios@1.14.1 or axios@0.30.4 in the environment. [Network]
- Malicious dependency detection: Monitor for the execution of plain-crypto-js and its associated post-install script. [Endpoint]

[[PAGE_BREAK]]

## 23. [Microsoft fixes Outlook Classic crashes caused by Teams Meeting add-in](https://www.bleepingcomputer.com/news/microsoft/microsoft-fixes-outlook-classic-crashes-caused-by-teams-meeting-add-in/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T12:04:15+00:00_

**Summary:** Microsoft has fixed a bug in Outlook Classic that caused crashes when using the Teams Meeting add-in. The issue was resolved by updating Microsoft Teams to version 26058.712.4527.9297, and users can also disable the add-in as a temporary workaround.
**Classification:** patch_advisory
**Threat Actor:** OneNote

[[PAGE_BREAK]]

## 24. [3 Reasons Attackers Are Using Your Trusted Tools Against You (And Why You Don’t See It Coming)](https://thehackernews.com/2026/04/3-reasons-attackers-are-using-your.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T10:58:00+00:00_

**Summary:** Attackers are increasingly using trusted tools and native binaries within an organization's environment to move laterally, escalate privileges, and persist undetected.
**Technical Analysis:** Attackers abuse legitimate admin utilities and native binaries to bypass security controls and maintain persistence. This can involve exploiting vulnerabilities in these tools or using them as a means to execute malicious code without raising alarms.
**Classification:** active_exploitation

**Detection Artifacts:**
- Trusted tool abuse detection: Monitor for suspicious usage of legitimate admin utilities and native binaries, particularly if they are being used in unexpected ways or at unusual times. [Endpoint]

[[PAGE_BREAK]]

## 25. [Google Attributes Axios npm Supply Chain Attack to North Korean Group UNC1069](https://thehackernews.com/2026/04/google-attributes-axios-npm-supply.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T07:44:00+00:00_

**Summary:** Google attributes Axios npm supply chain attack to North Korean group UNC1069.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, Korean

[[PAGE_BREAK]]

## 26. [Claude Code Source Leaked via npm Packaging Error, Anthropic Confirms](https://thehackernews.com/2026/04/claude-code-tleaked-via-npm-packaging.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T06:12:00+00:00_

**Summary:** Anthropic confirms that their Claude code source was leaked via npm packaging error, but assures no sensitive customer data was involved.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 27. [Android Developer Verification Rollout Begins Ahead of September Enforcement](https://thehackernews.com/2026/03/android-developer-verification-rollout.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T18:28:00+00:00_

**Summary:** Google rolls out Android developer verification to combat bad actors distributing harmful apps, ahead of mandatory verification in several countries starting September.
**Classification:** product_update

[[PAGE_BREAK]]

## 28. [TrueConf Zero-Day Exploited in Attacks on Southeast Asian Government Networks](https://thehackernews.com/2026/03/trueconf-zero-day-exploited-in-attacks.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T16:03:00+00:00_

**Summary:** TrueConf client video conferencing software has been exploited as a zero-day vulnerability in attacks on Southeast Asian government networks.
**Technical Analysis:** The vulnerability allows an attacker to distribute a tampered update by exploiting the lack of integrity check when fetching application update code. This enables malicious actors to inject malware or manipulate system behavior, compromising the security and integrity of affected systems.
**Classification:** active_exploitation
**Threat Actor:** TrueChaos
**Vulnerabilities:** CVE-2026-3502

**Detection Artifacts:**
- Tampered Update Detection: Monitor system logs for suspicious updates and verify their integrity using digital signatures or hash checks. [Endpoint]

[[PAGE_BREAK]]

## 29. [Vertex AI Vulnerability Exposes Google Cloud Data and Private Artifacts](https://thehackernews.com/2026/03/vertex-ai-vulnerability-exposes-google.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T13:09:00+00:00_

**Summary:** A vulnerability in Google Cloud's Vertex AI platform could allow attackers to access sensitive data and compromise cloud environments.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 30. [The AI Arms Race – Why Unified Exposure Management Is Becoming a Boardroom Priority](https://thehackernews.com/2026/03/the-ai-arms-race-why-unified-exposure.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T11:50:00+00:00_

**Summary:** The AI Arms Race is driving an unprecedented acceleration of cybersecurity threats, with a focus on speed of attack and exploitation.
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 31. [Silver Fox Expands Asia Cyber Campaign with AtlasCross RAT and Fake Domains](https://thehackernews.com/2026/03/silver-fox-expands-asia-cyber-campaign.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T11:46:00+00:00_

**Summary:** Silver Fox cyber campaign targets Chinese-speaking users with typosquatted domains delivering the AtlasCross RAT remote access trojan.
**Technical Analysis:** The attackers use typosquatted domains to deliver the AtlasCross RAT. This involves creating fake domains that are similar to trusted software brands, which are then used to distribute the malware. Once installed, the RAT allows the attacker to remotely access and control the compromised device.
**Classification:** active_exploitation
**Threat Actor:** Silver Fox, AtlasCross

**Detection Artifacts:**
- Monitor for suspicious network traffic related: Monitor for suspicious network traffic related to typosquatted domains impersonating trusted software brands. [Network]

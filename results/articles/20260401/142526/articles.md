# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-01 12:25 UTC
**Window:** Last 24 hours
**Collected:** 28 items

## 1. [Microsoft Teams to Improve Privacy With EXIF Data Removal Feature](https://gbhackers.com/microsoft-teams-exif-data-removal-feature/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T12:11:12+00:00_

**Summary:** Microsoft Teams introduces EXIF data removal feature to prevent accidental location leaks when sharing photos. Additionally, Microsoft is introducing biometric enrollment oversight and strict browser security requirements.
**Classification:** product_update
**MITRE Techniques:** T1204 (User Execution)

[[PAGE_BREAK]]

## 2. [Cisco Faces Alleged Data Leak as ShinyHunters Claims Responsibility](https://gbhackers.com/cisco-data-leak-as-shinyhunters-claims-responsibility/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:36:08+00:00_

**Summary:** Cisco faces alleged data leak after ShinyHunters claims responsibility for breaching its internal development networks, stealing sensitive source code and customer data.
**Technical Analysis:** The attackers used a malicious GitHub Action plugin tied to the Trivy compromise to steal credentials, bypassing security and entering Cisco's internal build environments. They then compromised dozens of devices, including lab workstations and developer computers, gaining direct access to highly sensitive corporate and customer data.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, PyPi, LiteLLM

**Detection Artifacts:**
- Monitor for suspicious activity on lab: Monitor for suspicious activity on lab workstations and developer computers, particularly related to Trivy and TeamPCP. [Endpoint]
- AWS key compromise: Monitor AWS cloud accounts for unauthorized actions and investigate potential exposure of sensitive customer data. [Cloud]

[[PAGE_BREAK]]

## 3. [Top 10 Best Dynamic Application Security Testing (DAST) Platforms in 2026](https://gbhackers.com/best-dynamic-application-security-testing-dast-platforms/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:25:33+00:00_

**Summary:** This article reviews the top 10 Dynamic Application Security Testing (DAST) platforms in 2026, highlighting their key features and ideal use cases. The platforms include Acunetix, Burp Suite, Rapid7 InsightAppSec, Invicti, AppCheck, and others.
**Classification:** vulnerability
**Threat Actor:** AppSec, InsightAppSec, AppCheck, AcuSensor, DevOps, GraphQL

[[PAGE_BREAK]]

## 4. [Vim Modeline Vulnerability Opens Door to Arbitrary OS Command Execution](https://gbhackers.com/vim-modeline-vulnerability-arbitrary-os-command-execution/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:15:17+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-34982) in Vim text editor allows attackers to execute arbitrary OS commands by tricking a user into opening a maliciously crafted file. The issue affects all Vim versions prior to 9.2.0276.
**Technical Analysis:** The vulnerability stems from missing security flags in specific Vim options, allowing attackers to bypass security checks and accept arbitrary lambda expressions. This is an OS Command Injection flaw (CWE-78), where the payload executes arbitrary commands with the same system privileges as the user running the editor.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-34982

**Detection Artifacts:**
- Vim modeline parsing anomaly detection: Monitor for suspicious modeline instructions or lambda expressions being executed within the Vim text editor. Investigate any instances where a user opens a file with a maliciously crafted modeline. [Endpoint]

[[PAGE_BREAK]]

## 5. [CrystalX Malware-as-a-Service Spreads via Telegram With Stealer, RAT Tools](https://gbhackers.com/crystalx-malware-as-a-service/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:56:55+00:00_

**Summary:** CrystalX Malware-as-a-Service (MaaS) platform spreads via Telegram with stealer, RAT tools. It offers a subscription model with three pricing tiers and has a broad feature set, including remote access, data theft, surveillance, and prank-based disruption features.
**Technical Analysis:** The malware uses WebSocket to connect to its command-and-control server and collects system data. It targets credentials from platforms like Steam, Discord, and Telegram, and extracts browser data using tools such as ChromeElevator. The malware stores collected data in temporary directories before exfiltrating it in JSON format.
**Classification:** malware_campaign
**Threat Actor:** Telegram, WebRAT, YouTube, ChaCha20, WebSocket, ChromeElevator
**MITRE Techniques:** T1055 (Process Injection)

**Detection Artifacts:**
- Monitor for suspicious websocket connections to: Monitor for suspicious WebSocket connections to command-and-control servers. Investigate system data collection and exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 6. [Cybersecurity Firm TAC Security Hits 10,000 Clients, Enters Top 5 in Global VM & AppSec](https://gbhackers.com/tac-security-10000-clients-top-5/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:35:05+00:00_

**Summary:** Cybersecurity firm TAC Security has reached 10,000 clients and entered the top 5 in global VM & AppSec. The company's growth is driven by its product strength, credibility, automation, and execution-led growth.
**Classification:** product_update
**Threat Actor:** AppSec, CyberNewswire, CyberScope, PayPal, SoftBank, BlackBerry, ZoomInfo, RocketReach, TransUnion, InfoSec

**IOCs:**
- url: https://tacsecurity.com
- domain: tacsecurity.com

[[PAGE_BREAK]]

## 7. [Hackers Exploit Hotel Booking Systems to Send Fake Payment Requests to Guests](https://gbhackers.com/hotel-booking-systems-exploited/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:26:37+00:00_

**Summary:** Hackers are exploiting hotel booking systems to trick travelers into handing over payment details by sending fake payment requests that appear legitimate due to real reservation data.
**Technical Analysis:** The attackers use a 'Reservation Hijack Scam' technique, which involves blending real reservation data with convincing social engineering. They phish hotel staff or partners to steal login credentials and gain access to real reservations, guest contact details, and sometimes payment information. Once inside, they can send messages directly through legitimate hotel or booking platform accounts.
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: booking.com

**Detection Artifacts:**
- Unsolicited messages in booking threads: Monitor legitimate booking threads for suspicious activity and verify requests through official apps or websites. [Network]
- Phishing-resistant authentication: Implement phishing-resistant authentication to prevent attackers from stealing login credentials. [Technical]

[[PAGE_BREAK]]

## 8. [PoC Exploit Code Published for nginx-ui Backup Restore Security Flaw](https://gbhackers.com/poc-exploit-code-published-for-nginx-ui/)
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
- Modified integrity metadata detection: Monitor for modified SHA-256 hashes or altered configuration files during the restore process. [Network]
- Arbitrary command execution detection: Monitor for suspicious activity, such as unexpected changes to system settings or execution of unknown commands. [Endpoint]

[[PAGE_BREAK]]

## 9. [North Korean Hackers Breach Axios Package, Target Windows, macOS, and Linux Systems](https://gbhackers.com/north-korean-hackers-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T07:45:03+00:00_

**Summary:** North Korean hackers breached the Axios NPM package, targeting Windows, macOS, and Linux systems with a backdoored dependency that silently installs a cross-platform RAT.
**Technical Analysis:** The attackers used a compromised maintainer account to push backdoored releases of the Axios package. The malicious dependency, plain-crypto-js, is not used in the Axios source code but executes a postinstall script (setup.js) that dynamically loads modules and downloads a secondary payload. The script fingerprints the host OS, deletes itself, and restores the original package.json file to erase forensic traces.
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
- c2: 142.11.206.73
- c2: sfrclak[.]com

**Detection Artifacts:**
- Axios NPM package compromise detection: Monitor for outbound connections to sfrclak[.]com:8000 and the distinctive User-Agent to identify potential beaconing hosts. [Network]

[[PAGE_BREAK]]

## 10. [CrewAI Hit by Critical Vulnerabilities Enabling Sandbox Escape and Host Compromise](https://gbhackers.com/crewai-hit-by-critical-vulnerabilities/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T07:13:08+00:00_

**Summary:** CrewAI, an AI tool for developers, has been hit by four critical vulnerabilities that allow attackers to escape secure sandboxes and compromise host machines. The flaws enable remote code execution, server-side request forgery, and arbitrary local file reads.
**Technical Analysis:** The primary threat stems from insecure fallback behaviors and configuration settings within the CrewAI agent and its Docker environments. Attackers can manipulate AI agents to escape secure sandboxes and compromise the host machine by using direct or indirect prompt injection. The Code Interpreter Tool is designed to safely execute Python code, but when exploited, it triggers remaining vulnerabilities to steal credentials or gain deeper network access.
**Classification:** vulnerability
**Threat Actor:** CrewAI, SandboxPython
**Vulnerabilities:** CVE-2026-2275, CVE-2026-2286, CVE-2026-2287, CVE-2026-2285

**Detection Artifacts:**
- CrewAI Code Interpreter Tool exploitation detection: Monitor for suspicious activity related to the Code Interpreter Tool, such as unexpected Python code execution or sandbox escapes. [Endpoint]
- Docker availability monitoring: Monitor Docker availability and ensure it is running continuously during CrewAI execution to prevent fallback to insecure sandbox modes. [Endpoint]

[[PAGE_BREAK]]

## 11. [FBI warns against using Chinese mobile apps due to privacy risks](https://www.bleepingcomputer.com/news/security/fbi-warns-against-using-chinese-mobile-apps-over-to-data-security-risks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T11:39:10+00:00_

**Summary:** The FBI warns Americans against using Chinese-developed mobile apps due to data security risks, citing potential access by the Chinese government.
**Classification:** opinion_editorial
**Threat Actor:** ByteDance

[[PAGE_BREAK]]

## 12. [Google fixes fourth Chrome zero-day exploited in attacks in 2026](https://www.bleepingcomputer.com/news/security/google-fixes-fourth-chrome-zero-day-exploited-in-attacks-in-2026/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T10:25:36+00:00_

**Summary:** Google has released an emergency update to fix a fourth Chrome zero-day vulnerability exploited in attacks this year. The vulnerability affects the Dawn implementation of WebGPU and can cause web browser crashes or data corruption.
**Technical Analysis:** The vulnerability is a use-after-free weakness in the Dawn cross-platform implementation of WebGPU, which allows attackers to trigger abnormal behavior such as web browser crashes or data corruption. This occurs when an attacker exploits the weakness by accessing memory that has already been freed, leading to unpredictable behavior and potential security breaches.
**Classification:** vulnerability
**Threat Actor:** WebGPU, JavaScript, WebAssembly
**Vulnerabilities:** CVE-2026-5281, CVE-2026-2441, CVE-2026-3909, CVE-2026-3910

**Detection Artifacts:**
- Chrome zero-day exploit detection: Monitor for abnormal behavior such as web browser crashes or data corruption. Investigate any suspicious activity related to the Dawn implementation of WebGPU. [Network]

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

**Summary:** Anthropic accidentally leaked the source code for its closed-source AI model Claude Code in an NPM package update. The leak includes approximately 1,900 files and 500,000 lines of code.
**Technical Analysis:** The leak occurred due to a human error in packaging, where a large .map file containing the source code was included in a public package. This allowed developers to reconstruct the entire source code tree from the file.
**Classification:** vulnerability
**Threat Actor:** JavaScript

**IOCs:**
- package: by==2.1.88

**Detection Artifacts:**
- Source code leak detection: Monitor for large .map files being included in public packages, and investigate any suspicious source code reconstruction attempts. [Endpoint]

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

**Summary:** Proton launches a new conferencing platform called Meet that focuses on end-to-end encryption (E2EE) to protect user conversations.
**Classification:** product_update
**Threat Actor:** WebRTC

[[PAGE_BREAK]]

## 18. [GIGABYTE Control Center vulnerable to arbitrary file write flaw](https://www.bleepingcomputer.com/news/security/gigabyte-control-center-vulnerable-to-arbitrary-file-write-flaw/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:28:02+00:00_

**Summary:** GIGABYTE Control Center has a vulnerability that allows remote attackers to write arbitrary files, potentially leading to code execution or privilege escalation.
**Technical Analysis:** The 'pairing' feature in the GIGABYTE Control Center enables unauthenticated remote attackers to write arbitrary files to any location on the underlying operating system. This is due to a flaw in the download path management and message processing of the Control Center, which can be exploited by an attacker to execute arbitrary code or escalate privileges.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-4415

**IOCs:**
- ip: 25.07.21.01 (scope=invalid)
- ip: 25.12.10.01 (scope=invalid; details=which includes fixes for download path management, message processing, and)

**Detection Artifacts:**
- Unusual file write activity on GIGABYTE Control Center: Monitor for unusual file write activity on the Control Center, especially if the 'pairing' feature is enabled. [Endpoint]

[[PAGE_BREAK]]

## 19. [Claude AI finds Vim, Emacs RCE bugs that trigger on file open](https://www.bleepingcomputer.com/news/security/claude-ai-finds-vim-emacs-rce-bugs-that-trigger-on-file-open/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T21:45:14+00:00_

**Summary:** Claude AI discovers remote code execution (RCE) vulnerabilities in Vim and GNU Emacs text editors that can be triggered by opening a file. The vulnerabilities allow an attacker to execute arbitrary commands with the privileges of the user running the editor.
**Technical Analysis:** The vulnerability in Vim is caused by missing security checks in modeline handling, allowing code embedded in a file to be executed upon opening. Even if the code was supposed to run in a sandbox, another problem allows it to bypass the restriction and execute commands in the context of the current user. In GNU Emacs, the vulnerability remains present due to its version control integration (vc-git), where opening a file triggers Git operations via vc-refresh-state.
**Classification:** vulnerability
**Threat Actor:** DevOps

**Detection Artifacts:**
- File open with RCE payload: Monitor for files being opened with suspicious payloads, especially when coming from unknown sources or downloaded online. [Endpoint]
- Git operations via vc-refresh-state: Monitor for Git operations triggered by vc-refresh-state, which can be used to execute arbitrary commands. [Endpoint]

[[PAGE_BREAK]]

## 20. [Cisco source code stolen in Trivy-linked dev environment breach](https://www.bleepingcomputer.com/news/security/cisco-source-code-stolen-in-trivy-linked-dev-environment-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T17:53:04+00:00_

**Summary:** Cisco's internal development environment was breached by threat actors who used stolen credentials from a recent Trivy supply chain attack to steal source code belonging to Cisco and its customers.
**Technical Analysis:** The attackers used a malicious GitHub Action plugin to steal credentials and data from the company's build and development environment. This plugin was likely distributed through official releases and GitHub Actions, exploiting the vulnerability in the Trivy scanner supply chain attack.
**Classification:** active_exploitation
**Threat Actor:** LiteLLM, TeamPCP, PyPi

**Detection Artifacts:**
- GitHub Action plugin detection: Monitor for suspicious GitHub Action plugins and investigate any unusual activity in the company's build and development environment. [Network]
- Credential rotation: Perform wide-scale credential rotation to prevent further unauthorized access. [Endpoint]

[[PAGE_BREAK]]

## 21. [How to Categorize AI Agents and Prioritize Risk](https://www.bleepingcomputer.com/news/security/how-to-categorize-ai-agents-and-prioritize-risk/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T14:00:10+00:00_

**Summary:** The article discusses the increasing use of AI agents in enterprises, which introduce new security challenges due to their access and autonomy. The author categorizes AI agents into three types: agentic chatbots, local agents, and production agents, each with different risk profiles.
**Classification:** research
**Threat Actor:** DevOps

**Detection Artifacts:**
- AI agent identity governance: Monitor and control AI agent identities to prevent unauthorized access and actions. Implement strong identity governance and credential management for chatbot agents. [Identity]
- Local agent visibility: Gain visibility into local agent interactions with enterprise systems, including access and autonomy levels. Implement monitoring and logging to detect potential security incidents. [Endpoint]

[[PAGE_BREAK]]

## 22. [Hackers compromise Axios npm package to drop cross-platform malware](https://www.bleepingcomputer.com/news/security/hackers-compromise-axios-npm-package-to-drop-cross-platform-malware/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T13:53:43+00:00_

**Summary:** Hackers compromised the Axios npm package to deliver cross-platform malware, targeting Linux, Windows, and macOS systems. The attackers published two malicious versions of the package, which were downloaded over 400 million times.
**Technical Analysis:** The attackers injected a malicious dependency called plain-crypto-js into the package.json file, which executes a post-install script that contacts a C2 server to retrieve a next-stage payload based on the detected operating system. The malware uses platform-specific attack chains to infect hosts with a remote access trojan (RAT), allowing attackers to execute commands and maintain persistence.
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
- Check for presence of axios@1.14.1 or plain-crypto-js: Look for the presence of the malicious packages in the system's package manager, and treat the system as compromised if any of them is detected. [Endpoint]

[[PAGE_BREAK]]

## 23. [3 Reasons Attackers Are Using Your Trusted Tools Against You (And Why You Don’t See It Coming)](https://thehackernews.com/2026/04/3-reasons-attackers-are-using-your.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T10:58:00+00:00_

**Summary:** Attackers are increasingly using trusted tools and native binaries within an organization's environment to move laterally, escalate privileges, and persist undetected.
**Technical Analysis:** Attackers use legitimate admin utilities and native binaries to evade detection by security controls. They exploit the trust placed in these tools to gain access to sensitive areas of the network and maintain persistence without raising alarms.
**Classification:** active_exploitation

**Detection Artifacts:**
- Trusted tool abuse detection: Monitor for suspicious activity involving trusted tools and native binaries, such as unusual login attempts or privilege escalations. [Endpoint]

[[PAGE_BREAK]]

## 24. [Google Attributes Axios npm Supply Chain Attack to North Korean Group UNC1069](https://thehackernews.com/2026/04/google-attributes-axios-npm-supply.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T07:44:00+00:00_

**Summary:** Google attributes Axios npm supply chain attack to financially motivated North Korean group UNC1069.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, Korean

**Detection Artifacts:**
- Axios npm package compromise detection: Monitor for suspicious activity related to the Axios npm package, such as unusual network connections or data exfiltration. [Network]

[[PAGE_BREAK]]

## 25. [Claude Code Source Leaked via npm Packaging Error, Anthropic Confirms](https://thehackernews.com/2026/04/claude-code-tleaked-via-npm-packaging.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T06:12:00+00:00_

**Summary:** Anthropic confirms that their Claude code source was leaked via npm packaging error, but assures no sensitive customer data or credentials were exposed.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 26. [Android Developer Verification Rollout Begins Ahead of September Enforcement](https://thehackernews.com/2026/03/android-developer-verification-rollout.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T18:28:00+00:00_

**Summary:** Google starts rolling out Android developer verification to combat bad actors distributing harmful apps.
**Classification:** product_update

[[PAGE_BREAK]]

## 27. [TrueConf Zero-Day Exploited in Attacks on Southeast Asian Government Networks](https://thehackernews.com/2026/03/trueconf-zero-day-exploited-in-attacks.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T16:03:00+00:00_

**Summary:** TrueConf video conferencing software has a zero-day vulnerability exploited in attacks on Southeast Asian government networks.
**Technical Analysis:** The vulnerability allows an attacker to distribute a tampered update by exploiting the lack of integrity check when fetching application update code. This enables malicious updates to be pushed to vulnerable systems, potentially leading to unauthorized access or data exfiltration.
**Classification:** active_exploitation
**Threat Actor:** TrueChaos
**Vulnerabilities:** CVE-2026-3502

**Detection Artifacts:**
- Anomalous update traffic from TrueConf client software: Monitor for suspicious update traffic originating from the TrueConf client software, potentially indicating exploitation of CVE-2026-3502. [Network]

[[PAGE_BREAK]]

## 28. [Vertex AI Vulnerability Exposes Google Cloud Data and Private Artifacts](https://thehackernews.com/2026/03/vertex-ai-vulnerability-exposes-google.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T13:09:00+00:00_

**Summary:** A vulnerability in Google Cloud's Vertex AI platform could allow attackers to access sensitive data and compromise cloud environments.
**Classification:** vulnerability

**Detection Artifacts:**
- Vertex AI permission model misuse detection: Monitor Vertex AI platform logs for suspicious activity related to permission model misuses. [Cloud]

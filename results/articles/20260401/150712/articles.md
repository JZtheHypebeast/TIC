# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-01 13:07 UTC
**Window:** Last 24 hours
**Collected:** 28 items

## 1. [Ethereum-Based EtherRAT, EtherHiding Power Stealthy Malware Campaigns](https://gbhackers.com/ethereum-based-etherrat/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T13:05:07+00:00_

**Summary:** Hackers are using the Ethereum blockchain to hide and control a Node.js backdoor called EtherRAT, which lets attackers run arbitrary commands, harvest credentials and cryptocurrency wallets, and perform deep host fingerprinting.
**Technical Analysis:** EtherRAT is a multi-stage Node.js loader that uses AES-256-CBC encryption to decrypt an encrypted stager from 'aeJ8aMT9ogQtKEb.dat' and executes the next script in memory with Node's internal module._compile(). The persistence command proxies node.exe execution through conhost.exe with an undocumented –headless argument, blending into normal Windows process activity. EtherRAT uses EtherHiding to retrieve C2 addresses from an Ethereum smart contract, turning the blockchain into resilient C2 infrastructure.
**Classification:** active_exploitation
**Threat Actor:** Service, EtherRAT, EtherHiding, ClickFix, JavaScript, QuickAssist, EtherScan
**MITRE Techniques:** T1202 (Indirect Command Execution), T1204 (User Execution), T1027 (Obfuscated Files or Information)

**IOCs:**
- code_symbol: child_process.spawn
- code_symbol: module._compile
- filetype: node.js
- domain: obfuscator.io
- filetype: 2htgipqluya3awq.cfg
- filetype: tlha1ilxof.bin
- filetype: reg.exe
- filetype: node.exe
- filetype: conhost.exe
- filetype: pcalua.exe
- filetype: mshta.exe
- filetype: svchost.log
- domain: etherscan.io

**Detection Artifacts:**
- Node.js malware execution: Monitor for suspicious Node.js process activity, particularly if it involves AES-256-CBC encryption or use of conhost.exe with an undocumented –headless argument. [Endpoint]
- C2 communication via Ethereum smart contract: Monitor for unusual C2 communication patterns involving Ethereum smart contracts, particularly if they involve the use of EtherHiding to retrieve C2 addresses. [Network]

[[PAGE_BREAK]]

## 2. [Google Warns of New Chrome Zero-Day Under Active Exploitation – Users Urged to Update Immediately](https://gbhackers.com/google-warns-of-new-chrome-zero-day-under-active-exploitation/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T12:51:48+00:00_

**Summary:** Google has released an urgent security update for its Chrome desktop browser to address 21 vulnerabilities, including a critical zero-day flaw that is actively being exploited in the wild.
**Technical Analysis:** The most severe vulnerability patched in this release is CVE-2026-5281, a high-severity "use after free" memory flaw located within the Dawn component. This type of memory corruption bug typically allows attackers to execute malicious code or trigger system crashes when a victim visits a compromised website.
**Classification:** active_exploitation
**Threat Actor:** WebCodecs, JavaScript, AddressSanitizer, MemorySanitizer, WebUSB, WebGL, WebView
**Vulnerabilities:** CVE-2026-5281, CVE-2026-5272, CVE-2026-5273, CVE-2026-5274, CVE-2026-5275, CVE-2026-5276, CVE-2026-5277, CVE-2026-5278, CVE-2026-5279, CVE-2026-5280, CVE-2026-5282, CVE-2026-5283, CVE-2026-5284, CVE-2026-5285, CVE-2026-5286, CVE-2026-5287, CVE-2026-5288, CVE-2026-5289, CVE-2026-5290, CVE-2026-5291, CVE-2026-5292

**IOCs:**
- hash: c6eed09fc8b174b0f3eebedcceb1e792
- hash: 86ac1f1587b71893ed2ad792cd7dde32

**Detection Artifacts:**
- Check for Chrome updates: Manually check for updates by navigating to browser settings menu immediately. [Endpoint]
- Monitor network traffic for signs of: Monitor network traffic for signs of remote code execution attempts. [Network]

[[PAGE_BREAK]]

## 3. [Microsoft Teams to Improve Privacy With EXIF Data Removal Feature](https://gbhackers.com/microsoft-teams-exif-data-removal-feature/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T12:11:12+00:00_

**Summary:** Microsoft Teams introduces features to improve user privacy by removing EXIF data from shared photos and enforcing strict browser security requirements.
**Classification:** product_update
**MITRE Techniques:** T1204 (User Execution)

[[PAGE_BREAK]]

## 4. [Cisco Faces Alleged Data Leak as ShinyHunters Claims Responsibility](https://gbhackers.com/cisco-data-leak-as-shinyhunters-claims-responsibility/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:36:08+00:00_

**Summary:** Cisco faces alleged data leak after ShinyHunters claims responsibility for breaching its internal development networks, stealing sensitive source code and customer data.
**Technical Analysis:** The attackers used a malicious GitHub Action plugin tied to the Trivy compromise to steal credentials, bypassing security and entering Cisco's internal build environments. They then compromised dozens of devices, including lab workstations and developer computers, gaining direct access to highly sensitive corporate and customer data.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, PyPi, LiteLLM

**Detection Artifacts:**
- Monitor for suspicious github action plugin: Monitor for suspicious GitHub Action plugin activity and Trivy compromise indicators. [Endpoint]
- AWS Key Compromise Detection: Monitor AWS account activity for unauthorized actions and detect compromised AWS keys. [Cloud]

[[PAGE_BREAK]]

## 5. [Top 10 Best Dynamic Application Security Testing (DAST) Platforms in 2026](https://gbhackers.com/best-dynamic-application-security-testing-dast-platforms/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:25:33+00:00_

**Summary:** This article reviews the top 10 Dynamic Application Security Testing (DAST) platforms in 2026, highlighting their key features and ideal use cases. The reviewed platforms include Acunetix, Burp Suite, Rapid7 InsightAppSec, Invicti, AppCheck, and others.
**Classification:** vulnerability
**Threat Actor:** AppSec, InsightAppSec, AppCheck, AcuSensor, DevOps, GraphQL

[[PAGE_BREAK]]

## 6. [Vim Modeline Vulnerability Opens Door to Arbitrary OS Command Execution](https://gbhackers.com/vim-modeline-vulnerability-arbitrary-os-command-execution/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:15:17+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-34982) in Vim versions prior to 9.2.0276 allows attackers to execute arbitrary OS commands by tricking a user into opening a maliciously crafted file.
**Technical Analysis:** The vulnerability stems from missing security flags in specific Vim options, allowing attackers to bypass security checks and accept arbitrary lambda expressions. The modeline feature is used to set preferences or configuration variables near the beginning or end of a text file, but lacks proper sandboxing, enabling OS command injection (CWE-78).
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-34982

**Detection Artifacts:**
- Vim modeline vulnerability detection: Monitor for suspicious file openings or execution of arbitrary OS commands in Vim installations prior to version 9.2.0276. [Endpoint]

[[PAGE_BREAK]]

## 7. [CrystalX Malware-as-a-Service Spreads via Telegram With Stealer, RAT Tools](https://gbhackers.com/crystalx-malware-as-a-service/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:56:55+00:00_

**Summary:** CrystalX Malware-as-a-Service (MaaS) spreads via Telegram with stealer, RAT tools, offering a powerful toolkit for cybercriminals. The platform has been observed in private Telegram channels since January 2026.
**Technical Analysis:** The malware uses WebSocket to connect to its command-and-control server and collects system data. It targets credentials from platforms like Steam, Discord, and Telegram, and extracts browser data using tools such as ChromeElevator. The malware stores collected data in temporary directories before exfiltrating it in JSON format.
**Classification:** malware_campaign
**Threat Actor:** Telegram, WebRAT, YouTube, ChaCha20, WebSocket, ChromeElevator
**MITRE Techniques:** T1055 (Process Injection)

**Detection Artifacts:**
- Monitor for suspicious websocket connections and: Monitor for suspicious WebSocket connections and data exfiltration attempts. [Endpoint]

[[PAGE_BREAK]]

## 8. [Cybersecurity Firm TAC Security Hits 10,000 Clients, Enters Top 5 in Global VM & AppSec](https://gbhackers.com/tac-security-10000-clients-top-5/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:35:05+00:00_

**Summary:** TAC Security reaches 10,000 clients and enters the top 5 in global VM & AppSec, expanding its reach to launch and scale next-generation security solutions.
**Classification:** product_update
**Threat Actor:** AppSec, CyberNewswire, CyberScope, PayPal, SoftBank, BlackBerry, ZoomInfo, RocketReach, TransUnion, InfoSec

**IOCs:**
- url: https://tacsecurity.com
- domain: tacsecurity.com

[[PAGE_BREAK]]

## 9. [Hackers Exploit Hotel Booking Systems to Send Fake Payment Requests to Guests](https://gbhackers.com/hotel-booking-systems-exploited/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:26:37+00:00_

**Summary:** Hackers are exploiting hotel booking systems to send fake payment requests to guests, using real reservation details to build trust. This 'Reservation Hijack Scam' is a sophisticated attack that can evade detection.
**Technical Analysis:** The attackers use phishing techniques to steal login credentials from hotel staff or partners, gaining access to real reservations and guest contact details. They then send personalized messages via various channels, including WhatsApp, SMS, email, or booking platform chats, pushing victims to fake payment pages or PDF links with urgent verification requests.
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: booking.com

**Detection Artifacts:**
- Monitor for suspicious activity on hotel: Monitor for suspicious activity on hotel systems, particularly around payment requests and guest messaging. Look for indicators of phishing attempts, such as fake login pages or malicious 'security updates'. [Endpoint]

[[PAGE_BREAK]]

## 10. [PoC Exploit Code Published for nginx-ui Backup Restore Security Flaw](https://gbhackers.com/poc-exploit-code-published-for-nginx-ui/)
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

[[PAGE_BREAK]]

## 11. [FBI warns against using Chinese mobile apps due to privacy risks](https://www.bleepingcomputer.com/news/security/fbi-warns-against-using-chinese-mobile-apps-over-to-data-security-risks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T11:39:10+00:00_

**Summary:** The FBI warns against using Chinese mobile apps due to privacy risks, citing potential access by the Chinese government to users' data.
**Classification:** opinion_editorial
**Threat Actor:** ByteDance

**Detection Artifacts:**
- Unusual data collection by mobile apps: Monitor for unusual data collection patterns in mobile apps, such as continuous data collection even when the app is inactive. [Endpoint]

[[PAGE_BREAK]]

## 12. [Google fixes fourth Chrome zero-day exploited in attacks in 2026](https://www.bleepingcomputer.com/news/security/google-fixes-fourth-chrome-zero-day-exploited-in-attacks-in-2026/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T10:25:36+00:00_

**Summary:** Google has released emergency updates to fix a fourth Chrome zero-day vulnerability exploited in attacks since the start of the year. The vulnerability affects Dawn, the underlying cross-platform implementation of the WebGPU standard used by the Chromium project.
**Technical Analysis:** Attackers can exploit this Dawn security flaw to trigger web browser crashes, data corruption, rendering issues, or other abnormal behavior. This is done through a use-after-free weakness in Dawn, which allows attackers to access memory that has already been freed.
**Classification:** vulnerability
**Threat Actor:** WebGPU, JavaScript, WebAssembly
**Vulnerabilities:** CVE-2026-5281, CVE-2026-2441, CVE-2026-3909, CVE-2026-3910

**Detection Artifacts:**
- Chrome zero-day vulnerability detection: Monitor for web browser crashes, data corruption, rendering issues, or other abnormal behavior in Chrome users. [Network]

[[PAGE_BREAK]]

## 13. [Google Drive ransomware detection now on by default for paying users](https://www.bleepingcomputer.com/news/security/google-drive-ransomware-detection-now-on-by-default-for-paying-users/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T06:35:34+00:00_

**Summary:** Google has enabled AI-powered ransomware detection by default for all paying users of Google Drive, which will pause file syncing when a ransomware attack is detected and notify users.
**Classification:** product_update
**Threat Actor:** Drive, When, AI-powered

[[PAGE_BREAK]]

## 14. [New Windows 11 emergency update fixes preview update install issues](https://www.bleepingcomputer.com/news/microsoft/new-windows-11-kb5086672-emergency-update-fixes-install-issues/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T05:33:43+00:00_

**Summary:** Microsoft released an emergency update (KB5086672) to fix installation issues with the March 2026 non-security preview update on Windows 11 systems.
**Classification:** patch_advisory
**Threat Actor:** OneDrive

[[PAGE_BREAK]]

## 15. [Claude Code source code accidentally leaked in NPM package](https://www.bleepingcomputer.com/news/artificial-intelligence/claude-code-source-code-accidentally-leaked-in-npm-package/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T00:32:25+00:00_

**Summary:** Anthropic accidentally leaked the source code for Claude Code in an NPM package update, exposing approximately 1,900 files and 500,000 lines of code. The leak has been reported to be non-sensitive, but developers are analyzing the source for undocumented features.
**Technical Analysis:** The source code was leaked through a large .map file (cli.js.map) that contained the full text of the original source files. This is because the map file included a field called 'sourcesContent' that embedded the entire source code tree directly in the map, making it possible to reconstruct the source code from the file.
**Classification:** vulnerability
**Threat Actor:** JavaScript

**IOCs:**
- package: by==2.1.88

**Detection Artifacts:**
- Large .map file in NPM package: Monitor for large .map files being uploaded to NPM packages, especially those containing source code. [Network]

[[PAGE_BREAK]]

## 16. [Google now allows you to change your @gmail.com address](https://www.bleepingcomputer.com/news/google/google-now-allows-you-to-change-your-gmailcom-address/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T23:13:56+00:00_

**Summary:** Google has rolled out a feature allowing users in the US to change their @gmail.com address or create a new alias.
**Classification:** product_update

**IOCs:**
- domain: gmail.com

[[PAGE_BREAK]]

## 17. [Proton launches new "Meet" privacy-focused conferencing platform](https://www.bleepingcomputer.com/news/security/proton-launches-new-meet-privacy-focused-conferencing-platform/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:42:07+00:00_

**Summary:** Proton launches Meet, a new privacy-focused conferencing platform that offers end-to-end encrypted calls.
**Classification:** product_update
**Threat Actor:** WebRTC

[[PAGE_BREAK]]

## 18. [GIGABYTE Control Center vulnerable to arbitrary file write flaw](https://www.bleepingcomputer.com/news/security/gigabyte-control-center-vulnerable-to-arbitrary-file-write-flaw/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:28:02+00:00_

**Summary:** GIGABYTE Control Center has a vulnerability (CVE-2026-4415) that allows remote attackers to write arbitrary files, potentially leading to code execution or privilege escalation. Users are advised to upgrade to the latest version of Control Center.
**Technical Analysis:** The 'pairing' feature in GIGABYTE Control Center versions 25.07.21.01 and earlier allows unauthenticated remote attackers to write arbitrary files to any location on the underlying operating system, leading to arbitrary code execution or privilege escalation. This is due to a flaw in the download path management, message processing, and command encryption.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-4415

**IOCs:**
- ip: 25.07.21.01 (scope=invalid)
- ip: 25.12.10.01 (scope=invalid; details=which includes fixes for download path management, message processing, and)

[[PAGE_BREAK]]

## 19. [Claude AI finds Vim, Emacs RCE bugs that trigger on file open](https://www.bleepingcomputer.com/news/security/claude-ai-finds-vim-emacs-rce-bugs-that-trigger-on-file-open/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T21:45:14+00:00_

**Summary:** Claude AI discovered remote code execution (RCE) vulnerabilities in Vim and GNU Emacs text editors that can be triggered by opening a file. The issues were found using simple prompts with the Claude assistant, which also created proof-of-concept exploits.
**Technical Analysis:** The vulnerability in Vim is caused by missing security checks and issues in modeline handling, allowing code embedded in a file to be executed upon opening. Even if the code was supposed to run in a sandbox, another problem allowed it to bypass the restriction and execute commands in the context of the current user.
**Classification:** vulnerability
**Threat Actor:** DevOps

**Detection Artifacts:**
- File open with RCE payload: Monitor for files being opened with suspicious payloads, especially if they contain code embedded in a modeline or Git config file. [Endpoint]
- Untrusted directory access: Monitor for untrusted directories being accessed by the text editor, especially if they contain malicious scripts or payloads. [Network]

[[PAGE_BREAK]]

## 20. [Cisco source code stolen in Trivy-linked dev environment breach](https://www.bleepingcomputer.com/news/security/cisco-source-code-stolen-in-trivy-linked-dev-environment-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T17:53:04+00:00_

**Summary:** Cisco's internal development environment was breached by threat actors who used stolen credentials from the Trivy supply chain attack to steal source code belonging to Cisco and its customers.
**Technical Analysis:** The attackers used a malicious GitHub Action plugin to steal credentials and data from Cisco's build and development environment, impacting dozens of devices. The breach was caused by the use of compromised CI/CD credentials obtained through the Trivy vulnerability scanner supply chain attack.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, LiteLLM, PyPi

**Detection Artifacts:**
- CI/CD credential theft: Monitor for suspicious activity in CI/CD pipelines, including unauthorized access to internal build environments. [Endpoint]
- GitHub Action plugin abuse: Detect and block malicious GitHub Actions that attempt to steal credentials or data from internal development environments. [Network]

[[PAGE_BREAK]]

## 21. [How to Categorize AI Agents and Prioritize Risk](https://www.bleepingcomputer.com/news/security/how-to-categorize-ai-agents-and-prioritize-risk/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T14:00:10+00:00_

**Summary:** The article discusses the increasing use of AI agents in enterprises and their potential security risks. It categorizes AI agents into three types: agentic chatbots, local agents, and production agents, each with different levels of access and autonomy.
**Classification:** opinion_editorial
**Threat Actor:** DevOps

[[PAGE_BREAK]]

## 22. [Hackers compromise Axios npm package to drop cross-platform malware](https://www.bleepingcomputer.com/news/security/hackers-compromise-axios-npm-package-to-drop-cross-platform-malware/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T13:53:43+00:00_

**Summary:** Hackers compromised the Axios npm package to deliver cross-platform malware, targeting Linux, Windows, and macOS systems. The attackers published two malicious versions of the package, axios@1.14.1 and axios@0.30.4, which were used to drop remote access trojans (RATs) on infected hosts.
**Technical Analysis:** The attackers injected a malicious dependency called plain-crypto-js into the package.json file, which executed a post-install script that contacted a command-and-control (C2) server to retrieve a next-stage payload based on the detected operating system. The malware used platform-specific attack chains to infect hosts with RATs, allowing attackers to execute commands and maintain persistence.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, North Korean, JavaScript, StepSecurity, OpenID, OpenSourceMalware, DigitalBrainJS, PowerShell, AppleScript, APT38, SentinelOne, IoCs, DeSimone
**MITRE Techniques:** T1059.001 (PowerShell), T1059.006 (Python), T1027 (Obfuscated Files or Information)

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
- Check for presence of axios@1.14.1 or axios@0.30.4: Monitor package installations and look for suspicious dependencies. [Endpoint]
- Rotate credentials on systems running a compromised version of Axios: Change passwords and rotate API keys to prevent further exploitation. [Technical]

[[PAGE_BREAK]]

## 23. [3 Reasons Attackers Are Using Your Trusted Tools Against You (And Why You Don’t See It Coming)](https://thehackernews.com/2026/04/3-reasons-attackers-are-using-your.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T10:58:00+00:00_

**Summary:** Attackers are using trusted tools against organizations, moving away from traditional malware and instead leveraging existing infrastructure for lateral movement, privilege escalation, and persistence.
**Classification:** active_exploitation

**Detection Artifacts:**
- Trusted tool abuse detection: Monitor for suspicious usage of trusted tools, such as unexpected lateral movement or privilege escalation. [Endpoint]

[[PAGE_BREAK]]

## 24. [Google Attributes Axios npm Supply Chain Attack to North Korean Group UNC1069](https://thehackernews.com/2026/04/google-attributes-axios-npm-supply.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T07:44:00+00:00_

**Summary:** Google attributes Axios npm supply chain attack to North Korean group UNC1069.
**Classification:** malware_campaign
**Threat Actor:** UNC1069, Korean

[[PAGE_BREAK]]

## 25. [Claude Code Source Leaked via npm Packaging Error, Anthropic Confirms](https://thehackernews.com/2026/04/claude-code-tleaked-via-npm-packaging.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T06:12:00+00:00_

**Summary:** Anthropic confirms that their Claude code source leaked via npm packaging error, but assures no sensitive customer data or credentials were exposed.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 26. [Android Developer Verification Rollout Begins Ahead of September Enforcement](https://thehackernews.com/2026/03/android-developer-verification-rollout.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T18:28:00+00:00_

**Summary:** Google rolls out Android developer verification to combat bad actors distributing harmful apps, ahead of mandatory verification in several countries starting September.
**Classification:** product_update

[[PAGE_BREAK]]

## 27. [TrueConf Zero-Day Exploited in Attacks on Southeast Asian Government Networks](https://thehackernews.com/2026/03/trueconf-zero-day-exploited-in-attacks.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T16:03:00+00:00_

**Summary:** TrueConf client video conferencing software has a zero-day vulnerability exploited in attacks on Southeast Asian government networks.
**Technical Analysis:** The vulnerability allows an attacker to distribute a tampered update by exploiting the lack of integrity check when fetching application update code. This enables malicious actors to inject malware or manipulate the TrueConf client's behavior, compromising the security and confidentiality of video conferencing sessions.
**Classification:** active_exploitation
**Threat Actor:** TrueChaos
**Vulnerabilities:** CVE-2026-3502

**Detection Artifacts:**
- Tampered update detection: Monitor for suspicious updates or modifications to the TrueConf client software, particularly if they occur without user interaction. [Endpoint]

[[PAGE_BREAK]]

## 28. [Vertex AI Vulnerability Exposes Google Cloud Data and Private Artifacts](https://thehackernews.com/2026/03/vertex-ai-vulnerability-exposes-google.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T13:09:00+00:00_

**Summary:** A vulnerability in Google Cloud's Vertex AI platform could allow attackers to access sensitive data and compromise cloud environments.
**Classification:** vulnerability

**Detection Artifacts:**
- Vertex AI permission model misuse detection: Monitor Vertex AI API calls for suspicious activity, such as unauthorized access to sensitive data. [Cloud]

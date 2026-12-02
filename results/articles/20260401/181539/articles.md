# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-01 16:15 UTC
**Window:** Last 24 hours
**Collected:** 29 items

## 1. [Ethereum-Based EtherRAT, EtherHiding Power Stealthy Malware Campaigns](https://gbhackers.com/ethereum-based-etherrat/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T13:05:07+00:00_

**Summary:** Hackers are using the Ethereum blockchain to hide and control a Node.js backdoor called EtherRAT, which lets attackers run arbitrary commands, harvest credentials and cryptocurrency wallets, and perform deep host fingerprinting.
**Technical Analysis:** EtherRAT uses a stealthy technique known as EtherHiding to retrieve C2 addresses from an Ethereum smart contract. Instead of hard-coding C2 domains, EtherRAT queries multiple public Ethereum RPC endpoints in parallel and chooses the most common C2 value returned. This enables attackers to reassert control over long-dormant infections by paying only small gas fees to update the contract state.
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
- Node.js malware execution: Monitor for suspicious Node.js activity, such as unusual network connections or file modifications. [Endpoint]
- LOLBin abuse detection: Monitor for suspicious LOLBin activity, such as pcalua.exe starting mshta.exe to retrieve a malicious file. [Endpoint]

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
- Chrome zero-day exploit detection: Monitor for suspicious network activity related to Chrome browser, particularly use-after-free errors or heap buffer overflows. [Network]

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
- Malicious GitHub Action plugin detection: Monitor for suspicious activity on GitHub repositories, particularly those related to Trivy and TeamPCP. [Network]
- AWS key theft detection: Monitor AWS account activity for unauthorized access or changes to security settings. [Cloud]

[[PAGE_BREAK]]

## 5. [Top 10 Best Dynamic Application Security Testing (DAST) Platforms in 2026](https://gbhackers.com/best-dynamic-application-security-testing-dast-platforms/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:25:33+00:00_

**Summary:** Best Dynamic Application Security Testing (DAST) Platforms cyber security Top 10 17 min. Read Top 10 Best Dynamic Application Security Testing (DAST) Platforms in 2026 By Varshini April 1, 2026 Share WhatsApp In today’s fast-paced software development world, where applications are released at an unprecedented rate, ensuring their security is more critical than ever.
**Classification:** vulnerability
**Threat Actor:** AppSec, InsightAppSec, AppCheck, AcuSensor, DevOps, GraphQL

[[PAGE_BREAK]]

## 6. [Vim Modeline Vulnerability Opens Door to Arbitrary OS Command Execution](https://gbhackers.com/vim-modeline-vulnerability-arbitrary-os-command-execution/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T11:15:17+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-34982) in Vim versions prior to 9.2.0276 allows attackers to execute arbitrary OS commands by tricking a user into opening a maliciously crafted file.
**Technical Analysis:** The vulnerability stems from missing security flags in specific Vim options, allowing attackers to bypass security checks and accept arbitrary lambda expressions. This is an OS Command Injection flaw (CWE-78), which can lead to unauthorized data access, system modifications, or further local machine compromise.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-34982

**Detection Artifacts:**
- Vim modeline vulnerability detection: Monitor for suspicious file openings or execution of arbitrary OS commands in Vim versions prior to 9.2.0276. [Endpoint]

[[PAGE_BREAK]]

## 7. [CrystalX Malware-as-a-Service Spreads via Telegram With Stealer, RAT Tools](https://gbhackers.com/crystalx-malware-as-a-service/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:56:55+00:00_

**Summary:** A new malware-as-a-service (MaaS) platform called CrystalX RAT is spreading via Telegram, offering a powerful toolkit with remote access, data theft, surveillance, and prank-based disruption features.
**Technical Analysis:** CrystalX connects to its command-and-control (C2) server via WebSocket and begins collecting system data. It targets credentials from platforms like Steam, Discord, and Telegram, and extracts browser data using tools such as ChromeElevator. The malware stores collected data in temporary directories before exfiltrating it in JSON format.
**Classification:** malware_campaign
**Threat Actor:** Telegram, WebRAT, YouTube, ChaCha20, WebSocket, ChromeElevator
**MITRE Techniques:** T1055 (Process Injection)

**Detection Artifacts:**
- Monitor for unusual system activity such: Monitor for unusual system activity, such as data exfiltration or credential theft. Investigate any suspicious processes or network connections. [Endpoint]

[[PAGE_BREAK]]

## 8. [Cybersecurity Firm TAC Security Hits 10,000 Clients, Enters Top 5 in Global VM & AppSec](https://gbhackers.com/tac-security-10000-clients-top-5/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:35:05+00:00_

**Summary:** Cybersecurity firm TAC Security has reached 10,000 clients and entered the top 5 in global vulnerability management and application security. This milestone is seen as a validation of their platform and a key step towards achieving $100M Annual Recurring Revenue (ARR) by 2030.
**Classification:** product_update
**Threat Actor:** AppSec, CyberNewswire, CyberScope, PayPal, SoftBank, BlackBerry, ZoomInfo, RocketReach, TransUnion, InfoSec

**IOCs:**
- url: https://tacsecurity.com
- domain: tacsecurity.com

[[PAGE_BREAK]]

## 9. [Hackers Exploit Hotel Booking Systems to Send Fake Payment Requests to Guests](https://gbhackers.com/hotel-booking-systems-exploited/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:26:37+00:00_

**Summary:** Hackers are exploiting hotel booking systems to trick travelers into handing over payment details using a 'Reservation Hijack Scam' that leverages real booking context to build trust.
**Technical Analysis:** The attackers use phishing techniques to steal login credentials from hotel staff or partners, which grants them access to real reservations and guest contact details. They then send personalized messages via various communication channels, including WhatsApp, SMS, email, or booking platform chats, pushing victims to fake payment pages or PDF links that demand urgent verification within 24-48 hours.
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: booking.com

**Detection Artifacts:**
- Monitor guest messaging systems for suspicious: Monitor guest messaging systems for suspicious activity, and verify requests through official apps or websites. [Endpoint]

[[PAGE_BREAK]]

## 10. [PoC Exploit Code Published for nginx-ui Backup Restore Security Flaw](https://gbhackers.com/poc-exploit-code-published-for-nginx-ui/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T08:46:12+00:00_

**Summary:** A critical security flaw (CVE-2026-33026) in nginx-ui's backup restore mechanism allows attackers to manipulate backups and execute arbitrary commands. PoC exploit code has been released.
**Technical Analysis:** The vulnerability stems from a circular trust model where the backup format lacks a secure integrity root. The application provides the AES encryption key and Initialization Vector (IV) directly to the client, which encrypts both data and integrity metadata. Attackers can use this token to decrypt the archive, alter configuration files, update hashes, and re-encrypt the bundle for restoration.
**Classification:** vulnerability
**Threat Actor:** CVE, ZipFile
**Vulnerabilities:** CVE-2026-33026

**IOCs:**
- code_symbol: f.read
- filetype: nginx-ui.zip
- filetype: nginx.zip

**Detection Artifacts:**
- nginx-ui backup integrity bypass detection: Monitor for suspicious activity during the backup and restore process, such as modified configuration files or hash mismatches. [Endpoint]
- nginx-ui exploit attempt detection: Detect and block traffic attempting to exploit this vulnerability, particularly if it involves decrypting archives or re-encrypting bundles. [Network]

[[PAGE_BREAK]]

## 11. [Routine Access Is Powering Modern Intrusions, a New Threat Report Finds](https://www.bleepingcomputer.com/news/security/routine-access-is-powering-modern-intrusions-a-new-threat-report-finds/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T14:05:15+00:00_

**Summary:** A new threat report finds that attackers are increasingly using legitimate access paths, such as remote access tools and user-driven actions, to gain access to organizations. This shift in behavior has led to a significant increase in successful intrusions.
**Technical Analysis:** Attackers use valid credentials, legitimate tools, and routine user-driven actions to gain access to organizations. They often abuse SSL VPNs, Remote Monitoring and Management (RMM) tools, and social engineering tactics to trick users into performing malicious actions. Once inside, they can move laterally within the network using WebSocket-based communication.
**Dutch Healthcare Relevance:** Healthcare organizations may be at risk due to the abuse of legitimate remote access tools and user-driven actions. However, no specific details are provided in the article about how attackers target healthcare systems.
**Classification:** active_exploitation
**Threat Actor:** ScreenConnect, ClickFix, WebSocket
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Monitor for suspicious websocket based communication: Monitor for suspicious WebSocket-based communication and lateral movement within the network. [Endpoint]
- Rogue RMM tool installation: Detect and block unauthorized installations of RMM tools, especially in environments with multiple remote access tools in use. [Endpoint]

[[PAGE_BREAK]]

## 12. [FBI warns against using Chinese mobile apps due to privacy risks](https://www.bleepingcomputer.com/news/security/fbi-warns-against-using-chinese-mobile-apps-over-to-data-security-risks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T11:39:10+00:00_

**Summary:** The FBI warns against using Chinese mobile apps due to privacy risks, citing potential access to user data by the Chinese government.
**Classification:** opinion_editorial
**Threat Actor:** ByteDance

[[PAGE_BREAK]]

## 13. [Google fixes fourth Chrome zero-day exploited in attacks in 2026](https://www.bleepingcomputer.com/news/security/google-fixes-fourth-chrome-zero-day-exploited-in-attacks-in-2026/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T10:25:36+00:00_

**Summary:** Google patches fourth Chrome zero-day vulnerability exploited in attacks this year, affecting Windows, macOS, and Linux users.
**Technical Analysis:** The vulnerability stems from a use-after-free weakness in Dawn, the underlying cross-platform implementation of the WebGPU standard used by the Chromium project. Attackers can exploit this flaw to trigger web browser crashes, data corruption, rendering issues, or other abnormal behavior.
**Classification:** vulnerability
**Threat Actor:** WebGPU, JavaScript, WebAssembly
**Vulnerabilities:** CVE-2026-5281, CVE-2026-2441, CVE-2026-3909, CVE-2026-3910

[[PAGE_BREAK]]

## 14. [Google Drive ransomware detection now on by default for paying users](https://www.bleepingcomputer.com/news/security/google-drive-ransomware-detection-now-on-by-default-for-paying-users/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T06:35:34+00:00_

**Summary:** Google has enabled AI-powered ransomware detection by default for all paying users of Google Drive, which will pause file syncing when a ransomware attack is detected and notify users and IT admins.
**Classification:** product_update
**Threat Actor:** Drive, When, AI-powered

[[PAGE_BREAK]]

## 15. [New Windows 11 emergency update fixes preview update install issues](https://www.bleepingcomputer.com/news/microsoft/new-windows-11-kb5086672-emergency-update-fixes-install-issues/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T05:33:43+00:00_

**Summary:** Microsoft released an emergency update (KB5086672) to fix installation issues with a previous Windows 11 preview update (KB5079391). The new update addresses the problem and includes all protections from the March 2026 security and non-security preview updates.
**Classification:** patch_advisory
**Threat Actor:** OneDrive

[[PAGE_BREAK]]

## 16. [Claude Code source code accidentally leaked in NPM package](https://www.bleepingcomputer.com/news/artificial-intelligence/claude-code-source-code-accidentally-leaked-in-npm-package/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T00:32:25+00:00_

**Summary:** Anthropic accidentally leaked the source code for Claude Code in an NPM package update, exposing approximately 1,900 files and 500,000 lines of code. The company claims no customer data or credentials were exposed.
**Technical Analysis:** The leak occurred due to a human error in packaging, where a large .map file containing the source code was included in a public package. This allowed developers to reconstruct the entire source code tree from the file. The source code includes details of several Claude-exclusive features and has been analyzed for undocumented capabilities.
**Classification:** vulnerability
**Threat Actor:** JavaScript

**IOCs:**
- package: by==2.1.88

[[PAGE_BREAK]]

## 17. [Google now allows you to change your @gmail.com address](https://www.bleepingcomputer.com/news/google/google-now-allows-you-to-change-your-gmailcom-address/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T23:13:56+00:00_

**Summary:** Google has rolled out a new feature allowing users in the US to change their @gmail.com address or create a new alias.
**Classification:** product_update

**IOCs:**
- domain: gmail.com

[[PAGE_BREAK]]

## 18. [Proton launches new "Meet" privacy-focused conferencing platform](https://www.bleepingcomputer.com/news/security/proton-launches-new-meet-privacy-focused-conferencing-platform/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:42:07+00:00_

**Summary:** Proton launches new 'Meet' conferencing platform with end-to-end encryption, aiming to protect user conversations from AI model training risks.
**Classification:** product_update
**Threat Actor:** WebRTC

[[PAGE_BREAK]]

## 19. [GIGABYTE Control Center vulnerable to arbitrary file write flaw](https://www.bleepingcomputer.com/news/security/gigabyte-control-center-vulnerable-to-arbitrary-file-write-flaw/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:28:02+00:00_

**Summary:** GIGABYTE Control Center has an arbitrary file-write flaw that allows remote attackers to access files on vulnerable hosts, potentially leading to code execution, privilege escalation, or denial-of-service.
**Technical Analysis:** The vulnerability occurs when the 'pairing' feature is enabled in Control Center versions 25.07.21.01 and earlier. Unauthenticated remote attackers can write arbitrary files to any location on the underlying operating system, allowing for arbitrary code execution or privilege escalation.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-4415

**IOCs:**
- ip: 25.07.21.01 (scope=invalid)
- ip: 25.12.10.01 (scope=invalid; details=which includes fixes for download path management, message processing, and)

**Detection Artifacts:**
- Control Center pairing feature enabled: Monitor for systems with the 'pairing' option enabled on Control Center versions 25.07.21.01 and earlier. [Endpoint]
- Arbitrary file-write attempts: Detect and block attempts to write arbitrary files to any location on the underlying operating system. [Network]

[[PAGE_BREAK]]

## 20. [Claude AI finds Vim, Emacs RCE bugs that trigger on file open](https://www.bleepingcomputer.com/news/security/claude-ai-finds-vim-emacs-rce-bugs-that-trigger-on-file-open/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T21:45:14+00:00_

**Summary:** Claude AI discovered remote code execution (RCE) bugs in Vim and GNU Emacs text editors that can be triggered by opening a file. The vulnerabilities affect all versions of Vim 9.2.0271 and earlier, while the issue remains unpatched in the latest version of GNU Emacs.
**Technical Analysis:** The RCE bug in Vim is caused by missing security checks and issues in modeline handling, allowing code embedded in a file to be executed upon opening. Even if the code was supposed to run in a sandbox, another problem allows it to bypass the restriction and execute commands in the context of the current user. In GNU Emacs, the vulnerability stems from its version control integration (vc-git), where opening a file triggers Git operations via vc-refresh-state, which can be abused to run arbitrary commands.
**Classification:** vulnerability
**Threat Actor:** DevOps

**Detection Artifacts:**
- Monitor for suspicious file opening behavior: Monitor for suspicious file opening behavior in Vim, such as opening files with unusual extensions or from unknown sources. [Endpoint]
- GNU Emacs RCE detection: Monitor for suspicious Git operations via vc-refresh-state in GNU Emacs, such as reading attacker-controlled config files or executing arbitrary commands. [Endpoint]

[[PAGE_BREAK]]

## 21. [Cisco source code stolen in Trivy-linked dev environment breach](https://www.bleepingcomputer.com/news/security/cisco-source-code-stolen-in-trivy-linked-dev-environment-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T17:53:04+00:00_

**Summary:** Cisco's internal development environment was breached by threat actors using stolen credentials from a recent Trivy supply chain attack. The attackers stole source code belonging to Cisco and its customers, including banks and US government agencies.
**Technical Analysis:** The breach involved a malicious GitHub Action plugin that stole credentials and data from the company's build and development environment. The attackers used these credentials to perform unauthorized activities across a small number of Cisco AWS accounts, cloning over 300 GitHub repositories in the process.
**Classification:** active_exploitation
**Threat Actor:** LiteLLM, TeamPCP, PyPi

**Detection Artifacts:**
- GitHub Action plugin detection: Monitor for suspicious activity in the company's build and development environment, particularly related to GitHub Actions. [Network]
- Credential dumping detection: Monitor for credential dumping activities on affected systems, including login attempts and password changes. [Endpoint]

[[PAGE_BREAK]]

## 22. [Microsoft Warns of WhatsApp-Delivered VBS Malware Hijacking Windows via UAC Bypass](https://thehackernews.com/2026/04/microsoft-warns-of-whatsapp-delivered.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T14:10:00+00:00_

**Summary:** Microsoft warns of a new campaign using WhatsApp messages to deliver VBS malware that bypasses Windows UAC, initiating a multi-stage infection chain.
**Technical Analysis:** The malware uses Visual Basic Script (VBS) files delivered via WhatsApp messages. These scripts initiate a multi-stage infection chain, which includes establishing persistence and enabling remote access. The exact mechanism of the UAC bypass is not described in the article.
**Classification:** malware_campaign
**MITRE Techniques:** T1212 (Exploitation for Credential Access)

**Detection Artifacts:**
- WhatsApp-delivered VBS malware detection: Monitor for suspicious Visual Basic Script (VBS) files delivered via WhatsApp messages, and investigate any attempts to bypass Windows UAC. [Endpoint]

[[PAGE_BREAK]]

## 23. [Block the Prompt, Not the Work: The End of "Doctor No"](https://thehackernews.com/2026/04/block-prompt-not-work-end-of-doctor-no.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:46:00+00:00_

**Summary:** The article discusses the concept of 'Doctor No' in enterprise security departments, who focus on blocking new technologies and tools without enabling them.
**Classification:** opinion_editorial
**Threat Actor:** ChatGPT, DeepSeek

[[PAGE_BREAK]]

## 24. [Casbaneiro Phishing Targets Latin America and Europe Using Dynamic PDF Lures](https://thehackernews.com/2026/04/casbaneiro-phishing-targets-latin.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:36:00+00:00_

**Summary:** A phishing campaign targeting Spanish-speaking users in Latin America and Europe delivers Windows banking trojans like Casbaneiro (aka Metamorfo) via Horabot malware.
**Technical Analysis:** The attackers use dynamic PDF lures to trick victims into opening malicious documents, which then deliver the Casbaneiro trojan. The Horabot malware is used as a dropper to install the trojan on the victim's machine.
**Classification:** malware_campaign
**Threat Actor:** Augmented Marauder, Water Saci

**Detection Artifacts:**
- Dynamic PDF lure detection: Monitor for suspicious emails with dynamic PDF attachments, especially those targeting Spanish-speaking users in Latin America and Europe. [Email]
- Horabot malware detection: Monitor for Horabot malware activity on endpoints, which may indicate the presence of the Casbaneiro trojan. [Endpoint]

[[PAGE_BREAK]]

## 25. [New Chrome Zero-Day CVE-2026-5281 Under Active Exploitation — Patch Released](https://thehackernews.com/2026/04/new-chrome-zero-day-cve-2026-5281-under.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T11:42:00+00:00_

**Summary:** Google has released security updates for Chrome to address 21 vulnerabilities, including a zero-day flaw (CVE-2026-5281) that is being actively exploited.
**Technical Analysis:** The vulnerability concerns a use-after-free bug in Dawn, an open-source implementation of the WebGPU standard. This occurs when memory is accessed after it has been freed, potentially allowing attackers to execute arbitrary code.
**Classification:** active_exploitation
**Threat Actor:** WebGPU
**Vulnerabilities:** CVE-2026-5281

[[PAGE_BREAK]]

## 26. [3 Reasons Attackers Are Using Your Trusted Tools Against You (And Why You Don’t See It Coming)](https://thehackernews.com/2026/04/3-reasons-attackers-are-using-your.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T10:58:00+00:00_

**Summary:** Attackers are increasingly using trusted tools and native binaries within an organization's environment to move laterally, escalate privileges, and persist undetected.
**Technical Analysis:** Attackers abuse legitimate admin utilities and native binaries to bypass security controls and maintain persistence. This can involve exploiting vulnerabilities in these tools or manipulating their behavior to evade detection.
**Classification:** active_exploitation

**Detection Artifacts:**
- Trusted tool abuse detection: Monitor for suspicious activity involving legitimate admin utilities and native binaries, such as unusual command-line arguments or network connections. [Endpoint]

[[PAGE_BREAK]]

## 27. [Google Attributes Axios npm Supply Chain Attack to North Korean Group UNC1069](https://thehackernews.com/2026/04/google-attributes-axios-npm-supply.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T07:44:00+00:00_

**Summary:** Google attributes Axios npm supply chain attack to financially motivated North Korean group UNC1069.
**Classification:** malware_campaign
**Threat Actor:** UNC1069, Korean

[[PAGE_BREAK]]

## 28. [Claude Code Source Leaked via npm Packaging Error, Anthropic Confirms](https://thehackernews.com/2026/04/claude-code-tleaked-via-npm-packaging.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T06:12:00+00:00_

**Summary:** Anthropic's Claude code source leaked due to npm packaging error, no sensitive customer data exposed.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 29. [Android Developer Verification Rollout Begins Ahead of September Enforcement](https://thehackernews.com/2026/03/android-developer-verification-rollout.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T18:28:00+00:00_

**Summary:** Google rolls out Android developer verification to combat bad actors distributing harmful apps, ahead of mandatory verification in several countries starting September.
**Classification:** product_update

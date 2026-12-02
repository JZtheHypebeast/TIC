# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-01 11:13 UTC
**Window:** Last 24 hours
**Collected:** 29 items

## 1. [CrystalX Malware-as-a-Service Spreads via Telegram With Stealer, RAT Tools](https://gbhackers.com/crystalx-malware-as-a-service/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:56:55+00:00_

**Summary:** CrystalX Malware-as-a-Service (MaaS) platform spreads via Telegram with stealer, RAT tools, offering a powerful toolkit for cybercriminals.
**Technical Analysis:** The malware uses WebSocket to connect to its C2 server, collects system data, and targets credentials from platforms like Steam, Discord, and Telegram. It includes multiple anti-analysis techniques such as proxy tool detection, virtual machine detection, anti-debugging loops, and patching of security-related functions. The malware stores collected data in temporary directories before exfiltrating it in JSON format.
**Classification:** malware_campaign
**Threat Actor:** Telegram, WebRAT, YouTube, ChaCha20, WebSocket, ChromeElevator
**MITRE Techniques:** T1055 (Process Injection)

**Detection Artifacts:**
- Monitor for suspicious websocket connections to: Monitor for suspicious WebSocket connections to unknown C2 servers. Look for malware samples with anti-analysis techniques such as proxy tool detection and virtual machine detection. [Endpoint]

[[PAGE_BREAK]]

## 2. [Cybersecurity Firm TAC Security Hits 10,000 Clients, Enters Top 5 in Global VM & AppSec](https://gbhackers.com/tac-security-10000-clients-top-5/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:35:05+00:00_

**Summary:** TAC Security has reached 10,000 clients and entered the top 5 in global VM & AppSec, with a client base including major brands such as Apple, Microsoft, Google, and HSBC.
**Classification:** product_update
**Threat Actor:** AppSec, CyberNewswire, CyberScope, PayPal, SoftBank, BlackBerry, ZoomInfo, RocketReach, TransUnion, InfoSec

**IOCs:**
- url: https://tacsecurity.com
- domain: tacsecurity.com

[[PAGE_BREAK]]

## 3. [Hackers Exploit Hotel Booking Systems to Send Fake Payment Requests to Guests](https://gbhackers.com/hotel-booking-systems-exploited/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T10:26:37+00:00_

**Summary:** Hackers are exploiting hotel booking systems to trick travelers into handing over payment details using the 'Reservation Hijack Scam' technique, which leverages real reservation data with convincing social engineering.
**Technical Analysis:** The attackers use phishing techniques to steal login credentials from hotel staff or partners, gaining access to real reservations and guest contact details. They then send personalized messages via various channels, including WhatsApp, SMS, email, or booking platform chats, pushing victims to fake payment pages or PDF links with urgent verification requests.
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: booking.com

**Detection Artifacts:**
- Unsolicited messages in booking threads: Monitor legitimate booking threads for suspicious activity, such as unsolicited messages or links. [Network]
- Phishing-resistant authentication: Implement phishing-resistant authentication methods to prevent attackers from stealing login credentials. [Technical]

[[PAGE_BREAK]]

## 4. [PoC Exploit Code Published for nginx-ui Backup Restore Security Flaw](https://gbhackers.com/poc-exploit-code-published-for-nginx-ui/)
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
- nginx-ui backup integrity bypass detection: Monitor for suspicious activity related to nginx-ui backup restore, such as modified integrity metadata or re-encrypted bundles. [Network]
- arbitrary command execution detection: Monitor for suspicious process creation or execution of unknown commands on the host machine. [Endpoint]

[[PAGE_BREAK]]

## 5. [North Korean Hackers Breach Axios Package, Target Windows, macOS, and Linux Systems](https://gbhackers.com/north-korean-hackers-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T07:45:03+00:00_

**Summary:** North Korean hackers breached the Axios NPM package, targeting Windows, macOS, and Linux systems with a backdoor that can silently execute code. The attack is attributed to UNC1069, a financially motivated threat cluster.
**Technical Analysis:** The attackers used a compromised maintainer account to push backdoored Axios releases 1.14.1 and 0.30.4 to NPM. The malicious plain-crypto-js package executes a postinstall script (setup.js) that dynamically loads the fs, os, and execSync modules to evade static analysis. The script fingerprints the host operating system, downloads a matching secondary payload, then attempts to delete itself and restore the original package.json from a backup file.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, UNC6780, ProtonMail, JavaScript, PowerShell, AppleScript, MicrosoftUpdate, CurrentVersion, PyPI
**MITRE Techniques:** T1190 (Exploit Public-Facing Application), T1547.001 (Registry Run Keys / Startup Folder), T1059.001 (PowerShell), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 142.11.206.73 (scope=public; details=C2 WAVESHAPER)
- ip: 23.254.167.216 (scope=public)
- registry_key: HKCU\Software\Microsoft\Windows\CurrentVersion\Run
- k8s_daemonset: plain-crypto-js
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
- c2: http://sfrclak[.]com:8000

**Detection Artifacts:**
- Axios NPM package compromise detection: Monitor for outbound connections to sfrclak[.]com:8000 and the distinctive User-Agent to identify potential beaconing hosts. [Network]

[[PAGE_BREAK]]

## 6. [CrewAI Hit by Critical Vulnerabilities Enabling Sandbox Escape and Host Compromise](https://gbhackers.com/crewai-hit-by-critical-vulnerabilities/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T07:13:08+00:00_

**Summary:** CrewAI, a tool for multi-agent AI systems, has been hit by four critical vulnerabilities that allow attackers to escape secure sandboxes and compromise host machines. The vulnerabilities enable remote code execution, server-side request forgery, and arbitrary local file reads.
**Technical Analysis:** The primary threat stems from insecure fallback behaviors and configuration settings within the CrewAI agent and its Docker environments. Attackers can manipulate AI agents to escape secure sandboxes and compromise the host machine by using direct or indirect prompt injection. The Code Interpreter Tool is designed to safely execute Python code, but when exploited, it triggers remaining vulnerabilities to steal credentials or gain deeper network access.
**Classification:** vulnerability
**Threat Actor:** CrewAI, SandboxPython
**Vulnerabilities:** CVE-2026-2275, CVE-2026-2286, CVE-2026-2287, CVE-2026-2285

**Detection Artifacts:**
- Disable Code Interpreter Tool: Administrators should completely disable the Code Interpreter Tool and ensure the allow_code_execution=True setting is turned off unless absolutely necessary. [Endpoint]
- Monitor Docker Availability: Security teams must strictly monitor Docker availability to prevent the system from triggering vulnerable fallback modes. [Endpoint]

[[PAGE_BREAK]]

## 7. [Windows 11 Update Fixes Critical Installation Loop Problem](https://gbhackers.com/windows-11-update-fixes-loop-problem/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T06:57:43+00:00_

**Summary:** Microsoft released an urgent update to fix a critical installation loop problem on Windows 11 versions 24H2 and 25H2. The issue caused systems to fail with error code 0x80073712, preventing future security patches.
**Classification:** patch_advisory

[[PAGE_BREAK]]

## 8. [PyPI Telnyx Python SDK Backdoored to Steal Credentials on Windows, macOS, and Linux](https://gbhackers.com/pypi-telnyx-python-sdk/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T06:43:49+00:00_

**Summary:** The Telnyx Python SDK on PyPI was backdoored to steal credentials across Windows, macOS, and Linux systems. The backdoor was triggered at module scope and used WAV steganography to hide the credential stealer.
**Technical Analysis:** The backdoor uses a multi-stage WAV steganography payload to retrieve a seemingly valid WAV file from an attacker-controlled server, which is then decoded and executed as a detached background process using subprocess.Popen. The decoded bytes are split so that the first eight bytes become an XOR key and the remainder form the XOR-encrypted payload; iterating over the blob with a rotating eight-byte key reconstructs the cleartext stealer.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, PyPI, LiteLLM, OpenSSL
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 83.142.209.203 (scope=public; details=port 8080; 8080, extracts a PE executable via the XOR steganography routine,)
- package: code==4.87.0
- campaign_id: entifier
- filetype: tpcp.tar.gz
- filetype: client.py
- filetype: msbuild.exe
- filetype: kamikaze.sh
- filetype: msbuild.exe.lock
- domain: models.litellm.cloud
- hash: tpcp.tar.gz

**Detection Artifacts:**
- Telnyx backdoor detection: Monitor for WAV file downloads from non-media IPs on port 8080, outbound HTTP POSTs carrying tpcp.tar.gz archives with an X-Filename: tpcp.tar.gz header, and anomalous msbuild.exe binaries or hidden .lock files in Windows Startup directories. [Network]

[[PAGE_BREAK]]

## 9. [TrueConf Vulnerability Under Active Exploitation in Southeast Asia Government Attacks](https://gbhackers.com/trueconf-vulnerability-under-active-exploitation/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T06:12:29+00:00_

**Summary:** A critical zero-day vulnerability (CVE-2026-3502) in TrueConf video conferencing client is being actively exploited by a Chinese-nexus threat actor in targeted attacks against government entities in Southeast Asia.
**Technical Analysis:** The vulnerability exists because the update process lacks proper security checks for authenticity and file integrity. An attacker controlling the central TrueConf server can replace the legitimate update with a malicious program, which will be blindly trusted and executed by connected clients.
**Classification:** active_exploitation
**Threat Actor:** TrueConf, TrueChaos, CheckPoint, ProgramData
**Vulnerabilities:** CVE-2026-3502
**MITRE Techniques:** T1204 (User Execution), T1212 (Exploitation for Credential Access)

**IOCs:**
- ip: 43.134.90.60 (scope=public; details=– Havoc C2)
- ip: 43.134.52.221 (scope=public; details=– Havoc C2)
- ip: 47.237.15.197 (scope=public)
- k8s_daemonset: poweriso.exe
- k8s_daemonset: iscsiexe.dll
- hash: 22e32bcf113326e366ac480b077067cf
- hash: 9b435ad985b733b64a6d5f39080f4ae0
- hash: 248a4d7d4c48478dcbeade8f7dba80b3
- filetype: poweriso.exe
- filetype: 7z-x64.dll
- filetype: iscsiexe.dll

**Detection Artifacts:**
- Unsigned update files: Monitor for unsigned update files in the ProgramData folder and investigate their presence. [Endpoint]
- Unexpected presence of poweriso.exe or 7z-x64.dll: Detect and investigate unexpected occurrences of these files, which are associated with the malicious payload delivery. [Endpoint]

[[PAGE_BREAK]]

## 10. [NPM Supply Chain Attack Uses undicy-http to Deploy RAT](https://gbhackers.com/npm-supply-chain-attack/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T05:58:09+00:00_

**Summary:** A sophisticated npm supply chain attack uses a fake HTTP client package to deliver a powerful RAT and a stealthy browser stealer. The malicious package, undicy-http, was uploaded to npm to impersonate the official HTTP client library, undici.
**Technical Analysis:** The malicious package contains no HTTP client logic; instead, its bin entry points straight to an obfuscated index.js payload. Once executed, the script first re-launches itself in a hidden context using a temporary VBScript wrapper and the _NYX_HIDDEN environment variable to avoid visible console windows. The Node.js RAT provides full interactive control over the infected host through WebSocket commands.
**Classification:** active_exploitation
**Threat Actor:** LofyGang, GlassWorm, ConsoleLofy, WebSocket, ScreenLiveClient, PowerShell, WinSvcHost, PyPI, AntiVM, JavaScript
**MITRE Techniques:** T1190 (Exploit Public-Facing Application), T1547.001 (Registry Run Keys / Startup Folder), T1053.005 (Scheduled Task), T1059.001 (PowerShell), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 24.152.36.243 (scope=public; details=port 3000; 3000 and the payload host amoboobs[)
- ip: 172.67.173.92 (scope=public; details=), alongside official Discord and Telegram APIs abused for exfiltration)
- package: undicy-http==2.0.0
- package: to==2.0.0
- filetype: node.js
- filetype: index.js
- filetype: chromelevator.exe
- domain: gofile.io
- filetype: wscript.exe

**Detection Artifacts:**
- Suspicious node and wscript.exe processes: Monitor for suspicious process activity, particularly related to node and wscript.exe. [Endpoint]
- Malicious package installation: Monitor for suspicious package installations on npm. [Network]

[[PAGE_BREAK]]

## 11. [Google fixes fourth Chrome zero-day exploited in attacks in 2026](https://www.bleepingcomputer.com/news/security/google-fixes-fourth-chrome-zero-day-exploited-in-attacks-in-2026/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T10:25:36+00:00_

**Summary:** Google has released emergency updates to fix a fourth Chrome zero-day vulnerability exploited in attacks since the start of the year. The vulnerability, CVE-2026-5281, is a use-after-free weakness in Dawn, the underlying cross-platform implementation of the WebGPU standard used by the Chromium project.
**Technical Analysis:** Attackers can exploit this vulnerability to trigger web browser crashes, data corruption, rendering issues, or other abnormal behavior. This occurs because of a use-after-free weakness in Dawn, which allows attackers to access memory that has already been freed, leading to potential security vulnerabilities.
**Classification:** vulnerability
**Threat Actor:** WebGPU, JavaScript, WebAssembly
**Vulnerabilities:** CVE-2026-5281, CVE-2026-2441, CVE-2026-3909, CVE-2026-3910

**Detection Artifacts:**
- Chrome zero-day exploit detection: Monitor for suspicious network activity related to Chrome browser crashes or data corruption, particularly if it occurs after a recent update. [Network]
- Dawn vulnerability detection: Look for signs of exploitation of the Dawn vulnerability on endpoints, such as unusual memory usage patterns or crashes. [Endpoint]

[[PAGE_BREAK]]

## 12. [Google Drive ransomware detection now on by default for paying users](https://www.bleepingcomputer.com/news/security/google-drive-ransomware-detection-now-on-by-default-for-paying-users/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T06:35:34+00:00_

**Summary:** Google has enabled AI-powered ransomware detection by default for all paying users of Google Drive, which will pause file syncing when a ransomware attack is detected and notify the user.
**Classification:** product_update
**Threat Actor:** Drive, When, AI-powered

[[PAGE_BREAK]]

## 13. [New Windows 11 emergency update fixes preview update install issues](https://www.bleepingcomputer.com/news/microsoft/new-windows-11-kb5086672-emergency-update-fixes-install-issues/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T05:33:43+00:00_

**Summary:** Microsoft released an emergency update (KB5086672) to fix installation issues with a previous Windows 11 preview update. The update addresses the problem and includes all protections from the March 2026 security and non-security preview updates.
**Classification:** patch_advisory
**Threat Actor:** OneDrive

[[PAGE_BREAK]]

## 14. [Claude Code source code accidentally leaked in NPM package](https://www.bleepingcomputer.com/news/artificial-intelligence/claude-code-source-code-accidentally-leaked-in-npm-package/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T00:32:25+00:00_

**Summary:** Anthropic accidentally leaked the source code for their closed-source AI model Claude Code through an NPM package update. The leak includes approximately 1,900 files, 500,000 lines of code, and details of several exclusive features.
**Technical Analysis:** The leak occurred due to a human error in packaging, where a large .map file containing the source code was included in a public package. This allowed developers to reconstruct the entire source code tree from the file.
**Classification:** vulnerability
**Threat Actor:** JavaScript

**IOCs:**
- package: by==2.1.88

**Detection Artifacts:**
- Source code leak detection: Monitor NPM package updates for large .map files containing source code. Investigate any suspicious activity related to the leaked code. [Network]

[[PAGE_BREAK]]

## 15. [Google now allows you to change your @gmail.com address](https://www.bleepingcomputer.com/news/google/google-now-allows-you-to-change-your-gmailcom-address/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T23:13:56+00:00_

**Summary:** Google has rolled out a new feature allowing users in the US to change their @gmail.com address or create a new alias.
**Classification:** product_update

**IOCs:**
- domain: gmail.com

[[PAGE_BREAK]]

## 16. [Proton launches new "Meet" privacy-focused conferencing platform](https://www.bleepingcomputer.com/news/security/proton-launches-new-meet-privacy-focused-conferencing-platform/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:42:07+00:00_

**Summary:** Proton launches new 'Meet' conferencing platform with end-to-end encryption (E2EE) to protect user conversations.
**Classification:** product_update
**Threat Actor:** WebRTC

[[PAGE_BREAK]]

## 17. [GIGABYTE Control Center vulnerable to arbitrary file write flaw](https://www.bleepingcomputer.com/news/security/gigabyte-control-center-vulnerable-to-arbitrary-file-write-flaw/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T22:28:02+00:00_

**Summary:** GIGABYTE Control Center has an arbitrary file-write flaw that allows remote attackers to access files on vulnerable hosts. This could lead to code execution, privilege escalation, or denial-of-service.
**Technical Analysis:** The vulnerability is in the 'pairing' feature of the GIGABYTE Control Center, which enables communication with other devices over the network. When pairing is enabled, unauthenticated remote attackers can write arbitrary files to any location on the underlying operating system, leading to arbitrary code execution or privilege escalation.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-4415

**IOCs:**
- ip: 25.07.21.01 (scope=invalid)
- ip: 25.12.10.01 (scope=invalid; details=which includes fixes for download path management, message processing, and)

**Detection Artifacts:**
- Unusual network activity from Control Center: Monitor for unusual network traffic from the Control Center, especially if pairing is enabled. [Network]
- Unauthorized file access: Monitor for unauthorized file access on vulnerable hosts, especially in locations where arbitrary files can be written. [Endpoint]

[[PAGE_BREAK]]

## 18. [Claude AI finds Vim, Emacs RCE bugs that trigger on file open](https://www.bleepingcomputer.com/news/security/claude-ai-finds-vim-emacs-rce-bugs-that-trigger-on-file-open/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T21:45:14+00:00_

**Summary:** Claude AI discovers remote code execution (RCE) vulnerabilities in Vim and GNU Emacs text editors that can be triggered by opening a file. The vulnerabilities allow an attacker to execute arbitrary commands with the privileges of the user running the editor.
**Technical Analysis:** The RCE vulnerability in Vim is caused by missing security checks in modeline handling, allowing code embedded in a file to be executed upon opening. Even if the code was supposed to run in a sandbox, another problem allows it to bypass the restriction and execute commands in the context of the current user. In GNU Emacs, the vulnerability remains present due to its version control integration (vc-git), which can be abused to run arbitrary commands when opening a file.
**Classification:** vulnerability
**Threat Actor:** DevOps

**Detection Artifacts:**
- Unusual file open behavior: Monitor for unusual file open behavior, such as opening files with suspicious metadata or executing arbitrary commands when opening files. [Endpoint]
- Git config manipulation: Monitor for Git config manipulation, such as modifying the .git/config file to execute arbitrary commands. [Network]

[[PAGE_BREAK]]

## 19. [Cisco source code stolen in Trivy-linked dev environment breach](https://www.bleepingcomputer.com/news/security/cisco-source-code-stolen-in-trivy-linked-dev-environment-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T17:53:04+00:00_

**Summary:** Cisco's internal development environment was breached by threat actors who used stolen credentials from a Trivy supply chain attack to steal source code belonging to Cisco and its customers.
**Technical Analysis:** The attackers used a malicious GitHub Action plugin to steal credentials and data from the company's build and development environment, impacting dozens of devices. The plugin was likely used to exfiltrate sensitive information such as AWS keys and CI/CD credentials.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, LiteLLM, PyPi
**MITRE Techniques:** T1212 (Exploitation for Credential Access)

**Detection Artifacts:**
- GitHub Action plugin detection: Monitor for suspicious GitHub Actions and detect malicious plugins. [Network]
- Monitor aws accounts for unauthorized activities: Monitor AWS accounts for unauthorized activities and detect stolen AWS keys. [Cloud]

[[PAGE_BREAK]]

## 20. [How to Categorize AI Agents and Prioritize Risk](https://www.bleepingcomputer.com/news/security/how-to-categorize-ai-agents-and-prioritize-risk/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T14:00:10+00:00_

**Summary:** The article discusses the increasing use of AI agents in enterprises, which introduce new security challenges due to their access and autonomy. The three categories of AI agents are agentic chatbots, local agents, and production agents, each with different levels of risk.
**Classification:** research
**Threat Actor:** DevOps

**Detection Artifacts:**
- AI agent identity governance: Monitor and control AI agent identities, access, and permissions to prevent unauthorized actions. [Identity]
- Agent autonomy monitoring: Detect and alert on unusual or suspicious behavior of AI agents, indicating potential autonomy issues. [Endpoint]

[[PAGE_BREAK]]

## 21. [Hackers compromise Axios npm package to drop cross-platform malware](https://www.bleepingcomputer.com/news/security/hackers-compromise-axios-npm-package-to-drop-cross-platform-malware/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T13:53:43+00:00_

**Summary:** Hackers compromised the Axios npm package to deliver cross-platform malware, targeting Linux, Windows, and macOS systems. The attack was not opportunistic but a carefully planned activity.
**Technical Analysis:** The attackers injected a malicious dependency called plain-crypto-js into the package.json file, which executes a post-install script that contacts a C2 server to retrieve a next-stage payload based on the detected operating system. On Windows, the malware mixes VBScript and PowerShell to run a hidden Command Prompt window and execute a malicious script. On macOS, it uses AppleScript to download a binary. On Linux systems, it fetches a Python-based payload stored at /tmp/ld.py.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, JavaScript, StepSecurity, OpenID, OpenSourceMalware, DigitalBrainJS, PowerShell, AppleScript, APT38, SentinelOne, IoCs, DeSimone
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
- Check for presence of axios@1.14.1, axios@0.30.4, or plain-crypto-js: Monitor package versions and dependencies to detect potential supply chain compromise. [Endpoint]
- Rotate credentials on systems running a compromised version of the Axios package: Rotate credentials to prevent exfiltration of sensitive data such as keys and tokens. [Technical]

[[PAGE_BREAK]]

## 22. [Microsoft fixes Outlook Classic crashes caused by Teams Meeting add-in](https://www.bleepingcomputer.com/news/microsoft/microsoft-fixes-outlook-classic-crashes-caused-by-teams-meeting-add-in/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-31T12:04:15+00:00_

**Summary:** Microsoft has fixed a bug in Outlook Classic that caused crashes when using the Teams Meeting add-in. The issue was resolved by updating Microsoft Teams to version 26058.712.4527.9297 or disabling the buggy add-in as a temporary workaround.
**Classification:** patch_advisory
**Threat Actor:** OneNote

[[PAGE_BREAK]]

## 23. [Google Attributes Axios npm Supply Chain Attack to North Korean Group UNC1069](https://thehackernews.com/2026/04/google-attributes-axios-npm-supply.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T07:44:00+00:00_

**Summary:** Google attributes Axios npm supply chain attack to North Korean group UNC1069.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, Korean

[[PAGE_BREAK]]

## 24. [Claude Code Source Leaked via npm Packaging Error, Anthropic Confirms](https://thehackernews.com/2026/04/claude-code-tleaked-via-npm-packaging.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T06:12:00+00:00_

**Summary:** Anthropic confirms that the Claude code source was leaked via npm packaging error, but assures no sensitive customer data or credentials were exposed.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 25. [Android Developer Verification Rollout Begins Ahead of September Enforcement](https://thehackernews.com/2026/03/android-developer-verification-rollout.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T18:28:00+00:00_

**Summary:** Google begins rolling out Android developer verification to combat malicious apps, ahead of mandatory enforcement in several countries.
**Classification:** product_update

[[PAGE_BREAK]]

## 26. [TrueConf Zero-Day Exploited in Attacks on Southeast Asian Government Networks](https://thehackernews.com/2026/03/trueconf-zero-day-exploited-in-attacks.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T16:03:00+00:00_

**Summary:** TrueConf client video conferencing software has been exploited as a zero-day vulnerability in attacks on Southeast Asian government networks.
**Technical Analysis:** The vulnerability allows an attacker to distribute a tampered update by exploiting the lack of integrity check when fetching application update code. This enables malicious updates to be pushed to vulnerable systems, potentially leading to remote code execution or other security compromises.
**Classification:** active_exploitation
**Threat Actor:** TrueConf, TrueChaos
**Vulnerabilities:** CVE-2026-3502

**Detection Artifacts:**
- Anomalous update traffic: Monitor for suspicious update traffic from TrueConf client software, particularly if it involves tampered updates. [Network]
- Look for signs of remote code: Look for signs of remote code execution or other security compromises on systems running the affected TrueConf client software. [Endpoint]

[[PAGE_BREAK]]

## 27. [Vertex AI Vulnerability Exposes Google Cloud Data and Private Artifacts](https://thehackernews.com/2026/03/vertex-ai-vulnerability-exposes-google.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T13:09:00+00:00_

**Summary:** A vulnerability in Google Cloud's Vertex AI platform could allow attackers to access sensitive data and compromise cloud environments.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 28. [The AI Arms Race – Why Unified Exposure Management Is Becoming a Boardroom Priority](https://thehackernews.com/2026/03/the-ai-arms-race-why-unified-exposure.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T11:50:00+00:00_

**Summary:** The cybersecurity landscape is accelerating due to the weaponization of Artificial Intelligence, leading to a dramatic increase in attack, exploitation, and change speed.
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 29. [Silver Fox Expands Asia Cyber Campaign with AtlasCross RAT and Fake Domains](https://thehackernews.com/2026/03/silver-fox-expands-asia-cyber-campaign.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-31T11:46:00+00:00_

**Summary:** Silver Fox cyber campaign targets Chinese-speaking users with typosquatted domains delivering the AtlasCross RAT remote access trojan.
**Technical Analysis:** The attackers use typosquatted domains to deliver the AtlasCross RAT. This involves registering domain names that are similar to trusted software brands, but with slight variations in spelling or punctuation. When a user visits one of these domains, they may be tricked into installing the malware, which grants the attacker remote access to the compromised device.
**Classification:** active_exploitation
**Threat Actor:** Silver Fox, AtlasCross

**IOCs:**
- k8s_daemonset: AtlasCross

**Detection Artifacts:**
- Monitor for suspicious domains with slight: Monitor for suspicious domains with slight variations in spelling or punctuation, especially those impersonating trusted software brands. [Network]

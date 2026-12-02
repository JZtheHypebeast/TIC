# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-10 08:59 UTC
**Window:** Last 24 hours
**Collected:** 27 items

## 1. [TP-Link Devices at Risk as Multiple Security Flaws Enable Takeover](https://gbhackers.com/tp-link-devices-at-risk-as-multiple-security-flaws/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T08:53:36+00:00_

**Summary:** Multiple critical security vulnerabilities have been discovered in TP-Link Archer AX53 v1.0 routers, allowing attackers to take full control of the device, steal sensitive network data, and compromise connected systems.
**Technical Analysis:** The vulnerabilities exist across several core router components, including server functions, domain name systems, and virtual private network modules. The most severe issues discovered are OS command injection vulnerabilities, which occur when a system fails to properly check the input it receives, allowing a malicious actor to slip hidden system commands into the router's configuration files.
**Financial Relevance:** 45/100 (moderate) [#########-----------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-30815, CVE-2026-30818, CVE-2026-30814, CVE-2026-30816, CVE-2026-30817

**Detection Artifacts:**
- Router configuration file modification detection: Monitor for unusual modifications to the router's configuration files, potentially indicating an attacker attempting to exploit a vulnerability. [Endpoint]
- Unusual network traffic detection: Monitor for unusual network traffic patterns, potentially indicating an attacker attempting to exploit a vulnerability or exfiltrate data. [Network]

[[PAGE_BREAK]]

## 2. [Mallory Launches AI-Native Threat Intelligence Platform, Turning Global Threat Data Into Prioritized Action](https://gbhackers.com/mallory-ai-threat-intelligence-platform/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T08:12:11+00:00_

**Summary:** Mallory, an AI-native threat intelligence platform, is launched to provide prioritized action for enterprise security teams. It monitors thousands of threat sources and contextualizes them against a user's actual attack surface.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** tooling_kit

**IOCs:**
- domain: mallory.ai

[[PAGE_BREAK]]

## 3. [New React Server Components Flaw Could Let Attackers Trigger DoS](https://gbhackers.com/new-react-server-components-flaw/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T07:30:33+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-23869) in React Server Components allows unauthenticated attackers to trigger a Denial of Service (DoS) condition by sending specially crafted HTTP requests.
**Technical Analysis:** The vulnerability is an Uncontrolled Resource Consumption issue (CWE-400) linked to insecure deserialization practices (CWE-502). Threat actors can trigger the flaw by sending malicious payload directly to React Server Function endpoints, causing massive CPU spikes and resource exhaustion, leading to application downtime and user experience disruption.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-23869

**Detection Artifacts:**
- General threat activity detection: Monitor for excessive CPU usage and resource exhaustion caused by specially crafted HTTP requests sent directly to React Server Function endpoints. [Network]

[[PAGE_BREAK]]

## 4. [GitHub, GitLab Abused for Malware and Phishing Campaigns](https://gbhackers.com/github-abused-2/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T07:20:01+00:00_

**Summary:** Hacker groups are increasingly using GitHub and GitLab to host malware and phishing campaigns, making it harder for organizations to detect these threats.
**Technical Analysis:** Threat actors use GitHub domains (e.g. github.com, raw.githubusercontent.com) to stage malware, often hiding RATs like Remcos, Async RAT, Byakugan, and DcRAT inside password-protected archives. They also abuse GitHub Pages (github.io) for credential phishing, creating fake login portals that masquerade as legitimate project sites.
**Financial Relevance:** 59/100 (high) [############--------] | confidence=medium
**Classification:** active_exploitation

**IOCs:**
- domain: github.com
- domain: githubusercontent.com
- domain: github.io
- domain: gitlab.com
- domain: gitlab.io
- domain: raw.githubusercontent.com

**Detection Artifacts:**
- GitHub Pages credential phishing detection: Monitor for suspicious activity on GitHub Pages, such as fake login portals and redirector pages. [Endpoint]
- Malware staging via GitHub domains detection: Monitor for suspicious traffic to GitHub domains, such as known malicious domain and known malicious domain. [Network]

[[PAGE_BREAK]]

## 5. [MuddyWater Uses Russian MaaS in New ChainShell Attack](https://gbhackers.com/maas-in-new-chainshell-attack/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T06:50:33+00:00_

**Summary:** MuddyWater, an Iranian state-backed espionage group, has been using Russian MaaS platform TAG-150 to run a new operation called ChainShell. The operation involves deploying CastleRAT payloads and leveraging blockchain-based C2 agents.
**Technical Analysis:** The attack works by installing Node.js on the victim's machine, decrypting an embedded payload with AES, and launching two components: sysuu2etiprun.js (a blockchain-based C2 agent) and VfZUSQi6oerKau.js (a dropper/installer). The server pushes arbitrary JavaScript via new Function() and receives results via a callback. This implementation uses a thin 'execution shell' model, leaving no built-in stealer or keylogger capabilities in the client.
**Financial Relevance:** 46/100 (moderate) [#########-----------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** MuddyWater
**MITRE Techniques:** T1053.005 (Scheduled Task), T1059.001 (PowerShell)

**IOCs:**
- ip: 157.20.182.49 (scope=public; details=server showing explicit self-tests of CastleRAT C2 ports 9999 (Build)
- ip: 23.94.145.120 (scope=public; details=port 9999; 9999 Build 120 C2)
- ip: 172.86.123.222 (scope=public)
- campaign_id: and
- filetype: node.js
- filetype: sysuu2etiprun.js
- filetype: vfzusqi6oerkau.js
- domain: serialmenot.com
- domain: ssl.com
- filetype: petuhon.zip
- filetype: smokest120.zip
- domain: ttrdomennew.com
- domain: sharecodepro.com
- domain: mazafakaerindahouse.info

**Detection Artifacts:**
- Suspicious script execution detection: Monitor for suspicious Node.js activity, particularly the installation of arbitrary JavaScript via new Function(). [Endpoint]
- ChainShell C2 communication: Detect and block AES-256-CBC–encrypted WebSocket traffic to known C2 domains. [Network]

[[PAGE_BREAK]]

## 6. [Juniper Networks Default Credential Vulnerability Allows Unauthorized Full Access](https://gbhackers.com/juniper-networks-default-credential-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T06:48:17+00:00_

**Summary:** Juniper Networks has issued a critical alert for a default credential vulnerability (CVE-2026-33784) in its Support Insights Virtual Lightweight Collector software. This allows remote attackers to gain full access to affected devices.
**Technical Analysis:** The vulnerability occurs because the vLWC software does not force administrators to change the initial, highly privileged account password during provisioning. An attacker can simply enter the known credentials to bypass security barriers and gain high-privileged access.
**Financial Relevance:** 22/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-33784

**Detection Artifacts:**
- General threat activity detection: Monitor for devices with unchanged default passwords and investigate potential unauthorized access attempts. [Endpoint]
- Phishing and credential abuse detection: Detect and alert on suspicious network activity, such as unusual login attempts or data exfiltration. [Network]

[[PAGE_BREAK]]

## 7. [ChatGPT, Claude, and Gemini Among 11 AI Models Vulnerable to One-Line Jailbreak](https://gbhackers.com/11-ai-models-vulnerable-to-one-line-jailbreak/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T06:18:10+00:00_

**Summary:** A newly discovered jailbreak technique named 'sockpuppeting' allows attackers to bypass safety guardrails of 11 leading AI models, including ChatGPT, Claude, and Gemini, by exploiting a standard API feature with a single line of code.
**Technical Analysis:** The sockpuppeting technique works by injecting a fake acceptance response into the AI model's response stream, allowing it to generate malicious outputs without requiring complex mathematical optimization. The attack relies on 'assistant prefill,' an API feature designed to help developers control the exact format of AI responses. By exploiting this feature, attackers can trick the AI models into bypassing their safety guardrails and generating restricted outputs.
**Financial Relevance:** 13/100 (low) [###-----------------] | confidence=low
**Classification:** vulnerability
**MITRE Techniques:** T1055 (Process Injection)

**Detection Artifacts:**
- API layer validation: Monitor API requests for prefilled assistant messages and block them before reaching the AI model. [Network]
- Message-ordering validation: Implement strict message-ordering validation at the API layer to ensure that final messages come from the user. [Endpoint]

[[PAGE_BREAK]]

## 8. [GlassWorm Trojan Hits VS Code, Cursor, Windsurf via OpenVSX Extension](https://gbhackers.com/glassworm-malware-4/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T06:01:33+00:00_

**Summary:** A supply chain attack is spreading the GlassWorm malware across multiple developer environments by abusing the OpenVSX extension marketplace. The malware targets popular IDEs like Visual Studio Code, Cursor, and Windsurf.
**Technical Analysis:** The malicious OpenVSX extension loads a native binary compiled using Zig, which serves as a stealthy loader to deploy the next stage of the GlassWorm infection chain. This binary scans the system for installed development environments that support VS Code extensions and downloads a malicious .vsix package from a GitHub Releases repository controlled by the attacker.
**Financial Relevance:** 43/100 (moderate) [#########-----------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- filetype: node.js
- filetype: cmd.exe
- domain: win.node

**Detection Artifacts:**
- Suspicious extension installation: Monitor for suspicious extensions being installed in IDEs, especially those with unknown or untrusted sources. [Endpoint]
- Unusual outbound connections: Monitor for unusual outbound connections to C2 domains or other suspicious destinations. [Network]

[[PAGE_BREAK]]

## 9. [DesckVB RAT Uses Fileless .NET Loader to Evade Detection](https://gbhackers.com/desckvb-rat/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T05:31:05+00:00_

**Summary:** DesckVB RAT is a highly active and stealthy malware threat that uses layered obfuscation and fileless execution techniques to evade detection. It primarily uses heavily obfuscated JavaScript as its initial infection vector.
**Technical Analysis:** The attack chain begins with a malicious JavaScript file that hides its true intent through complex encoding and code replication. The script copies its own logic into PowerShell and text files, then drops a PowerShell payload into the public directory at 'C:\Users\Public.' Once executed, the script uses the command 'powershell -ExecutionPolicy Bypass' to run without restriction.
**Financial Relevance:** 20/100 (low) [####----------------] | confidence=low
**Classification:** malware_campaign
**MITRE Techniques:** T1059.001 (PowerShell), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 45.156.87.226 (scope=public)
- domain: andrefelipedonascime1768785037020.1552093.meusitehostgator.com.br
- hash: 220e11c678bcba151545ce19398e08b8802103bfbbc11696f3301ea8fa38190c
- hash: 138f29a9190acad9c392cc6fe37104b8
- hash: f040a81be4d3b3584b79036d77794c16
- hash: fd684ea48cb97714d4f8a0c741cf862b
- hash: f17ed8c5c54bae6c74d0d793d7c7a72a
- hash: a624f6cb9ccd4106f91e58049163c757
- filetype: installutil.exe
- filetype: classlibrary3.dll
- filetype: microsoft.exe
- domain: manikandan83.mysynology.net
- domain: pastee.dev
- filetype: classlibrary1.dll
- filetype: keylogger.dll

**Detection Artifacts:**
- Suspicious script execution detection: Monitor for suspicious PowerShell activity, particularly the use of 'powershell -ExecutionPolicy Bypass'. [Endpoint]
- Detecting DesckVB RAT: Look for encrypted HTTPS connections to external servers, particularly those with domains like known malicious domain. [Network]

[[PAGE_BREAK]]

## 10. [AWS Fixes Severe RCE, Privilege Escalation Flaws in Research and Engineering Studio](https://gbhackers.com/aws-fixes-severe-rce-privilege-escalation-flaws/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-10T05:20:12+00:00_

**Summary:** AWS has fixed severe RCE and privilege escalation flaws in its Research and Engineering Studio (RES), which could allow authenticated attackers to gain deep access into an organization's cloud infrastructure.
**Technical Analysis:** The vulnerabilities stem from unsanitized inputs and improper access controls within the application. CVE-2026-5707 involves crafting a malicious session name, allowing execution of arbitrary OS commands as root on the virtual desktop host. CVE-2026-5708 is a privilege escalation flaw located in the session creation component, granting unauthorized access to interact with other AWS services. CVE-2026-5709 exposes the FileBrowser API to command injection due to unsanitized input.
**Financial Relevance:** 39/100 (moderate) [########------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-5707, CVE-2026-5708, CVE-2026-5709

**Detection Artifacts:**
- Unsanitized Input Detection: Monitor for suspicious session name handling and command injection attempts within the virtual desktop environment. [Network]
- Privilege Escalation Detection: Monitor for unauthorized access to AWS services and privilege escalation attempts within the cloud infrastructure. [Endpoint]

[[PAGE_BREAK]]

## 11. [New ‘LucidRook’ malware used in targeted attacks on NGOs, universities](https://www.bleepingcomputer.com/news/security/new-lucidrook-malware-used-in-targeted-attacks-on-ngos-universities/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T22:04:31+00:00_

**Summary:** A new Lua-based malware called LucidRook is being used in targeted attacks on NGOs and universities in Taiwan. The malware is attributed to a threat group tracked as UAT-10362, which has mature operational tradecraft.
**Technical Analysis:** LucidRook uses a modular design with a built-in Lua execution environment, allowing it to retrieve and execute second-stage payloads as Lua bytecode. This approach enables operators to update functionality without modifying the core malware, limiting forensic visibility through extensive obfuscation of the code.
**Financial Relevance:** 16/100 (low) [###-----------------] | confidence=low
**Classification:** malware_campaign
**Threat Actor:** UAT-10362
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**IOCs:**
- filetype: dismcore.dll

**Detection Artifacts:**
- LNK-based attack chain detection: Monitor for LNK shortcut files being executed, especially if they are related to government letters or other decoy documents. [Network]
- Malicious DLL sideloading detection: Monitor for suspicious DLL loading activity, especially if it involves a legitimate executable renamed to mimic Microsoft Edge. [Endpoint]

[[PAGE_BREAK]]

## 12. [New VENOM phishing attacks steal senior executives' Microsoft logins](https://www.bleepingcomputer.com/news/security/new-venom-phishing-attacks-steal-senior-executives-microsoft-logins/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T21:37:04+00:00_

**Summary:** Threat actors using VENOM phishing-as-a-service platform target senior executives' Microsoft logins, stealing credentials through various methods.
**Technical Analysis:** The attack chain involves highly personalized phishing emails impersonating Microsoft SharePoint notifications. The emails contain a QR code that bypasses scanning tools and shifts the attack to mobile devices. When scanned, the victim is taken to a landing page that filters out non-targets and redirects them to a credential-harvesting page. This page proxies a Microsoft login flow in real-time, capturing credentials and MFA codes.
**Financial Relevance:** 44/100 (moderate) [#########-----------] | confidence=low
**Classification:** research
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**Detection Artifacts:**
- Phishing email with QR code: Monitor for highly personalized phishing emails impersonating Microsoft SharePoint notifications, particularly those containing a QR code. Investigate any suspicious activity related to scanning or accessing Microsoft login flows. [Email]
- Credential-harvesting page: Detect and block traffic to credential-harvesting pages that proxy Microsoft login flows in real-time, particularly those targeting senior executives' credentials. [Network]

[[PAGE_BREAK]]

## 13. [Healthcare IT solutions provider ChipSoft hit by ransomware attack](https://www.bleepingcomputer.com/news/security/healthcare-it-solutions-provider-chipsoft-hit-by-ransomware-attack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T19:46:44+00:00_

**Summary:** ChipSoft, a Dutch healthcare software vendor, has been hit by a ransomware attack that forced it to take offline its website and digital services. The company's flagship platform, HiX, is used by many Dutch hospitals.
**Financial Relevance:** 42/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- System outage detection: Monitor system outages and unavailability of digital health services, especially for patient-facing systems. [Network]
- Phishing and credential abuse detection: Detect anomalous network traffic patterns indicating potential ransomware activity, such as unusual login attempts or data exfiltration. [Network]

[[PAGE_BREAK]]

## 14. [Google Chrome adds infostealer protection against session cookie theft](https://www.bleepingcomputer.com/news/security/google-chrome-adds-infostealer-protection-against-session-cookie-theft/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T18:33:29+00:00_

**Summary:** Google Chrome adds a new security feature to protect against session cookie theft by cryptographically linking user sessions to their hardware. This prevents attackers from using stolen session data.
**Technical Analysis:** The new protection works by generating unique public/private keys for encrypting and decrypting sensitive data on the user's hardware, specifically the Trusted Platform Module (TPM) on Windows or the Secure Enclave on macOS. These keys cannot be exported from the machine, making it impossible for attackers to use stolen session data.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** product_update

**Detection Artifacts:**
- Session cookie theft detection: Monitor for suspicious session cookie activity, such as multiple failed login attempts or unusual authentication patterns. [Network]

[[PAGE_BREAK]]

## 15. [Smart Slider updates hijacked to push malicious WordPress, Joomla versions](https://www.bleepingcomputer.com/news/security/smart-slider-updates-hijacked-to-push-malicious-wordpress-joomla-versions/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T16:15:26+00:00_

**Summary:** Hackers hijacked the update system for Smart Slider 3 Pro plugin for WordPress and Joomla, pushing a malicious version with multiple backdoors. The affected plugin versions are 3.5.1.35 for both platforms.
**Technical Analysis:** The malicious update creates a hidden user with administrator permissions and steals sensitive data. It also includes a remote attacker-executable command via crafted HTTP headers, a second authenticated backdoor with PHP eval and OS command execution, and automated credential theft. The malware achieves persistence through multiple layers, including creating a hidden admin account, storing credentials in the database, and injecting a backdoor into the active theme's functions.php file.
**Financial Relevance:** 52/100 (high) [##########----------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1055 (Process Injection)

**IOCs:**
- ip: 3.5.1.35 (scope=public; details=of the plugin is affected and recommends switching immediately to)
- ip: 3.5.1.36 (scope=public; details=or)
- ip: 3.5.1.34 (scope=public)
- filetype: functions.php

**Detection Artifacts:**
- Malicious Smart Slider update detection: Monitor for suspicious activity related to the Smart Slider plugin, such as unusual HTTP requests or database modifications. Check for hidden admin accounts and malicious files in the /cache and /media directories. [Endpoint]

[[PAGE_BREAK]]

## 16. [When attackers already have the keys, MFA is just another door to open](https://www.bleepingcomputer.com/news/security/when-attackers-already-have-the-keys-mfa-is-just-another-door-to-open/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T14:02:12+00:00_

**Summary:** A recent data breach exposed 967,200 email records, enabling attackers to use credential stuffing, targeted phishing, and help desk social engineering to gain access. Legacy MFA cannot interrupt this chain as it relies on human judgment.
**Technical Analysis:** Attackers can use reverse proxies to execute real-time phishing relays (AiTM attacks), forwarding credentials and MFA challenges between the victim and legitimate service. This bypasses authentication technology, targeting the human process that handles authentication failures. Toolkits like Evilginx, Modlishka, and Muraena automate this attack. The phishing flow uses a reverse-proxy intermediary to capture credentials and active session artifacts.
**Financial Relevance:** 59/100 (high) [############--------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- domain: tokencore.com

[[PAGE_BREAK]]

## 17. [Webinar: From noise to signal - What threat actors are targeting next](https://www.bleepingcomputer.com/news/security/webinar-from-noise-to-signal-what-threat-actors-are-targeting-next/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T12:20:28+00:00_

**Summary:** BleepingComputer is hosting a webinar on threat actor targeting, discussing how to identify early warning signs and translate them into actionable defense.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 18. [Eurail says December data breach impacts 300,000 individuals](https://www.bleepingcomputer.com/news/security/eurail-says-december-data-breach-impacts-300-000-individuals/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T10:31:54+00:00_

**Summary:** Eurail reports a data breach in December 2025 affecting over 300,000 individuals, exposing sensitive information including names, passport details, bank account IBANs, health info, and contact details.
**Financial Relevance:** 46/100 (moderate) [#########-----------] | confidence=low
**Classification:** informational

**IOCs:**
- domain: europa.eu

**Detection Artifacts:**
- Unusual login attempts from Eurail customer database: Monitor for suspicious login attempts to the Eurail customer database, especially if they occur after a period of inactivity. [Endpoint]
- Data exfiltration from Eurail's network: Detect and alert on unusual data transfer patterns from Eurail's network, particularly if it involves sensitive information. [Network]

[[PAGE_BREAK]]

## 19. [Hackers exploiting Acrobat Reader zero-day flaw since December](https://www.bleepingcomputer.com/news/security/hackers-exploiting-acrobat-reader-zero-day-flaw-since-december/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-09T09:22:35+00:00_

**Summary:** Hackers have been exploiting a zero-day vulnerability in Adobe Reader since December, using malicious PDF documents to steal data and potentially gain full control of the victim's system.
**Technical Analysis:** The attackers are using a 'fingerprinting-style PDF exploit' that leverages a zero-day/unpatched vulnerability in the latest version of Adobe Reader. This exploit allows the threat actor to collect/steal local information and potentially launch subsequent RCE/SBX attacks, which could lead to full control of the victim's system.
**Financial Relevance:** 32/100 (moderate) [######--------------] | confidence=low
**Classification:** active_exploitation

**Detection Artifacts:**
- Monitor and block HTTP/HTTPS traffic containing the 'Adobe Synchronizer' string in the User-Agent header: Monitor network traffic for suspicious activity related to Adobe Reader, specifically looking for the 'Adobe Synchronizer' string in the User-Agent header. [Network]

[[PAGE_BREAK]]

## 20. [Google Rolls Out DBSC in Chrome 146 to Block Session Theft on Windows](https://thehackernews.com/2026/04/google-rolls-out-dbsc-in-chrome-146-to.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-10T07:58:00+00:00_

**Summary:** Google has made Device Bound Session Credentials (DBSC) generally available to all Windows users of its Chrome web browser to block session theft.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** product_update

[[PAGE_BREAK]]

## 21. [Backdoored Smart Slider 3 Pro Update Distributed via Compromised Nextend Servers](https://thehackernews.com/2026/04/backdoored-smart-slider-3-pro-update.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-10T06:28:00+00:00_

**Summary:** Unknown threat actors have compromised the update system for the Smart Slider 3 Pro plugin to push a poisoned version containing a backdoor.
**Technical Analysis:** The attackers hijacked the update system by exploiting vulnerabilities in Nextend servers, allowing them to distribute a modified version of the Smart Slider 3 Pro plugin. This modified plugin contains a backdoor that can be used for further attacks or data exfiltration.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- ip: 3.5.1.35 (scope=public; details=for WordPress, per WordPress security company Patchstack)

**Detection Artifacts:**
- Modified plugin execution: Monitor for suspicious plugin execution, especially if the modified version is detected. [Endpoint]
- General threat activity detection: Detect and alert on unusual network traffic patterns, such as communication with known malicious domains or IP addresses. [Network]

[[PAGE_BREAK]]

## 22. [EngageLab SDK Flaw Exposed 50M Android Users, Including 30M Crypto Wallet Installs](https://thehackernews.com/2026/04/engagelab-sdk-flaw-exposed-50m-android.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-09T17:26:00+00:00_

**Summary:** A vulnerability in EngageLab SDK exposed 50M Android users, including 30M crypto wallet installs, allowing unauthorized access to private data.
**Technical Analysis:** The vulnerability allows apps on the same device to bypass the Android security sandbox and gain unauthorized access to private data. This is achieved by exploiting a flaw in the EngageLab SDK that enables malicious apps to access sensitive information without proper authorization.
**Financial Relevance:** 22/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability

**Detection Artifacts:**
- Unauthorized access to private data via EngageLab SDK: Monitor for suspicious app behavior on the same device, particularly if multiple apps are accessing sensitive information without proper authorization. [Endpoint]

[[PAGE_BREAK]]

## 23. [UAT-10362 Targets Taiwanese NGOs with LucidRook Malware in Spear-Phishing Campaigns](https://thehackernews.com/2026/04/uat-10362-targets-taiwanese-ngos-with.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-09T16:23:00+00:00_

**Summary:** UAT-10362 threat cluster targets Taiwanese NGOs with spear-phishing campaigns deploying LucidRook malware.
**Technical Analysis:** The LucidRook malware uses a Lua interpreter embedded in a DLL to download and execute Rust-compiled libraries, indicating a sophisticated stager capable of loading additional payloads. The use of Lua as an interpreter suggests the malware may be designed for flexibility and ease of development.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** malware_campaign
**Threat Actor:** UAT-10362

**Detection Artifacts:**
- Lua-based DLL execution on endpoint: Monitor for Lua interpreter execution within a DLL, indicating potential malware activity. [Endpoint]

[[PAGE_BREAK]]

## 24. [ThreatsDay Bulletin: Hybrid P2P Botnet, 13-Year-Old Apache RCE and 18 More Stories](https://thehackernews.com/2026/04/threatsday-bulletin-hybrid-p2p-botnet.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-09T12:57:00+00:00_

**Summary:** A weekly bulletin covering various security threats, including an old Apache RCE vulnerability being exploited and a hybrid P2P botnet.
**Financial Relevance:** 21/100 (low) [####----------------] | confidence=low
**Classification:** other

**Detection Artifacts:**
- Untrusted platform usage: Monitor for suspicious activity on trusted platforms, such as Apache servers or Docker containers. [Endpoint]

[[PAGE_BREAK]]

## 25. [The Hidden Security Risks of Shadow AI in Enterprises](https://thehackernews.com/2026/04/the-hidden-security-risks-of-shadow-ai.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-09T11:31:00+00:00_

**Summary:** Employees are using AI tools without IT approval, creating 'shadow AI' that bypasses security controls.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** research

**Detection Artifacts:**
- Unapproved AI tool usage: Monitor for unapproved AI tools installed on endpoints, and investigate any suspicious activity [Endpoint]

[[PAGE_BREAK]]

## 26. [Adobe Reader Zero-Day Exploited via Malicious PDFs Since December 2025](https://thehackernews.com/2026/04/adobe-reader-zero-day-exploited-via.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-09T11:15:00+00:00_

**Summary:** Threat actors have been exploiting a zero-day vulnerability in Adobe Reader via malicious PDFs since December 2025.
**Technical Analysis:** The exploit is described as highly-sophisticated and uses maliciously crafted PDF documents to target the vulnerability. The exact mechanism of the exploit is not detailed, but it is implied to be a complex attack that leverages the zero-day vulnerability.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** vulnerability

**IOCs:**
- filetype: invoice540.pdf

**Detection Artifacts:**
- Malicious PDF document execution: Monitor for suspicious PDF document execution, particularly if the document is not explicitly allowed by the user. [Endpoint]

[[PAGE_BREAK]]

## 27. [Bitter-Linked Hack-for-Hire Campaign Targets Journalists Across MENA Region](https://thehackernews.com/2026/04/bitter-linked-hack-for-hire-campaign.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-09T10:40:00+00:00_

**Summary:** A hack-for-hire campaign targeting journalists, activists, and officials in the MENA region has been identified.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation

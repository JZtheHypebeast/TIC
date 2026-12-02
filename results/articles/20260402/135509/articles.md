# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-02 11:55 UTC
**Window:** Last 24 hours
**Collected:** 43 items

## 1. [Fake CERT-UA Site Spreads Go-Based RAT in Phishing Campaign](https://gbhackers.com/fake-cert-ua-site/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T11:14:16+00:00_

**Summary:** A phishing campaign impersonated Ukraine's CERT-UA website to distribute a Go-based RAT (AGEWHEEZE) to government agencies, financial institutions, educational bodies, medical centers, and IT companies.
**Technical Analysis:** The payload installs AGEWHEEZE, a multifunctional RAT written in the Go programming language. Once executed, the malware provides attackers with extensive control over infected systems, including executing commands, managing files, capturing screenshots, monitoring user activity, simulating mouse and keyboard input, accessing clipboard data, and managing processes and system services.
**Healthcare Relevance:** 30/100 (moderate) [######--------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** UAC-0255
**MITRE Techniques:** T1053.005 (Scheduled Task)

**IOCs:**
- ip: 54.36.237.92 (scope=public; details=port 8443; 8443, hosted on OVH infrastructure)
- domain: cert.gov.ua
- filetype: syssvc.exe
- filetype: service.exe
- domain: files.fm

**Detection Artifacts:**
- Phishing email with fake CERT-UA website: Look for emails impersonating CERT-UA, especially those with links to download archives from known malicious domain. [Email]
- RAT activity on infected systems: Monitor endpoint protection tools for RAT behavior and investigate suspicious network connections. [Endpoint]

[[PAGE_BREAK]]

## 2. [RFQ Malware Campaign Uses DOCX, RTF, JS, and Python](https://gbhackers.com/rfq-malware-campaign/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T10:29:10+00:00_

**Summary:** A sophisticated spear-phishing campaign impersonating Boeing procurement uses DOCX, RTF, JavaScript, PowerShell, and Python to deliver an in-memory Cobalt Strike beacon. The operation chains six stages with strong evasion tactics.
**Technical Analysis:** The attack begins with targeted RFQ-themed emails spoofing Boeing procurement under the tag NKFZ5966PURCHASE. The attached documents use rotating filenames but share identical metadata and document structure. The embedded RTF files carry hex-encoded content that decodes to another OOXML structure wrapping an OLE object containing obfuscated JavaScript. This JavaScript launches PowerShell with a Base64-encoded command implementing a downloader with evasion tactics, including disabling TLS certificate validation.
**Healthcare Relevance:** 25/100 (moderate) [#####---------------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1059.001 (PowerShell), T1059.006 (Python), T1027 (Obfuscated Files or Information)

**IOCs:**
- filetype: license.js
- domain: filemail.com
- domain: 2007.filemail.com
- domain: 2117.filemail.com
- filetype: pythonw.exe
- filetype: protected.py
- filetype: builtin.py
- filetype: license.pdf
- filetype: syncappvpublishingserver.vbs

**Detection Artifacts:**
- Persistence mechanism detection: Monitor for unusual Python runtimes in user profiles and hunt for suspicious Realtek-like Run keys chained to known malicious domain on endpoints. [Endpoint]

[[PAGE_BREAK]]

## 3. [NoVoice on Google Play Exploits 22 Flaws to Hit Millions of Android Users](https://gbhackers.com/novoice-on-google-play/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:25:43+00:00_

**Summary:** NoVoice is an Android rootkit campaign that exploited 22 vulnerabilities to hijack millions of older and unpatched Android devices. The campaign abused known Android vulnerabilities patched between 2016 and 2021 to gain root on vulnerable devices.
**Technical Analysis:** The attack starts when a user installs one of the trojanized apps from Google Play and opens it for the first time. The initial malicious payload is stored as a polyglot image in the app's assets directory, which renders as a normal PNG but carries an encrypted APK appended after the PNG IEND marker. When the hidden code runs, it extracts and decrypts this payload in memory, loads it as an additional APK, and cleans up intermediate files to reduce forensic traces.
**Healthcare Relevance:** 30/100 (moderate) [######--------------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- filetype: enc.apk
- filetype: h.apk

**Detection Artifacts:**
- Android/NoVoice malware family: Detect the presence of the NoVoice malware family on Android devices using signature-based detection. Monitor for suspicious activity, such as unusual network connections or data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 4. [CISA Issues Alert on Chrome Zero-Day Under Active Exploitation](https://gbhackers.com/cisa-alert-on-chrome-zero-day/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:16:35+00:00_

**Summary:** CISA has issued an alert on a critical zero-day vulnerability affecting Google Chrome and other Chromium-based web browsers, which is under active exploitation by hackers.
**Technical Analysis:** The vulnerability originates in Google Dawn, an open-source web graphics component used within the Chromium browser engine. Cybercriminals can weaponize this memory confusion to crash the software or hijack the system. To exploit this flaw, an attacker must trick a victim into visiting a specially crafted, malicious web page.
**Healthcare Relevance:** 40/100 (moderate) [########------------] | confidence=medium
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-5281

**Detection Artifacts:**
- Malicious web page visit detection: Monitor for suspicious network traffic, particularly visits to unknown or untrusted websites, and investigate any potential exploitation of the relevant CVE vulnerability. [Network]

[[PAGE_BREAK]]

## 5. [Apple Releases iOS 18.7.7 Update to Defend Against DarkSword Exploit](https://gbhackers.com/apple-ios-18-7-7-update-defend-against-darksword-exploit/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:04:35+00:00_

**Summary:** Apple releases iOS 18.7.7 update to defend against DarkSword exploit, a critical web-based threat that compromises systems through malicious web content.
**Technical Analysis:** The DarkSword exploit relies on malicious web content to compromise systems. The update addresses over 15 significant security flaws, including kernel-level vulnerabilities that allow unauthorized access to sensitive data or execution of code.
**Healthcare Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** patch_advisory
**Vulnerabilities:** CVE-2026-20687, CVE-2026-20643, CVE-2026-28864, CVE-2026-28866, CVE-2026-28865, CVE-2026-28880, CVE-2026-28878

**Detection Artifacts:**
- Malicious web content detection: Monitor for suspicious web traffic, particularly from untrusted sources, and investigate any potential exploitation of the DarkSword exploit. [Network]
- Kernel memory access monitoring: Monitor kernel memory access patterns to detect potential unauthorized access or data exfiltration related to relevant CVE. [Endpoint]

[[PAGE_BREAK]]

## 6. [Axios npm Supply Chain Breach: Microsoft Shares Mitigation Steps](https://gbhackers.com/axios-npm-supply-chain/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:02:18+00:00_

**Summary:** Microsoft shares mitigation steps for Axios npm supply chain breach attributed to North Korean threat actor Sapphire Sleet. The attack involved malicious dependencies that contacted attacker C2 infrastructure and downloaded a second-stage RAT.
**Technical Analysis:** The attackers added a rogue dependency, [email protected], which executes silently at install time via npm lifecycle hooks. This 'phantom' dependency is never imported by Axios at runtime, so applications can appear to function normally while malware is installed during npm install or npm update on developer machines and CI/CD runners.
**Healthcare Relevance:** 40/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** Sapphire Sleet
**MITRE Techniques:** T1204 (User Execution), T1547.001 (Registry Run Keys / Startup Folder), T1059.001 (PowerShell), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 142.11.206.73 (scope=public; details=) linked to Sapphire Sleet operations)
- filetype: setup.js
- domain: packagesckages.npm.org
- filetype: wt.exe
- filetype: ld.py
- filetype: package.json

**Detection Artifacts:**
- npm install events resolving to compromised versions or plain-crypto-js: Monitor for npm install events that resolved to the compromised versions or plain-crypto-js, and scan developer and server file systems for those packages. [Network]
- Outbound connections to sfrclak[.]com or associated IP on port 8000: Monitor for outbound connections to known malicious domain or the associated IP on port 8000, and investigate any suspicious activity. [Network]

[[PAGE_BREAK]]

## 7. [FBI Warns Chinese Mobile Apps Could Expose User Data to Cyberattacks](https://gbhackers.com/chinese-mobile-apps/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T07:30:38+00:00_

**Summary:** The FBI warns that Chinese mobile apps may expose user data to cyberattacks due to potential access by government authorities under China's national security laws. Users are advised to follow basic cybersecurity practices to reduce exposure.
**Technical Analysis:** Apps request broad permissions during installation, allowing continuous data collection even when the app is not in use. This data can include sensitive personal details and contact list information. Compromised apps can install backdoors, escalate privileges, and enable unauthorized access to sensitive data.
**Healthcare Relevance:** 40/100 (moderate) [########------------] | confidence=low
**Classification:** vulnerability

**IOCs:**
- domain: ic3.gov

**Detection Artifacts:**
- Unnecessary app permissions enabled: Monitor and alert on apps requesting broad permissions during installation. Investigate and block suspicious data collection activity. [Endpoint]
- Compromised app detected: Monitor network traffic for signs of unauthorized access or data exfiltration by compromised apps. Investigate and isolate affected devices. [Network]

[[PAGE_BREAK]]

## 8. [New ZAP PTK Add-On Converts Browser Security Findings Into Native ZAP Alerts](https://gbhackers.com/new-zap-ptk-add-on-native-zap-alerts/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T07:28:03+00:00_

**Summary:** A new ZAP PTK add-on converts browser security findings into native ZAP alerts, addressing client-side vulnerabilities missed by traditional proxy tools.
**Healthcare Relevance:** 20/100 (low) [####----------------] | confidence=low
**Classification:** tooling_kit

**Detection Artifacts:**
- Client-side vulnerability detection in ZAP: Monitor for client-side alerts in ZAP, particularly those related to DOM-based XSS or JavaScript patterns. [Endpoint]

[[PAGE_BREAK]]

## 9. [Cisco Smart Software Manager Flaw Allowed Arbitrary Command Execution](https://gbhackers.com/cisco-smart-software-manager-flaw/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:50:27+00:00_

**Summary:** Cisco has released a high-priority security advisory regarding a critical vulnerability in its Smart Software Manager On-Prem (SSM On-Prem) platform. The flaw allows an unauthenticated, remote attacker to execute arbitrary commands with root privileges on the underlying operating system.
**Technical Analysis:** The vulnerability stems from the unintentional exposure of an internal service within the SSM On-Prem environment. Threat actors can exploit this weakness by sending specially crafted requests directly to the exposed service’s API. This allows them to gain root access and take complete control over the host machine, potentially pivoting into other areas of the network.
**Healthcare Relevance:** 15/100 (low) [###-----------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-20160

**Detection Artifacts:**
- Unusual API requests to SSM On-Prem: Monitor for unusual API requests to the exposed service’s API, particularly those that attempt to execute arbitrary commands with root privileges on the underlying operating system. [Network]

[[PAGE_BREAK]]

## 10. [Critical PX4 Autopilot Vulnerability Let Attackers Gain Control of Drones](https://gbhackers.com/critical-px4-autopilot-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:46:42+00:00_

**Summary:** A critical vulnerability (CVE-2026-1579) in the PX4 Autopilot system allows attackers to gain control of drones used in various sectors, including transportation, emergency services, and defense. The flaw enables arbitrary shell commands execution without authentication.
**Technical Analysis:** The vulnerability stems from a missing authentication mechanism for critical functions within the MAVLink interface. An attacker can exploit this weakness by bypassing security checks and executing unauthorized instructions on the drone's flight controller.
**Healthcare Relevance:** 15/100 (low) [###-----------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-1579

**Detection Artifacts:**
- Unusual MAVLink traffic: Monitor MAVLink communication for suspicious activity, such as unauthorized commands or data exfiltration. [Network]
- Unauthorized shell command execution: Detect and block arbitrary shell command execution on drone flight controllers. [Endpoint]

[[PAGE_BREAK]]

## 11. [Critical Cisco IMC auth bypass gives attackers Admin access](https://www.bleepingcomputer.com/news/security/critical-cisco-imc-auth-bypass-gives-attackers-admin-access/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-02T11:01:14+00:00_

**Summary:** A critical vulnerability in Cisco's Integrated Management Controller (IMC) allows attackers to gain Admin access. The vulnerability can be remotely exploited by sending a crafted HTTP request.
**Technical Analysis:** The vulnerability is due to incorrect handling of password change requests, allowing an attacker to bypass authentication and alter passwords of any user on the system, including an Admin user. A successful exploit could allow the attacker to gain access to the system as that user.
**Healthcare Relevance:** 40/100 (moderate) [########------------] | confidence=medium
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-20093, CVE-2026-20160, CVE-2026-20131

**Detection Artifacts:**
- IMC authentication bypass attempt: Monitor for crafted HTTP requests sent to the IMC service, particularly those attempting to bypass authentication or alter passwords of Admin users. [Network]

[[PAGE_BREAK]]

## 12. [Microsoft links Classic Outlook issue to email delivery problems](https://www.bleepingcomputer.com/news/microsoft/microsoft-links-classic-outlook-bug-to-email-delivery-issues/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-02T09:12:12+00:00_

**Summary:** Microsoft is investigating an issue in Classic Outlook that prevents some users from sending emails via Outlook.com. The problem may be caused by the account being linked to another Exchange account or having an Exchange Online mail contact with the same SMTP address.
**Healthcare Relevance:** 20/100 (low) [####----------------] | confidence=low
**Classification:** vulnerability

**IOCs:**
- domain: outlook.com

[[PAGE_BREAK]]

## 13. [Over 14,000 F5 BIG-IP APM instances still exposed to RCE attacks](https://www.bleepingcomputer.com/news/security/over-14-000-f5-big-ip-apm-instances-still-exposed-to-rce-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-02T08:25:50+00:00_

**Summary:** Over 14,000 F5 BIG-IP APM instances are exposed to RCE attacks due to a critical-severity vulnerability (CVE-2025-53521). Attackers can gain remote code execution on unpatched systems without privileges.
**Technical Analysis:** The vulnerability allows attackers to exploit a remote code execution (RCE) bug in BIG-IP APM instances. This is possible because the flaw was initially disclosed as a denial-of-service (DoS) issue but was later reclassified as an RCE bug. Attackers can exploit this security issue by accessing policies configured on a virtual server, allowing them to gain remote code execution on unpatched systems without privileges.
**Healthcare Relevance:** 35/100 (moderate) [#######-------------] | confidence=medium
**Classification:** vulnerability
**Vulnerabilities:** CVE-2025-53521

**Detection Artifacts:**
- Phishing and credential abuse detection: Monitor for suspicious activity on BIG-IP APM instances, such as unusual login attempts or changes to access policies. Check for signs of malicious activity in logs and terminal history. [Network]

[[PAGE_BREAK]]

## 14. [New CrystalRAT malware adds RAT, stealer and prankware features](https://www.bleepingcomputer.com/news/security/new-crystalrat-malware-adds-rat-stealer-and-prankware-features/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T23:17:09+00:00_

**Summary:** A new malware-as-a-service called CrystalRAT is being promoted on Telegram, offering remote access, data theft, keylogging, and prankware features.
**Technical Analysis:** CrystalRAT connects to the command-and-control (C2) via WebSocket and sends info about the host for profiling and infection tracking. The generated payloads are zlib-compressed and encrypted with the ChaCha20 symmetric stream cipher for protection. The malware also exhibits spyware-like behavior, as it can capture video and audio from the microphone.
**Healthcare Relevance:** 20/100 (low) [####----------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- Unusual WebSocket connections to C2: Monitor for unusual WebSocket connections to suspicious domains, especially those related to command-and-control servers. [Network]
- Suspicious file system activity: Monitor for suspicious file system activity, such as the creation of new files or directories with unusual names or permissions. [Endpoint]

[[PAGE_BREAK]]

## 15. [Apple expands iOS 18 updates to more iPhones to block DarkSword attacks](https://www.bleepingcomputer.com/news/security/apple-expands-ios-18-updates-to-more-iphones-to-block-darksword-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T21:50:49+00:00_

**Summary:** Apple expands iOS 18 updates to more iPhones to block DarkSword attacks, a widely used exploit kit targeting older devices.
**Technical Analysis:** The DarkSword exploit kit uses six vulnerabilities (CVE-2025-31277, CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, and CVE-2025-43520) to gain unauthorized access to iPhones running iOS 18. The exploit kit is used by various threat actors, including Turkish commercial surveillance vendor PARS Defense (UNC6748) and a suspected Russian espionage group (UNC6353).
**Healthcare Relevance:** 35/100 (moderate) [#######-------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** UNC6748 (PARS Defense), UNC6353 (suspected Russian espionage group)
**Vulnerabilities:** CVE-2025-31277, CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, CVE-2025-43520

**Detection Artifacts:**
- iOS exploit detection: Monitor for suspicious activity on iOS devices, such as unusual network connections or data exfiltration. [Endpoint]
- Infostealer detection: Detect and block the GhostBlade, GhostKnife, and GhostSaber malware families deployed by the DarkSword exploit kit. [Endpoint]

[[PAGE_BREAK]]

## 16. [Hackers exploit TrueConf zero-day to push malicious software updates](https://www.bleepingcomputer.com/news/security/hackers-exploit-trueconf-zero-day-to-push-malicious-software-updates/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T21:35:47+00:00_

**Summary:** Hackers are exploiting a zero-day vulnerability in TrueConf video conferencing software to push malicious updates to connected endpoints.
**Technical Analysis:** The flaw stems from a missing integrity check in the update mechanism, allowing attackers to replace legitimate updates with malicious variants. The client trusts the server-provided update without proper validation, enabling the delivery and execution of arbitrary files under the guise of a legitimate TrueConf update.
**Healthcare Relevance:** 40/100 (moderate) [########------------] | confidence=medium
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-3502

**IOCs:**
- filetype: iscicpl.exe
- filetype: poweriso.exe
- filetype: 7z-x64.dll
- filetype: iscsiexe.dll

**Detection Artifacts:**
- DLL sideloading detection: Monitor for suspicious DLL loading and execution, particularly if it involves known malicious files like poweriso.exe or 7z-x64.dll. [Endpoint]
- Privilege escalation detection: Monitor for UAC bypass attempts via iscicpl.exe and other suspicious privilege escalation techniques. [Endpoint]

[[PAGE_BREAK]]

## 17. [New EvilTokens service fuels Microsoft device code phishing attacks](https://www.bleepingcomputer.com/news/security/new-eviltokens-service-fuels-microsoft-device-code-phishing-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T19:42:25+00:00_

**Summary:** A new malicious kit called EvilTokens integrates device code phishing capabilities to hijack Microsoft accounts and facilitate business email compromise attacks.
**Technical Analysis:** EvilTokens uses the OAuth 2.0 device authorization flow to trick victims into authorizing a malicious device, allowing attackers to gain access to victim accounts and provide advanced features for BEC attacks. The kit is sold over Telegram and its author plans to extend support for Gmail and Okta phishing pages.
**Healthcare Relevance:** 15/100 (low) [###-----------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- Device Code Phishing Detection: Monitor for suspicious device code requests and authentication attempts to legitimate Microsoft URLs. [Network]
- EvilTokens Infrastructure Detection: Block traffic to known EvilTokens infrastructure IP addresses and domains. [Network]

[[PAGE_BREAK]]

## 18. ['NoVoice' Android malware on Google Play infected 2.3 million devices](https://www.bleepingcomputer.com/news/security/novoice-android-malware-on-google-play-infected-23-million-devices/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T18:07:21+00:00_

**Summary:** A new Android malware named NoVoice was found on Google Play, infecting over 2.3 million devices by exploiting old Android vulnerabilities.
**Technical Analysis:** The malware tries to obtain root access on the device by exploiting old Android vulnerabilities that received patches between 2016 and 2021. It then contacts a command-and-control server, collects device information, and downloads various components for device-specific exploits designed to root the victim system. The malware establishes multiple layers of persistence, including installing recovery scripts, replacing system libraries with hooked wrappers, and storing fallback payloads on the system partition.
**Healthcare Relevance:** 20/100 (low) [####----------------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1055 (Process Injection)

**IOCs:**
- filetype: enc.apk
- filetype: h.apk

**Detection Artifacts:**
- Android malware exploiting old vulnerabilities: Monitor for suspicious app behavior, such as attempting to exploit known vulnerabilities or contacting a command-and-control server. [Endpoint]
- Malware communicating with C2 server: Detect and block communication between the malware and its C2 server using network traffic analysis tools. [Network]

[[PAGE_BREAK]]

## 19. [Routine Access Is Powering Modern Intrusions, a New Threat Report Finds](https://www.bleepingcomputer.com/news/security/routine-access-is-powering-modern-intrusions-a-new-threat-report-finds/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T14:05:15+00:00_

**Summary:** A new threat report finds that attackers are increasingly using legitimate access paths, such as remote access tools and user-driven actions, to gain access to organizations. This shift in behavior has led to a significant increase in successful intrusions.
**Technical Analysis:** Attackers are abusing legitimate Remote Monitoring and Management (RMM) tools, such as ScreenConnect, to gain access to internal systems. They are also using valid but compromised credentials to log in through SSL VPNs, which provides broad internal reach and allows them to move rapidly toward high-value systems.
**Healthcare Relevance:** 15/100 (low) [###-----------------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Unusual RMM activity: Monitor for unusual RMM activity, such as unexpected logins or changes to RMM configurations. [Endpoint]
- Invalid VPN sessions: Detect and block invalid VPN sessions that appear legitimate but are actually used by attackers. [Network]

[[PAGE_BREAK]]

## 20. [Researchers Uncover Mining Operation Using ISO Lures to Spread RATs and Crypto Miners](https://thehackernews.com/2026/04/researchers-uncover-mining-operation.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-02T11:42:00+00:00_

**Summary:** A financially motivated operation, REF1695, has been spreading RATs and crypto miners since November 2023 using fake installers.
**Technical Analysis:** The threat actor uses fake installers to deploy remote access trojans (RATs) and cryptocurrency miners. The RATs allow the attacker to maintain unauthorized access to compromised systems, while the crypto miners monetize infections through cryptocurrency mining.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** malware_campaign
**Threat Actor:** REF1695

**Detection Artifacts:**
- Fake installer deployment: Monitor for suspicious software installation activity, particularly fake installers that may be used to deploy RATs and crypto miners. [Endpoint]
- RAT/Crypto miner execution: Detect and block the execution of known RATs and crypto miners, as well as monitor for suspicious network activity related to these threats. [Endpoint]

[[PAGE_BREAK]]

## 21. [The State of Trusted Open Source Report](https://thehackernews.com/2026/04/the-state-of-trusted-open-source-report.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-02T11:30:00+00:00_

**Summary:** The State of Trusted Open Source Report provides insights into open source consumption across various projects, highlighting vulnerabilities and usage patterns.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** research

[[PAGE_BREAK]]

## 22. [WhatsApp Alerts 200 Users After Fake iOS App Installed Spyware; Italian Firm Faces Action](https://thehackernews.com/2026/04/whatsapp-alerts-200-users-after-fake.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-02T09:51:00+00:00_

**Summary:** WhatsApp alerted 200 users who installed a fake iOS app infected with spyware, mainly targeting Italian users.
**Technical Analysis:** The attack involves social engineering to trick users into installing a malicious version of the WhatsApp iOS app. Once installed, the spyware can potentially collect sensitive user data.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** research
**MITRE Techniques:** T1204 (User Execution)

[[PAGE_BREAK]]

## 23. [Apple Expands iOS 18.7.7 Update to More Devices to Block DarkSword Exploit](https://thehackernews.com/2026/04/apple-expands-ios-1877-update-to-more.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-02T07:09:00+00:00_

**Summary:** Apple expands iOS 18.7.7 update to protect against DarkSword exploit kit.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** patch_advisory

[[PAGE_BREAK]]

## 24. [CERT-UA Impersonation Campaign Spread AGEWHEEZE Malware to 1 Million Emails](https://thehackernews.com/2026/04/cert-ua-impersonation-campaign-spread.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T16:10:00+00:00_

**Summary:** CERT-UA impersonation campaign distributed AGEWHEEZE malware via phishing emails to 1 million recipients.
**Technical Analysis:** The attackers sent emails posing as CERT-UA, containing a password-protected ZIP archive that likely contained the AGEWHEEZE remote administration tool. The recipient would need to open the archive and enter the password to execute the malware.
**Healthcare Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** malware_campaign
**Threat Actor:** UAC-0255

**Detection Artifacts:**
- Phishing email with password-protected ZIP archive: Monitor for emails from unknown senders containing password-protected archives, especially those claiming to be from trusted sources like CERT-UA. [Email]

[[PAGE_BREAK]]

## 25. [Microsoft Warns of WhatsApp-Delivered VBS Malware Hijacking Windows via UAC Bypass](https://thehackernews.com/2026/04/microsoft-warns-of-whatsapp-delivered.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T14:10:00+00:00_

**Summary:** Microsoft warns of a new campaign using WhatsApp messages to deliver VBS malware that bypasses Windows UAC, initiating a multi-stage infection chain.
**Technical Analysis:** The malware uses Visual Basic Script (VBS) files delivered via WhatsApp messages. These scripts initiate a multi-stage infection chain, allowing the threat actors to establish persistence and enable remote access. The exact mechanism of how the VBS files bypass Windows User Account Control (UAC) is not explicitly described in the article.
**Healthcare Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- WhatsApp-delivered VBS file execution: Monitor for suspicious VBS file executions, especially those delivered via WhatsApp messages. Look for indicators of a multi-stage infection chain. [Endpoint]

[[PAGE_BREAK]]

## 26. [Block the Prompt, Not the Work: The End of "Doctor No"](https://thehackernews.com/2026/04/block-prompt-not-work-end-of-doctor-no.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:46:00+00:00_

**Summary:** The article discusses the concept of 'Doctor No', a character that represents a restrictive approach to security, and how it's becoming outdated as technology advances.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 27. [Casbaneiro Phishing Targets Latin America and Europe Using Dynamic PDF Lures](https://thehackernews.com/2026/04/casbaneiro-phishing-targets-latin.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:36:00+00:00_

**Summary:** A phishing campaign targeting Spanish-speaking users in Latin America and Europe delivers Windows banking trojans like Casbaneiro (aka Metamorfo) via Horabot malware.
**Technical Analysis:** The attackers use dynamic PDF lures to deliver the malware, which is likely spread through spear-phishing emails. The PDFs contain malicious links or attachments that, when clicked or opened, download and execute the Horabot malware on the victim's device. Horabot then delivers the Casbaneiro banking trojan.
**Healthcare Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** malware_campaign
**Threat Actor:** Augmented Marauder and Water Saci

[[PAGE_BREAK]]

## 28. [Poisoned pixels, phishing, prompt injection: Cybersecurity threats in AI-driven radiology - healthcare-in-europe.com](https://news.google.com/rss/articles/CBMiiAFBVV95cUxQeElIdmEzUkhpNUdVWmMzdWtRRXE1OGVfYWFfZm8tSkVEQTNKTWZMOFVMaGlPSmR0QTUyWkQxdE9maUcxQkxoVjJTcnB5cFBGYy01d2VJYUkzOHRwSlY1NV94NEl1amRObngtLXg5ekpsazBtMHZPVVJPdHFEcjY4clJDejZUSGJw?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital+OR+%22medical+sector%22)+(Europe+OR+EU+OR+European)+(cyberattack+OR+cybersecurity+OR+ransomware+OR+breach+OR+incident)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-02T04:03:12+00:00_

**Summary:** Cybersecurity threats in AI-driven radiology include poisoned pixels, phishing, and prompt injection. These threats can compromise patient data and disrupt medical imaging services.
**Healthcare Relevance:** 15/100 (low) [###-----------------] | confidence=low
**Classification:** research

**IOCs:**
- domain: healthcare-in-europe.com

[[PAGE_BREAK]]

## 29. [Cyber Resilience Act: ZVEI warns of implementation bottlenecks - Table.Briefings](https://news.google.com/rss/articles/CBMioAFBVV95cUxQY2t0QncwWUdObFpCQ3VyVGZMZGlpVWVyZWZ1cXdlMmd4SFBjYmcySmwteWRZZnNtcm5CNnpsNk42XzhxMlgzc1hGNUVTcGNJS3p0TmNWSWRPUFh3akR0VTUzNkpHM01lZFU0SWoxVHljOTlGM2FZU1hoSXFQS2RrdFUycW14TVg5clBJVjFnc1ptdnI0QjJQY29tS2lzN0tR?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital+OR+%22medical+sector%22)+(Europe+OR+EU+OR+European)+(cyberattack+OR+cybersecurity+OR+ransomware+OR+breach+OR+incident)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-02T03:06:38+00:00_

**Summary:** The German industry association ZVEI has warned about potential implementation bottlenecks in the Cyber Resilience Act.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 30. [China's Global Espionage Tactics Unveiled in US, Europe - 조선일보](https://news.google.com/rss/articles/CBMihwFBVV95cUxQOXp2OEptNTFkT2VYemNvNHdCdFlLLVlDYl9MS3NYdFlZTVJIcFRfcGdxVW5UZ05yNjRQOGUzNDZQQkx1TWZBQ0RNZk96S0RWLWNwbVJwWGdQazU2Z01VMm9tS2dCb1luS1lBbG1abkc3ZU54aE5QYlZJLTBuemduQVpCV1I3Q2M?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital+OR+%22medical+sector%22)+(Europe+OR+EU+OR+European)+(cyberattack+OR+cybersecurity+OR+ransomware+OR+breach+OR+incident)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T19:48:26+00:00_

**Summary:** Chinese espionage tactics have been exposed in the US and Europe, highlighting the country's global reach.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** research

[[PAGE_BREAK]]

## 31. [Three More Suspects Detained Over London Ambulance Attack - The European Conservative](https://news.google.com/rss/articles/CBMitAFBVV95cUxQMXUzNEpFaXFYQUw1QlNadWFmNWdqbG9LUzRhbGtMajhuTUFKX2FsYzJRZmN6M0JwMGdROFp4eC1EM2xTVEp2U2Znb2V3VHJQeHZLcE1PQTdCNnNQZEt4WWtBMDhWS25HcVZjMUFfTTVzN2hmcUJCa1N0dXZiTzRXalFaVUx0OUZhdkdwdFlPdWlFbGJYQ2E3MjE4eEtqRzBrTDAtaEoyLXpLZFl6MENhQ3JQYk4?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital+OR+%22medical+sector%22)+(Europe+OR+EU+OR+European)+(cyberattack+OR+cybersecurity+OR+ransomware+OR+breach+OR+incident)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T15:57:27+00:00_

**Summary:** Three more suspects have been detained in connection with the attack on a London ambulance.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** other

[[PAGE_BREAK]]

## 32. [Eight killed, four injured in Egypt road crash - Gulf News](https://news.google.com/rss/articles/CBMikwFBVV95cUxPbWNJSTZoYVVRdTlwSGRHM1BxVzhpOXliTHRtTEluLVQzcDBIMmE3bVBUdWc4VVVXQTR3bmFwLUgyQVRhdlhvUUtOTUtqYXJkWUU4ZlU3MlFTWmV2bmZVVUkyWnIzRlVPY2NvZ1MtS1p6RmxiQ1U4d0d5N1JXRDJacm1GdzF3bzdDOTBTN3RZdEFGcE3SAaYBQVVfeXFMUFlPMFQ0WDhrTDNWeGZzYWRIalZTR29mdDZ0aEY5eVMyTlM0cUM2MUpKbFhERlB0Mi1uQnRhWlNtdHJDM25jM3QzMFhqajl5NGUxemFfbTEyZlhlbjEzRk9jMDdzcFNUVjg1aTFnbGNZWVNfcmdIS050ZE5Pc2ROVXVySVVyOUtuSXgwclJuWDA1Z29IRnlqNUNNUTBkUTdVNk5zVG8yUQ?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital+OR+%22medical+sector%22)+(Europe+OR+EU+OR+European)+(cyberattack+OR+cybersecurity+OR+ransomware+OR+breach+OR+incident)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-02T08:45:38+00:00_

**Summary:** A road crash in Egypt has resulted in eight fatalities and four injuries.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** other

[[PAGE_BREAK]]

## 33. [Data Breach Alert: Edelson Lechtzin LLP Investigates Nacogdoches Memorial Hospital Data Breach - WFXG](https://news.google.com/rss/articles/CBMioAJBVV95cUxQdWJEZVpoRjNYS3BMUzVMeGhPLWNweVltd0drUWYxc0syaVlnZ3dQaUlZQ0JlLWR6bTNXb3JiV1VBQ3FuWG1pRGM1UEdIRml1SjFLTk5FNXZNcmxFdXZkQ1JDaU1MY3poYmRpazVpUWNQeVBiZXdhdHRlWFRyME13VktVM0hWaGJ1ZDJuWlZ2OVJXdTlHN3ZIN1ZhemwyYnU0TGI3bTlsRjlvbFFxZ0dfZlM0RzgtemJqX1lHU2ZDcWZ3RzU3YUgxSFN0SF9xNUZpaE1NQWlfQ085ZVJadnE5NnYyMWxGVjk4V0tZaFFZMHE3bzYwejZZUGgzMmhQWENjcF9HOHh5MHNjY0ttcWRHREpRbTl4aE13OVZQVTVqelQ?oc=5)
_Source: https://news.google.com/rss/search?q=(hospital+OR+healthcare)+(Europe+OR+EU+OR+European)+(ransomware+OR+%22data+breach%22+OR+phishing+OR+malware)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T21:56:45+00:00_

**Summary:** Edelson Lechtzin LLP is investigating a data breach at Nacogdoches Memorial Hospital.
**Healthcare Relevance:** 15/100 (low) [###-----------------] | confidence=low
**Classification:** other

[[PAGE_BREAK]]

## 34. [Intuitive Surgical Phishing Breach Tests Data Security And Investor Risk Views - simplywall.st](https://news.google.com/rss/articles/CBMi2wFBVV95cUxQbll3Ui1GUDM4czBpU0dSd1pZNS1FWWU0cXBaTmlqS0owYW5ZZW5ZNzBYdDcwOFJidTRfSlFiUUFFbGswd2JlX29aSWNGUV9MdHFiWWNTYjVieUV2S1N4VnpMLUhDTTlRZS1yWU54djNQdldKME1QeUpqOHdIN3N3OFFidTdLM1NMZFp5b0ZKeWhhbEt2N2N6ZGNCeUhjUnBLNl9fRmNBZVNta1puUzFYZzIyQXpaVWZUYk9Ya09jTVpaZTZ5b21KZjlyVFlQNFo1WGpXTTJrMlBXR2PSAdsBQVVfeXFMUG5Zd1ItRlAzOHMwaVNHUndaWTUtRVllNHFwWk5paktKMGFuWWVuWTcwWHQ3MDhSYnU0X0pRYlFBRWxrMHdiZV9vWkljRlFfTHRxYlljU2I1YnlFdktTeFZ6TC1IQ005UWUtcllOeHYzUHZXSjBNUHlKajh3SDdzdzhRYnU3SzNTTGRaeW9GSnloYWxLdjdjemRjQnlIY1JwSzZfX0ZjQWVTbWtablMxWGcyMkF6WlVmVGJPWGtPY01aWmU2eW9tSmY5clRZUDRaNVhqV00yazJQV0dj?oc=5)
_Source: https://news.google.com/rss/search?q=(hospital+OR+healthcare)+(Europe+OR+EU+OR+European)+(ransomware+OR+%22data+breach%22+OR+phishing+OR+malware)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T20:33:00+00:00_

**Summary:** Intuitive Surgical, a medical device company, has been breached through a phishing attack. The attackers tested the security and investor risk views of the company.
**Healthcare Relevance:** 20/100 (low) [####----------------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- domain: simplywall.st

[[PAGE_BREAK]]

## 35. [Toy Giant Hasbro Hit by Cyberattack - SecurityWeek](https://news.google.com/rss/articles/CBMic0FVX3lxTE5WSFEyMmVFXzdPT0ZVWjhIRTNxbUdQTW0yRDgtd1dZVERXMk04X0NLNWJFcWg5dG9meVdsbi1Yd0NDcmwySTVHeWMwVXJBX3E2bEp0QWh2X1dhbHc4X3p3eVNDeHFnazFkZUxLZnFZUUtMWnfSAXhBVV95cUxQVEdxM0tBZ09BTk1aeTY1R3Rmekx4LW1fOEpHUzd1b0VMbW9YYUpPbzVzYS0zU2ZKZ0RubWowSkk4RjhrazdqNThQWnRaam5FdU81LWhqVWlPRXJPNDdaaUthOThBM2wyZVFmQzItUDRVTGlNWWVFQXQ?oc=5)
_Source: https://news.google.com/rss/search?q=(hospital+OR+healthcare)+(Europe+OR+EU+OR+European)+(ransomware+OR+%22data+breach%22+OR+phishing+OR+malware)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T15:35:47+00:00_

**Summary:** Hasbro, a toy giant, has been hit by a cyberattack. The impact of the attack is not specified.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** active_exploitation

[[PAGE_BREAK]]

## 36. [CloudM Launches Continuity: Instant M365 Outage Recovery - TradingView](https://news.google.com/rss/articles/CBMirgFBVV95cUxOMjN3QnFxYUl4VWw4UW1nbWg2SXA2WlQySDBfZm9CdjdOT0ZOTlBJR2dKNGlYdGtxaFVKNzBMVTNReTlwX2RQeFY5NlJNcE03QVR0OVRjOVIxQ3N2NEh0WUI4bjZyRFFhMmEyS040OFlDRjNKV1dCTDlJdDVLa21FX0xlbVdraHU0NHlEVFNmLUpBa0NJQ1lQV0pWQkxtOXU3S3JnVGdob2xoUjdZZ3c?oc=5)
_Source: https://news.google.com/rss/search?q=(hospital+OR+healthcare)+(Europe+OR+EU+OR+European)+(supplier+OR+vendor+OR+third-party+OR+cloud+OR+SaaS)+(outage+OR+ransomware+OR+breach)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T15:10:22+00:00_

**Summary:** CloudM has launched Continuity, a service that provides instant recovery for Microsoft 365 outages. This allows users to quickly resume their work without downtime.
**Healthcare Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** product_update

[[PAGE_BREAK]]

## 37. [Antimicrobial Coated Medical Devices Market to Reach USD 12.4 Billion by 2033, Registering 8.1% CAGR - openPR.com](https://news.google.com/rss/articles/CBMingFBVV95cUxOVmRJU2Q1SWdCTmtuYkFDZW5qYmhBOU93LXI4NVNHT0dSUS03dzJNMVNHM0RsSGYzTW04dldHWGNhZjBqb0NWZVItanNtMHdKUlVaMEp5S1hrME5uVE1wcUFVMFNtTlhzbERpektFcmNtU29ncGhrdnRFSlNvNmZkNk9tdzhGWVVDajdOMDEwajVzbC1LeGE5ZDNSZnJZdw?oc=5)
_Source: https://news.google.com/rss/search?q=(medical+device+OR+IoMT+OR+%22connected+medical+device%22)+(Europe+OR+EU+OR+European)+(vulnerability+OR+CVE+OR+advisory+OR+exploit)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T14:52:35+00:00_

**Summary:** The article discusses the growth of the antimicrobial coated medical devices market, reaching $12.4 billion by 2033 with a 8.1% CAGR.
**Healthcare Relevance:** 20/100 (low) [####----------------] | confidence=low
**Classification:** opinion_editorial

**IOCs:**
- domain: openpr.com

[[PAGE_BREAK]]

## 38. [Artificial Urinary Sphincter Market to Reach USD 1,120 Million by 2033, Driven by 6.5% CAGR - openPR.com](https://news.google.com/rss/articles/CBMinwFBVV95cUxOY0U4NHpyRW5RZkhHRDkzZlU3b3FqQWpqRHNvUUJ1VnNWcFlyVzJqMGVRMDRvbTJ6YUJmcXdFOFF5TjFBRGxlck00YWJCVlVickRvS0x5VDloZE1xRTFVMEhtdFRmdDlsby1FVFJGZGhWVjhrbGMySFdrZTlBa212ZjlsNmhYc1hENXFOS0hSVkFqNE53REdtYlFlcXVERzA?oc=5)
_Source: https://news.google.com/rss/search?q=(medical+device+OR+IoMT+OR+%22connected+medical+device%22)+(Europe+OR+EU+OR+European)+(vulnerability+OR+CVE+OR+advisory+OR+exploit)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-02T08:32:05+00:00_

**Summary:** The artificial urinary sphincter market is expected to reach $1,120 million by 2033 with a 6.5% CAGR.
**Healthcare Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** opinion_editorial

**IOCs:**
- domain: openpr.com

[[PAGE_BREAK]]

## 39. [Senior Iranian official seriously injured in US-Israeli attack - TRT World](https://news.google.com/rss/articles/CBMiWEFVX3lxTE9GLVFCMy03dmp5d1lLcHF1MlJhbDJPLWNSbWNWV2FBSDd4Q0MzcXV6NkROVDdGZ3dvNUtrUkNTRXd3M2lvUTZESEpfazRCSkpuWGRVR2pSWWbSAV5BVV95cUxOdEJQMzlZV3QzMGZvdXU4c3dISm9HalRydHdiOUR5VkQtSkJ1bV9IN0RXczFDTnY5T0xnMTlmWjFqMS1fY0VfTC1wN3EteEoxd29lTG44STNaOXVlTWRR?oc=5)
_Source: https://news.google.com/rss/search?q=(hospital+OR+healthcare)+(Europe+OR+EU+OR+European)+(DDoS+OR+disruption+OR+outage+OR+incident)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T21:42:18+00:00_

**Summary:** A senior Iranian official was seriously injured in a US-Israeli attack, according to reports.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 40. [Man 'made threats' before frightening crossbow incident at Glasgow hospital - Glasgow Live](https://news.google.com/rss/articles/CBMilwFBVV95cUxNaW1HdVVrT0RaQUxnRjdfLWZzQmE1SXQtdzdtaUkwakdGbWVtX3AzZV8yVTgtSHdNanJNZWdSUEkzQ3FkOVJneTltVG04djJNYUxvaUQtSWtndzdXc3dRSzZjQnlCOUJEc2dhZ244QlBISTJTeW1fMXE5NFJzZkNMNXhZXzJwYjVENUFIQXlMSVE0cjBwV3B30gGcAUFVX3lxTE1sWUZRcFNBZFBodDhFU2hncG55WW9yejZpWXFrR01LQ3U0OHA3MjlSTHc0YXlyd1JCdjZneEdiMTEtdnU3dklqZkMtU2NYMXNfWUJXemlfSHJEZnBvSm1INDVjSGlFOHUyd1d2U2F3Nmp0RmJwZ2xzQm9yaUs4cEFOd1puQTUwY3FzZFJWckJ1WGk4QkFuVHZMbUN0aA?oc=5)
_Source: https://news.google.com/rss/search?q=(hospital+OR+healthcare)+(Europe+OR+EU+OR+European)+(DDoS+OR+disruption+OR+outage+OR+incident)+when:14d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T14:17:00+00:00_

**Summary:** A man made threats before a frightening crossbow incident at a Glasgow hospital.
**Healthcare Relevance:** 15/100 (low) [###-----------------] | confidence=low
**Classification:** other

[[PAGE_BREAK]]

## 41. [Retractable Needle Safety Syringes Market Forecast 2026-2035: Growth Analysis and Key Trends - News and Statistics - IndexBox](https://news.google.com/rss/articles/CBMizgFBVV95cUxQYURwWENQNEdZdTU4akpQaVNmNVZNREE0c2lZdlRjSjNYRjlkUWJzc1Y0b0haZUxsaThlU0NYRUozR1R6SlIxMEF4X21iS0tPZ01yVGp1cHZ5Q3ZUYU1tclJxMmZFZF9ZY0YyeG9USnBBcFdIaUV2X1BzMGZaalVVMTd5SDZrR2dhQ3ZsdXdaNHhHQ2kwVWl1bldUd1ZQbWVZdG83ZWtsWUYzcmdINnpTQVc1bVlWSWNUU1VORmNjRTZSemo2T192Z0xVbmFVdw?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital)+(Europe+OR+EU+OR+European)+(NIS2+OR+ENISA+OR+NCSC+OR+regulation)+when:30d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-02T04:46:05+00:00_

**Summary:** Retractable Needle Safety Syringes Market Forecast 2026-2035: Growth Analysis and Key Trends - News and Statistics IndexBox
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** other

[[PAGE_BREAK]]

## 42. [Europe Medical Lasers Market Size, Share & Trends, 2034 - Market Data Forecast](https://news.google.com/rss/articles/CBMihAFBVV95cUxPUkJmNXdlYUN6LURrTHh5alNkNG9OaFhjQy1VYjZCRU1wcHhidFJUMVJJVlBUVnE1SFdab05kWkhRd1g4bUctRGdlZEIwSzhzVDJhLUgwZ05TaHlBdlRObUxvU2w2T2F4OEkzeFc5cHdfRVZwbWlPY0lLN3RDU0ljV0N1bzQ?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital)+(Europe+OR+EU+OR+European)+(NIS2+OR+ENISA+OR+NCSC+OR+regulation)+when:30d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-02T08:24:43+00:00_

**Summary:** This article discusses market trends and size of the Europe medical lasers market in 2034.
**Healthcare Relevance:** 5/100 (low) [#-------------------] | confidence=low
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 43. [Molbio’s Prognosys Secures EU MDR Certification for Digital Imaging Portfolio - Voice of Healthcare](https://news.google.com/rss/articles/CBMiuAFBVV95cUxQUWNaUzhZYU5QOHZHUk9XTXM2WDRsX3dZa2t1Qk43dzlVVGJycG16M2hDTkRZYW5sN0Ffc0dyblAyU3FSdzlFQnFYX2c1QlFQV3poV2tVYWJTdk1US0E2dmFtZkpQOGtITXZkYUN4ZDNta3EzX2V3MDlackpZR01MNTN0Z3lQRFU4S0J4UUJ1dE00UUgtb3NoN2lKYkdMNzEyeTBncFcwZ0ZqNlFQRXplRVF2NVBIRTlN?oc=5)
_Source: https://news.google.com/rss/search?q=(healthcare+OR+hospital)+(Europe+OR+EU+OR+European)+(NIS2+OR+ENISA+OR+NCSC+OR+regulation)+when:30d&hl=en-US&gl=US&ceid=US:en | Timestamp: 2026-04-01T13:22:05+00:00_

**Summary:** Molbio's Prognosys has secured EU MDR certification for its digital imaging portfolio.
**Healthcare Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** product_update

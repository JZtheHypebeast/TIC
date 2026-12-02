# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-02 10:59 UTC
**Window:** Last 24 hours
**Collected:** 26 items

## 1. [RFQ Malware Campaign Uses DOCX, RTF, JS, and Python](https://gbhackers.com/rfq-malware-campaign/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T10:29:10+00:00_

**Summary:** A sophisticated spear-phishing campaign using DOCX, RTF, JS, and Python to deliver an in-memory Cobalt Strike beacon is targeting procurement teams with lures impersonating Boeing. The campaign reuses the same encryption keys across all known samples.
**Technical Analysis:** The campaign abuses Word's aFChunk feature to embed and render an RTF as part of the document, hiding the real payload behind a normal-looking RFQ. The embedded RTF files carry hex-encoded content that decodes to another OOXML structure wrapping an OLE object containing obfuscated JavaScript.
**Financial Relevance:** 59/100 (high) [############--------] | confidence=low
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
- DOCX aFChunk-embedded RTF content detection: Detect and block DOCX files with embedded RTF content, especially those with unusual sizes or hidden data. [Network]
- Unusual Python runtime in user profiles detection: Monitor for suspicious Python runtimes in user profiles, especially those with unusual behavior or configuration. [Endpoint]

[[PAGE_BREAK]]

## 2. [NoVoice on Google Play Exploits 22 Flaws to Hit Millions of Android Users](https://gbhackers.com/novoice-on-google-play/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:25:43+00:00_

**Summary:** NoVoice is an Android rootkit campaign that exploited 22 vulnerabilities to hijack millions of older and unpatched Android devices. The campaign abused known Android vulnerabilities patched between 2016 and 2021 to gain root on vulnerable devices.
**Technical Analysis:** The attack starts when a user installs one of the trojanized apps from Google Play and opens it for the first time. The initial malicious payload is stored as a polyglot image in the app's assets directory, which renders as a normal PNG but carries an encrypted APK appended after the PNG IEND marker. When the hidden code runs, it extracts and decrypts this payload in memory, loads it as an additional APK, and cleans up intermediate files to reduce forensic traces.
**Financial Relevance:** 66/100 (high) [#############-------] | confidence=low
**Classification:** active_exploitation

**IOCs:**
- filetype: enc.apk
- filetype: h.apk

**Detection Artifacts:**
- Android/NoVoice malware family detection: Monitor for suspicious app installation and removal, as well as unusual network activity. [Endpoint]

[[PAGE_BREAK]]

## 3. [CISA Issues Alert on Chrome Zero-Day Under Active Exploitation](https://gbhackers.com/cisa-alert-on-chrome-zero-day/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:16:35+00:00_

**Summary:** CISA issues alert on Chrome zero-day under active exploitation, allowing attackers to crash software or hijack systems by visiting malicious web pages.
**Technical Analysis:** The vulnerability originates in Google Dawn, an open-source web graphics component used within the Chromium browser engine. Cybercriminals can weaponize this memory confusion to crash the software or hijack the system. To exploit this flaw, an attacker must trick a victim into visiting a specially crafted, malicious web page.
**Financial Relevance:** 36/100 (moderate) [#######-------------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-5281

**Detection Artifacts:**
- Malicious web page visit detection: Monitor network traffic for suspicious activity, such as visits to known malicious web pages or domains associated with the vulnerability. [Network]
- Arbitrary code execution detection: Monitor endpoint logs for signs of arbitrary code execution, such as unusual system calls or API usage. [Endpoint]

[[PAGE_BREAK]]

## 4. [Apple Releases iOS 18.7.7 Update to Defend Against DarkSword Exploit](https://gbhackers.com/apple-ios-18-7-7-update-defend-against-darksword-exploit/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:04:35+00:00_

**Summary:** Apple releases iOS 18.7.7 update to defend against DarkSword exploit, a critical web-based threat that compromises systems through malicious web content.
**Technical Analysis:** The DarkSword exploit relies on malicious web content to compromise systems by exploiting vulnerabilities in the Kernel, WebKit, Security, Clipboard, and Network components of iOS. The exploit can cause system crashes, unauthorized kernel memory writing, bypassing the Same Origin Policy via web attacks, local attackers gaining access to Keychain items, apps secretly accessing sensitive copied user data, and intercepting network traffic from a privileged position.
**Financial Relevance:** 13/100 (low) [###-----------------] | confidence=low
**Classification:** patch_advisory
**Vulnerabilities:** CVE-2026-20687, CVE-2026-20643, CVE-2026-28864, CVE-2026-28866, CVE-2026-28865, CVE-2026-28880, CVE-2026-28878

**Detection Artifacts:**
- Unusual web traffic patterns: Monitor for unusual web traffic patterns, such as frequent connections to suspicious domains or IP addresses. [Network]
- Unauthorized kernel memory access: Monitor for unauthorized kernel memory access attempts, which could indicate a system compromise. [Endpoint]

[[PAGE_BREAK]]

## 5. [Axios npm Supply Chain Breach: Microsoft Shares Mitigation Steps](https://gbhackers.com/axios-npm-supply-chain/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T09:02:18+00:00_

**Summary:** Microsoft details how to detect and mitigate a recent supply chain compromise involving malicious Axios npm releases attributed to the North Korean threat actor Sapphire Sleet.
**Technical Analysis:** The attacker added a rogue dependency [email protected] that executes silently at install time via npm lifecycle hooks. The dependency contacts C2 infrastructure hosted on a VPS IP (142.11.206[.]73) linked to Sapphire Sleet operations. The client encodes OS selection via POST bodies, allowing the server to return tailored payloads for macOS, Windows, or Linux.
**Financial Relevance:** 66/100 (high) [#############-------] | confidence=low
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
- npm install event detection: Monitor CI/CD logs for npm install events that resolved to the compromised versions or plain-crypto-js. [Network]
- outbound connection detection: Scan developer and server file systems for those packages and monitor for outbound connections to known malicious domain or the associated IP on port 8000. [Network]

[[PAGE_BREAK]]

## 6. [FBI Warns Chinese Mobile Apps Could Expose User Data to Cyberattacks](https://gbhackers.com/chinese-mobile-apps/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T07:30:38+00:00_

**Summary:** The FBI warns that Chinese mobile apps may expose user data to cyberattacks due to access to sensitive information and potential backdoors.
**Financial Relevance:** 42/100 (moderate) [########------------] | confidence=low
**Classification:** vulnerability

**IOCs:**
- domain: ic3.gov

**Detection Artifacts:**
- Unnecessary app permissions enabled: Monitor for apps requesting broad permissions and investigate if they are necessary. [Endpoint]
- Data sharing settings not configured properly: Regularly review data sharing settings and ensure they are set to the minimum required by the app. [Endpoint]

[[PAGE_BREAK]]

## 7. [New ZAP PTK Add-On Converts Browser Security Findings Into Native ZAP Alerts](https://gbhackers.com/new-zap-ptk-add-on-native-zap-alerts/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T07:28:03+00:00_

**Summary:** The OWASP Zed Attack Proxy (ZAP) has received an upgrade with the release of the ZAP PTK Add-on 0.3.0, which converts browser-based security findings into native ZAP alerts.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** product_update

[[PAGE_BREAK]]

## 8. [Cisco Smart Software Manager Flaw Allowed Arbitrary Command Execution](https://gbhackers.com/cisco-smart-software-manager-flaw/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:50:27+00:00_

**Summary:** Cisco has released a high-priority security advisory regarding a critical vulnerability in its Smart Software Manager On-Prem (SSM On-Prem) platform. The flaw allows an unauthenticated, remote attacker to execute arbitrary commands with root privileges on the underlying operating system.
**Technical Analysis:** The vulnerability stems from the unintentional exposure of an internal service within the SSM On-Prem environment. Threat actors can exploit this weakness by sending specially crafted requests directly to the exposed service’s API. This allows them to gain root access, which enables complete control over the host machine and potential pivot into other areas of the network.
**Financial Relevance:** 31/100 (moderate) [######--------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-20160

**Detection Artifacts:**
- Unusual API requests to SSM On-Prem: Monitor for unusual API requests to the exposed service’s API in the SSM On-Prem environment, indicating potential exploitation of the vulnerability. [Network]

[[PAGE_BREAK]]

## 9. [Critical PX4 Autopilot Vulnerability Let Attackers Gain Control of Drones](https://gbhackers.com/critical-px4-autopilot-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:46:42+00:00_

**Summary:** A critical vulnerability (CVE-2026-1579) in the PX4 Autopilot system allows attackers to gain control of drones used in various sectors, including transportation, emergency services, and defense. The flaw stems from a missing authentication mechanism for critical functions.
**Technical Analysis:** The vulnerability exists in how the PX4 Autopilot software handles communication through the MAVLink interface. An attacker can bypass security checks by exploiting this weakness, allowing them to execute arbitrary shell commands without requiring cryptographic authentication. This enables unauthorized access to the flight controller and potential hijacking of drones.
**Financial Relevance:** 31/100 (moderate) [######--------------] | confidence=low
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-1579

**Detection Artifacts:**
- Unusual MAVLink interface activity: Monitor MAVLink traffic for suspicious commands or unauthorized access attempts. Look for unusual patterns of communication between drones and ground control stations. [Network]
- Unauthorized shell command execution: Detect and block arbitrary shell command execution on drone flight controllers. Monitor system logs for signs of unauthorized access or malicious activity. [Endpoint]

[[PAGE_BREAK]]

## 10. [TA416 Broadens Europe Spy Campaign With Web Bugs and Malware](https://gbhackers.com/ta416-broadens-europe/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:43:17+00:00_

**Summary:** TA416, a China-aligned threat actor, has resumed large-scale espionage against European governments and expanded to Middle Eastern diplomatic targets. They use web bug reconnaissance and evolving malware delivery chains to install a customized PlugX backdoor.
**Technical Analysis:** TA416 uses a combination of classic phishing and web bug tracking to profile potential victims before deploying malware. The group sends emails with embedded tiny tracking pixels that leak IP address, user agent, and open time when the email is viewed. They use DLL sideloading triads to load their custom PlugX backdoor via ZIP smuggling with LNK files or CSPROJ downloaders.
**Financial Relevance:** 42/100 (moderate) [########------------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** Mustang Panda

**Detection Artifacts:**
- Email tracking pixel detection: Monitor for tiny tracking pixels in emails that leak IP address, user agent, and open time. [Network]
- DLL sideloading triad detection: Detect DLL sideloading triads used to load PlugX backdoor via ZIP smuggling with LNK files or CSPROJ downloaders. [Endpoint]

[[PAGE_BREAK]]

## 11. [Microsoft links Classic Outlook issue to email delivery problems](https://www.bleepingcomputer.com/news/microsoft/microsoft-links-classic-outlook-bug-to-email-delivery-issues/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-02T09:12:12+00:00_

**Summary:** Microsoft is investigating an issue in Classic Outlook that prevents some users from sending emails via Outlook.com. The problem may be caused by the account being linked to another Exchange account or having an Exchange Online mail contact with the same SMTP address.
**Financial Relevance:** 10/100 (low) [##------------------] | confidence=low
**Classification:** vulnerability

**IOCs:**
- domain: outlook.com

[[PAGE_BREAK]]

## 12. [Over 14,000 F5 BIG-IP APM instances still exposed to RCE attacks](https://www.bleepingcomputer.com/news/security/over-14-000-f5-big-ip-apm-instances-still-exposed-to-rce-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-02T08:25:50+00:00_

**Summary:** Over 14,000 F5 BIG-IP APM instances are still exposed to RCE attacks, despite a critical-severity vulnerability being disclosed in October. Attackers can exploit this flaw to gain remote code execution on unpatched systems.
**Technical Analysis:** Attackers without privileges can exploit the CVE-2025-53521 vulnerability by accessing BIG-IP APM systems with access policies configured on a virtual server. This allows them to execute arbitrary code remotely, potentially leading to data breaches or other malicious activities.
**Financial Relevance:** 45/100 (moderate) [#########-----------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2025-53521

**Detection Artifacts:**
- Phishing and credential abuse detection: Monitor for suspicious network activity, such as unusual login attempts or data exfiltration. Check logs and terminal history for signs of malicious activity. [Network]

[[PAGE_BREAK]]

## 13. [New CrystalRAT malware adds RAT, stealer and prankware features](https://www.bleepingcomputer.com/news/security/new-crystalrat-malware-adds-rat-stealer-and-prankware-features/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T23:17:09+00:00_

**Summary:** A new malware-as-a-service called CrystalRAT is being promoted on Telegram, offering remote access, data theft, keylogging, and clipboard hijacking capabilities.
**Technical Analysis:** CrystalRAT uses a WebSocket connection to communicate with its command-and-control server. It sends information about the infected host for profiling and infection tracking. The malware also uses a ChaCha20 symmetric stream cipher to encrypt payloads. The remote access module can execute commands via CMD, upload/download files, browse the file system, and control the machine in real time via built-in VNC.
**Financial Relevance:** 32/100 (moderate) [######--------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- Command-and-control communication detection: Monitor for suspicious process creation, particularly those related to Chromium-based browsers. Investigate any processes that exhibit unusual behavior or communicate with known C2 domains. [Endpoint]
- CrystalRAT WebSocket connection: Monitor for WebSocket connections to unknown domains, particularly those associated with the CrystalRAT campaign. Investigate any suspicious network activity related to these connections. [Network]

[[PAGE_BREAK]]

## 14. [Apple expands iOS 18 updates to more iPhones to block DarkSword attacks](https://www.bleepingcomputer.com/news/security/apple-expands-ios-18-updates-to-more-iphones-to-block-darksword-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T21:50:49+00:00_

**Summary:** Apple expands iOS 18 updates to more iPhones to block DarkSword attacks, a widely used exploit kit targeting older devices.
**Technical Analysis:** The DarkSword exploit kit uses six vulnerabilities (CVE-2025-31277, CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, and CVE-2025-43520) to gain access to iPhones running iOS 18.4 through 18.7. The exploit kit is used to deploy three information-stealing malware families: GhostBlade, GhostKnife, and GhostSaber.
**Financial Relevance:** 56/100 (high) [###########---------] | confidence=low
**Classification:** active_exploitation
**Threat Actor:** UNC6748, UNC6353
**Vulnerabilities:** CVE-2025-31277, CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, CVE-2025-43520

**Detection Artifacts:**
- iOS device with outdated software: Monitor for devices running older versions of iOS and detect attempts to install malicious apps or exploit kits. [Endpoint]
- Suspicious network activity on iOS devices: Detect unusual network traffic patterns on iOS devices, such as communication with known C2 servers or command and control protocols. [Network]

[[PAGE_BREAK]]

## 15. [Hackers exploit TrueConf zero-day to push malicious software updates](https://www.bleepingcomputer.com/news/security/hackers-exploit-trueconf-zero-day-to-push-malicious-software-updates/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T21:35:47+00:00_

**Summary:** Hackers are exploiting a zero-day vulnerability in TrueConf video conferencing servers to push malicious software updates, affecting over 100,000 organizations worldwide.
**Technical Analysis:** The attackers exploit a missing integrity check in the update mechanism of TrueConf's self-hosted server, allowing them to replace legitimate updates with malicious variants. The client trusts the server-provided update without proper validation, enabling the delivery and execution of arbitrary executable files under the guise of a legitimate TrueConf update.
**Financial Relevance:** 48/100 (moderate) [##########----------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-3502

**IOCs:**
- filetype: iscicpl.exe
- filetype: poweriso.exe
- filetype: 7z-x64.dll
- filetype: iscsiexe.dll

**Detection Artifacts:**
- Malicious DLL sideloading: Monitor for suspicious DLL loading on compromised systems, particularly poweriso.exe or 7z-x64.dll. [Endpoint]
- Suspicious network traffic: Detect and block network traffic pointing to Havoc C2 infrastructure, such as known malicious domain or known malicious domain. [Network]

[[PAGE_BREAK]]

## 16. [New EvilTokens service fuels Microsoft device code phishing attacks](https://www.bleepingcomputer.com/news/security/new-eviltokens-service-fuels-microsoft-device-code-phishing-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T19:42:25+00:00_

**Summary:** A new malicious kit called EvilTokens integrates device code phishing capabilities to hijack Microsoft accounts and facilitate business email compromise attacks.
**Technical Analysis:** EvilTokens uses the OAuth 2.0 device authorization flow to trick victims into authorizing a malicious device, allowing attackers to gain access to victim accounts and provide advanced features for BEC attacks. The kit is sold on Telegram and is under continuous development, with its author planning to extend support for Gmail and Okta phishing pages.
**Financial Relevance:** 38/100 (moderate) [########------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- Device Code Phishing Detection: Monitor for suspicious device code requests and verify the authenticity of Microsoft login pages. [Endpoint]
- Phishing Template Detection: Identify and block phishing templates impersonating legitimate business content, such as financial documents or meeting invitations. [Network]

[[PAGE_BREAK]]

## 17. ['NoVoice' Android malware on Google Play infected 2.3 million devices](https://www.bleepingcomputer.com/news/security/novoice-android-malware-on-google-play-infected-23-million-devices/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T18:07:21+00:00_

**Summary:** A new Android malware named NoVoice infected over 2.3 million devices on Google Play, exploiting old vulnerabilities to gain root access and steal sensitive data from WhatsApp.
**Technical Analysis:** The malware uses steganography to hide an encrypted payload in a PNG image file, which is then extracted and loaded into system memory. It exploits old Android vulnerabilities to obtain root access, disables SELinux enforcement, and replaces key system libraries with hooked wrappers that intercept system calls. The rootkit establishes multiple layers of persistence, including installing recovery scripts and storing fallback payloads on the system partition.
**Financial Relevance:** 52/100 (high) [##########----------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1055 (Process Injection)

**IOCs:**
- filetype: enc.apk
- filetype: h.apk

**Detection Artifacts:**
- Android device with NoVoice malware: Monitor for suspicious app behavior, such as unusual network activity or system calls. Look for signs of root access, such as changes to system libraries or SELinux enforcement. [Endpoint]
- WhatsApp data theft: Monitor for suspicious communication between the device and WhatsApp servers. Look for signs of data exfiltration, such as unusual network activity or encrypted payloads. [Network]

[[PAGE_BREAK]]

## 18. [Routine Access Is Powering Modern Intrusions, a New Threat Report Finds](https://www.bleepingcomputer.com/news/security/routine-access-is-powering-modern-intrusions-a-new-threat-report-finds/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T14:05:15+00:00_

**Summary:** A new threat report finds that attackers are increasingly using legitimate access paths, such as remote access tools and user-driven actions, to gain access to organizations. This shift in behavior has led to a significant increase in successful intrusions.
**Technical Analysis:** Attackers use valid credentials, legitimate tools, and routine user-driven actions to gain access to organizations. They often abuse SSL VPNs, Remote Monitoring and Management (RMM) tools, and social engineering tactics to deceive users into executing malicious commands. Once access is established, attackers can move rapidly toward high-value systems without triggering alerts.
**Financial Relevance:** 36/100 (moderate) [#######-------------] | confidence=low
**Classification:** active_exploitation
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Unusual RMM activity: Monitor for unusual Remote Monitoring and Management (RMM) tool activity, such as unexpected installations or execution from user-writable directories. [Endpoint]
- Suspicious VPN sessions: Detect suspicious SSL VPN sessions that appear legitimate but may be used by attackers to gain access to organizations. [Network]

[[PAGE_BREAK]]

## 19. [FBI warns against using Chinese mobile apps due to privacy risks](https://www.bleepingcomputer.com/news/security/fbi-warns-against-using-chinese-mobile-apps-over-to-data-security-risks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T11:39:10+00:00_

**Summary:** The FBI warns against using Chinese mobile apps due to privacy risks, citing potential access to user data by the Chinese government.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** opinion_editorial

**Detection Artifacts:**
- Unusual data collection by mobile app: Monitor for unusual data collection activity by mobile apps, particularly those developed in China. Look for excessive data collection or transmission of sensitive information. [Endpoint]

[[PAGE_BREAK]]

## 20. [WhatsApp Alerts 200 Users After Fake iOS App Installed Spyware; Italian Firm Faces Action](https://thehackernews.com/2026/04/whatsapp-alerts-200-users-after-fake.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-02T09:51:00+00:00_

**Summary:** WhatsApp alerted 200 users who installed a fake iOS app with spyware, mostly in Italy.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** research
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Social engineering attempts: Look for unusual login attempts or phishing emails that try to trick users into installing malware. [Network]

[[PAGE_BREAK]]

## 21. [Apple Expands iOS 18.7.7 Update to More Devices to Block DarkSword Exploit](https://thehackernews.com/2026/04/apple-expands-ios-1877-update-to-more.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-02T07:09:00+00:00_

**Summary:** Apple expands iOS 18.7.7 update to protect against DarkSword exploit kit.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** patch_advisory

[[PAGE_BREAK]]

## 22. [CERT-UA Impersonation Campaign Spread AGEWHEEZE Malware to 1 Million Emails](https://thehackernews.com/2026/04/cert-ua-impersonation-campaign-spread.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T16:10:00+00:00_

**Summary:** CERT-UA was impersonated in a phishing campaign that distributed AGEWHEEZE malware to over 1 million emails.
**Technical Analysis:** The attackers sent emails posing as CERT-UA, containing a password-protected ZIP archive. The archive likely contained the AGEWHEEZE remote administration tool, which allows threat actors to gain unauthorized access to compromised systems.
**Financial Relevance:** 7/100 (low) [#-------------------] | confidence=low
**Classification:** malware_campaign
**Threat Actor:** UAC-0255

**Detection Artifacts:**
- Phishing email with password-protected ZIP archive: Monitor for emails from unknown senders containing password-protected ZIP archives, especially those claiming to be from CERT-UA. [Email]

[[PAGE_BREAK]]

## 23. [Microsoft Warns of WhatsApp-Delivered VBS Malware Hijacking Windows via UAC Bypass](https://thehackernews.com/2026/04/microsoft-warns-of-whatsapp-delivered.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T14:10:00+00:00_

**Summary:** Microsoft warns of WhatsApp-delivered VBS malware hijacking Windows via UAC bypass, starting in late February 2026.
**Technical Analysis:** The malware uses a multi-stage infection chain to establish persistence and enable remote access. It begins with a malicious Visual Basic Script (VBS) file delivered via WhatsApp messages. The script initiates the infection chain, which includes steps to bypass User Account Control (UAC) and ultimately gain elevated privileges.
**Financial Relevance:** 16/100 (low) [###-----------------] | confidence=low
**Classification:** malware_campaign

**Detection Artifacts:**
- WhatsApp-delivered VBS file execution: Monitor for suspicious Visual Basic Script (VBS) file executions, particularly those delivered via WhatsApp messages. [Endpoint]

[[PAGE_BREAK]]

## 24. [Block the Prompt, Not the Work: The End of "Doctor No"](https://thehackernews.com/2026/04/block-prompt-not-work-end-of-doctor-no.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:46:00+00:00_

**Summary:** The character 'Doctor No' in enterprise security departments, who only says 'No' to various tools and technologies, is being phased out as it's no longer seen as effective.
**Financial Relevance:** 4/100 (low) [#-------------------] | confidence=low
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 25. [Casbaneiro Phishing Targets Latin America and Europe Using Dynamic PDF Lures](https://thehackernews.com/2026/04/casbaneiro-phishing-targets-latin.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:36:00+00:00_

**Summary:** A multi-pronged phishing campaign is targeting Spanish-speaking users in organizations across Latin America and Europe, delivering Windows banking trojans like Casbaneiro (aka Metamorfo) via Horabot malware.
**Financial Relevance:** 44/100 (moderate) [#########-----------] | confidence=low
**Classification:** malware_campaign
**Threat Actor:** Augmented Marauder and Water Saci

**Detection Artifacts:**
- Phishing email with dynamic PDF lure: Monitor for emails with suspicious attachments or links, especially those containing PDF files. Investigate any emails with unusual sender addresses or domains. [Email]

[[PAGE_BREAK]]

## 26. [New Chrome Zero-Day CVE-2026-5281 Under Active Exploitation — Patch Released](https://thehackernews.com/2026/04/new-chrome-zero-day-cve-2026-5281-under.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T11:42:00+00:00_

**Summary:** Google released security updates for Chrome to address 21 vulnerabilities, including a zero-day flaw CVE-2026-5281 that has been exploited in the wild.
**Technical Analysis:** The vulnerability concerns a use-after-free bug in Dawn, an open-source and cross-platform implementation of the WebGPU standard. This type of bug occurs when memory is accessed after it has already been freed, potentially leading to arbitrary code execution.
**Financial Relevance:** 14/100 (low) [###-----------------] | confidence=low
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-5281

**Detection Artifacts:**
- Use-after-free bug detection: Monitor for use-after-free bugs in Dawn, an open-source and cross-platform implementation of the WebGPU standard. Look for suspicious memory access patterns or crashes related to this vulnerability. [Endpoint]

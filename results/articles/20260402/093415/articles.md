# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-04-02 07:34 UTC
**Window:** Last 24 hours
**Collected:** 25 items

## 1. [FBI Warns Chinese Mobile Apps Could Expose User Data to Cyberattacks](https://gbhackers.com/chinese-mobile-apps/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T07:30:38+00:00_

**Summary:** The FBI warns that Chinese mobile apps may expose user data to cyberattacks due to China's national security laws allowing government access. Apps request broad permissions, collect sensitive personal details, and can install backdoors.
**Technical Analysis:** Apps operating in China's digital infrastructure are subject to the country's national security laws, which allow government authorities to access user data stored by these platforms. This allows developers to collect and store sensitive information such as names, phone numbers, email addresses, physical addresses, and user IDs, not just for the user but also for individuals in their contact list.
**Classification:** active_exploitation

**IOCs:**
- domain: ic3.gov

**Detection Artifacts:**
- Unnecessary app permissions: Monitor and alert on apps requesting broad permissions during installation. [Endpoint]
- Data sharing settings: Regularly review and disable unnecessary data sharing settings in mobile apps. [Endpoint]

[[PAGE_BREAK]]

## 2. [New ZAP PTK Add-On Converts Browser Security Findings Into Native ZAP Alerts](https://gbhackers.com/new-zap-ptk-add-on-native-zap-alerts/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T07:28:03+00:00_

**Summary:** The OWASP Zed Attack Proxy (ZAP) has been upgraded with a new PTK add-on that converts browser security findings into native ZAP alerts. This addresses client-side vulnerabilities hidden in modern Single Page Applications (SPAs).
**Classification:** product_update
**Threat Actor:** PenTest, JavaScript, ZaProxy

[[PAGE_BREAK]]

## 3. [Cisco Smart Software Manager Flaw Allowed Arbitrary Command Execution](https://gbhackers.com/cisco-smart-software-manager-flaw/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:50:27+00:00_

**Summary:** Cisco has released a high-priority security advisory for a critical vulnerability (CVE-2026-20160) in its Smart Software Manager On-Prem platform, allowing unauthenticated remote attackers to execute arbitrary commands with root privileges.
**Technical Analysis:** The vulnerability stems from the unintentional exposure of an internal service within the SSM On-Prem environment. Threat actors can exploit this weakness by sending specially crafted requests directly to the exposed service's API, which does not require any prior authentication or user interaction.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-20160

**Detection Artifacts:**
- Unusual API requests to SSM On-Prem: Monitor for unusual API requests to the SSM On-Prem platform, particularly those that do not require prior authentication or user interaction. [Network]

[[PAGE_BREAK]]

## 4. [Critical PX4 Autopilot Vulnerability Let Attackers Gain Control of Drones](https://gbhackers.com/critical-px4-autopilot-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:46:42+00:00_

**Summary:** A critical vulnerability (CVE-2026-1579) in the PX4 Autopilot system allows attackers to gain control of drones used in various infrastructure sectors, including transportation, emergency services, and defense.
**Technical Analysis:** The vulnerability exists in how the software handles communication through the MAVLink interface. An attacker can bypass security checks by exploiting this weakness, execute arbitrary shell commands, and hijack the flight controller without needing a password or security key.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-1579

**Detection Artifacts:**
- Unusual MAVLink traffic: Monitor MAVLink communication for unusual patterns or unauthorized access attempts. [Network]
- Unauthorized shell command execution: Detect and block arbitrary shell command execution on drone flight controllers. [Endpoint]

[[PAGE_BREAK]]

## 5. [TA416 Broadens Europe Spy Campaign With Web Bugs and Malware](https://gbhackers.com/ta416-broadens-europe/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T06:43:17+00:00_

**Summary:** China-aligned threat actor TA416 has resumed large-scale espionage against European governments and Middle Eastern diplomatic targets, using web bug reconnaissance and evolving malware delivery chains to install a customized PlugX backdoor.
**Technical Analysis:** TA416 uses a combination of classic phishing and web bug tracking to profile potential victims before deploying malware. The group sends waves of emails with embedded tiny tracking pixels that leak IP address, user agent, and open time when the email is viewed. The malware delivery chains involve ZIP smuggling with LNK files or CSPROJ downloaders to drop a signed executable, a loader DLL, and an encrypted payload that ultimately injects PlugX into memory.
**Classification:** active_exploitation
**Threat Actor:** Mustang Panda, UNK_SteadySplit, SharePoint, DarkPeony

**Detection Artifacts:**
- TA416 phishing email detection: Monitor for emails with embedded tracking pixels or suspicious URLs, especially those targeting government entities and diplomatic missions. [Email]
- TA416 malware delivery chain detection: Monitor for ZIP smuggling with LNK files or CSPROJ downloaders, as well as suspicious activity involving signed executables and loader DLLs. [Network]

[[PAGE_BREAK]]

## 6. [WhatsApp Attack Chain Delivers VBS, Cloud Payloads, MSI Backdoor](https://gbhackers.com/whatsapp-attack-chain/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T05:53:41+00:00_

**Summary:** A new WhatsApp malware campaign delivers VBS files to Windows users, enabling persistent remote access through unsigned MSI installers. The attackers use living-off-the-land binaries (LOLBins) and reputable cloud services to host droppers and command-and-control resources.
**Technical Analysis:** The attack chain starts with a malicious VBS attachment delivered via WhatsApp message. When opened on Windows, the script creates hidden folders under C:\ProgramData and copies legitimate Windows tools into these locations, renaming them to misleading filenames. The attackers then use these renamed tools to retrieve secondary VBS payloads from trusted cloud infrastructure, including AWS S3, Tencent Cloud, and Backblaze B2. The malware repeatedly attempts to launch cmd.exe with administrative rights and modifies registry keys under HKLM\Software\Microsoft\Win to suppress UAC prompts and allow silent elevation.
**Classification:** active_exploitation
**Threat Actor:** OriginalFileName, ConsentPromptBehaviorAdmin, WinRAR, LinkPoint, AnyDesk
**MITRE Techniques:** T1547.001 (Registry Run Keys / Startup Folder), T1027 (Obfuscated Files or Information)

**IOCs:**
- registry_key: HKLM\Software\Microsoft\Win
- registry_key: HKLM\Software\Microsoft\Win and detect repeated UAC tampering as potential compromise indicators
- filetype: curl.exe
- filetype: bitsadmin.exe
- filetype: netapi.dll
- filetype: sc.exe
- filetype: auxs.vbs
- filetype: 2009.vbs
- filetype: cmd.exe

**Detection Artifacts:**
- Renamed Windows utilities executed with atypical flags: Monitor for renamed or hidden Windows utilities executed with unusual command-line arguments. [Endpoint]
- Repeated UAC tampering: Detect repeated attempts to launch cmd.exe with administrative rights and modify registry keys under HKLM\Software\Microsoft\Win. [Endpoint]

[[PAGE_BREAK]]

## 7. [Cisco Warns of Critical IMC Vulnerability Enabling Authentication Bypass](https://gbhackers.com/cisco-warns-of-critical-imc-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T05:26:45+00:00_

**Summary:** Cisco has published an urgent security advisory for CVE-2026-20093, a critical authentication bypass vulnerability affecting its Integrated Management Controller (IMC) software. This flaw enables unauthenticated remote attackers to overwrite administrative passwords and gain full control over vulnerable Cisco servers.
**Technical Analysis:** The core of this vulnerability is caused by the management software failing to properly handle and process user password change requests. Threat actors can easily exploit this critical weakness by sending a maliciously crafted HTTP request directly to the management interface of a vulnerable device.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-20093

**Detection Artifacts:**
- Unauthenticated HTTP requests to IMC management interface: Monitor for unauthenticated HTTP requests to the IMC management interface, particularly those attempting to change administrative passwords. [Network]
- Suspicious password changes in IMC logs: Monitor IMC logs for suspicious password changes, especially if they occur without user interaction or authentication. [Endpoint]

[[PAGE_BREAK]]

## 8. [Remcos RAT Attack Uses Obfuscated Scripts, Trusted Windows Tools](https://gbhackers.com/remcos-rat-attack/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T05:24:06+00:00_

**Summary:** Remcos RAT operators are using obfuscated scripts and trusted Windows binaries to deliver a stealthy, largely fileless infection chain that runs almost entirely in memory and evades traditional defenses.
**Technical Analysis:** The attack starts with a phishing email carrying a ZIP archive containing an obfuscated JavaScript file. The script creates key ActiveX objects for command execution, HTTP communications, and local file operations, then reaches out to download the next-stage PowerShell payload from a malicious URL. The payload is launched with execution-policy bypass flags, ensuring that even hardened PowerShell configurations cannot easily block the script.
**Classification:** active_exploitation
**Threat Actor:** JavaScript, FileSystemObject, PowerShell, FromBase64S, FromBase64String, ScriptBlock, UltraAV
**MITRE Techniques:** T1059.001 (PowerShell), T1059.006 (Python), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 192.3.27.141 (scope=public; details=port 8087; 8087, with continuous send/receive operations indicating active C2 communication rather)
- hash: 75b7ed9f524cdb1c6f044864c4d3353c
- hash: a739d0c4821d2bc1b8a226a5d8846c28
- hash: a5c70d896526146238a15a93dfdb2f97
- hash: d79dbfab8af7a6f19b6abf934a90c1b7
- hash: 957b2710fef66141707064c76f1dd1a9
- hash: 508c092eaf1c1a178195aadfa1b7ecae
- hash: 0a9728de22d85c6a2b375924bfb643dc
- filetype: specification.zip
- filetype: specification.js
- filetype: alternate.dll
- filetype: cqeqpvzeia.exe

**Detection Artifacts:**
- Obfuscated script activity: Monitor for suspicious scripts and encoded blobs in network traffic. [Network]
- Encoded payload patterns: Look for encoded payloads and Base64 strings in endpoint logs and memory. [Endpoint]

[[PAGE_BREAK]]

## 9. [Symantec DLP Agent Flaw Exposed Systems to Privilege Escalation Attacks](https://gbhackers.com/symantec-dlp-agent-flaw/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-02T05:02:39+00:00_

**Summary:** A high-severity vulnerability (CVE-2026-3991) in Symantec DLP Agent for Windows allows low-privileged attackers to escalate privileges to SYSTEM, potentially leading to deep compromise. The flaw requires a basic foothold on the target computer.
**Technical Analysis:** The vulnerability originates from a hardcoded file path pointing to an internal build directory in the OpenSSL library, which is compiled and integrated into the Symantec DLP Agent software. An attacker can supply a custom OpenSSL configuration file that the privileged process will consume, leading to the loading of a malicious dynamic-link library (DLL). The DLL executes with SYSTEM rights, granting the attacker total system control.
**Classification:** vulnerability
**Threat Actor:** OpenSSL, InfoGuard, VontuDev
**Vulnerabilities:** CVE-2026-3991

**IOCs:**
- filetype: edpa.exe

**Detection Artifacts:**
- Suspicious OpenSSL configuration file loading: Monitor network traffic for suspicious OpenSSL configuration file loading, particularly from non-existent paths. [Network]
- Malicious DLL loading: Monitor endpoint logs for suspicious DLL loading, particularly in the context of the Symantec DLP Agent process. [Endpoint]

[[PAGE_BREAK]]

## 10. [Ethereum-Based EtherRAT, EtherHiding Power Stealthy Malware Campaigns](https://gbhackers.com/ethereum-based-etherrat/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-04-01T13:05:07+00:00_

**Summary:** Hackers are using the Ethereum blockchain to hide and control a Node.js backdoor called EtherRAT, which lets attackers run arbitrary commands, harvest credentials and cryptocurrency wallets, and perform deep host fingerprinting.
**Technical Analysis:** EtherRAT is a multi-stage Node.js loader that decrypts an encrypted stager from "aeJ8aMT9ogQtKEb.dat" using AES-256-CBC. The first stage executes the next script in memory with Node's internal module._compile(), keeping payloads largely off disk in early stages. Stage 2 decrypts and launches the EtherRAT payload stored in "2htgIPQLUYA3aWq.cfg", writes the obfuscated implant as "TLHA1IlxoF.bin", and executes it via child_process.spawn().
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
- Node.js malware execution via child_process.spawn(): Monitor for suspicious Node.js process creation and execution, particularly if it involves child_process.spawn(). [Endpoint]
- Obfuscated implant execution via conhost.exe: Monitor for suspicious conhost.exe process creation and execution, particularly if it involves an obfuscated implant. [Endpoint]

[[PAGE_BREAK]]

## 11. [New CrystalRAT malware adds RAT, stealer and prankware features](https://www.bleepingcomputer.com/news/security/new-crystalrat-malware-adds-rat-stealer-and-prankware-features/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T23:17:09+00:00_

**Summary:** A new malware-as-a-service called CrystalRAT offers remote access, data theft, keylogging, and prankware features. It emerged in January with a tiered subscription model and has been promoted on Telegram and YouTube.
**Technical Analysis:** CrystalRAT uses a WebSocket connection to communicate with its command-and-control server, sending information about the infected host for profiling and infection tracking. The malware generates payloads that are zlib-compressed and encrypted with ChaCha20 symmetric stream cipher. It targets Chromium-based browsers via ChromeElevator tool and collects data from desktop apps such as Steam, Discord, and Telegram.
**Classification:** malware_campaign
**Threat Actor:** CrystalRAT, YouTube, WebRAT, ChaCha20, WebSocket, ChromeElevator

**Detection Artifacts:**
- General threat activity detection: Monitor for suspicious activity related to ChromeElevator tool and other desktop apps targeted by CrystalRAT's infostealer component. [Endpoint]
- CrystalX RAT WebSocket connection: Detect WebSocket connections to command-and-control servers associated with CrystalRAT. [Network]

[[PAGE_BREAK]]

## 12. [Apple expands iOS 18 updates to more iPhones to block DarkSword attacks](https://www.bleepingcomputer.com/news/security/apple-expands-ios-18-updates-to-more-iphones-to-block-darksword-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T21:50:49+00:00_

**Summary:** Apple expands iOS 18 updates to more iPhones to block DarkSword attacks, a highly targeted exploit kit used by various threat actors.
**Technical Analysis:** The DarkSword exploit kit targets six vulnerabilities in iOS 18, allowing attackers to execute code and steal data. The kit uses JavaScript infostealers, backdoors, and malware families to compromise devices.
**Classification:** active_exploitation
**Threat Actor:** DarkSword, JavaScript, GhostKnife, GhostSaber
**Vulnerabilities:** CVE-2025-31277, CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, CVE-2025-43520

**Detection Artifacts:**
- iOS exploit kit detection: Detect network traffic related to the DarkSword exploit kit, including communication with command and control servers. [Network]
- Infostealer detection: Monitor for suspicious activity on endpoints, including execution of JavaScript infostealers and backdoors. [Endpoint]

[[PAGE_BREAK]]

## 13. [Hackers exploit TrueConf zero-day to push malicious software updates](https://www.bleepingcomputer.com/news/security/hackers-exploit-trueconf-zero-day-to-push-malicious-software-updates/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T21:35:47+00:00_

**Summary:** Hackers are exploiting a zero-day vulnerability in TrueConf video conferencing servers to push malicious software updates. Over 100,000 organizations use TrueConf, including government agencies, military forces, and oil and gas corporations.
**Technical Analysis:** The flaw is due to a missing integrity check in the update mechanism, allowing attackers to replace legitimate updates with malicious ones. The client trusts the server-provided update without proper validation, enabling the delivery and execution of arbitrary executables under the guise of a legitimate TrueConf update.
**Classification:** active_exploitation
**Threat Actor:** TrueChaos, IoCs, AppData
**Vulnerabilities:** CVE-2026-3502

**IOCs:**
- filetype: iscicpl.exe
- filetype: poweriso.exe
- filetype: 7z-x64.dll
- filetype: iscsiexe.dll

**Detection Artifacts:**
- DLL sideloading detection: Monitor for suspicious DLL loading and execution, particularly if it involves reconnaissance tools or privilege escalation techniques. [Endpoint]
- Privilege escalation detection: Monitor for UAC bypass attempts via iscicpl.exe and other suspicious activity that may indicate privilege escalation. [Endpoint]

[[PAGE_BREAK]]

## 14. [New EvilTokens service fuels Microsoft device code phishing attacks](https://www.bleepingcomputer.com/news/security/new-eviltokens-service-fuels-microsoft-device-code-phishing-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T19:42:25+00:00_

**Summary:** A new malicious kit called EvilTokens integrates device code phishing capabilities to hijack Microsoft accounts and enable business email compromise attacks.
**Technical Analysis:** EvilTokens uses the OAuth 2.0 device authorization flow to trick victims into authorizing a malicious device, granting attackers access to victim accounts. The attack involves sending phishing emails with links or QR codes that lead to a phishing page impersonating a trusted service. The attacker then requests a device code using a legitimate Microsoft application and tricks the victim into authenticating to the legitimate Microsoft URL.
**Classification:** research
**Threat Actor:** UNK_AcademicFlare, EvilTokens, ShinyHunters, DocuSign, SharePoint

**Detection Artifacts:**
- Device Code Phishing Detection: Monitor for suspicious device code requests and authentication attempts to legitimate Microsoft URLs. [Network]
- Phishing Page Impersonation Detection: Look for indicators of phishing page impersonation, such as unusual login pages or verification codes. [Endpoint]

[[PAGE_BREAK]]

## 15. ['NoVoice' Android malware on Google Play infected 2.3 million devices](https://www.bleepingcomputer.com/news/security/novoice-android-malware-on-google-play-infected-23-million-devices/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T18:07:21+00:00_

**Summary:** A new Android malware named NoVoice was found on Google Play, infecting over 2.3 million devices. The malware exploits old Android vulnerabilities to obtain root access and steal sensitive data from WhatsApp.
**Technical Analysis:** The NoVoice malware uses steganography to hide an encrypted payload within a PNG image file. Once launched, it attempts to obtain root access by exploiting old Android vulnerabilities that were patched between 2016 and 2021. The malware then contacts a command-and-control server to collect device information and download device-specific exploits designed to root the victim system.
**Classification:** malware_campaign
**Threat Actor:** NoVoice, McAfee
**MITRE Techniques:** T1210 (Exploitation of Remote Services), T1055 (Process Injection)

**IOCs:**
- filetype: enc.apk
- filetype: h.apk

**Detection Artifacts:**
- Android malware infection via Google Play: Monitor for suspicious app installations, especially those from untrusted sources. Look for signs of root access or system library modifications. [Endpoint]
- WhatsApp data theft via NoVoice malware: Monitor for unusual network activity related to WhatsApp communication. Investigate any suspicious data exfiltration to command-and-control servers. [Network]

[[PAGE_BREAK]]

## 16. [Routine Access Is Powering Modern Intrusions, a New Threat Report Finds](https://www.bleepingcomputer.com/news/security/routine-access-is-powering-modern-intrusions-a-new-threat-report-finds/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T14:05:15+00:00_

**Summary:** A new threat report finds that attackers are increasingly using legitimate access paths, such as remote access tools and user-driven actions, to gain access to organizations. This shift in attacker behavior has resulted in a significant increase in successful intrusions.
**Technical Analysis:** Attackers are exploiting the trust inherent in remote access tools and user-driven actions to gain access to organizations. They use valid credentials, legitimate tools, and routine user-driven actions to bypass security controls and move undetected within the network.
**Classification:** active_exploitation
**Threat Actor:** ScreenConnect, ClickFix, WebSocket
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Abuse of Remote Access Tools: Monitor remote access tool usage and detect suspicious activity, such as unauthorized installations or execution from user-writable directories. [Endpoint]
- Social Engineering Detection: Detect and block fake CAPTCHA and ClickFix-style campaigns, which may involve phishing or other social engineering tactics. [Network]

[[PAGE_BREAK]]

## 17. [FBI warns against using Chinese mobile apps due to privacy risks](https://www.bleepingcomputer.com/news/security/fbi-warns-against-using-chinese-mobile-apps-over-to-data-security-risks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T11:39:10+00:00_

**Summary:** The FBI warns Americans against using Chinese-developed mobile apps due to privacy risks, citing potential access to user data by the Chinese government.
**Classification:** opinion_editorial
**Threat Actor:** ByteDance

**Detection Artifacts:**
- Unusual data collection by mobile app: Monitor mobile app activity for unusual data collection patterns, such as collecting user data without explicit permission or collecting extensive information with default permissions. [Endpoint]

[[PAGE_BREAK]]

## 18. [Google fixes fourth Chrome zero-day exploited in attacks in 2026](https://www.bleepingcomputer.com/news/security/google-fixes-fourth-chrome-zero-day-exploited-in-attacks-in-2026/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-04-01T10:25:36+00:00_

**Summary:** Google has released emergency updates to fix a fourth Chrome zero-day vulnerability exploited in attacks since the start of the year. The vulnerability affects users in the Stable Desktop channel on Windows, macOS, and Linux.
**Technical Analysis:** The vulnerability stems from a use-after-free weakness in Dawn, the underlying cross-platform implementation of the WebGPU standard used by the Chromium project. Attackers can exploit this security flaw to trigger web browser crashes, data corruption, rendering issues, or other abnormal behavior.
**Classification:** vulnerability
**Threat Actor:** WebGPU, JavaScript, WebAssembly
**Vulnerabilities:** CVE-2026-5281, CVE-2026-2441, CVE-2026-3909, CVE-2026-3910

**Detection Artifacts:**
- Abnormal Browser Behavior: Monitor for unusual browser crashes, data corruption, or rendering issues that may indicate exploitation of the relevant CVE vulnerability. [Endpoint]

[[PAGE_BREAK]]

## 19. [CERT-UA Impersonation Campaign Spread AGEWHEEZE Malware to 1 Million Emails](https://thehackernews.com/2026/04/cert-ua-impersonation-campaign-spread.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T16:10:00+00:00_

**Summary:** CERT-UA was impersonated in a phishing campaign that distributed AGEWHEEZE malware to over 1 million emails.
**Technical Analysis:** The attackers sent emails posing as CERT-UA, containing a password-protected ZIP archive. The archive likely contained the AGEWHEEZE remote administration tool, which would allow the attackers to gain unauthorized access to compromised systems.
**Classification:** malware_campaign
**Threat Actor:** UAC-0255

**Detection Artifacts:**
- Suspicious password-protected ZIP archive: Monitor for password-protected ZIP archives being executed on endpoints, especially in the context of phishing emails. [Endpoint]
- Unusual email activity from CERT-UA impersonation: Monitor for unusual email activity from addresses claiming to be CERT-UA, especially if they contain password-protected ZIP archives. [Email]

[[PAGE_BREAK]]

## 20. [Microsoft Warns of WhatsApp-Delivered VBS Malware Hijacking Windows via UAC Bypass](https://thehackernews.com/2026/04/microsoft-warns-of-whatsapp-delivered.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T14:10:00+00:00_

**Summary:** Microsoft warns of a new campaign using WhatsApp messages to deliver VBS malware that bypasses Windows UAC, initiating a multi-stage infection chain.
**Technical Analysis:** The attackers send malicious VBS files via WhatsApp, which are then executed by the user. The script initiates a UAC bypass, allowing it to establish persistence and enable remote access through a multi-stage infection chain.
**Classification:** active_exploitation

**Detection Artifacts:**
- WhatsApp-delivered VBS malware execution: Monitor for suspicious VBS file execution, especially if initiated by a user through WhatsApp. [Endpoint]
- UAC bypass detection: Detect and block UAC bypass attempts to prevent malware persistence and remote access. [Endpoint]

[[PAGE_BREAK]]

## 21. [Block the Prompt, Not the Work: The End of "Doctor No"](https://thehackernews.com/2026/04/block-prompt-not-work-end-of-doctor-no.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:46:00+00:00_

**Summary:** The 'Doctor No' character in enterprise security departments, who rejects new tools and features without justification, is being phased out as organizations prioritize innovation and flexibility.
**Classification:** opinion_editorial
**Threat Actor:** ChatGPT, DeepSeek

[[PAGE_BREAK]]

## 22. [Casbaneiro Phishing Targets Latin America and Europe Using Dynamic PDF Lures](https://thehackernews.com/2026/04/casbaneiro-phishing-targets-latin.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T12:36:00+00:00_

**Summary:** A phishing campaign, attributed to the Augmented Marauder and Water Saci cybercrime groups, targets Spanish-speaking users in Latin America and Europe with Windows banking trojans like Casbaneiro.
**Classification:** malware_campaign
**Threat Actor:** Augmented Marauder, Water Saci

**Detection Artifacts:**
- Dynamic PDF lure detection: Monitor for emails with dynamic PDF attachments, especially those targeting Spanish-speaking users in Latin America and Europe. [Email]

[[PAGE_BREAK]]

## 23. [New Chrome Zero-Day CVE-2026-5281 Under Active Exploitation — Patch Released](https://thehackernews.com/2026/04/new-chrome-zero-day-cve-2026-5281-under.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T11:42:00+00:00_

**Summary:** Google released security updates for Chrome to address 21 vulnerabilities, including a zero-day flaw CVE-2026-5281 that has been exploited in the wild.
**Technical Analysis:** The vulnerability concerns a use-after-free bug in Dawn, an open-source and cross-platform implementation of the WebGPU standard. This type of bug occurs when memory is accessed after it has already been freed, potentially allowing attackers to execute arbitrary code.
**Classification:** active_exploitation
**Threat Actor:** WebGPU
**Vulnerabilities:** CVE-2026-5281

**Detection Artifacts:**
- Use After Free Detection: Monitor for crashes or unexpected behavior in affected platform processes, particularly those related to Dawn. Investigate memory access patterns and look for signs of use-after-free bugs. [Endpoint]

[[PAGE_BREAK]]

## 24. [3 Reasons Attackers Are Using Your Trusted Tools Against You (And Why You Don’t See It Coming)](https://thehackernews.com/2026/04/3-reasons-attackers-are-using-your.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T10:58:00+00:00_

**Summary:** Attackers are increasingly using trusted tools and native binaries within an organization's environment to move laterally, escalate privileges, and persist undetected.
**Classification:** active_exploitation

**Detection Artifacts:**
- Unusual admin utility usage: Monitor for unusual usage of admin utilities, such as PowerShell or Command Prompt, and investigate any suspicious activity. [Endpoint]

[[PAGE_BREAK]]

## 25. [Google Attributes Axios npm Supply Chain Attack to North Korean Group UNC1069](https://thehackernews.com/2026/04/google-attributes-axios-npm-supply.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-04-01T07:44:00+00:00_

**Summary:** Google attributes Axios npm supply chain attack to North Korean group UNC1069.
**Classification:** active_exploitation
**Threat Actor:** UNC1069, Korean

**Detection Artifacts:**
- npm package compromise detection: Monitor npm package downloads and look for suspicious activity, such as unusual login attempts or unauthorized access to sensitive packages. [Network]

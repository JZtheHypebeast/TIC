# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-19 11:52 UTC
**Window:** Last 24 hours
**Collected:** 29 items

## 1. [Pyronut Package Backdoors Telegram Bots With RCE](https://gbhackers.com/pyronut-package/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T10:07:41+00:00_

**Summary:** A malicious Python package called 'pyronut' was uploaded to PyPI, impersonating a popular Telegram API framework. It backdoors Telegram bots and userbots, allowing attackers to execute code remotely.
**Technical Analysis:** The payload runs at client startup, silently importing a hidden module every time a Telegram client starts. The attacker's own accounts are excluded from the backdoor. For other users, two hidden message handlers listen for specific commands from attacker-controlled accounts, improving operational security and reducing obvious traces.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: client.start
- filetype: start.py
- filetype: secret.py
- domain: pyrogram.client
- domain: subprocess.run
- domain: requirements.txt
- domain: pyproject.toml

[[PAGE_BREAK]]

## 2. [OpenWebUI Servers Targeted in Attacks Using AI Payloads to Steal Data](https://gbhackers.com/openwebui-servers-targeted/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T09:59:23+00:00_

**Summary:** OpenWebUI servers are being targeted by attackers using AI-generated payloads to steal data, with over 17,000 instances globally exposed due to misconfigurations.
**Technical Analysis:** Attackers exploited internet-exposed systems that retained administrative privileges, allowing them to inject an AI-generated Python script to download cryptominers and infostealers. The payload featured heavily obfuscated code using PyObfuscator (pyklump) with 64 recursive layers of Base64 compression, and utilized a targeted Discord webhook for command and control operations.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- filetype: extensions.json
- filetype: application-ref.jar

[[PAGE_BREAK]]

## 3. [Horabot Returns in Mexico, Spreading via Phishing and Email Worm Attacks](https://gbhackers.com/horabot-returns-in-mexico/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T09:42:37+00:00_

**Summary:** Horabot, a Latin American banking trojan, has resurfaced in Mexico with a complex multi-stage kill chain that blends phishing and email worm attacks to deliver the Delphi banking trojan. The campaign targets Spanish-speaking users in Latin America.
**Technical Analysis:** The infection starts with a fake CAPTCHA page hosted on attacker infrastructure that instructs victims to open the Run dialog and execute a supplied mshta command pointing to a remote HTA file. The HTA behaves as a small loader, displaying a blank window while pulling external JavaScript that dynamically injects a VBScript reference into the page header. Subsequent VBScript stages become increasingly complex, implementing heavy obfuscation, custom string decoders, anti-VM checks, basic anti-Avast logic, host profiling, and data exfiltration to a command-and-control server.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- url: https://evs.grupotuis[
- domain: evs.grupotuis

[[PAGE_BREAK]]

## 4. [CISA Adds Exploited Zimbra Collaboration Suite Flaw to Warning List](https://gbhackers.com/cisa-adds-exploited-zimbra-collaboration-suite-flaw/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T08:35:12+00:00_

**Summary:** CISA adds a critical vulnerability in the Zimbra Collaboration Suite (ZCS) to its Known Exploited Vulnerabilities (KEV) catalog. The flaw allows attackers to access sensitive emails and hijack user sessions.
**Technical Analysis:** The vulnerability involves a stored Cross-Site Scripting (XSS) issue within the Zimbra Classic UI, allowing attackers to bypass standard input filters by abusing Cascading Style Sheets (CSS) @import directives embedded in HTML emails. This enables malicious scripts to execute within the context of the target's current session.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 5. [Open VSX Extension Delivers RAT and Stealer via GitHub Downloader](https://gbhackers.com/open-vsx-extension/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T08:06:08+00:00_

**Summary:** An Open VSX extension used by thousands of developers has been caught silently pulling a full-featured remote access trojan and infostealer from GitHub. The extension's version history shows an irregular pattern, suggesting a compromised publisher account or stolen release token.
**Technical Analysis:** The malicious extension uses a GitHub-hosted downloader to fetch a second-stage payload from the BlokTrooper/extension repository. The payload is a compact attack framework that fans out into four parallel modules: a Socket.IO-based RAT, a browser and crypto wallet stealer, a file exfiltration component, and a clipboard surveillance routine.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- url: http://195[
- ip: 195.201.104.53 (scope=public; details=with active ports 6931, 6936, and 6939)
- domain: open-vsx.org
- domain: raw.githubusercontent.com
- filetype: node.js
- domain: socket.io
- domain: fd.onlyonceplease

[[PAGE_BREAK]]

## 6. [Iran-Linked Botnet Exposed After Open Directory Leak Reveals 15-Node Relay Network](https://gbhackers.com/iran-linked-botnet/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T07:10:38+00:00_

**Summary:** A misconfigured open directory on an Iranian server exposed a live censorship-bypass relay and SSH-based botnet operation, revealing a 15-node network across Iran and Finland.
**Technical Analysis:** The botnet uses commodity tools and sloppy operational security to stitch together a 15-node network. The Paqet tunnel client is used for KCP-based traffic forwarding, while MHDDOS and custom SYN/UDP flood tools are used for DDoS attacks. The botnet source files are hosted on the open directory, which also contains bash history revealing three phases of activity: initial tunnel deployment, DDoS tooling, and botnet build-out.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- ip: 185.221.239.162 (scope=public; details=hosted by Iranian ISP Dade Samane Fanava Company (PJS), contained)
- ip: 212.74.39.128 (scope=public; details=Shared TLS certificate)
- ip: 65.109.187.102 (scope=public; details=), with control traffic on port 9999)
- ip: 5.42.223.60 (scope=public; details=30120 and a web host at)
- ip: 194.147.222.151 (scope=public; details=(ports 80/443))
- ip: 65.109.184.58 (scope=public; details=Shared TLS certificate)
- ip: 65.109.196.138 (scope=public; details=Shared TLS certificate)
- ip: 65.109.204.0 (scope=public; details=Shared TLS certificate)

[[PAGE_BREAK]]

## 7. [Aura Confirms Data Breach Exposing 900,000 Customer Records](https://gbhackers.com/aura-confirms-data-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T06:40:24+00:00_

**Summary:** Aura confirms a data breach exposing approximately 900,000 customer records following a targeted social engineering attack.
**Technical Analysis:** The attacker used a targeted phone phishing attack to manipulate an Aura employee into granting unauthorized access to the employee's account. The threat actor maintained access for approximately one hour before security teams detected the anomaly and terminated the compromised session.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 8. [WaterPlum Unleashes “StoatWaffle” Malware in VSCode Supply Chain Attack](https://gbhackers.com/stoatwaffle-malware/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T06:30:18+00:00_

**Summary:** WaterPlum, a North Korea-linked threat group, has introduced 'StoatWaffle' malware in a VSCode supply chain attack, targeting developers with blockchain projects.
**Technical Analysis:** The attack begins with a malicious repository disguised as a legitimate project. The attackers include a hidden .vscode directory containing a specially crafted tasks.json file that abuses the 'runOn' configuration to execute a predefined task automatically when a victim opens and trusts the repository in VSCode. The malware then downloads payload data from a Vercel-hosted web application, executed via cmd.exe, which acts as a simple downloader retrieving a secondary script named vscode-bootstrap.cmd.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- filetype: tasks.json
- filetype: node.js
- domain: env.npl
- filetype: package.json
- filetype: cmd.exe
- domain: vscode-bootstrap.cmd
- filetype: extensions.json

[[PAGE_BREAK]]

## 9. [ScreenConnect Flaw Lets Hackers Steal Machine Keys and Hijack Sessions](https://gbhackers.com/screenconnect-flaw-hackers-steal-machine-keys/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T06:25:04+00:00_

**Summary:** ConnectWise has released a critical security update for its ScreenConnect remote desktop software to address a severe vulnerability that allows attackers to hijack user sessions.
**Technical Analysis:** The vulnerability, tracked under CVE-2026-3564, stems from improper verification of cryptographic signatures within the software architecture. This allows unauthorized threat actors to extract sensitive machine keys and misuse them to forge session authentication, granting them unauthorized access to connected endpoints and compromising confidential data.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 10. [SnappyClient Implant Blends Remote Access, Data Theft, and Stealth Evasion](https://gbhackers.com/snappyclient-implant/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T05:50:08+00:00_

**Summary:** SnappyClient is a powerful C2 implant that blends remote access, credential theft, and stealthy evasion into a single framework targeting Windows systems and cryptocurrency users.
**Technical Analysis:** SnappyClient uses multiple evasion layers to resist detection and maintain persistence on infected endpoints. It hooks LoadLibraryExW to detect when amsi.dll is loaded, then patches AmsiScanBuffer and AmsiScanString to return AMSI_RESULT_CLEAN, effectively disabling script-content scanning by the Antimalware Scan Interface. The malware relies on Heaven's Gate and direct system calls from a 64-bit mapped copy of ntdll to bypass user-mode hooks typically placed by EDR solutions.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- hash: 61e103db36ebb57770443d9249b5024ee0ae4c54d17fe10c1d44e87e2fc5ee99
- hash: 23e2a0c25c95eebe1a593b27ac1b81a73b23ddad7617b3b11c69a89c3d49812e
- hash: 00019221fb0b61b769d4168664f11c1258e4d61659bd3ffecb126eaf92dbfe2f
- hash: 6e360fca0b1e3021908f8de271d80620d634600955fefc9fd0af40557cd517d7
- hash: 64a2609d6707a2ebfe5b40f5227d0f9b85911b752cd04f830d1bbc8aa6bec2c8
- filetype: amsi.dll

[[PAGE_BREAK]]

## 11. [CISA urges US orgs to secure Microsoft Intune systems after Stryker breach](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T11:02:27+00:00_

**Summary:** CISA warns US organizations to secure Microsoft Intune systems after a cyberattack exploited it to wipe Stryker's systems, urging them to harden endpoint management system configurations.
**Technical Analysis:** The attackers used a new Global Administrator account created after compromising an administrator account to execute the built-in wipe command in Microsoft's Intune cloud-based endpoint management tool. This highlights the importance of implementing least-privilege approach for admin roles and enforcing MFA and privileged-access hygiene.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 12. [New ‘Perseus’ Android malware checks user notes for secrets](https://www.bleepingcomputer.com/news/security/new-perseus-android-malware-checks-user-notes-for-secrets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:13:23+00:00_

**Summary:** A new Android malware called Perseus is checking user-curated notes to steal sensitive information, like passwords, recovery phrases, or financial data. It allows complete device takeover, screenshot capturing, and overlay attacks.
**Technical Analysis:** Perseus abuses Android Accessibility Services to give operators full remote control over the infected devices. It captures screenshots continuously, streams them to the operator, and enables a black screen overlay to hide activity from the victim. The malware also simulates taps, swipes, text input, long presses, and other UI navigation actions.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 13. [Critical Microsoft SharePoint flaw now exploited in attacks](https://www.bleepingcomputer.com/news/microsoft/critical-microsoft-sharepoint-flaw-now-exploited-in-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:06:38+00:00_

**Summary:** A critical Microsoft SharePoint vulnerability (CVE-2026-20963) patched in January is now being exploited in attacks, allowing unauthenticated attackers to achieve remote code execution on unpatched servers.
**Technical Analysis:** The vulnerability exploits a deserialization of untrusted data weakness, enabling threat actors to write arbitrary code and inject it into the SharePoint Server. This allows for low-complexity attacks that can execute malicious code remotely without requiring privileges.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 14. [Aura confirms data breach exposing 900,000 marketing contacts](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T22:56:50+00:00_

**Summary:** Aura, a consumer digital safety firm, has confirmed a data breach exposing nearly 900,000 marketing contacts' names and email addresses. The incident was caused by a voice phishing attack targeting an employee.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 15. [CISA orders feds to patch Zimbra XSS flaw exploited in attacks](https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-patch-zimbra-xss-flaw-exploited-in-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T19:57:13+00:00_

**Summary:** CISA orders US government agencies to patch Zimbra XSS flaw exploited in attacks, urging all organizations to do the same.
**Technical Analysis:** The vulnerability stems from a stored cross-site scripting (XSS) weakness in the Classic UI that remote unauthenticated attackers can exploit by abusing Cascading Style Sheets (CSS) @import directives in email HTML. This allows attackers to execute arbitrary JavaScript via malicious HTML-based emails, potentially allowing them to hijack user sessions and steal sensitive data within the compromised Zimbra environment.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 16. [ConnectWise patches new flaw allowing ScreenConnect hijacking](https://www.bleepingcomputer.com/news/security/connectwise-patches-new-flaw-allowing-screenconnect-hijacking/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T18:10:35+00:00_

**Summary:** ConnectWise has patched a cryptographic signature verification vulnerability in ScreenConnect that could lead to unauthorized access and privilege escalation. The flaw affects versions before 26.1 and has been assigned CVE-2026-3564 with a critical severity score.
**Technical Analysis:** The vulnerability allows an attacker to extract and use the ASP.NET machine keys for unauthorized session authentication, potentially leading to unauthorized access and actions within ScreenConnect. This is achieved by exploiting the weakness in cryptographic signature verification, which can be used to generate or modify protected values accepted as valid by the instance.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: asp.net

[[PAGE_BREAK]]

## 17. [Ransomware gang exploits Cisco flaw in zero-day attacks since January](https://www.bleepingcomputer.com/news/security/interlock-ransomware-exploited-secure-fmc-flaw-in-zero-day-attacks-since-january/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T16:53:42+00:00_

**Summary:** The Interlock ransomware gang has been exploiting a maximum severity remote code execution (RCE) vulnerability in Cisco's Secure Firewall Management Center (FMC) software since late January.
**Technical Analysis:** The vulnerability allows unauthenticated attackers to remotely execute arbitrary Java code as root on unpatched devices. This is achieved through the exploitation of a web interface flaw, which enables attackers to bypass authentication and gain elevated privileges.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 18. [Marquis: Ransomware gang stole data of 672K people in cyberattack](https://www.bleepingcomputer.com/news/security/marquis-ransomware-gang-stole-data-of-672-000-people-in-2025-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T15:32:39+00:00_

**Summary:** Marquis, a Texas-based financial services provider, suffered a ransomware attack in August 2025 that compromised the data of over 670,000 individuals and disrupted operations at 74 banks across the United States.
**Technical Analysis:** The attackers breached Marquis's network by compromising a SonicWall firewall. They then stole a wide range of personal and financial information, including names, dates of birth, addresses, phone numbers, Social Security numbers, Taxpayer Identification Numbers, and financial account information without security or access codes.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 19. [The Refund Fraud Economy: Exploiting Major Retailers and Payment Platforms](https://www.bleepingcomputer.com/news/security/the-refund-fraud-economy-exploiting-major-retailers-and-payment-platforms/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T14:05:15+00:00_

**Summary:** Refund fraud has evolved into a structured underground marketplace where threat actors package and sell refund methods, exploiting customer service processes and payment dispute systems to extract money or goods from companies.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 20. [New DarkSword iOS exploit used in infostealer attack on iPhones](https://www.bleepingcomputer.com/news/security/new-darksword-ios-exploit-used-in-infostealer-attack-on-iphones/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T14:02:08+00:00_

**Summary:** A new exploit kit called DarkSword has been used to steal personal information from iPhones running iOS 18.4-18.7, including data from cryptocurrency wallet apps.
**Technical Analysis:** The DarkSword exploit kit uses six vulnerabilities (CVE-2025-31277, CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, and CVE-2025-43520) to gain kernel read/write access and execute code through a main orchestrator component. The orchestrator injects a JavaScript engine into privileged iOS services such as App Access, Wi-Fi, Springboard, Keychain, and iCloud, and then activates data-stealing modules that collect sensitive information.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 21. [Nordstrom's email system abused to send crypto scams to customers](https://www.bleepingcomputer.com/news/security/nordstroms-email-system-abused-to-send-crypto-scams-to-customers/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T13:55:49+00:00_

**Summary:** Nordstrom customers received phishing emails promoting cryptocurrency scams sent from the company's own email system.
**Classification:** informational
**Priority:** low
**Source Verified:** Yes

[[PAGE_BREAK]]

## 22. [How Ceros Gives Security Teams Visibility and Control in Claude Code](https://thehackernews.com/2026/03/how-ceros-gives-security-teams.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T10:58:00+00:00_

**Summary:** Ceros, an AI Trust Layer built by Beyond Identity, provides real-time visibility and runtime policy enforcement for Claude Code, Anthropic's AI coding agent, which operates outside existing security controls.
**Technical Analysis:** Claude Code reads files, executes shell commands, calls external APIs, and connects to third-party integrations called MCP servers. It does this autonomously with the full permissions of the developer who launched it, on the developer's local machine, before any network-layer security tool can see it.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- url: https://agent.beyondidentity.com/install.sh
- domain: agent.beyondidentity.com
- filetype: install.sh
- domain: beyondidentity.ai

[[PAGE_BREAK]]

## 23. [DarkSword iOS Exploit Kit Uses 6 Flaws, 3 Zero-Days for Full Device Takeover](https://thehackernews.com/2026/03/darksword-ios-exploit-kit-uses-6-flaws.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T09:14:00+00:00_

**Summary:** A new exploit kit called DarkSword is being used by multiple threat actors to steal sensitive data from iOS devices.
**Technical Analysis:** DarkSword is a JavaScript-based exploit chain that leverages multiple vulnerabilities to establish privileged code execution on an iOS device. It breaks the confines of the WebContent sandbox and injects into mediaplaybackd, a system daemon introduced by Apple, to gain access to restricted parts of the file system. The malware then uses an orchestrator module to load additional components designed to harvest sensitive data and inject an exfiltration payload into Springboard.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 24. [CISA Warns of Zimbra, SharePoint Flaw Exploits; Cisco Zero-Day Hit in Ransomware Attacks](https://thehackernews.com/2026/03/cisa-warns-of-zimbra-sharepoint-flaw.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T06:05:00+00:00_

**Summary:** CISA warns of Zimbra and SharePoint flaws being actively exploited in the wild, urging government agencies to apply patches for CVE-2025-66376 and CVE-2026-20963.
**Technical Analysis:** The vulnerabilities allow attackers to exploit stored cross-site scripting (XSS) and deserialization of untrusted data. The XSS vulnerability allows attackers to execute code over a network by abusing Cascading Style Sheets (CSS) @import directives in an HTML email message. The deserialization vulnerability allows unauthorized attackers to execute code over a network.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: hydro.gov

[[PAGE_BREAK]]

## 25. [OFAC Sanctions DPRK IT Worker Network Funding WMD Programs Through Fake Remote Jobs](https://thehackernews.com/2026/03/ofac-sanctions-dprk-it-worker-network.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T17:26:00+00:00_

**Summary:** The US Treasury's OFAC has sanctioned six individuals and two entities for their involvement in a North Korean IT worker scheme that defrauds US businesses and generates illicit revenue for the regime to fund its WMD programs.
**Technical Analysis:** The scheme relies on bogus documentation, stolen identities, and fabricated personas to help the IT workers obscure their true origins and land jobs at legitimate companies. The threat actors use AI-powered services to enable identity fabrication, social engineering, and long-term operational persistence at low cost.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 26. [Interlock Ransomware Exploits Cisco FMC Zero-Day CVE-2026-20131 for Root Access](https://thehackernews.com/2026/03/interlock-ransomware-exploits-cisco-fmc.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T16:00:00+00:00_

**Summary:** Interlock ransomware is actively exploiting a critical zero-day vulnerability (CVE-2026-20131) in Cisco FMC Software for root access. The vulnerability allows an unauthenticated attacker to execute arbitrary Java code as root on an affected device.
**Technical Analysis:** The attack chain involves sending crafted HTTP requests to a specific path in the affected software, which executes arbitrary Java code after authentication bypass. The compromised system then issues an HTTP PUT request to an external server to confirm successful exploitation. Subsequent commands are sent to fetch an ELF binary from a remote server, hosting other tools linked to Interlock.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 27. [Critical Unpatched Telnetd Flaw (CVE-2026-32746) Enables Unauthenticated Root RCE](https://thehackernews.com/2026/03/critical-telnetd-flaw-cve-2026-32746.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T12:30:00+00:00_

**Summary:** Critical unpatched Telnetd flaw (CVE-2026-32746) enables unauthenticated root RCE, affecting all versions of the Telnet service implementation through 2.7.
**Technical Analysis:** The vulnerability is a case of out-of-bounds write in the LINEMODE Set Local Characters (SLC) suboption handler that results in a buffer overflow, ultimately paving the way for code execution. An unauthenticated remote attacker can exploit this by sending a specially crafted message during the initial connection handshake.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 28. [Claude Code Security and Magecart: Getting the Threat Model Right](https://thehackernews.com/2026/03/claude-code-security-and-magecart.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T11:58:00+00:00_

**Summary:** Magecart campaign uses favicon steganography to hide malicious JavaScript in third-party assets, evading repository-based static analysis tools like Claude Code Security. Runtime monitoring is critical for detecting these attacks.
**Technical Analysis:** The attack involves a three-stage loader chain that hides the payload inside a favicon's EXIF metadata. The initial loader looks like a benign third-party include, and the payload is executed via new Function() in the browser at runtime. Exfiltration happens directly from the shopper's browser to an attacker-controlled server.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: favicon.ico

[[PAGE_BREAK]]

## 29. [NCSC-2026-0076 [1.01] [H/H] Kwetsbaarheden verholpen in Cisco Secure Firewall Management Center](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0076)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-19T11:48:18+00:00_

**Summary:** Two vulnerabilities, CVE-2026-20079 and CVE-2026-20131, have been discovered in the web interface of Cisco Secure Firewall Management Center. An unauthenticated attacker can exploit these vulnerabilities to gain root access to the device.
**Technical Analysis:** The vulnerabilities are caused by insecure deserialization of user-provided Java byte streams (CVE-2026-20131) and a misused system process during boot-up that can be exploited through HTTP requests (CVE-2026-20079).
**Classification:** malware_campaign
**Priority:** medium
**Source Verified:** Yes

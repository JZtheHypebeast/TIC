# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-19 10:26 UTC
**Window:** Last 24 hours
**Collected:** 28 items

## 1. [Pyronut Package Backdoors Telegram Bots With RCE](https://gbhackers.com/pyronut-package/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T10:07:41+00:00_

**Summary:** A malicious Python package called 'pyronut' was uploaded to PyPI, impersonating a popular Telegram API framework. It backdoors Telegram bots and userbots, giving attackers remote code execution.
**Technical Analysis:** The attacker modified the core Client.start() method in pyrogram to silently import a hidden module every time a Telegram client starts. The init_secret() function checks if the current Telegram account matches one of two hardcoded owner IDs and exits if it does. For all other users, it registers two hidden message handlers that listen for /e and /shell commands from attacker-controlled accounts.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: client.start
- filetype: start.py (context=...e core Client.start() method pyrogram/methods/utilities/start.py to silently import a hidden module, pyrogram/helpers/se...)
- filetype: secret.py (context=...py to silently import a hidden module, pyrogram/helpers/secret.py, every time a Telegram client starts, wrapping the enti...)
- domain: pyrogram.client
- domain: subprocess.run
- domain: requirements.txt
- domain: pyproject.toml

[[PAGE_BREAK]]

## 2. [OpenWebUI Servers Targeted in Attacks Using AI Payloads to Steal Data](https://gbhackers.com/openwebui-servers-targeted/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T09:59:23+00:00_

**Summary:** Threat actors are targeting OpenWebUI servers with AI-generated payloads to steal data, exploiting misconfigurations and administrative privileges.
**Technical Analysis:** Attackers inject an AI-generated Python script into the Open WebUI Tools plugin system, which downloads cryptominers and infostealers. The payload is heavily obfuscated using PyObfuscator and features 64 recursive layers of Base64 compression. Upon reversing the obfuscation, researchers found a script likely written with the help of artificial intelligence.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- filetype: extensions.json (context=...ted Discord webhook for command and control operations. extensions.json (Source: Sysdig) On Linux systems, the attackers prior...)
- filetype: application-ref.jar (context=...Development Kit alongside a malicious loader file named application-ref.jar. This loader executed secondary resource files, droppin...)

[[PAGE_BREAK]]

## 3. [Horabot Returns in Mexico, Spreading via Phishing and Email Worm Attacks](https://gbhackers.com/horabot-returns-in-mexico/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T09:42:37+00:00_

**Summary:** Horabot, a Latin American banking trojan, has resurfaced in Mexico with a complex multi-stage kill chain that blends phishing and email worm attacks to deliver malware.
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

**Summary:** CISA adds exploited Zimbra Collaboration Suite flaw to warning list due to a stored Cross-Site Scripting (XSS) vulnerability. The flaw allows attackers to bypass standard input filters and execute malicious scripts within the context of user sessions.
**Technical Analysis:** The XSS vulnerability is rooted in how the software processes malicious email content, specifically Cascading Style Sheets (CSS) @import directives embedded in HTML emails. Attackers can use this exploit to access sensitive emails, hijack user sessions, and potentially compromise the wider collaboration environment.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 5. [Open VSX Extension Delivers RAT and Stealer via GitHub Downloader](https://gbhackers.com/open-vsx-extension/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T08:06:08+00:00_

**Summary:** An Open VSX extension used by thousands of developers has been caught silently pulling a full-featured remote access trojan and infostealer from GitHub. The extension's version history shows an irregular pattern, with malicious versions alternating between benign and backdoored builds.
**Technical Analysis:** The attack starts inside the extension's activation logic. Fast-draft reaches out to raw.githubusercontent.com/BlokTrooper/extension and pipes the response directly into a shell, effectively treating GitHub as a remote code execution delivery channel. The extension fetches platform-specific scripts from the repository's scripts directory and executes them via sh or cmd, depending on the operating system.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- url: http://195[
- ip: 195.201.104.53 (scope=public; context=...resolve configuration values to the IP address 195.201.104.53 with active ports 6931, 6936, and 6939. ​ The...)
- domain: open-vsx.org
- domain: raw.githubusercontent.com
- filetype: node.js (context=...unpack them into a temporary folder, and run a bundled Node.js binary against an obfuscated payload extracted into tha...)
- domain: socket.io
- domain: fd.onlyonceplease

[[PAGE_BREAK]]

## 6. [Iran-Linked Botnet Exposed After Open Directory Leak Reveals 15-Node Relay Network](https://gbhackers.com/iran-linked-botnet/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T07:10:38+00:00_

**Summary:** A misconfigured open directory on an Iranian server has exposed a live censorship-bypass relay and SSH-based botnet operation, revealing a 15-node network across Iran and Finland.
**Technical Analysis:** The botnet uses commodity tools and sloppy operational security to stitch together a 15-node network. The Paqet tunnel client is used for KCP-based traffic forwarding on ports 8443 and 2053, with control traffic on port 9999. The botnet source files are hosted on the node, which also hosts MHDDOS and custom SYN/UDP flood tools.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- ip: 185.221.239.162 (scope=public; context=...cripts, and logs for analysis. One directory on 185.221.239[.]162, hosted by Iranian ISP Dade Samane Fanava Compa...)
- ip: 212.74.39.128 (scope=public; context=...infrastructure, including an OVH-hosted node at 212.74.39[.]128 (robot5.server21[.]org), suggesting the operato...)
- ip: 65.109.187.102 (scope=public; context=...affic on ports 8443 and 2053 to a Hetzner node (65.109.187[.]102), with control traffic on port 9999. IP Summary...)
- ip: 5.42.223.60 (scope=public; context=...against targets including a FiveM GTA server on 5.42.223[.]60:30120 and a web host at 194.147.222[.]151 (port...)
- ip: 194.147.222.151 (scope=public; context=...server on 5.42.223[.]60:30120 and a web host at 194.147.222[.]151 (ports 80/443). ​Reviewing WHOIS records for th...)
- ip: 65.109.184.58 (scope=public; context=...65.109.187[.]102 Shared TLS certificate 65.109.184[.]58 Shared TLS certificate 65.109.196[.]138 Sh...)
- ip: 65.109.196.138 (scope=public; context=...e 65.109.184[.]58 Shared TLS certificate 65.109.196[.]138 Shared TLS certificate 65.109.204[.]0 Shar...)
- ip: 65.109.204.0 (scope=public; context=...65.109.196[.]138 Shared TLS certificate 65.109.204[.]0 Shared TLS certificate 65.109.209[.]147 Sh...)

[[PAGE_BREAK]]

## 7. [Aura Confirms Data Breach Exposing 900,000 Customer Records](https://gbhackers.com/aura-confirms-data-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T06:40:24+00:00_

**Summary:** Aura confirms a data breach exposing approximately 900,000 customer records following a targeted social engineering attack.
**Technical Analysis:** The attacker successfully obtained access to an Aura employee's account through a targeted phone phishing attack. The threat actor maintained unauthorized access for approximately one hour before security teams detected the anomaly and terminated the compromised session.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 8. [WaterPlum Unleashes “StoatWaffle” Malware in VSCode Supply Chain Attack](https://gbhackers.com/stoatwaffle-malware/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T06:30:18+00:00_

**Summary:** WaterPlum, a North Korea-linked threat group, has introduced the 'StoatWaffle' malware in a VSCode supply chain attack. The malware targets developers, particularly those involved in blockchain projects, by abusing trusted development environments.
**Technical Analysis:** The attack begins with a malicious repository disguised as a legitimate blockchain-related project. Within this repository, attackers include a hidden .vscode directory containing a specially crafted tasks.json file that abuses the 'runOn' configuration to execute a predefined task automatically when a victim opens and trusts the repository in VSCode. The malware then downloads payload data from a Vercel-hosted web application and executes it via cmd.exe, acting as a simple downloader. It continues executing commands delivered from the C2 server.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- filetype: tasks.json (context=...hidden .vscode directory containing a specially crafted tasks.json file. This file abuses the “runOn” configuration by set...)
- filetype: node.js (context=...sistence of the attack chain. It first verifies whether Node.js is installed on the system. If not, it downloads and in...)
- domain: env.npl
- filetype: package.json (context=...the script downloads two additional files: env.npl and package.json. It then executes env.npl, marking the transition into...)
- filetype: cmd.exe (context=...cel-hosted web application. The payload is executed via cmd.exe and acts as a simple downloader, retrieving a secondary...)
- domain: vscode-bootstrap.cmd
- filetype: extensions.json (context=...ved credentials. In Firefox environments, it parses the extensions.json file to identify targeted extensions based on specific...)

[[PAGE_BREAK]]

## 9. [ScreenConnect Flaw Lets Hackers Steal Machine Keys and Hijack Sessions](https://gbhackers.com/screenconnect-flaw-hackers-steal-machine-keys/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T06:25:04+00:00_

**Summary:** A critical vulnerability (CVE-2026-3564) in ScreenConnect remote desktop software allows attackers to hijack user sessions and steal machine keys, compromising confidential data. ConnectWise has released a security update (version 26.1) to address the issue.
**Technical Analysis:** The vulnerability stems from improper verification of cryptographic signatures within the software architecture. Attackers can extract unique machine keys stored in server configuration files, which they can misuse to forge session authentication and hijack active remote sessions.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 10. [SnappyClient Implant Blends Remote Access, Data Theft, and Stealth Evasion](https://gbhackers.com/snappyclient-implant/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T05:50:08+00:00_

**Summary:** SnappyClient is a powerful C2 implant that blends remote access, credential theft, and stealthy evasion into a single framework targeting Windows systems and cryptocurrency users.
**Technical Analysis:** SnappyClient operates as a flexible command-and-control implant written in C++, supporting capabilities such as screenshots, keylogging, remote shell access, and large-scale data theft from browsers, extensions, and desktop applications. It uses multiple evasion layers to resist detection and maintain persistence on infected endpoints, including hooking LoadLibraryExW to detect AMSI loading, patching AmsiScanBuffer and AmsiScanString to return AMSI_RESULT_CLEAN, and using transacted hollowing for process injection.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- hash: 61e103db36ebb57770443d9249b5024ee0ae4c54d17fe10c1d44e87e2fc5ee99 (context=SnappyClient v0.1.11)
- hash: 23e2a0c25c95eebe1a593b27ac1b81a73b23ddad7617b3b11c69a89c3d49812e (context=SnappyClient v0.1.9)
- hash: 00019221fb0b61b769d4168664f11c1258e4d61659bd3ffecb126eaf92dbfe2f (context=SnappyClient v0.1.8)
- hash: 6e360fca0b1e3021908f8de271d80620d634600955fefc9fd0af40557cd517d7 (context=SnappyClient v0.1.7)
- hash: 64a2609d6707a2ebfe5b40f5227d0f9b85911b752cd04f830d1bbc8aa6bec2c8 (context=SnappyClient v0.1.5 Follow us on Google News , LinkedIn , and X)
- filetype: amsi.dll (context=...ected endpoints. It hooks LoadLibraryExW to detect when amsi.dll is loaded, then patches AmsiScanBuffer and AmsiScanStri...)

[[PAGE_BREAK]]

## 11. [New ‘Perseus’ Android malware checks user notes for secrets](https://www.bleepingcomputer.com/news/security/new-perseus-android-malware-checks-user-notes-for-secrets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:13:23+00:00_

**Summary:** A new Android malware called Perseus checks user-curated notes to steal sensitive information, such as passwords and financial data. It is distributed through unofficial stores disguised as IPTV apps.
**Technical Analysis:** Perseus abuses Android Accessibility Services to give operators full remote control over infected devices. It captures screenshots continuously, streams them to the operator, and enables overlay attacks, keylogging, and UI navigation actions. The malware also targets notes apps, including Google Keep, Xiaomi Notes, and Microsoft OneNote.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 12. [Critical Microsoft SharePoint flaw now exploited in attacks](https://www.bleepingcomputer.com/news/microsoft/critical-microsoft-sharepoint-flaw-now-exploited-in-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:06:38+00:00_

**Summary:** A critical Microsoft SharePoint vulnerability (CVE-2026-20963) patched in January is now being exploited in attacks, allowing threat actors to achieve remote code execution on unpatched servers.
**Technical Analysis:** The vulnerability affects SharePoint Enterprise Server 2016, SharePoint Server 2019, and SharePoint Server Subscription Edition. Successful exploitation enables an attacker to write arbitrary code to inject and execute code remotely on the SharePoint Server due to a deserialization of untrusted data weakness.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 13. [Aura confirms data breach exposing 900,000 marketing contacts](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T22:56:50+00:00_

**Summary:** Aura, a consumer digital safety firm, has confirmed a data breach exposing nearly 900,000 marketing contacts' names and email addresses. The incident was caused by a voice phishing attack targeting an employee.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 14. [CISA orders feds to patch Zimbra XSS flaw exploited in attacks](https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-patch-zimbra-xss-flaw-exploited-in-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T19:57:13+00:00_

**Summary:** CISA orders federal agencies to patch Zimbra XSS flaw exploited in attacks, which can execute arbitrary JavaScript and steal sensitive data.
**Technical Analysis:** The vulnerability stems from a stored cross-site scripting (XSS) weakness in the Classic UI of Zimbra Collaboration Suite. Remote unauthenticated attackers can exploit this by abusing Cascading Style Sheets (CSS) @import directives in email HTML, potentially allowing them to execute arbitrary JavaScript and hijack user sessions.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 15. [ConnectWise patches new flaw allowing ScreenConnect hijacking](https://www.bleepingcomputer.com/news/security/connectwise-patches-new-flaw-allowing-screenconnect-hijacking/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T18:10:35+00:00_

**Summary:** ConnectWise has patched a cryptographic signature verification vulnerability in ScreenConnect, allowing unauthorized access and privilege escalation. The flaw affects versions before 26.1 and has been observed being abused in the wild.
**Technical Analysis:** The vulnerability allows an attacker to extract and use the ASP.NET machine keys for unauthorized session authentication. This can result in unauthorized access and actions within ScreenConnect. The vendor addressed this by adding stronger protection for machine keys, including encrypted storage and improved handling starting from ScreenConnect version 26.1.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: asp.net

[[PAGE_BREAK]]

## 16. [Ransomware gang exploits Cisco flaw in zero-day attacks since January](https://www.bleepingcomputer.com/news/security/interlock-ransomware-exploited-secure-fmc-flaw-in-zero-day-attacks-since-january/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T16:53:42+00:00_

**Summary:** The Interlock ransomware gang has been exploiting a maximum severity remote code execution (RCE) vulnerability in Cisco's Secure Firewall Management Center (FMC) software since late January.
**Technical Analysis:** The vulnerability allows unauthenticated attackers to remotely execute arbitrary Java code as root on unpatched devices. This is achieved through the web interface of the FMC software, which has a flaw that enables RCE attacks.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 17. [Marquis: Ransomware gang stole data of 672K people in cyberattack](https://www.bleepingcomputer.com/news/security/marquis-ransomware-gang-stole-data-of-672-000-people-in-2025-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T15:32:39+00:00_

**Summary:** Marquis, a Texas-based financial services provider, suffered a ransomware attack in August 2025 that compromised the data of over 670,000 individuals and disrupted operations at 74 banks across the United States.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 18. [The Refund Fraud Economy: Exploiting Major Retailers and Payment Platforms](https://www.bleepingcomputer.com/news/security/the-refund-fraud-economy-exploiting-major-retailers-and-payment-platforms/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T14:05:15+00:00_

**Summary:** Refund fraud has evolved into a structured underground marketplace where threat actors sell and trade methods for exploiting customer service processes and payment dispute systems, costing retailers billions of dollars.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 19. [New DarkSword iOS exploit used in infostealer attack on iPhones](https://www.bleepingcomputer.com/news/security/new-darksword-ios-exploit-used-in-infostealer-attack-on-iphones/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T14:02:08+00:00_

**Summary:** A new exploit kit called DarkSword has been used to steal personal information from iPhones running iOS 18.4-18.7, including data from cryptocurrency wallet apps.
**Technical Analysis:** The DarkSword exploit kit uses six vulnerabilities (CVE-2025-31277, CVE-2025-43529, CVE-2026-20700, CVE-2025-14174, CVE-2025-43510, and CVE-2025-43520) to gain kernel read/write access and execute code through a main orchestrator component. The exploit kit injects a JavaScript engine into privileged iOS services such as App Access, Wi-Fi, Springboard, Keychain, and iCloud, and then activates data-stealing modules that collect sensitive information.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 20. [Nordstrom's email system abused to send crypto scams to customers](https://www.bleepingcomputer.com/news/security/nordstroms-email-system-abused-to-send-crypto-scams-to-customers/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T13:55:49+00:00_

**Summary:** Nordstrom's email system was abused by a threat actor to send cryptocurrency scams to customers, with the scammer using an official Nordstrom email address and creating a sense of urgency to trick victims into sending funds.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: eml.nordstrom.com

[[PAGE_BREAK]]

## 21. [DarkSword iOS Exploit Kit Uses 6 Flaws, 3 Zero-Days for Full Device Takeover](https://thehackernews.com/2026/03/darksword-ios-exploit-kit-uses-6-flaws.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T09:14:00+00:00_

**Summary:** DarkSword iOS exploit kit uses 6 flaws and 3 zero-days to steal sensitive data from iPhones running iOS versions between 18.4 and 18.7, targeting Saudi Arabia, Turkey, Malaysia, and Ukraine.
**Technical Analysis:** The DarkSword exploit chain leverages multiple vulnerabilities to establish privileged code execution on the device, allowing it to access sensitive information and exfiltrate it off the device. The attack chain begins when a user visits a web page that embeds an iFrame containing JavaScript, which breaks the confines of the WebContent sandbox and injects into mediaplaybackd, enabling the dataminer malware to gain access to privileged processes and restricted parts of the file system.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 22. [CISA Warns of Zimbra, SharePoint Flaw Exploits; Cisco Zero-Day Hit in Ransomware Attacks](https://thehackernews.com/2026/03/cisa-warns-of-zimbra-sharepoint-flaw.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T06:05:00+00:00_

**Summary:** CISA warns of actively exploited vulnerabilities in Zimbra and SharePoint, urging government agencies to apply patches.
**Technical Analysis:** The vulnerabilities allow attackers to exploit stored cross-site scripting (XSS) and deserialization of untrusted data flaws. The XSS vulnerability allows attackers to execute code over a network by abusing Cascading Style Sheets (CSS) @import directives in an HTML email message. The deserialization flaw enables unauthorized execution of code.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: hydro.gov

[[PAGE_BREAK]]

## 23. [OFAC Sanctions DPRK IT Worker Network Funding WMD Programs Through Fake Remote Jobs](https://thehackernews.com/2026/03/ofac-sanctions-dprk-it-worker-network.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T17:26:00+00:00_

**Summary:** The US Department of the Treasury's Office of Foreign Assets Control (OFAC) has sanctioned six individuals and two entities for their involvement in a North Korean IT worker scheme that defrauds U.S. businesses and generates illicit revenue for the regime to fund its weapons of mass destruction programs.
**Technical Analysis:** The IT worker scheme relies on bogus documentation, stolen identities, and fabricated personas to help the IT workers obscure their true origins and land jobs at legitimate companies in the U.S. and elsewhere. A disproportionate portion of the salaries is then funneled back to North Korea to facilitate the nation's missile programs in violation of international sanctions.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 24. [Interlock Ransomware Exploits Cisco FMC Zero-Day CVE-2026-20131 for Root Access](https://thehackernews.com/2026/03/interlock-ransomware-exploits-cisco-fmc.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T16:00:00+00:00_

**Summary:** Interlock ransomware is actively exploiting a critical zero-day vulnerability (CVE-2026-20131) in Cisco FMC Software for root access. The vulnerability allows an unauthenticated attacker to execute arbitrary Java code as root.
**Technical Analysis:** The attack involves sending crafted HTTP requests to a specific path in the affected software, which executes arbitrary Java code after authentication bypass. The compromised system then issues an HTTP PUT request to an external server to confirm successful exploitation. Subsequent commands are sent to fetch an ELF binary from a remote server, hosting other tools linked to Interlock.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 25. [Critical Unpatched Telnetd Flaw (CVE-2026-32746) Enables Unauthenticated Root RCE](https://thehackernews.com/2026/03/critical-telnetd-flaw-cve-2026-32746.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T12:30:00+00:00_

**Summary:** A critical security flaw (CVE-2026-32746) in the GNU InetUtils telnet daemon (telnetd) allows an unauthenticated remote attacker to execute arbitrary code with elevated privileges.
**Technical Analysis:** The vulnerability is caused by a buffer overflow in the LINEMODE Set Local Characters (SLC) suboption handler, which can be triggered before authentication. An attacker can send a specially crafted message during the initial connection handshake to exploit this flaw and gain remote code execution as root.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 26. [Claude Code Security and Magecart: Getting the Threat Model Right](https://thehackernews.com/2026/03/claude-code-security-and-magecart.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T11:58:00+00:00_

**Summary:** Magecart skimmer uses three-stage loader chain to hide payload in favicon EXIF metadata, evading repository scanners. Runtime monitoring is critical for detecting such attacks.
**Technical Analysis:** The Magecart skimmer uses a three-stage loader chain to inject malicious code into the browser at runtime. The initial loader appears as a benign third-party include, while the payload is hidden in binary image metadata. The script retrieves the favicon as binary data, parses the EXIF metadata to extract a malicious string, and executes it via new Function().
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: favicon.ico

[[PAGE_BREAK]]

## 27. [9 Critical IP KVM Flaws Enable Unauthenticated Root Access Across Four Vendors](https://thehackernews.com/2026/03/9-critical-ip-kvm-flaws-enable.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T11:42:00+00:00_

**Summary:** Nine critical vulnerabilities in IP KVM devices from four vendors allow unauthenticated root access and can be exploited for remote code execution. These flaws are similar to those found in IoT devices a decade ago, but now provide the equivalent of physical access to connected systems.
**Technical Analysis:** The vulnerabilities enable attackers to inject keystrokes, boot from removable media to bypass disk encryption or Secure Boot protections, circumvent lock screens and access systems, and remain undetected by security software installed at the operating system level. The flaws are due to missing firmware signature validation, no brute-force protection, broken access controls, and exposed debug interfaces.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

[[PAGE_BREAK]]

## 28. [Product Walkthrough: How Mesh CSMA Reveals and Breaks Attack Paths to Crown Jewels](https://thehackernews.com/2026/03/product-walkthrough-how-mesh-csma.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T10:30:00+00:00_

**Summary:** Mesh CSMA platform reveals and breaks attack paths to crown jewels by unifying context across the entire stack, prioritizing based on active threats, and eliminating attack paths systematically.
**Technical Analysis:** The Mesh CSMA platform uses a composable, distributed security layer to connect existing tools and data lakes, creating a continuously updating graph of entities in the environment. This graph maps access paths, trust relationships, entitlement chains, and network exposure relative to crown jewels, allowing for prioritization based on live threat intelligence.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-26 09:13 UTC
**Window:** Last 24 hours
**Collected:** 26 items

## 1. [IDrive for Windows Vulnerability Allows Attackers to Escalate Privileges and Gain Unauthorized Access](https://gbhackers.com/idrive-for-windows-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T09:03:09+00:00_

**Summary:** A critical vulnerability (CVE-2026-1995) in IDrive Cloud Backup Client for Windows allows attackers to escalate privileges and gain unauthorized access. The flaw affects versions 7.0.0.63 and earlier, allowing authenticated attackers to execute arbitrary code with SYSTEM privileges.
**Technical Analysis:** The vulnerability resides in the id_service.exe utility, which operates with elevated NT AUTHORITY\SYSTEM privileges. An attacker can exploit weak permission configurations on the C:\ProgramData\IDrive directory by overwriting existing files or adding new ones. This tricks the elevated id_service.exe process into running a malicious script or executable, inheriting SYSTEM privileges upon execution.
**Classification:** vulnerability
**Threat Actor:** WhatsApp, ProgramData, LinkedIn
**Vulnerabilities:** CVE-2026-1995

**IOCs:**
- ip: 7.0.0.63 (scope=public; details=and earlier)

**Detection Artifacts:**
- IDrive client version check: Monitor for IDrive client versions 7.0.0.63 and earlier, and restrict write permissions on the C:\ProgramData\IDrive directory. [Endpoint]
- Unauthorized file modifications: Leverage Endpoint Detection and Response (EDR) solutions to monitor for unauthorized file modifications in the C:\ProgramData\IDrive directory. [Endpoint]

[[PAGE_BREAK]]

## 2. [Kiss Loader Malware Targets with Early Bird APC Injection in New Attack Campaign](https://gbhackers.com/kiss-loader-malware/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T08:29:14+00:00_

**Summary:** A new malware loader called 'Kiss Loader' has been identified, using advanced process injection techniques and dynamic delivery infrastructure. It is still under active development and has shown signs of evolving into a mature attack tool.
**Technical Analysis:** The malware uses a layered execution approach to obscure the later stages of the attack, reducing immediate detection. The loader creates a legitimate process in a suspended state, allocates executable memory within it, and writes the decrypted shellcode. It then queues an Asynchronous Procedure Call (APC) to the primary thread, which executes before normal process initialization, allowing the malicious code to run under a trusted process context.
**Classification:** active_exploitation
**Threat Actor:** WhatsApp, WebDAV, TryCloudflare, VenomRAT, AsyncRAT, LinkedIn
**MITRE Techniques:** T1055 (Process Injection), T1059.006 (Python)

**IOCs:**
- hash: 6abd118a0e6f5d67bfe1a79dacc1fd198059d8d66381563678f4e27ecb413fa7
- hash: e8f83d67a6b894399fad774ac196c71683de9ddca3cf0441bb95318f5136b553
- hash: 549c1f1998f22e06dde086f70f031dbf5a3481bd3c5370d7605006b6a20b5b0b
- hash: 6d62b39805529aefe0ac0270a0b805de6686d169348a90866bf47a07acde2284
- hash: b4525711eafbd70288a9869825e5bb3045af072b5821cf8fbc89245aba57270a
- hash: e8dbdab0afac4decce1e4f8e74cc1c1649807f791c29df20ff72701a9086c2a0
- hash: 5cab6bf65f7836371d5c27fbfc20fe10c0c4a11784990ed1a3d2585fa5431ba6
- hash: 20a585c4d153f5f551aaa509c8c1fa289fa6f964fe53f241ef9431a9390b3175
- hash: 6a7c3029cd4f7ffe9a24ea5d696e1f612ada91b5a5ca5b28d4972d9c772051fd
- hash: 665f44b5a46947ad4fdac34a2dca4cf52b3e7e21cfa3bd0fc3ef10bd901ad651
- hash: b3737f621eb2ee6d784a6b9d695b890a5f22ee69e96058c99d9048b479451fbd
- hash: 130ca411a3ef6c37dbd0b1746667b1386c3ac3be089c8177bc8bee5896ad2a02
- hash: 2b40a8a79b6cf90160450caaad12f9c178707bead32bcc187deb02f71c25c354
- filetype: explorer.exe
- filetype: ccv.js
- filetype: gg.bat
- filetype: pol.bat
- filetype: vwo.zip
- filetype: so.py
- filetype: tv.bin
- filetype: t.json
- filetype: ov.bin
- filetype: a.json

**Detection Artifacts:**
- Kiss Loader Execution Chain Detection: Monitor for suspicious process injection activity, particularly using Early Bird APC injection. Look for connections to dynamic delivery infrastructure, such as Cloudflare. [Network]

[[PAGE_BREAK]]

## 3. [Preventing Account Takeovers: A Practical Guide to Detection and Response](https://gbhackers.com/account-takeover-prevention-solutions/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T08:07:56+00:00_

**Summary:** Account takeovers are a growing threat, with billions in fraud losses and shaken customer trust. A layered defence approach is necessary to prevent these attacks.
**Technical Analysis:** Attackers use credential stuffing exploits, phishing pages, and malware to gain access to accounts. They often use headless browsers like Playwright or Puppeteer to bypass legacy defences. To stop takeover attempts, it's essential to strengthen authentication at the front door, watch behaviour, not just logins, shut the door on bots and automated fraud, train people and tighten policy.
**Classification:** active_exploitation
**Threat Actor:** WhatsApp

[[PAGE_BREAK]]

## 4. [Synology DiskStation Manager Vulnerability Puts Users at Risk of Remote Command Execution Attacks](https://gbhackers.com/synology-diskstation-manager-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T08:06:34+00:00_

**Summary:** Synology DiskStation Manager (DSM) vulnerability allows remote command execution attacks due to a buffer overflow defect in the Telnet daemon.
**Technical Analysis:** The vulnerability originates from a classic buffer overflow defect, CWE-120, located in the LINEMODE SLC suboption handler of the Telnet daemon. The software's add_slc function fails to check whether the memory buffer is full before writing new data, creating an out-of-bounds write condition. This allows external threat actors to force the system to run malicious commands without valid login credentials.
**Classification:** vulnerability
**Threat Actor:** DiskStation, WhatsApp, BeeStation, LinkedIn
**Vulnerabilities:** CVE-2026-32746

**Detection Artifacts:**
- Telnet service disabled: Monitor for Telnet service being disabled or removed from affected systems, as this may indicate an attempt to mitigate the vulnerability. [Endpoint]
- Unusual network activity: Monitor for unusual network activity on affected NAS devices, such as unexpected connections or data transfers, which may indicate exploitation of the vulnerability. [Network]

[[PAGE_BREAK]]

## 5. [Fake npm Install Messages Conceal RAT Malware in New Open Source Supply Chain Attack](https://gbhackers.com/fake-npm-install-messages/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T07:43:21+00:00_

**Summary:** Fake npm Install Messages Conceal RAT Malware in New Open Source Supply Chain Attack
gbhackers.
Thursday, March 26, 2026
Linkedin
RSS
Twitter
gbhackers.
Home
Threats
Cyber Attack
Data Breach
Vulnerability
What is
DFIR
Top 10
Search
Follow us On Linkedin
cyber security      Cyber Security News      Malware
6   min.  Read
Fake npm Install Messages Conceal RAT Malware in New Open Source Supply Chain Attack
By   Mayura Kathir
March 26, 2026
Share
Facebook
Twitter
Pinterest
WhatsApp
Fake npm install messages are the latest social engineering trick in the open source supply chain, with attackers abusing npm post‑install scripts to silently deploy a crypto‑stealing remote access trojan (RAT) in what ReversingLabs is calling the “Ghost campaign.”
By wrapping their payloads in realistic but entirely bogus npm install logs, the threat actors turn routine package installation into a covert phishing and malware delivery channel that is hard for developers to notice in the moment.
Over the last year, defenders have already had to process incidents like the Shai‑hulud npm worm and Graphalgo.
This North Korea‑linked campaign used fake recruiter approaches and “coding tests” to drop custom RATs onto crypto developers’ systems.
Ghost fits into the same trend of increasingly interactive supply chain attacks, but shifts the focus to tricking developers at install time rather than just slipping malicious code into dependencies.
ReversingLabs  first saw Ghost activity at the start of February 2026 , tied to seven npm packages published by a user using the handle “mikilanjillo,” each reusing a common downloader core and layering on new obfuscation and phishing features.
Fake npm logs as cover and lure
The innovation in Ghost is not a particularly advanced payload, but a polished console experience that looks like a noisy npm install session.
Fake npm install logs  (Source :ReversingLabs).
After installation, the malicious script prints detailed status messages claiming to fetch additional packages, with package names randomly chosen from a predefined list, injects random delays between lines, and sometimes even shows a progress bar that “fills” based on random values.
Because this ou
**Classification:** malware_campaign
**Threat Actor:** Ghost, GhostClaw, WhatsApp, ReversingLabs, LinkedIn
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- hash: bdffc2f98ff422db9f9ddc190401cfcb686e3c32
- hash: 5928e3121f12f3c5d690bc7968b28b2f67835ef5
- hash: cbe7c87293de7ab5853e2aef3f638d54c45f5c9f
- hash: 1b4916fd65934f2f9efa7125335a85c104e1e17c
- hash: 32d6b0b70ba825456471fab82119980de01e57d0
- hash: a5d4a4dbf036e4d7a5453db191f6e4320f604446
- hash: be10e30cf25d57385c31281219daf87dc7921da6
- hash: 874919fbd4e23da4f959447acf394a619cc23f72
- hash: 7562690617de6eafe29c3f1d83c029ee73b9f50b
- hash: b75fc27053819cd2e7f5cfe193a91844c199c285
- hash: f9400843b42f0187e826e4c7a9786b0f09ab8992
- hash: fe6ee1104c4b02be39819822ed959039ea313e67
- hash: dc8ee405dd4402addae67ba6546f4f3781d7bdec
- hash: 84aab614cf6ad92b5498398e914a8f22056722d8
- hash: a1cff6b52b7bfc61d08360af364ff7a4b4b2c504
- hash: 22ada4f5a95fd9b5edb76426b7dddb168145fda7
- hash: 729fbce89101f8f79a57189e89a7e63ee7d61388
- hash: befa10ca40c2923390db04eb34391c32aa29e611
- hash: e6cfaef4b50d2a4ddd8453bf5a91e81a092d6e09
- hash: 56b78d2027cbf7b40dcbd10f17462cd029d13dda
- hash: 1d92c73a859096cf107d11c4acd089f7b4e61a5b
- hash: 6169a0bc69c94f3a5c13d899ac612d2fabe98611
- hash: 963b79f59fb2c070a06b9a2af9db2b5512c1ed74
- hash: 1ac0d6fac272903eb83a885a40c6ce5b2656b6f3
- hash: d1a1f76cce48be58e5d72f31ba54e4e2372848ea
- hash: f579b2d0b65a3a3cb52be535a591bc8d0f1077b7
- hash: 870636bcf3d2c0b9c4c12809a19af153ef154260
- hash: d22eb34facf13b5c1e820d9e6358eb4cd3797eaa
- hash: 2a8c625660ad6bb7d7c953a147c84c0fcc75794b
- hash: 63783f6e59d20e2c664123b349f22dd53d1293d4
- hash: 60c88674128680b7e474607ba0fb8020c141ac71
- hash: b70a40b199d9a3cbbebfb0c1148b110acf3ec4eb
- hash: 59ca6306e77eb7f93528016dca14964968556310
- hash: 6c17eccf82c7d85a883dfa7feac0be835f827fe3
- hash: fb147ad540ae975228f8fe7d7fb557ff0670f69f
- hash: c486f9be10e6db40b8c30c8053dd44a6b2ac867e
- hash: e91baf3d270a21948833c50da1f0345d20ee1ec7
- hash: 43a361eec666edab60f0e95740cf9e51c06106bc
- hash: bc3c787cf2b768f0a021fc3ca4fde65658a3f9e5
- hash: 6d115186018b396ea62afce46d6616957bf3d7c0
- hash: 4439720f0722d3c92615114f1099471efd280feb
- hash: cb9208d756dc4d4674801611d8d5f5ba79e76366
- hash: 34ba816adda6ab74d0f4bbb04fdb8ed49b1137bb
- hash: 46e034baab242c110355eba0937d9e505232e8dc
- hash: c02624f8cefe790b6dee529c7a0e97f4241d79ed
- hash: d5ade32ac52140e6c25f50780dc4ff4d466faddb

[[PAGE_BREAK]]

## 6. [LeakBase Forum Admin Arrested by Russian Authorities in Global Cybercrime Operation](https://gbhackers.com/leakbase-forum-admin-arrested/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T07:03:08+00:00_

**Summary:** Russian authorities arrested the administrator of LeakBase, a global cybercrime forum with hundreds of millions of stolen records, disrupting the trade of compromised information.
**Classification:** active_exploitation
**Threat Actor:** LeakBase, LinkedIn

**Detection Artifacts:**
- LeakBase forum activity: Monitor for suspicious network traffic related to the LeakBase forum, including login attempts and data exchange. [Network]

[[PAGE_BREAK]]

## 7. [Microsoft Unveils New Guidance to Detect and Defend Against Trivy Supply Chain Attack](https://gbhackers.com/microsoft-to-detect-defend-against-trivy-supply-chain-attack/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T06:47:09+00:00_

**Summary:** Microsoft has released new guidance to detect and defend against the Trivy supply chain attack, which was carried out by TeamPCP using a CI/CD compromise. The attackers injected credential-stealing malware into official releases of Trivy, a vulnerability scanner.
**Technical Analysis:** The attackers used mutable tags and self-declared commit identities in Git to force-push malicious commits to version tags in the trivy-action repository. This allowed them to execute attacker-controlled code without altering visible release metadata. The malware also published an infected Trivy binary to official GitHub Releases and container registries.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, WhatsApp, GitHub, LiteLLM, WireGuard, LinkedIn
**Vulnerabilities:** CVE-2026-33634
**MITRE Techniques:** T1059.006 (Python)

**Detection Artifacts:**
- Detect secret reconnaissance and malicious metadata access: Monitor for suspicious DNS queries directed at the TeamPCP command-and-control infrastructure, and track compromised installations and data exfiltration events using advanced hunting queries. [Endpoint]

[[PAGE_BREAK]]

## 8. [Fake VS Code Security Alerts on GitHub Spread Malware in Massive Phishing Attack](https://gbhackers.com/fake-vs-code-security/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T06:32:18+00:00_

**Summary:** A large-scale phishing campaign on GitHub uses fake VS Code security alerts to distribute malware. Thousands of identical posts are created across multiple repositories, tricking developers into downloading malicious updates.
**Technical Analysis:** The attackers create GitHub Discussions with fabricated CVE references and fake affected version ranges to appear credible. The messages urge users to download a 'patched' version of VS Code via external links, bypassing official distribution channels. The campaign employs several evasion tactics, including JavaScript obfuscation, environment checks, rapid posting across repositories, and reuse of templated content.
**Classification:** active_exploitation
**Threat Actor:** GitHub, WhatsApp, JavaScript, LinkedIn
**MITRE Techniques:** T1027 (Obfuscated Files or Information)

**Detection Artifacts:**
- Monitor for suspicious activity on github: Monitor for suspicious activity on GitHub, such as rapid posting across repositories or reuse of templated content. Look for JavaScript obfuscation and environment checks in code. [Endpoint]

[[PAGE_BREAK]]

## 9. [Cisco Secure Firewall Vulnerability Exposes Systems to Remote Code Execution by Attackers](https://gbhackers.com/cisco-secure-firewall-vulnerability-3/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T04:56:59+00:00_

**Summary:** Cisco has released critical security updates to address a maximum-severity vulnerability (CVE-2026-20131) affecting its Secure Firewall Management Center Software, allowing unauthenticated remote attackers to execute arbitrary code.
**Technical Analysis:** The vulnerability originates in the web-based management interface of the Cisco Secure FMC Software due to insecure deserialization of a user-supplied Java byte stream. A remote attacker can exploit this by sending a specially crafted serialized Java object directly to the targeted management interface, allowing them to execute arbitrary Java code on the underlying operating system with full root-level privileges.
**Classification:** vulnerability
**Threat Actor:** WhatsApp, LinkedIn
**Vulnerabilities:** CVE-2026-20131
**MITRE Techniques:** T1210 (Exploitation of Remote Services)

**Detection Artifacts:**
- FMC Software version check: Check the FMC Software version to determine if it is affected by the vulnerability. If vulnerable, upgrade to the fixed software releases immediately. [Endpoint]
- Network traffic analysis: Monitor network traffic for suspicious activity related to the exploitation of this vulnerability, such as unusual Java byte stream deserialization attempts. [Network]

[[PAGE_BREAK]]

## 10. [Node.js Releases Urgent Patches for Multiple Vulnerabilities Exposing Systems to DoS and Crashes](https://gbhackers.com/node-js-releases-urgent-patches-for-multiple-vulnerabilities/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-26T04:38:32+00:00_

**Summary:** Node.js releases urgent patches for multiple vulnerabilities exposing systems to DoS and crashes. Seven distinct issues are addressed, including high-severity TLS crash vulnerability CVE-2026-21637.
**Technical Analysis:** The most severe vulnerability patched is CVE-2026-21637, a high-severity flaw stemming from an incomplete fix in Node.js TLS error handling. If a TLS client sends an unexpected servername value, the resulting exception bypasses standard TLS error handlers, propagating as an uncaught exception and immediately crashing the Node.js process outright.
**Classification:** vulnerability
**Threat Actor:** WhatsApp, HashDoS, LinkedIn
**Vulnerabilities:** CVE-2026-21637, CVE-2026-21714, CVE-2026-21717, CVE-2026-21713, CVE-2026-21710, CVE-2026-21716, CVE-2026-21715

**IOCs:**
- code_symbol: JSON.parse
- filetype: node.js

**Detection Artifacts:**
- TLS client sending unexpected servername value: Monitor for TLS clients sending unexpected servername values, which may trigger process termination and indicate exploitation of CVE-2026-21637. [Network]
- Malformed WINDOW_UPDATE frames on stream 0: Monitor for malicious clients sending malformed WINDOW_UPDATE frames on stream 0, which may trigger a memory leak and indicate exploitation of CVE-2026-21714. [Network]

[[PAGE_BREAK]]

## 11. [GitHub adds AI-powered bug detection to expand security coverage](https://www.bleepingcomputer.com/news/security/github-adds-ai-powered-bug-detection-to-expand-security-coverage/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T23:23:39+00:00_

**Summary:** GitHub adds AI-powered bug detection to expand security coverage, allowing for broader vulnerability detections beyond traditional static analysis.
**Classification:** product_update
**Threat Actor:** private, GitHub, LiteLLM, PyPI, HackerOne, ShinyHunters, PolyShell, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, CodeQL

[[PAGE_BREAK]]

## 12. [PolyShell attacks target 56% of all vulnerable Magento stores](https://www.bleepingcomputer.com/news/security/polyshell-attacks-target-56-percent-of-all-vulnerable-magento-stores/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T21:40:21+00:00_

**Summary:** PolyShell attacks target 56% of all vulnerable Magento stores, exploiting a critical vulnerability in version 2 of Magento Open Source and Adobe Commerce installations.
**Technical Analysis:** The PolyShell vulnerability allows remote code execution or account takeover via stored cross-site scripting (XSS) if the web server configuration allows it. The threat actor delivers a novel payment card skimmer that uses Web Real-Time Communication (WebRTC) to exfiltrate data, bypassing security controls and Content Security Policy (CSP) controls.
**Classification:** active_exploitation
**Threat Actor:** PolyShell, LiteLLM, PyPI, HackerOne, ShinyHunters, GitHub, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, BleepingComputer, WebRTC, JavaScript

**Detection Artifacts:**
- PolyShell vulnerability detection: Monitor for suspicious file uploads to the Magento REST API and detect polyglot files that achieve remote code execution or account takeover via stored cross-site scripting (XSS). [Network]

[[PAGE_BREAK]]

## 13. [Bubble AI app builder abused to steal Microsoft account credentials](https://www.bleepingcomputer.com/news/security/bubble-ai-app-builder-abused-to-steal-microsoft-account-credentials/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T19:48:36+00:00_

**Summary:** Threat actors are abusing the Bubble AI app builder platform to generate and host malicious web apps that steal Microsoft account credentials, evading phishing detection by using a legitimate platform.
**Technical Analysis:** The attackers create complex JavaScript bundles and Shadow DOM-heavy structures in the Bubble app, making it difficult for automated analysis tools to flag as malicious. The app is hosted on Bubble's infrastructure under *.bubble.io, which is trusted and unlikely to trigger security warnings.
**Classification:** active_exploitation
**Threat Actor:** LiteLLM, PyPI, HackerOne, ShinyHunters, GitHub, PolyShell, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, JavaScript, AiTM, BleepingComputer

**IOCs:**
- domain: bubble.io

**Detection Artifacts:**
- Bubble app builder abuse detection: Monitor for suspicious traffic to *.bubble.io, especially if it's related to phishing or credential theft. [Network]

[[PAGE_BREAK]]

## 14. [New Torg Grabber infostealer malware targets 728 crypto wallets](https://www.bleepingcomputer.com/news/security/new-torg-grabber-infostealer-malware-targets-728-crypto-wallets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T18:32:37+00:00_

**Summary:** A new infostealer malware called Torg Grabber targets 728 crypto wallets, stealing sensitive data from browser extensions, password managers, and other applications.
**Technical Analysis:** Torg Grabber uses the ClickFix technique to hijack the clipboard and trick users into executing a malicious PowerShell command. It then uses an HTTPS connection routed through Cloudflare infrastructure for data exfiltration, supporting chunked data uploads and payload delivery. The malware features anti-analysis mechanisms, multi-layered obfuscation, and direct syscalls and reflective loading for evasion.
**Classification:** malware_campaign
**Threat Actor:** LiteLLM, PyPI, HackerOne, ShinyHunters, GitHub, PolyShell, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, ClickFix, PowerShell, VoidStealer, MetaMask, TrustWallet, TronLink, LastPass, KeePass, NordPass, ProtonPass, ChaCha
**MITRE Techniques:** T1059.001 (PowerShell)

**Detection Artifacts:**
- Torg Grabber PowerShell command execution: Monitor for suspicious PowerShell commands and detect the use of ClickFix technique to hijack the clipboard. [Endpoint]
- Cloudflare-based data exfiltration: Detect unusual HTTPS connections routed through Cloudflare infrastructure, indicating potential data exfiltration. [Network]

[[PAGE_BREAK]]

## 15. [Citrix urges admins to patch NetScaler flaws as soon as possible](https://www.bleepingcomputer.com/news/security/citrix-urges-admins-to-patch-netscaler-flaws-as-soon-as-possible/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T15:52:10+00:00_

**Summary:** Citrix has patched two vulnerabilities affecting NetScaler ADC networking appliances and NetScaler Gateway secure remote access solutions, one of which is similar to the CitrixBleed vulnerability exploited in zero-day attacks.
**Technical Analysis:** The critical security bug (CVE-2026-3055) stems from insufficient input validation, leading to a memory overread on Citrix ADC or Citrix Gateway appliances configured as a SAML identity provider. This can enable remote attackers without privileges to steal sensitive information such as session tokens. The vulnerability affects NetScaler ADC and NetScaler Gateway versions 13.1 and 14.1.
**Classification:** vulnerability
**Threat Actor:** Shadowserver, NetScaler, LiteLLM, PyPI, HackerOne, ShinyHunters, GitHub, PolyShell, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, CitrixBleed, CitrixBleed2
**Vulnerabilities:** CVE-2026-3055, CVE-2026-4368, CVE-2023-4966

**Detection Artifacts:**
- NetScaler ADC and Gateway version check: Check the version of NetScaler ADC and Gateway appliances to determine if they are affected by the vulnerability. Remediate the issue as soon as possible. [Endpoint]

[[PAGE_BREAK]]

## 16. [Paid AI Accounts Are Now a Hot Underground Commodity](https://www.bleepingcomputer.com/news/security/paid-ai-accounts-are-now-a-hot-underground-commodity/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T14:02:12+00:00_

**Summary:** Threat actors are buying and selling access to premium AI platforms, including ChatGPT, Claude, and Microsoft Copilot, on the dark web. This underground market is driven by the value of AI accounts in facilitating fraud, phishing, and other malicious activities.
**Technical Analysis:** The attackers use various methods to obtain AI accounts, including exposed keys and secrets, credential theft and account takeover, bulk account creation and verification bypass, abuse of trials and promotional programs, shared or resold subscriptions, and potential API key or developer access resale. The AI platforms are then used to generate phishing messages, scam scripts, and multilingual social engineering content at scale.
**Classification:** active_exploitation
**Threat Actor:** LiteLLM, PyPI, HackerOne, ShinyHunters, GitHub, PolyShell, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, ChatGPT, SysAdmin, BleepingComputer
**MITRE Techniques:** T1204 (User Execution)

[[PAGE_BREAK]]

## 17. [Kali Linux 2026.1 released with 8 new tools, new BackTrack mode](https://www.bleepingcomputer.com/news/linux/kali-linux-20261-released-with-8-new-tools-new-backtrack-mode/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T12:31:26+00:00_

**Summary:** Kali Linux 2026.1 has been released with 8 new tools, a theme refresh, and a new BackTrack mode for Kali-Undercover.
**Classification:** tooling_kit
**Threat Actor:** BackTrack, LiteLLM, PyPI, HackerOne, ShinyHunters, GitHub, PolyShell, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, NetHunter, AdaptixC2, MetasploitMCP, WordPress

**IOCs:**
- url: http://http.kali.org/kali
- domain: http.kali.org

[[PAGE_BREAK]]

## 18. [TP-Link warns users to patch critical router auth bypass flaw](https://www.bleepingcomputer.com/news/security/tp-link-warns-users-to-patch-critical-router-auth-bypass-flaw/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-25T11:11:00+00:00_

**Summary:** TP-Link has patched several vulnerabilities in its Archer NX router series, including a critical-severity flaw that may allow attackers to bypass authentication and upload new firmware.
**Technical Analysis:** The vulnerability stems from a missing authentication check in the HTTP server to certain cgi endpoints, allowing unauthenticated access intended for authenticated users. An attacker can perform privileged HTTP actions without authentication, including firmware upload and configuration operations.
**Classification:** vulnerability
**Threat Actor:** Quad7, LiteLLM, PyPI, HackerOne, ShinyHunters, GitHub, PolyShell, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube
**Vulnerabilities:** CVE-2025-15517, CVE-2025-15605, CVE-2025-15518, CVE-2025-15519, CVE-2023-50224, CVE-2025-9377, CVE-2015-3035

**Detection Artifacts:**
- Archer NX router series firmware update detection: Monitor for firmware updates on Archer NX routers and alert if the version is not up-to-date. [Endpoint]
- HTTP server authentication check detection: Monitor HTTP traffic to Archer NX routers and alert if an unauthenticated user attempts to access a cgi endpoint without proper authentication. [Network]

[[PAGE_BREAK]]

## 19. [WebRTC Skimmer Bypasses CSP to Steal Payment Data from E-Commerce Sites](https://thehackernews.com/2026/03/webrtc-skimmer-bypasses-csp-to-steal.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-26T06:53:00+00:00_

**Summary:** A new payment skimmer uses WebRTC data channels to bypass security controls and steal payment data from e-commerce sites.
**Technical Analysis:** This malware uses WebRTC data channels to load its payload and exfiltrate stolen payment data, effectively bypassing Content Security Policy (CSP) restrictions. This allows the attacker to receive payloads and transmit sensitive information without being detected by traditional security measures.
**Classification:** active_exploitation
**Threat Actor:** WebRTC

**Detection Artifacts:**
- WebRTC data channel activity: Monitor for unusual WebRTC data channel activity, particularly in e-commerce sites. Look for suspicious payloads being received or transmitted through these channels. [Network]

[[PAGE_BREAK]]

## 20. [LeakBase Admin Arrested in Russia Over Massive Stolen Credential Marketplace](https://thehackernews.com/2026/03/leakbase-admin-arrested-in-russia-over.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-25T17:35:00+00:00_

**Summary:** The administrator of LeakBase, a cybercrime forum, has been arrested in Russia for running a massive stolen credential marketplace.
**Classification:** active_exploitation

**Detection Artifacts:**
- LeakBase forum activity: Monitor network traffic for suspicious activity related to the LeakBase forum. [Network]

[[PAGE_BREAK]]

## 21. [GlassWorm Malware Uses Solana Dead Drops to Deliver RAT and Steal Browser, Crypto Data](https://thehackernews.com/2026/03/glassworm-malware-uses-solana-dead.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-25T14:26:00+00:00_

**Summary:** GlassWorm malware uses Solana dead drops to deliver RAT and steal browser, crypto data.
**Classification:** malware_campaign
**Threat Actor:** GlassWorm

**Detection Artifacts:**
- GlassWorm RAT installation: Monitor for suspicious executable files or registry modifications related to the GlassWorm campaign. [Endpoint]
- Malicious Chrome extension deployment: Detect and block suspicious network traffic related to the installation of a Google Chrome extension masquerading as an offline version of Google Docs. [Network]

[[PAGE_BREAK]]

## 22. [The Kill Chain Is Obsolete When Your AI Agent Is the Threat](https://thehackernews.com/2026/03/the-kill-chain-is-obsolete-when-your-ai.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-25T11:58:00+00:00_

**Summary:** State-sponsored threat actor uses AI coding agent to execute autonomous cyber espionage campaign against 30 global targets.
**Classification:** active_exploitation

**Detection Artifacts:**
- AI agent execution detection: Monitor endpoint logs for suspicious AI-related activity, such as unusual code execution or lateral movement. [Endpoint]

[[PAGE_BREAK]]

## 23. [Russian Hacker Sentenced to 2 Years for TA551 Botnet-Driven Ransomware Attacks](https://thehackernews.com/2026/03/russian-hacker-sentenced-to-2-years-for.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-25T11:52:00+00:00_

**Summary:** A Russian hacker has been sentenced to 2 years in prison for managing a botnet used in ransomware attacks against US companies.
**Classification:** active_exploitation
**Threat Actor:** okart

**Detection Artifacts:**
- TA551 botnet activity detection: Monitor network traffic for signs of TA551 botnet activity, such as unusual communication patterns or malware deployment. [Network]

[[PAGE_BREAK]]

## 24. [Device Code Phishing Hits 340+ Microsoft 365 Orgs Across Five Countries via OAuth Abuse](https://thehackernews.com/2026/03/device-code-phishing-hits-340-microsoft.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-25T11:34:00+00:00_

**Summary:** A device code phishing campaign is targeting Microsoft 365 identities across over 340 organizations in five countries.
**Technical Analysis:** The attackers are abusing OAuth to gain unauthorized access to Microsoft 365 accounts. They use a legitimate device code flow, but inject malicious URLs to redirect users to fake login pages. Once the user enters their credentials, the attackers can obtain an authorization code and access the account without needing the actual password.
**Classification:** research
**MITRE Techniques:** T1189 (Drive-by Compromise)

**Detection Artifacts:**
- OAuth abuse detection: Monitor for suspicious OAuth requests, especially those with malicious URLs or IP addresses. [Network]

[[PAGE_BREAK]]

## 25. [NCSC-2026-0102 [1.00] [M/H] Kwetsbaarheden verholpen in Apple macOS](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0102)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-25T14:15:56+00:00_

**Summary:** Apple has patched multiple vulnerabilities in macOS (specifically for Sequoia 15.7.5, Sonoma 14.8.5, and Tahoe 26.4) that could allow attackers to gain unauthorized access to sensitive user data.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 26. [NCSC-2026-0101 [1.00] [M/H] Kwetsbaarheden verholpen in Apple iOS en iPadOS](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0101)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-25T14:02:07+00:00_

**Summary:** Apple has patched multiple vulnerabilities in iOS and iPadOS, including issues with path management, memory management, and insufficient input validation.
**Classification:** vulnerability

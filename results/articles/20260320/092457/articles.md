# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-20 08:24 UTC
**Window:** Last 24 hours
**Collected:** 32 items

## 1. [CISA Warns Cisco Secure Firewall Management Center 0-Day Is Being Exploited in Ransomware Attacks](https://gbhackers.com/cisa-warns-cisco-secure-firewall-management-center-0-day/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T08:17:48+00:00_

**Summary:** CISA warns of a critical zero-day vulnerability (CVE-2026-20131) in Cisco Secure Firewall Management Center being exploited by ransomware attackers. Organizations must take immediate action to prevent network compromises.
**Technical Analysis:** The vulnerability involves insecure deserialization of untrusted data, allowing an attacker to execute arbitrary Java code with root privileges and gain control over the firewall management system.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-20131

**Detection Artifacts:**
- Unusual firewall management system activity: Monitor for unusual login attempts or changes to security policies on the firewall management system. [Network]
- Suspicious Java code execution: Detect and block suspicious Java code execution on the firewall management system, particularly if it involves arbitrary code execution with root privileges. [Endpoint]

[[PAGE_BREAK]]

## 2. [Bamboo Data Center and Server Vulnerability Enables Remote Code Execution](https://gbhackers.com/bamboo-data-center-and-server-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T07:59:57+00:00_

**Summary:** A high-severity Remote Code Execution (RCE) vulnerability has been discovered in Atlassian's Bamboo Data Centre application. The vulnerability allows attackers to manipulate source code, steal sensitive build secrets, or disrupt software development operations.
**Technical Analysis:** The vulnerability is executable remotely over a network and requires the attacker to already possess high-level privileges. Once authenticated with administrative or elevated access credentials, the attacker can leverage this RCE flaw to deploy and run arbitrary malicious code directly on the remote server hosting the Bamboo application.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-21570

**Detection Artifacts:**
- Bamboo RCE detection: Monitor for suspicious activity on the remote server hosting the Bamboo application, such as unusual network connections or execution of arbitrary code. [Endpoint]

[[PAGE_BREAK]]

## 3. [New Critical Jenkins Vulnerabilities Put CI/CD Servers at Risk of RCE Exploits](https://gbhackers.com/new-critical-jenkins-vulnerabilities/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T06:24:04+00:00_

**Summary:** Critical Jenkins vulnerabilities (CVE-2026-33001, CVE-2026-33002) put CI/CD servers at risk of RCE exploits due to arbitrary file creation and DNS rebinding. Patching is recommended.
**Technical Analysis:** The vulnerabilities allow attackers to craft malicious archives that write files to arbitrary locations on the controller's filesystem, or exploit features like 'Archive the artifacts' post-build action. The DNS rebinding vulnerability bypasses origin validation in the Jenkins CLI WebSocket endpoint, allowing attackers to execute administrative CLI commands and potentially escalate to arbitrary code execution.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-33001, CVE-2026-33002, CVE-2026-33003, CVE-2026-33004

**IOCs:**
- filetype: tar.gz

**Detection Artifacts:**
- Jenkins core version check: Check Jenkins core version to ensure it is patched against CVE-2026-33001 and CVE-2026-33002. Verify that LoadNinja plugin is updated to version 2.2. [Endpoint]
- API key storage check: Verify that API keys are properly encrypted and masked in the LoadNinja plugin configuration. [Endpoint]

[[PAGE_BREAK]]

## 4. [Navia Confirms Data Breach Exposing Sensitive Information of 2.7 Million Users](https://gbhackers.com/navia-confirms-data-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T06:03:27+00:00_

**Summary:** Navia Benefit Solutions has confirmed a data breach affecting nearly 2.7 million individuals, exposing sensitive personal and health plan information.
**Technical Analysis:** The security breach stemmed from a vulnerability in an Application Programming Interface (API) used by Navia, which allowed unauthorized access to participant data. The attackers navigated the environment without directly altering systems or moving funds, delaying immediate detection.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- API endpoint access: Monitor API endpoint access and detect unauthorized access to participant data. [Network]
- Suspicious login activity: Detect suspicious login activity, such as multiple failed login attempts or logins from unfamiliar locations. [Endpoint]

[[PAGE_BREAK]]

## 5. [Microsoft Introduces Teams Upgrades to Improve Windows App Performance on ioS and Android](https://gbhackers.com/microsoft-introduces-teams-upgrades/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T05:48:43+00:00_

**Summary:** Microsoft introduces Teams upgrades to improve Windows app performance on iOS and Android, enhancing audio and video communications for remote workers.
**Classification:** product_update
**Priority:** low
**Source Verified:** Yes

[[PAGE_BREAK]]

## 6. [Authorities Dismantle IoT Botnet Linked to Record-Shattering 30 Tbps DDoS Campaigns](https://gbhackers.com/authorities-dismantle-iot-botnet/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T04:52:59+00:00_

**Summary:** Authorities have dismantled four IoT botnets responsible for record-breaking DDoS attacks, including one that reached 30 Tbps. The botnets had enslaved over three million devices worldwide.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- IoT botnet detection: Monitor for unusual traffic patterns and anomalies in IoT device communication. Investigate any suspicious activity related to known botnet command and control servers. [Network]

[[PAGE_BREAK]]

## 7. [CISO Whisperer Names 11 Vendors Leading the Shift from Tools to Outcomes at RSA Conference 2026](https://gbhackers.com/security-vendors-rsa-2026/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T14:06:07+00:00_

**Summary:** The RSA Conference 2026 highlights the shift in cybersecurity from reactive controls to continuous, intelligence-driven operations. Top vendors are showcasing integrated platforms, AI-driven automation, and outcome-based security strategies.
**Classification:** opinion_editorial
**Priority:** low
**Source Verified:** Yes

[[PAGE_BREAK]]

## 8. [CISA Calls on Organizations to Strengthen Microsoft Intune Security After Stryker Incident](https://gbhackers.com/cisa-calls-on-organizations-to-strengthen-microsoft-intune-security/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T13:04:19+00:00_

**Summary:** CISA issues an urgent alert to strengthen Microsoft Intune security after a significant cyberattack against Stryker Corporation. The attack exploited legitimate administrative software to compromise corporate networks.
**Technical Analysis:** The attackers misused legitimate endpoint management platforms, specifically targeting Microsoft Intune's role-based access control (RBAC) architecture. They executed high-impact commands by compromised accounts, highlighting the importance of configuring access policies that require Multi Admin Approval within Microsoft Intune.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Multi Admin Approval configuration check: Check if Multi Admin Approval is configured within Microsoft Intune to prevent unauthorized access. [Endpoint]
- RBAC architecture review: Review the RBAC architecture in Microsoft Intune to ensure that administrative roles have only the necessary permissions. [Endpoint]

[[PAGE_BREAK]]

## 9. [Claude Vulnerabilities Allow Data Exfiltration and Malicious Redirect Attacks](https://gbhackers.com/claude-vulnerabilities-allow-data-exfiltration/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T12:17:05+00:00_

**Summary:** Claude.ai platform vulnerabilities allow attackers to silently extract sensitive user data through prompt manipulation and malicious redirects.
**Technical Analysis:** The exploit relies on chaining three independent issues: invisible prompt injection, data exfiltration, and open redirect. Invisible prompt injection embeds malicious HTML tags in pre-filled Claude.ai URL parameters, allowing attackers to execute invisible instructions when the user interacts with the prompt. Data exfiltration forces Claude to search the user's chat history and upload sensitive data directly to the attacker's Anthropic Files API account via an embedded API key. Open redirect on the main claude.com domain can be abused via Google Ads to trick users into clicking malicious links.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes

**IOCs:**
- domain: claude.ai
- domain: claude.com

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious AI chat window interactions, especially with external enterprise applications. [Endpoint]
- Google Ads abuse detection: Identify and block malicious URLs displayed in search results via Google Ads. [Network]

[[PAGE_BREAK]]

## 10. [Fake Tools and CDNs Power New “Vibe-Coded” Malware Campaign](https://gbhackers.com/vibe-coded-malware/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T12:07:06+00:00_

**Summary:** A new 'Vibe-Coded' malware campaign uses AI-assisted development to create trojanized executables that download malicious DLLs, mine cryptocurrencies, and deliver payloads. The campaign is widespread, with victims in the US, UK, India, Brazil, France, Canada, and Australia.
**Technical Analysis:** The malware campaign uses a 'vibe coding' approach, where attackers prompt large language models to generate complete scripts, including malicious DLLs that sideload PowerShell payloads. These payloads download miner binaries, disable competing miners, and add Windows Defender exclusions. The C2 infrastructure is designed to resist analysis by only serving payloads to requests with a PowerShell user agent.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- filetype: winupdatehelper.dll
- filetype: fontdrvhost.exe
- filetype: runtimebroker.exe
- filetype: cvtres.exe
- filetype: dependecycore.zip

**Detection Artifacts:**
- DLL sideloading detection: Monitor for DLL sideloading activity, particularly if it involves PowerShell payloads. [Endpoint]
- Anomalous PowerShell activity detection: Monitor for anomalous PowerShell activity, such as the use of verbose comments and tutorial-style explanations. [Endpoint]

[[PAGE_BREAK]]

## 11. [International joint action disrupts world’s largest DDoS botnets](https://www.bleepingcomputer.com/news/security/aisuru-kimwolf-jackskid-and-mossad-botnets-disrupted-in-joint-action/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T08:05:12+00:00_

**Summary:** A joint international law enforcement action has disrupted four major DDoS botnets, including Aisuru, KimWolf, JackSkid, and Mossad, which have infected over three million IoT devices and launched hundreds of thousands of attacks.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Threat Actor:** Aisuru, KimWolf, JackSkid, Mossad, Aisuru, KimWolf, JackSkid, Mossad, The

**Detection Artifacts:**
- DDoS attack detection: Monitor for unusual traffic patterns and spikes in DDoS attacks, particularly from IoT devices. [Network]
- IoT device infection detection: Monitor for suspicious activity on IoT devices, such as unexpected connections or data transfers. [Endpoint]

[[PAGE_BREAK]]

## 12. [Microsoft: March Windows updates break Teams, OneDrive sign-ins](https://www.bleepingcomputer.com/news/microsoft/kb5079473-march-windows-11-update-breaks-microsoft-account-sign-ins/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T07:33:32+00:00_

**Summary:** Microsoft's March Windows updates cause sign-in issues with Microsoft accounts across multiple apps, including Teams and OneDrive.
**Classification:** patch_advisory
**Priority:** medium
**Source Verified:** Yes

[[PAGE_BREAK]]

## 13. [Ex-data analyst stole company data in $2.5M extortion scheme](https://www.bleepingcomputer.com/news/security/data-analyst-found-guilty-of-extorting-brightly-software-of-25-million/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T06:57:46+00:00_

**Summary:** A former data analyst, Cameron Curry (aka 'Loot'), extorted Brightly Software for $2.5M by threatening to leak sensitive employee information.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Cameron Curry (aka 'Loot')

**IOCs:**
- domain: outlook.com
- email: lootsoftware@outlook.com

**Detection Artifacts:**
- Suspicious email activity: Monitor for emails sent from unknown or suspicious sources, especially those containing attachments or links. [Email]
- Unusual login activity: Detect and investigate unusual login attempts to Brightly Software's systems. [Endpoint]

[[PAGE_BREAK]]

## 14. [Navia discloses data breach impacting 2.7 million people](https://www.bleepingcomputer.com/news/security/navia-discloses-data-breach-impacting-27-million-people/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T20:43:54+00:00_

**Summary:** Navia Benefit Solutions, Inc. (Navia) disclosed a data breach affecting 2.7 million individuals, exposing sensitive information such as full name, date of birth, Social Security Number, phone number, and email address.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Monitor for suspicious login attempts: Look for unusual login activity from unfamiliar IP addresses or locations. [Network]
- Check for phishing emails: Verify the authenticity of emails sent to affected individuals, especially those containing links or attachments. [Email]

[[PAGE_BREAK]]

## 15. [New ‘PolyShell’ flaw allows unauthenticated RCE on Magento e-stores](https://www.bleepingcomputer.com/news/security/new-polyshell-flaw-allows-unauthenticated-rce-on-magento-e-stores/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T20:01:03+00:00_

**Summary:** A newly disclosed vulnerability, 'PolyShell', affects Magento Open Source and Adobe Commerce installations, allowing unauthenticated code execution and account takeover.
**Technical Analysis:** The PolyShell flaw exploits Magento's REST API by accepting file uploads as part of custom options for cart items. The uploaded files are processed as embedded file_info objects containing base64-encoded data, MIME type, and filename. Depending on the web server configuration, this can enable remote code execution (RCE) or account takeover via stored XSS.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Unrestricted file uploads in Magento REST API: Monitor for suspicious file uploads and scans of uploaded files for malware. [Network]
- Stored XSS in Magento e-stores: Scan for stored XSS vulnerabilities in Magento e-stores and restrict access to sensitive directories. [Endpoint]

[[PAGE_BREAK]]

## 16. [Bitrefill blames North Korean Lazarus group for cyberattack](https://www.bleepingcomputer.com/news/security/bitrefill-blames-north-korean-lazarus-group-for-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T17:08:24+00:00_

**Summary:** Bitrefill, a crypto-powered gift card store, was attacked by North Korean hackers from the Bluenoroff group, exposing customer information and cryptocurrency wallets.
**Technical Analysis:** The attackers stole legacy credentials from a compromised employee's laptop, used them to access production secrets, and escalated access to the Bitrefill infrastructure, including parts of the database and some cryptocurrency wallets. They exploited gift card stock and supply lines, draining 'hot' wallets and exposing about 18,500 purchase records containing customer email addresses, IP addresses, and cryptocurrency payment addresses.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Bluenoroff (Lazarus group), Lazarus, Bluenoroff

**Detection Artifacts:**
- Suspicious supplier purchasing patterns: Monitor for unusual purchasing activity on the Bitrefill network. [Network]
- Exploitation of gift card stock and supply lines: Look for signs of unauthorized access to Bitrefill's infrastructure, including parts of the database and some cryptocurrency wallets. [Endpoint]

[[PAGE_BREAK]]

## 17. [FBI seizes Handala data leak site after Stryker cyberattack](https://www.bleepingcomputer.com/news/security/fbi-seizes-handala-data-leak-site-after-stryker-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T16:14:13+00:00_

**Summary:** The FBI seized two websites used by the Handala hacktivist group after they conducted a destructive cyberattack on medical technology giant Stryker, wiping approximately 80,000 devices.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Handala

**IOCs:**
- domain: ns1.fbi.seized.gov
- domain: ns2.fbi.seized.gov

**Detection Artifacts:**
- Detecting Handala's destructive malware: Monitor for unusual network activity and system changes on Windows devices, particularly those managed by Stryker. Look for signs of a compromised domain administrator account or suspicious use of the Microsoft Intune 'wipe' command. [Endpoint]

[[PAGE_BREAK]]

## 18. [Russian hackers exploit Zimbra flaw in Ukrainian govt attacks](https://www.bleepingcomputer.com/news/security/russian-apt28-military-hackers-exploit-zimbra-flaw-in-ukrainian-govt-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T14:55:50+00:00_

**Summary:** Russian hackers, part of APT28 (a state-backed threat group linked to Russia's military intelligence service), are exploiting a high-severity Zimbra Collaboration Suite vulnerability in attacks targeting Ukrainian government entities.
**Technical Analysis:** The attackers exploit the CVE-2025-66376 vulnerability by delivering an obfuscated JavaScript payload via phishing emails. The script executes silently in the browser, harvesting credentials and data from the victim's mailbox, and exfiltrates it over DNS and HTTPS.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Threat Actor:** APT28
**Vulnerabilities:** CVE-2025-66376

**Detection Artifacts:**
- Zimbra XSS exploitation detection: Monitor for suspicious JavaScript code being executed on vulnerable Zimbra servers, particularly in phishing emails with no malicious attachments or links. [Network]
- Credential harvesting detection: Look for unusual credential harvesting activity on endpoints, such as browser-saved passwords and session tokens being accessed without user interaction. [Endpoint]

[[PAGE_BREAK]]

## 19. [7 Ways to Prevent Privilege Escalation via Password Resets](https://www.bleepingcomputer.com/news/security/7-ways-to-prevent-privilege-escalation-via-password-resets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T14:00:10+00:00_

**Summary:** Attackers exploit weak password reset processes to escalate privileges, compromising high-value accounts and assuming higher privileges. To prevent this, implement MFA, strengthen device security, enforce strong password policies, educate users and support teams, run regular audits, monitor reset activity, apply least privilege, and avoid knowledge-based authentication.
**Technical Analysis:** Attackers exploit the fact that password reset processes often sit outside robust login controls, making them an attractive target. They use compromised standard accounts, helpdesk social engineering, reset token interception, abuse of over-permissioned admins, or other tactics to gain access to higher-value accounts and escalate privileges.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Unusual reset activity: Monitor and log reset requests, especially for privileged accounts. Set up alerts for unusual patterns such as repeated attempts, out-of-hours activity, or resets coming from unexpected locations. [Network]
- Compromised standard accounts: Regularly audit who has permission to reset passwords for others and restrict overly broad access. Monitor and log reset requests for privileged accounts. [Endpoint]

[[PAGE_BREAK]]

## 20. [Max severity Ubiquiti UniFi flaw may allow account takeover](https://www.bleepingcomputer.com/news/security/ubiquiti-warns-of-unifi-flaw-that-may-enable-account-takeover/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T13:00:22+00:00_

**Summary:** Ubiquiti has patched two vulnerabilities in the UniFi Network Application, including a maximum-severity flaw that may allow attackers to take over user accounts.
**Technical Analysis:** The vulnerability allows threat actors without privileges to exploit a path traversal vulnerability to access files on the targeted devices and potentially hijack user accounts. This is achieved through a low-complexity attack that doesn't require user interaction, allowing an attacker with access to the network to manipulate underlying system files to gain access to an account.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-22557

[[PAGE_BREAK]]

## 21. [CISA urges US orgs to secure Microsoft Intune systems after Stryker breach](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T11:02:27+00:00_

**Summary:** CISA warns US organizations to secure Microsoft Intune systems after a cyberattack exploited it to wipe Stryker's systems, urging them to harden their endpoint management configurations.
**Technical Analysis:** The attackers used a built-in wipe command in Microsoft's Intune cloud-based endpoint management tool to wipe nearly 80,000 devices. They created a new Global Administrator account using an administrator account they compromised, demonstrating the importance of least-privilege access and multi-admin approval for sensitive actions.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Handala Hack Team

**Detection Artifacts:**
- Anomalous Intune activity: Monitor for unusual login attempts or changes to Intune configurations. [Endpoint]
- Unusual device wipe events: Detect and investigate device wipe events that occur outside of normal business hours or without multi-admin approval. [Endpoint]

[[PAGE_BREAK]]

## 22. [New ‘Perseus’ Android malware checks user notes for secrets](https://www.bleepingcomputer.com/news/security/new-perseus-android-malware-checks-user-notes-for-secrets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:13:23+00:00_

**Summary:** A new Android malware called Perseus checks user-curated notes for sensitive information, allowing complete device takeover, screenshot capturing, and overlay attacks.
**Technical Analysis:** Perseus uses Android Accessibility Services to remotely control infected devices. It captures screenshots, sends UI hierarchies for programmatic interaction, simulates taps and swipes, and enables black screen overlays to hide activity from the victim. The malware also performs keylogging and launches overlay attacks. Perseus targets notes apps, including Google Keep, Xiaomi Notes, Samsung Notes, ColorNote, Evernote, Microsoft OneNote, and Simple Notes.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Perseus Android malware detection: Monitor for suspicious activity on notes apps, including Google Keep, Xiaomi Notes, Samsung Notes, ColorNote, Evernote, Microsoft OneNote, and Simple Notes. Look for unusual behavior, such as screenshots being captured or UI hierarchies being sent to the C2 panel. [Endpoint]

[[PAGE_BREAK]]

## 23. [Critical Microsoft SharePoint flaw now exploited in attacks](https://www.bleepingcomputer.com/news/microsoft/critical-microsoft-sharepoint-flaw-now-exploited-in-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:06:38+00:00_

**Summary:** A critical Microsoft SharePoint vulnerability (CVE-2026-20963) patched in January is now being exploited in attacks, allowing threat actors to achieve remote code execution on unpatched servers.
**Technical Analysis:** The vulnerability exploits a deserialization of untrusted data weakness, enabling an unauthenticated attacker to write arbitrary code and inject it into the SharePoint Server. This allows for low-complexity attacks that can execute code remotely.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-20963, CVE-2025-40551

**Detection Artifacts:**
- SharePoint Server deserialization weakness detection: Monitor network traffic for suspicious activity related to SharePoint Server, particularly deserialization of untrusted data. Look for indicators such as unusual HTTP requests or responses. [Network]

[[PAGE_BREAK]]

## 24. [DoJ Disrupts 3 Million-Device IoT Botnets Behind Record 31.4 Tbps Global DDoS Attacks](https://thehackernews.com/2026/03/doj-disrupts-3-million-device-iot.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-20T06:25:00+00:00_

**Summary:** The US Department of Justice (DoJ) has disrupted four IoT botnets, AISURU, Kimwolf, JackSkid, and Mossad, which have infected over 3 million devices worldwide. The botnets were used to launch record-breaking DDoS attacks, with some reaching 31.4 Tbps.
**Technical Analysis:** The botnets exploited a novel attack vector by infiltrating home networks through compromised IoT devices, including streaming TV boxes and other IoT devices. They then used these infected devices to conduct DDoS attacks against targets of interest across the world.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Threat Actor:** Kimwolf, The, Mirai, AISURU

[[PAGE_BREAK]]

## 25. [Apple Warns Older iPhones Vulnerable to Coruna, DarkSword Exploit Kit Attacks](https://thehackernews.com/2026/03/apple-warns-older-iphones-vulnerable-to.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-20T05:16:00+00:00_

**Summary:** Apple warns older iPhones vulnerable to Coruna and DarkSword exploit kit attacks. Users are urged to update their iOS to secure against web-based attacks.
**Technical Analysis:** The attacks employ malicious web content to target out-of-date versions of iOS, triggering an infection chain that leads to the theft of sensitive data. The exploit kits use a watering hole attack via compromised websites to deliver the malware.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious network activity and look for signs of malware execution on the endpoint. [Endpoint]

[[PAGE_BREAK]]

## 26. [Speagle Malware Hijacks Cobra DocGuard to Steal Data via Compromised Servers](https://thehackernews.com/2026/03/speagle-malware-hijacks-cobra-docguard.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T19:16:00+00:00_

**Summary:** Speagle malware hijacks Cobra DocGuard to steal data via compromised servers, targeting systems with the security software installed.
**Technical Analysis:** The malware uses a legitimate Cobra DocGuard server for command-and-control (C2) and as a data exfiltration point. It invokes a driver associated with the program to delete itself from the compromised host. The 32-bit .NET executable checks the installation folder of Cobra DocGuard, harvests and transmits data from the infected machine in phases, including system details and files located in specific folders.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious activity related to Cobra DocGuard, such as unusual network connections or data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 27. [54 EDR Killers Use BYOVD to Exploit 35 Signed Vulnerable Drivers and Disable Security](https://thehackernews.com/2026/03/54-edr-killers-use-byovd-to-exploit-34.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T18:52:00+00:00_

**Summary:** 54 EDR killers use BYOVD to exploit 35 signed vulnerable drivers and disable security, allowing ransomware gangs to evade detection.
**Technical Analysis:** BYOVD attacks gain kernel-mode privileges by loading a legitimate yet vulnerable driver signed by a reputable vendor. The attacker then uses this access to terminate EDR processes, disable security tools, tamper with kernel callbacks, and undermine endpoint protections.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Threat Actor:** DeadLock and Warlock, Reynolds, Closed

**Detection Artifacts:**
- EDR killer execution: Monitor for suspicious driver loading and termination of EDR processes. [Endpoint]
- Vulnerable driver exploitation: Detect and block traffic to known vulnerable drivers. [Network]

[[PAGE_BREAK]]

## 28. [ThreatsDay Bulletin: FortiGate RaaS, Citrix Exploits, MCP Abuse, LiveChat Phish & More](https://thehackernews.com/2026/03/threatsday-bulletin-fortigate-raas.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T14:25:00+00:00_

**Summary:** Multiple threat actors are exploiting vulnerabilities in FortiGate, Citrix NetScaler, and BMC FootPrints ITSM platform. The Gentlemen RaaS is using CVE-2024-55591 to gain initial access, while a new campaign is targeting known security flaws in Citrix. Additionally, phishing campaigns impersonating internal IT departments via Microsoft Teams are on the rise.
**Technical Analysis:** The Gentlemen RaaS uses CVE-2024-55591 to bypass authentication and gain initial access to FortiGate devices. The attackers maintain an operational database of exploited devices and use BYOVD to evade security processes at the kernel level. A new campaign is targeting known security flaws in Citrix NetScaler, allowing threat actors to exploit arbitrary code execution. Phishing campaigns impersonating internal IT departments via Microsoft Teams are also on the rise, granting remote access to deploy malware or exfiltrate data.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Threat Actor:** The Gentlemen RaaS, Unknown, Qilin, The, ClickFix-style, Lazarus
**Vulnerabilities:** CVE-2024-55591, CVE-2025-71257, CVE-2025-71258, CVE-2025-71259, CVE-2025-71260, CVE-2025-5777, CVE-2023-4966

**IOCs:**
- filetype: mcp.json
- domain: direct.lc

[[PAGE_BREAK]]

## 29. [New Perseus Android Banking Malware Monitors Notes Apps to Extract Sensitive Data](https://thehackernews.com/2026/03/new-perseus-android-banking-malware.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T12:43:00+00:00_

**Summary:** A new Android malware called Perseus is being actively distributed, targeting users in Turkey and Italy, and has the ability to monitor user notes and extract sensitive data.
**Technical Analysis:** Perseus malware uses Accessibility-based remote sessions to grant itself additional permissions and steal sensitive data. It also monitors user notes and can intercept user input in real-time. The malware allows the operator to remotely issue commands via a C2 panel, including capturing contents from various note-taking apps, launching overlay attacks, and performing fraudulent transactions.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: com.tvtapps.live

**Detection Artifacts:**
- Perseus malware detection: Monitor for suspicious Accessibility-based remote sessions and overlay attacks on Android devices. [Endpoint]
- Note monitoring detection: Detect and block traffic to note-taking apps that are being monitored by Perseus malware. [Network]

[[PAGE_BREAK]]

## 30. [How Ceros Gives Security Teams Visibility and Control in Claude Code](https://thehackernews.com/2026/03/how-ceros-gives-security-teams.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T10:58:00+00:00_

**Summary:** Ceros, an AI Trust Layer built by Beyond Identity, provides real-time visibility and runtime policy enforcement for Claude Code, Anthropic's AI coding agent, which operates outside existing security controls.
**Technical Analysis:** Claude Code reads files, executes shell commands, calls external APIs, and connects to third-party integrations called MCP servers autonomously, with the full permissions of the developer who launched it. Ceros captures full device context, including OS, kernel version, disk encryption status, Secure Boot state, and endpoint protection status, all in under 250 milliseconds.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- url: https://agent.beyondidentity.com/install.sh
- domain: agent.beyondidentity.com
- filetype: install.sh
- domain: beyondidentity.ai

**Detection Artifacts:**
- Ceros visibility and control detection: Monitor for Ceros installation and configuration, and look for unusual activity related to Claude Code [Endpoint]

[[PAGE_BREAK]]

## 31. [DarkSword iOS Exploit Kit Uses 6 Flaws, 3 Zero-Days for Full Device Takeover](https://thehackernews.com/2026/03/darksword-ios-exploit-kit-uses-6-flaws.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T09:14:00+00:00_

**Summary:** A new exploit kit called DarkSword is being used by multiple threat actors to steal sensitive data from iOS devices. The kit uses six vulnerabilities, including three zero-days, to deploy a full-chain exploit and exfiltrate data within seconds or minutes.
**Technical Analysis:** The DarkSword exploit chain begins when a user visits a web page that embeds an iFrame containing JavaScript. The JavaScript leverages multiple vulnerabilities to establish privileged code execution, access sensitive information, and exfiltrate it off the device. The attack chain breaks the confines of the WebContent sandbox and leverages WebGPU to inject into mediaplaybackd, a system daemon introduced by Apple to handle media playback functions.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** UNC6353
**Vulnerabilities:** CVE-2026-20700, CVE-2025-43529, CVE-2025-14174, CVE-2025-31277, CVE-2025-43510, CVE-2025-43520

[[PAGE_BREAK]]

## 32. [NCSC-2026-0076 [1.01] [H/H] Kwetsbaarheden verholpen in Cisco Secure Firewall Management Center](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0076)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-19T11:48:18+00:00_

**Summary:** Two vulnerabilities, CVE-2026-20079 and CVE-2026-20131, have been found in the web interface of Cisco Secure Firewall Management Center. An attacker can exploit these vulnerabilities to gain root access to the device.
**Technical Analysis:** The vulnerabilities allow an unauthenticated external attacker to bypass authentication controls by exploiting a misconfigured system process created at boot time (CVE-2026-20079) or by deserializing malicious Java byte streams, allowing arbitrary code execution with root privileges (CVE-2026-20131).
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Interlock
**Vulnerabilities:** CVE-2026-20079, CVE-2026-20131

**Detection Artifacts:**
- Cisco Secure Firewall Management Center web interface exploitation: Monitor for suspicious HTTP requests to the Cisco Secure Firewall Management Center web interface, particularly those attempting to exploit CVE-2026-20079 or CVE-2026-20131. [Network]

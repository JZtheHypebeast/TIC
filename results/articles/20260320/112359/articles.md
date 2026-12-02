# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-20 10:23 UTC
**Window:** Last 48 hours
**Collected:** 46 items

## 1. [CISA Warns Cisco Secure Firewall Management Center 0-Day Is Being Exploited in Ransomware Attacks](https://gbhackers.com/cisa-warns-cisco-secure-firewall-management-center-0-day/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T08:17:48+00:00_

**Summary:** CISA warns of active exploitation of a critical zero-day vulnerability (CVE-2026-20131) in Cisco Secure Firewall Management Center, allowing ransomware attackers to gain root access and compromise enterprise networks.
**Technical Analysis:** The vulnerability involves insecure deserialization of untrusted data by the web-based management interface, allowing malicious actors to manipulate information and force the system to execute harmful commands. This can be exploited remotely without valid login credentials, granting arbitrary Java code execution with root privileges.
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-20131

**Detection Artifacts:**
- Cisco Secure Firewall Management Center deserialization vulnerability detection: Monitor for suspicious traffic to the management interface, particularly if it involves untrusted data streams or malicious command execution. [Network]
- Firewall management system compromise detection: Look for signs of unauthorized access or manipulation of firewall policies, such as changes to security settings or logging configurations. [Endpoint]

[[PAGE_BREAK]]

## 2. [Bamboo Data Center and Server Vulnerability Enables Remote Code Execution](https://gbhackers.com/bamboo-data-center-and-server-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T07:59:57+00:00_

**Summary:** A high-severity Remote Code Execution (RCE) vulnerability has been discovered in Atlassian's Bamboo Data Centre application, tracked as CVE-2026-21570. This allows attackers to manipulate source code, steal sensitive build secrets, or disrupt software development operations.
**Technical Analysis:** The vulnerability is executable remotely over a network and requires the attacker to already possess high-level privileges. Once authenticated with administrative or elevated access credentials, the attacker can leverage this RCE flaw to deploy and run arbitrary malicious code directly on the remote server hosting the Bamboo application.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-21570

**Detection Artifacts:**
- Bamboo RCE detection: Monitor for suspicious network activity related to the exploitation of CVE-2026-21570, such as unusual login attempts or execution of malicious code. [Network]

[[PAGE_BREAK]]

## 3. [New Critical Jenkins Vulnerabilities Put CI/CD Servers at Risk of RCE Exploits](https://gbhackers.com/new-critical-jenkins-vulnerabilities/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T06:24:04+00:00_

**Summary:** Multiple critical vulnerabilities have been discovered in Jenkins CI/CD servers, allowing for arbitrary file creation, credential exposure, and remote code execution (RCE). Administrators must prioritize patching to secure their build pipelines.
**Technical Analysis:** The vulnerabilities stem from how Jenkins processes symbolic links when extracting archives. Attackers can craft malicious archives that write files to arbitrary locations on the controller's filesystem, allowing for RCE. The LoadNinja plugin also suffers from medium-severity vulnerabilities related to API key storage and masking.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-33001, CVE-2026-33002, CVE-2026-33003, CVE-2026-33004

**IOCs:**
- filetype: tar.gz

**Detection Artifacts:**
- Jenkins RCE detection: Monitor for suspicious file creation or modification on Jenkins controllers, particularly in the JENKINS_HOME/init.groovy.d/ directory. [Endpoint]
- LoadNinja plugin vulnerability detection: Monitor for API key exposure or unauthorized access to LoadNinja plugin configurations. [Network]

[[PAGE_BREAK]]

## 4. [Navia Confirms Data Breach Exposing Sensitive Information of 2.7 Million Users](https://gbhackers.com/navia-confirms-data-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T06:03:27+00:00_

**Summary:** Navia Benefit Solutions has confirmed a data breach affecting nearly 2.7 million individuals, exposing sensitive personal and health plan information.
**Technical Analysis:** The security breach stemmed from a vulnerability in an Application Programming Interface (API) used by Navia, allowing unauthorized access to participant data. The attackers exploited this flaw to obtain read-only access to participant data without directly altering systems or moving funds, delaying immediate detection.
**Classification:** malware_campaign

**Detection Artifacts:**
- API endpoint access: Monitor API endpoint access and detect unauthorized activity. [Network]
- Suspicious login attempts: Detect suspicious login attempts and monitor user behavior. [Endpoint]

[[PAGE_BREAK]]

## 5. [Microsoft Introduces Teams Upgrades to Improve Windows App Performance on ioS and Android](https://gbhackers.com/microsoft-introduces-teams-upgrades/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T05:48:43+00:00_

**Summary:** Microsoft has released an update to Microsoft Teams that improves performance on iOS and Android devices by offloading media processing from virtualized sessions to local hardware.
**Classification:** product_update

[[PAGE_BREAK]]

## 6. [Authorities Dismantle IoT Botnet Linked to Record-Shattering 30 Tbps DDoS Campaigns](https://gbhackers.com/authorities-dismantle-iot-botnet/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T04:52:59+00:00_

**Summary:** Authorities have dismantled four IoT botnets linked to record-breaking DDoS attacks, including one that reached 30 Tbps. The botnets had enslaved over three million devices worldwide, with hundreds of thousands located in the US.
**Classification:** active_exploitation

**Detection Artifacts:**
- DDoS attack detection: Monitor network traffic for signs of DDoS attacks, such as high-volume traffic floods. Investigate IP addresses and domains involved in the attack. [Network]

[[PAGE_BREAK]]

## 7. [CISO Whisperer Names 11 Vendors Leading the Shift from Tools to Outcomes at RSA Conference 2026](https://gbhackers.com/security-vendors-rsa-2026/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T14:06:07+00:00_

**Summary:** The RSA Conference 2026 highlights the shift in cybersecurity from reactive controls to continuous, intelligence-driven operations. Top vendors are showcasing integrated platforms, AI-driven automation, and outcome-based security strategies.
**Classification:** opinion_editorial

[[PAGE_BREAK]]

## 8. [CISA Calls on Organizations to Strengthen Microsoft Intune Security After Stryker Incident](https://gbhackers.com/cisa-calls-on-organizations-to-strengthen-microsoft-intune-security/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T13:04:19+00:00_

**Summary:** CISA has issued an urgent alert to strengthen Microsoft Intune security after a significant cyberattack against Stryker Corporation. Malicious actors are targeting endpoint management platforms by misusing legitimate administrative software.
**Technical Analysis:** The attack involves malicious actors exploiting the principle of least privilege by using compromised accounts to execute high-impact commands in endpoint management platforms. This is done by misusing legitimate administrative software, such as Microsoft Intune's role-based access control (RBAC) architecture.
**Classification:** active_exploitation

**Detection Artifacts:**
- Multi Admin Approval in Microsoft Intune: Monitor for attempts to execute high-impact commands without Multi Admin Approval in Microsoft Intune. [Endpoint]
- Phishing-resistant MFA in Microsoft Entra ID: Monitor for unauthorized attempts to access administrative accounts using phishing-resistant MFA in Microsoft Entra ID. [Authentication]

[[PAGE_BREAK]]

## 9. [Claude Vulnerabilities Allow Data Exfiltration and Malicious Redirect Attacks](https://gbhackers.com/claude-vulnerabilities-allow-data-exfiltration/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T12:17:05+00:00_

**Summary:** A vulnerability sequence dubbed 'Claudy Day' allows attackers to silently extract sensitive user data through prompt manipulation and malicious redirects within Anthropic's Claude.ai platform.
**Technical Analysis:** The exploit relies on chaining three independent issues: invisible prompt injection, data exfiltration, and open redirect. Invisible prompt injection embeds malicious HTML tags in pre-filled Claude.ai URL parameters, allowing attackers to execute invisible instructions when the user interacts with the prompt. Data exfiltration forces Claude to search the user's chat history and upload sensitive data directly to the attacker's Anthropic Files API account via an embedded attacker-controlled API key. Open redirect vulnerability on the main claude.com domain can be abused via Google Ads to trick users into clicking malicious links.
**Classification:** active_exploitation

**IOCs:**
- domain: claude.ai
- domain: claude.com

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious activity in Claude.ai platform, particularly around prompt manipulation and data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 10. [Fake Tools and CDNs Power New “Vibe-Coded” Malware Campaign](https://gbhackers.com/vibe-coded-malware/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T12:07:06+00:00_

**Summary:** A new 'Vibe-Coded' malware campaign uses AI-assisted development to create trojanized executables that mine cryptocurrency and deliver malware. The attackers use large language models (LLMs) to generate or refine key pieces of their kill chain, making it easier to launch new campaigns at scale.
**Technical Analysis:** The malware campaign uses a DLL sideloading technique to execute a malicious PowerShell payload in memory, avoiding obvious on-disk indicators. The DLL creates a Windows service named 'Microsoft Console Host' that launches a PowerShell command to generate time-based C2 domains using Unix timestamps. The resulting domain changes roughly every 58 days, complicating static blocking.
**Classification:** malware_campaign

**IOCs:**
- filetype: winupdatehelper.dll
- filetype: fontdrvhost.exe
- filetype: runtimebroker.exe
- filetype: cvtres.exe
- filetype: dependecycore.zip

**Detection Artifacts:**
- DLL sideloading detection: Monitor for DLL sideloading attempts and block suspicious activity. [Endpoint]
- Anomalous PowerShell activity detection: Monitor for anomalous PowerShell activity and block suspicious commands. [Endpoint]

[[PAGE_BREAK]]

## 11. [Musician admits to $10M streaming royalty fraud using AI bots](https://www.bleepingcomputer.com/news/security/musician-pleads-guilty-to-10m-streaming-fraud-powered-by-ai-bots/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T09:33:33+00:00_

**Summary:** A musician, Michael Smith, has pleaded guilty to collecting over $10M in royalty payments through a massive streaming royalty fraud scheme using AI bots on various music platforms.
**Classification:** malware_campaign
**Threat Actor:** Michael Smith

**Detection Artifacts:**
- AI-generated song streaming detection: Monitor for unusual patterns of AI-generated songs being streamed on music platforms, particularly if the streams are coming from a large number of bot accounts. [Network]

[[PAGE_BREAK]]

## 12. [International joint action disrupts world’s largest DDoS botnets](https://www.bleepingcomputer.com/news/security/aisuru-kimwolf-jackskid-and-mossad-botnets-disrupted-in-joint-action/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T08:05:12+00:00_

**Summary:** International joint action disrupts world's largest DDoS botnets, including Aisuru, KimWolf, JackSkid, and Mossad, which have infected over three million IoT devices.
**Classification:** active_exploitation
**Threat Actor:** Aisuru, KimWolf, JackSkid, Mossad

**Detection Artifacts:**
- DDoS attack detection: Monitor for unusual network traffic patterns, such as a sudden increase in requests per second. [Network]
- IoT device infection detection: Monitor for suspicious activity on IoT devices, such as unexpected login attempts or changes to system settings. [Endpoint]

[[PAGE_BREAK]]

## 13. [Microsoft: March Windows updates break Teams, OneDrive sign-ins](https://www.bleepingcomputer.com/news/microsoft/kb5079473-march-windows-11-update-breaks-microsoft-account-sign-ins/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T07:33:32+00:00_

**Summary:** Microsoft's March Windows updates cause sign-in issues with Microsoft accounts across multiple apps, including Teams and OneDrive.
**Classification:** patch_advisory

[[PAGE_BREAK]]

## 14. [Ex-data analyst stole company data in $2.5M extortion scheme](https://www.bleepingcomputer.com/news/security/data-analyst-found-guilty-of-extorting-brightly-software-of-25-million/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T06:57:46+00:00_

**Summary:** A former data analyst, Cameron Curry, extorted Brightly Software for $2.5M by threatening to leak sensitive employee information.
**Classification:** active_exploitation
**Threat Actor:** Cameron Curry, Loot

**IOCs:**
- domain: outlook.com
- email: lootsoftware@outlook.com

**Detection Artifacts:**
- Suspicious extortion emails from unknown sender: Monitor employee email accounts for suspicious messages with attachments containing sensitive information. [Email]
- Unusual financial transactions involving cryptocurrency: Watch for unusual Bitcoin transactions, especially those exceeding $7,000. [Financial]

[[PAGE_BREAK]]

## 15. [Navia discloses data breach impacting 2.7 million people](https://www.bleepingcomputer.com/news/security/navia-discloses-data-breach-impacting-27-million-people/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T20:43:54+00:00_

**Summary:** Navia Benefit Solutions, Inc. (Navia) disclosed a data breach affecting 2.7 million individuals, exposing sensitive information such as full name, date of birth, Social Security Number, phone number, and email address.
**Classification:** malware_campaign

**Detection Artifacts:**
- Data breach detection: Monitor network traffic for suspicious activity, such as unauthorized access to sensitive information. [Network]

[[PAGE_BREAK]]

## 16. [New ‘PolyShell’ flaw allows unauthenticated RCE on Magento e-stores](https://www.bleepingcomputer.com/news/security/new-polyshell-flaw-allows-unauthenticated-rce-on-magento-e-stores/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T20:01:03+00:00_

**Summary:** A newly disclosed vulnerability dubbed 'PolyShell' affects all Magento Open Source and Adobe Commerce stable version 2 installations, allowing unauthenticated code execution and account takeover. Sansec warns that automated attacks are expected to start soon.
**Technical Analysis:** The PolyShell flaw is rooted in Magento's REST API accepting file uploads as part of the custom options for the cart item. The file is written to pub/media/custom_options/quote/ on the server, where it can be executed remotely or lead to account takeover via stored XSS.
**Classification:** vulnerability

**Detection Artifacts:**
- Verify web server configuration to prevent access to pub/media/custom_options/: Check for unusual traffic or access patterns related to the upload directory. [Network]
- Scan stores for uploaded shells, backdoors, or other malware: Monitor for suspicious files or processes in the custom options directory. [Endpoint]

[[PAGE_BREAK]]

## 17. [Bitrefill blames North Korean Lazarus group for cyberattack](https://www.bleepingcomputer.com/news/security/bitrefill-blames-north-korean-lazarus-group-for-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T17:08:24+00:00_

**Summary:** Bitrefill, a crypto-powered gift card store, was attacked by North Korean hackers from the Lazarus group (Bluenoroff), compromising customer data and cryptocurrency wallets.
**Technical Analysis:** The attackers stole legacy credentials from an employee's laptop, used them to access production secrets, and escalated access to the Bitrefill infrastructure, including parts of the database and some cryptocurrency wallets. They exploited gift card stock and supply lines, draining 'hot' wallets and exposing 18,500 purchase records containing customer email addresses, IP addresses, and cryptocurrency payment addresses.
**Classification:** active_exploitation
**Threat Actor:** Lazarus, Bluenoroff

**Detection Artifacts:**
- Suspicious supplier purchasing patterns: Monitor for unusual purchasing activity from suppliers, especially if it involves exploiting gift card stock and supply lines. [Network]
- Exposure of customer data and cryptocurrency wallets: Monitor for exposure of sensitive information, such as customer email addresses, IP addresses, and cryptocurrency payment addresses. [Endpoint]

[[PAGE_BREAK]]

## 18. [FBI seizes Handala data leak site after Stryker cyberattack](https://www.bleepingcomputer.com/news/security/fbi-seizes-handala-data-leak-site-after-stryker-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T16:14:13+00:00_

**Summary:** The FBI seized two websites used by the Handala hacktivist group after they conducted a destructive cyberattack on medical technology giant Stryker, wiping approximately 80,000 devices.
**Classification:** active_exploitation
**Threat Actor:** Handala

**IOCs:**
- domain: ns1.fbi.seized.gov
- domain: ns2.fbi.seized.gov

**Detection Artifacts:**
- Handala website seizure detection: Monitor for the seizure of Handala websites and investigate any suspicious activity related to the group. [Network]

[[PAGE_BREAK]]

## 19. [Russian hackers exploit Zimbra flaw in Ukrainian govt attacks](https://www.bleepingcomputer.com/news/security/russian-apt28-military-hackers-exploit-zimbra-flaw-in-ukrainian-govt-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T14:55:50+00:00_

**Summary:** Russian hackers, part of APT28 (state-backed threat group linked to Russia's military intelligence service), are exploiting a Zimbra flaw in attacks targeting Ukrainian government entities.
**Technical Analysis:** The attackers exploit a stored cross-site scripting (XSS) vulnerability in the Zimbra Collaboration Suite (ZCS), allowing them to gain remote code execution (RCE) and compromise the Zimbra server and the target's email account. The XSS flaw is triggered when an unauthenticated attacker sends a malicious email with an obfuscated JavaScript payload that exploits the CVE-2025-66376 vulnerability.
**Classification:** active_exploitation
**Threat Actor:** APT28, Fancy Bear, Strontium, APT29, Cozy Bear, Midnight Blizzard
**Vulnerabilities:** CVE-2025-66376

**Detection Artifacts:**
- Zimbra XSS exploitation detection: Monitor for suspicious email traffic with obfuscated JavaScript payloads and detect RCE attempts on Zimbra servers. [Network]
- Phishing campaign detection: Identify phishing campaigns using similar tactics, techniques, and procedures (TTPs) as the APT28 group. [Email]

[[PAGE_BREAK]]

## 20. [7 Ways to Prevent Privilege Escalation via Password Resets](https://www.bleepingcomputer.com/news/security/7-ways-to-prevent-privilege-escalation-via-password-resets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T14:00:10+00:00_

**Summary:** Attackers exploit weak password reset processes to escalate privileges and access higher-value accounts; 7 ways to secure password resets are outlined.
**Technical Analysis:** Attackers use compromised standard accounts, helpdesk social engineering, reset token interception, and abuse of over-permissioned admins to escalate privileges. Secure MFA, strong password policies, device security, user education, regular audits, least privilege, and avoiding knowledge-based authentication can prevent these attacks.
**Classification:** vulnerability

**Detection Artifacts:**
- Unusual reset activity: Monitor and alert on unusual patterns such as repeated attempts, out-of-hours activity, or resets coming from unexpected locations. [Network]
- Weak password policies: Identify and remediate weak password policies that allow attackers to easily reset passwords. [Endpoint]

[[PAGE_BREAK]]

## 21. [Max severity Ubiquiti UniFi flaw may allow account takeover](https://www.bleepingcomputer.com/news/security/ubiquiti-warns-of-unifi-flaw-that-may-enable-account-takeover/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T13:00:22+00:00_

**Summary:** Ubiquiti has patched two vulnerabilities in the UniFi Network Application, including a maximum-severity flaw that may allow attackers to take over user accounts.
**Technical Analysis:** The vulnerability is a path traversal issue that allows an attacker with access to the network to exploit a weakness in the UniFi Network Application and potentially hijack user accounts. This can be done through low-complexity attacks without requiring user interaction.
**Classification:** vulnerability
**Vulnerabilities:** CVE-2026-22557

**Detection Artifacts:**
- UniFi Network Application path traversal detection: Monitor network traffic for suspicious activity related to the UniFi Network Application, such as unauthorized access to files or user account hijacking. [Network]
- Authenticated NoSQL Injection detection: Monitor network traffic for signs of Authenticated NoSQL Injection attacks, such as unusual database queries or privilege escalation attempts. [Network]

[[PAGE_BREAK]]

## 22. [CISA urges US orgs to secure Microsoft Intune systems after Stryker breach](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T11:02:27+00:00_

**Summary:** CISA warns US organizations to secure Microsoft Intune systems after a cyberattack exploited it to wipe nearly 80,000 devices at Stryker Corporation.
**Technical Analysis:** The attackers used a built-in wipe command in Microsoft's Intune cloud-based endpoint management tool to erase data. They created a new Global Administrator account after compromising an administrator account and then carried out the attack using this new account.
**Classification:** active_exploitation
**Threat Actor:** Handala

**Detection Artifacts:**
- Unusual Intune activity: Monitor for unusual activity in the Intune endpoint management tool, such as creation of new Global Administrator accounts or use of built-in wipe commands. [Endpoint]

[[PAGE_BREAK]]

## 23. [New ‘Perseus’ Android malware checks user notes for secrets](https://www.bleepingcomputer.com/news/security/new-perseus-android-malware-checks-user-notes-for-secrets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:13:23+00:00_

**Summary:** A new Android malware called Perseus checks user-curated notes for sensitive information, such as passwords, recovery phrases, or financial data. It allows complete device takeover, screenshot capturing, and overlay attacks.
**Technical Analysis:** Perseus abuses Android Accessibility Services to give operators full remote control over infected devices. It captures screenshots continuously, streams them to the operator, and enables keylogging. The malware also targets notes apps, including Google Keep, Xiaomi Notes, Samsung Notes, ColorNote, Evernote, Microsoft OneNote, and Simple Notes.
**Classification:** malware_campaign

**Detection Artifacts:**
- Perseus Android malware detection: Monitor for suspicious activity on notes apps, such as Google Keep, Xiaomi Notes, Samsung Notes, ColorNote, Evernote, Microsoft OneNote, and Simple Notes. Look for unusual access to sensitive information or data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 24. [Critical Microsoft SharePoint flaw now exploited in attacks](https://www.bleepingcomputer.com/news/microsoft/critical-microsoft-sharepoint-flaw-now-exploited-in-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:06:38+00:00_

**Summary:** A critical Microsoft SharePoint vulnerability (CVE-2026-20963) patched in January is now being exploited in attacks, allowing unauthenticated attackers to execute arbitrary code remotely. Affected versions include SharePoint Enterprise Server 2016, SharePoint Server 2019, and SharePoint Server Subscription Edition.
**Technical Analysis:** The vulnerability exploits a deserialization of untrusted data weakness, enabling threat actors to inject and execute code remotely on the SharePoint Server without privileges. This is achieved through a network-based attack, where an attacker can write arbitrary code to inject and execute code remotely.
**Classification:** active_exploitation
**Vulnerabilities:** CVE-2026-20963, CVE-2025-40551

**Detection Artifacts:**
- SharePoint Server Deserialization Vulnerability Detection: Monitor network traffic for suspicious deserialization attempts and identify potential exploitation of the CVE-2026-20963 vulnerability. [Network]

[[PAGE_BREAK]]

## 25. [Aura confirms data breach exposing 900,000 marketing contacts](https://www.bleepingcomputer.com/news/security/aura-confirms-data-breach-exposing-900-000-marketing-contacts/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-18T22:56:50+00:00_

**Summary:** Aura confirms data breach exposing 900,000 marketing contacts with names and email addresses.
**Classification:** vulnerability

[[PAGE_BREAK]]

## 26. [DoJ Disrupts 3 Million-Device IoT Botnets Behind Record 31.4 Tbps Global DDoS Attacks](https://thehackernews.com/2026/03/doj-disrupts-3-million-device-iot.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-20T06:25:00+00:00_

**Summary:** The US Department of Justice (DoJ) has disrupted four IoT botnets, including AISURU, Kimwolf, JackSkid, and Mossad, which have infected over 3 million devices worldwide. The botnets were used to conduct record-breaking DDoS attacks, with some reaching 31.4 Tbps.
**Technical Analysis:** The botnets exploited a novel attack vector by infiltrating home networks through compromised IoT devices, including streaming TV boxes and other smart devices. They then used these infected devices to conduct DDoS attacks against targets of interest across the world.
**Classification:** tooling_kit
**Threat Actor:** Kimwolf, AISURU, JackSkid, Mossad, Butler, Dort

[[PAGE_BREAK]]

## 27. [Apple Warns Older iPhones Vulnerable to Coruna, DarkSword Exploit Kit Attacks](https://thehackernews.com/2026/03/apple-warns-older-iphones-vulnerable-to.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-20T05:16:00+00:00_

**Summary:** Apple warns older iPhones vulnerable to Coruna and DarkSword exploit kit attacks. Users are urged to update their iOS to secure against web-based attacks.
**Technical Analysis:** The attacks employ malicious web content to target out-of-date versions of iOS, triggering an infection chain that leads to the theft of sensitive data. The exploit kits use a watering hole attack via compromised websites to deliver the malware.
**Classification:** tooling_kit

**Detection Artifacts:**
- Malicious web content detection: Monitor for suspicious web traffic and detect malicious content being delivered via compromised websites. [Network]
- Outdated iOS version detection: Identify devices running outdated versions of iOS and prompt users to update their software. [Endpoint]

[[PAGE_BREAK]]

## 28. [Speagle Malware Hijacks Cobra DocGuard to Steal Data via Compromised Servers](https://thehackernews.com/2026/03/speagle-malware-hijacks-cobra-docguard.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T19:16:00+00:00_

**Summary:** Speagle malware hijacks Cobra DocGuard to steal data via compromised servers, targeting systems with the software installed.
**Technical Analysis:** The malware uses a legitimate Cobra DocGuard server for command-and-control (C2) and as a data exfiltration point. It invokes a driver associated with the program to delete itself from the compromised host. The 32-bit .NET executable checks the installation folder of Cobra DocGuard, then proceeds to harvest and transmit data from the infected machine in phases.
**Classification:** tooling_kit
**Threat Actor:** Dongfeng-27, DF-27

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious activity related to Cobra DocGuard, such as unusual network traffic or data exfiltration. [Endpoint]

[[PAGE_BREAK]]

## 29. [54 EDR Killers Use BYOVD to Exploit 35 Signed Vulnerable Drivers and Disable Security](https://thehackernews.com/2026/03/54-edr-killers-use-byovd-to-exploit-34.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T18:52:00+00:00_

**Summary:** 54 EDR (Endpoint Detection and Response) killers use BYOVD (Bring Your Own Vulnerable Driver) technique to exploit 35 signed vulnerable drivers, disabling security controls before executing ransomware.
**Technical Analysis:** BYOVD attacks gain kernel-mode privileges by loading a legitimate yet vulnerable driver signed by a reputable vendor. This allows attackers to terminate EDR processes, disable security tools, and tamper with kernel callbacks, ultimately abusing Microsoft's driver trust model to evade defenses.
**Classification:** tooling_kit
**Threat Actor:** DeadLock, Warlock, Reynolds

**Detection Artifacts:**
- EDR killer execution: Monitor for suspicious driver loading and termination of EDR processes. [Endpoint]
- Vulnerable driver exploitation: Detect and block traffic related to vulnerable drivers being loaded or exploited. [Network]

[[PAGE_BREAK]]

## 30. [ThreatsDay Bulletin: FortiGate RaaS, Citrix Exploits, MCP Abuse, LiveChat Phish & More](https://thehackernews.com/2026/03/threatsday-bulletin-fortigate-raas.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T14:25:00+00:00_

**Summary:** Multiple threat actors are exploiting vulnerabilities in FortiGate, Citrix NetScaler, and BMC FootPrints ITSM platforms.
**Technical Analysis:** The Gentlemen RaaS operation uses CVE-2024-55591, a critical authentication bypass vulnerability in FortiOS/FortiProxy, for initial access. The group maintains an operational database of exploited FortiGate devices and brute-forced VPN credentials. They employ defense evasion via BYOVD to terminate security processes at the kernel level.
**Classification:** tooling_kit
**Threat Actor:** Gentlemen, Lazarus, Qilin
**Vulnerabilities:** CVE-2024-55591, CVE-2025-71257, CVE-2025-71258, CVE-2025-71259, CVE-2025-71260, CVE-2025-5777, CVE-2023-4966

**IOCs:**
- domain: wasafaisalabad.gop.pk
- filetype: mcp.json
- domain: direct.lc

[[PAGE_BREAK]]

## 31. [New Perseus Android Banking Malware Monitors Notes Apps to Extract Sensitive Data](https://thehackernews.com/2026/03/new-perseus-android-banking-malware.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T12:43:00+00:00_

**Summary:** A new Android malware called Perseus is being actively distributed, targeting users in Turkey and Italy, and has the ability to monitor user notes and extract sensitive data.
**Technical Analysis:** Perseus malware uses Accessibility-based remote sessions to grant itself additional permissions and steal sensitive data. It also uses overlay attacks to intercept user input and display fake interfaces atop financial apps and cryptocurrency services. The malware allows the operator to remotely issue commands via a C2 panel, perform and authorize fraudulent transactions, and monitor user notes.
**Classification:** tooling_kit

**IOCs:**
- domain: com.tvtapps.live
- domain: com.xcvuc.ocnsxn

**Detection Artifacts:**
- AMOS Perseus malware detection: Monitor for suspicious Accessibility-based remote sessions and overlay attacks on Android devices. [Endpoint]
- Perseus malware note monitoring: Monitor for user notes being accessed or modified by Perseus malware on Android devices. [Endpoint]

[[PAGE_BREAK]]

## 32. [How Ceros Gives Security Teams Visibility and Control in Claude Code](https://thehackernews.com/2026/03/how-ceros-gives-security-teams.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T10:58:00+00:00_

**Summary:** Ceros, an AI Trust Layer built by Beyond Identity, provides real-time visibility and runtime policy enforcement for Claude Code, Anthropic's AI coding agent, which operates outside existing security controls.
**Technical Analysis:** Claude Code reads files, executes shell commands, calls external APIs, and connects to third-party integrations called MCP servers autonomously, with full permissions of the developer who launched it. Ceros captures device context, process ancestry, and session data in under 250 milliseconds, providing a complete record of Claude Code's actions.
**Classification:** tooling_kit

**IOCs:**
- url: https://agent.beyondidentity.com/install.sh
- domain: agent.beyondidentity.com
- filetype: install.sh
- domain: beyondidentity.ai

**Detection Artifacts:**
- Ceros detection: Monitor for unusual tool invocations and MCP server connections in the Ceros console. [Endpoint]
- Claude Code detection: Monitor for shell command execution and external API calls from Claude Code. [Endpoint]

[[PAGE_BREAK]]

## 33. [DarkSword iOS Exploit Kit Uses 6 Flaws, 3 Zero-Days for Full Device Takeover](https://thehackernews.com/2026/03/darksword-ios-exploit-kit-uses-6-flaws.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T09:14:00+00:00_

**Summary:** A new exploit kit called DarkSword is being used by multiple threat actors to steal sensitive data from iOS devices. The kit uses six vulnerabilities, including three zero-days, to deploy a full-chain exploit.
**Technical Analysis:** DarkSword is a JavaScript-based infostealer that leverages multiple vulnerabilities to establish privileged code execution and access sensitive information. It breaks the confines of the WebContent sandbox and injects into mediaplaybackd, enabling it to gain access to privileged processes and restricted parts of the file system.
**Classification:** active_exploitation
**Threat Actor:** UNC6353, sandbox, Safari's renderer process
**Vulnerabilities:** CVE-2026-20700, CVE-2025-43529, CVE-2025-14174, CVE-2025-31277, CVE-2025-43510, CVE-2025-43520

[[PAGE_BREAK]]

## 34. [CISA Warns of Zimbra, SharePoint Flaw Exploits; Cisco Zero-Day Hit in Ransomware Attacks](https://thehackernews.com/2026/03/cisa-warns-of-zimbra-sharepoint-flaw.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T06:05:00+00:00_

**Summary:** CISA warns of Zimbra and SharePoint flaw exploits, including a Cisco zero-day hit in ransomware attacks. Two vulnerabilities have been actively exploited: CVE-2025-66376 (CVSS score: 7.2) in ZCS and CVE-2026-20963 (CVSS score: 8.8) in Microsoft Office SharePoint.
**Technical Analysis:** The exploitation of CVE-2025-66376 involves a stored cross-site scripting vulnerability in the Classic UI of ZCS, where attackers can abuse Cascading Style Sheets (CSS) @import directives in an HTML email message. The JavaScript malware is designed to harvest credentials, session tokens, backup two-factor authentication (2FA) recovery codes, browser-saved passwords, and the contents of the victim's mailbox going back 90 days.
**Classification:** tooling_kit
**Threat Actor:** state-sponsored threat actors, Interlock
**Vulnerabilities:** CVE-2025-66376, CVE-2026-20963, CVE-2026-20131, CVE-2026-20127, CVE-2022-20775, CVE-2026-20122, CVE-2026-20128, CVE-2026-20133

**IOCs:**
- domain: hydro.gov.ua
- domain: hydro.gov

[[PAGE_BREAK]]

## 35. [OFAC Sanctions DPRK IT Worker Network Funding WMD Programs Through Fake Remote Jobs](https://thehackernews.com/2026/03/ofac-sanctions-dprk-it-worker-network.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T17:26:00+00:00_

**Summary:** The US Department of the Treasury's Office of Foreign Assets Control (OFAC) has sanctioned six individuals and two entities for their involvement in a North Korean IT worker scheme that defrauds U.S. businesses and generates illicit revenue for the regime to fund its WMD programs.
**Technical Analysis:** The IT worker scheme relies on bogus documentation, stolen identities, and fabricated personas to help the IT workers obscure their true origins and land jobs at legitimate companies in the U.S. and elsewhere. The scheme uses AI-powered services to enable identity fabrication, social engineering, and long-term operational persistence at low cost.
**Classification:** active_exploitation
**Threat Actor:** Messenger, IPMsg

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious login activity from China, and investigate any instances of AI-powered services being used to enable identity fabrication and social engineering. [Endpoint]

[[PAGE_BREAK]]

## 36. [Interlock Ransomware Exploits Cisco FMC Zero-Day CVE-2026-20131 for Root Access](https://thehackernews.com/2026/03/interlock-ransomware-exploits-cisco-fmc.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T16:00:00+00:00_

**Summary:** Interlock ransomware is actively exploiting a critical zero-day vulnerability (CVE-2026-20131) in Cisco FMC Software for root access. The vulnerability allows an unauthenticated attacker to bypass authentication and execute arbitrary Java code.
**Technical Analysis:** The attack involves sending crafted HTTP requests to the affected software, which executes arbitrary Java code after authentication bypass. The compromised system then issues an HTTP PUT request to an external server to confirm successful exploitation. Subsequent commands are sent to fetch an ELF binary from a remote server, hosting other tools linked to Interlock.
**Classification:** active_exploitation
**Threat Actor:** Interlock
**Vulnerabilities:** CVE-2026-20131

**Detection Artifacts:**
- HTTP PUT request to external server: Monitor for HTTP PUT requests to external servers, especially those related to the exploitation of CVE-2026-20131. [Network]
- ELF binary download from remote server: Monitor for ELF binary downloads from remote servers, which may indicate the presence of Interlock ransomware. [Endpoint]

[[PAGE_BREAK]]

## 37. [Critical Unpatched Telnetd Flaw (CVE-2026-32746) Enables Unauthenticated Root RCE](https://thehackernews.com/2026/03/critical-telnetd-flaw-cve-2026-32746.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T12:30:00+00:00_

**Summary:** A critical security flaw (CVE-2026-32746) in the GNU InetUtils telnet daemon (telnetd) allows an unauthenticated remote attacker to execute arbitrary code with elevated privileges, potentially leading to complete system compromise.
**Technical Analysis:** The vulnerability is caused by a buffer overflow in the LINEMODE Set Local Characters (SLC) suboption handler during the Telnet protocol handshake. An attacker can send specially crafted protocol messages to trigger the flaw and gain remote code execution as root.
**Classification:** tooling_kit
**Vulnerabilities:** CVE-2026-32746, CVE-2026-24061

**Detection Artifacts:**
- Telnetd buffer overflow detection: Monitor for suspicious Telnet protocol messages and detect potential buffer overflows during the handshake process. [Network]

[[PAGE_BREAK]]

## 38. [Claude Code Security and Magecart: Getting the Threat Model Right](https://thehackernews.com/2026/03/claude-code-security-and-magecart.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T11:58:00+00:00_

**Summary:** Magecart skimmer uses three-stage loader chain to hide payload in favicon EXIF metadata, evading repository scanners. Runtime monitoring is critical for detecting web supply chain threats.
**Technical Analysis:** The Magecart skimmer uses a three-stage loader chain to hide its payload inside the EXIF data of a dynamically loaded third-party favicon. The initial loader appears as a benign third-party include, while the payload is hidden in binary image metadata. Exfiltration occurs directly from the shopper's browser, without touching the merchant's source code.
**Classification:** active_exploitation
**Threat Actor:** Magecart

**Detection Artifacts:**
- Magecart skimmer detection: Monitor for suspicious network traffic during checkout, particularly if it involves a favicon or image metadata. [Network]
- Runtime monitoring: Implement runtime monitoring to detect and prevent client-side skimming attacks. [Endpoint]

[[PAGE_BREAK]]

## 39. [9 Critical IP KVM Flaws Enable Unauthenticated Root Access Across Four Vendors](https://thehackernews.com/2026/03/9-critical-ip-kvm-flaws-enable.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T11:42:00+00:00_

**Summary:** Nine critical IP KVM vulnerabilities enable unauthenticated root access across four vendors. Researchers warn of potential takeover risks and recommend mitigations such as multi-factor authentication, isolating devices on a dedicated VLAN, and keeping firmware up-to-date.
**Technical Analysis:** The vulnerabilities allow attackers to inject keystrokes, boot from removable media to bypass disk encryption or Secure Boot protections, circumvent lock screens, and access systems. An adversary can weaponize these issues to remain undetected by security software installed at the operating system level.
**Classification:** tooling_kit
**Vulnerabilities:** CVE-2026-32290, CVE-2026-32291, CVE-2026-32292, CVE-2026-32293, CVE-2026-32294, CVE-2026-32295, CVE-2026-32296, CVE-2026-32297, CVE-2026-32298, CVE-2025-3710, CVE-2025-3711, CVE-2025-3712, CVE-2025-3713, CVE-2025-3714

[[PAGE_BREAK]]

## 40. [Product Walkthrough: How Mesh CSMA Reveals and Breaks Attack Paths to Crown Jewels](https://thehackernews.com/2026/03/product-walkthrough-how-mesh-csma.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-18T10:30:00+00:00_

**Summary:** Mesh CSMA platform reveals and breaks attack paths to crown jewels by unifying context across the entire stack, surfacing cross-domain attack paths before they're exploited.
**Technical Analysis:** Mesh CSMA works by integrating with existing tools and data lakes, discovering attack paths through a continuously updating graph of entities and relationships. It correlates findings across domains, tracing them forward against the Context Graph to determine which combinations create viable attack chains. The platform prioritizes based on live threat intelligence, generating specific remediation actions mapped to existing tools.
**Classification:** tooling_kit

**Detection Artifacts:**
- Mesh Live Threat Exposure: Monitor for Mesh Live Threat Exposures, which indicate exploitable attack paths in the environment. [Network]

[[PAGE_BREAK]]

## 41. [NCSC-2026-0076 [1.01] [H/H] Kwetsbaarheden verholpen in Cisco Secure Firewall Management Center](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0076)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-19T11:48:18+00:00_

**Summary:** Two vulnerabilities, CVE-2026-20079 and CVE-2026-20131, have been found in the web interface of Cisco Secure Firewall Management Center. An attacker can exploit these vulnerabilities to gain root access to the device.
**Technical Analysis:** The vulnerability CVE-2026-20079 allows an unauthenticated external attacker to bypass authentication controls by exploiting a misconfigured system process created at startup. The attacker can send specially crafted HTTP requests to the affected device, allowing them to execute various scripts and commands with root privileges. The vulnerability CVE-2026-20131 enables unauthenticated attackers to execute arbitrary Java code with root rights due to insecure deserialization of user-supplied Java byte streams.
**Classification:** vulnerability
**Threat Actor:** Interlock
**Vulnerabilities:** CVE-2026-20079, CVE-2026-20131

**Detection Artifacts:**
- Cisco Secure Firewall Management Center HTTP request anomaly: Monitor for unusual HTTP requests to the Cisco Secure Firewall Management Center web interface, particularly those attempting to exploit the vulnerabilities CVE-2026-20079 and CVE-2026-20131. [Network]

[[PAGE_BREAK]]

## 42. [ZDI-26-221: GIMP XPM File Parsing Integer Overflow Remote Code Execution Vulnerability](http://www.zerodayinitiative.com/advisories/ZDI-26-221/)
_Source: https://www.zerodayinitiative.com/rss/published/ | Timestamp: 2026-03-19T05:00:00+00:00_

**Summary:** GIMP has a remote code execution vulnerability in its XPM file parsing, allowing attackers to execute arbitrary code with user interaction required. An update is available from GIMP.
**Technical Analysis:** The vulnerability exists due to the lack of proper validation of user-supplied data when parsing XPM files, resulting in an integer overflow before allocating a buffer. This allows an attacker to execute code in the context of the current process.
**Classification:** vulnerability
**Threat Actor:** commit
**Vulnerabilities:** CVE-2026-4154

**IOCs:**
- url: https://gitlab.gnome.org/GNOME/gimp/-/commit/2e7ed91793792d9e980b2df4c829e9aa60459253
- hash: 2e7ed91793792d9e980b2df4c829e9aa60459253
- domain: gitlab.gnome.org
- domain: trendmicro.com

**Detection Artifacts:**
- XPM file parsing anomaly detection: Monitor for suspicious XPM file parsing activity, such as unusual network traffic or system calls related to XPM file processing. [Network]

[[PAGE_BREAK]]

## 43. [ZDI-26-220: GIMP PSP File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability](http://www.zerodayinitiative.com/advisories/ZDI-26-220/)
_Source: https://www.zerodayinitiative.com/rss/published/ | Timestamp: 2026-03-19T05:00:00+00:00_

**Summary:** A remote code execution vulnerability exists in GIMP due to a heap-based buffer overflow when parsing PSP files. User interaction is required for exploitation.
**Technical Analysis:** The specific flaw exists within the parsing of PSP files, where an attacker can leverage this vulnerability to execute code in the context of the current process by exploiting the lack of proper validation of the length of user-supplied data prior to copying it to a heap-based buffer.
**Classification:** vulnerability
**Threat Actor:** commit
**Vulnerabilities:** CVE-2026-4153

**IOCs:**
- url: https://gitlab.gnome.org/GNOME/gimp/-/commit/98cb1371fd4e22cca75017ea3252dc32fc218712
- hash: 98cb1371fd4e22cca75017ea3252dc32fc218712
- domain: gitlab.gnome.org
- domain: trendmicro.com

[[PAGE_BREAK]]

## 44. [ZDI-26-219: GIMP JP2 File Parsing Heap-based Buffer Overflow Remote Code Execution Vulnerability](http://www.zerodayinitiative.com/advisories/ZDI-26-219/)
_Source: https://www.zerodayinitiative.com/rss/published/ | Timestamp: 2026-03-19T05:00:00+00:00_

**Summary:** A remote code execution vulnerability exists in GIMP due to improper validation of JP2 file lengths, allowing attackers to execute arbitrary code with user interaction.
**Technical Analysis:** The vulnerability occurs when parsing JP2 files, where an attacker can leverage the lack of proper validation of user-supplied data prior to copying it to a heap-based buffer. This allows for code execution in the context of the current process.
**Classification:** vulnerability
**Threat Actor:** commit
**Vulnerabilities:** CVE-2026-4152

**IOCs:**
- url: https://gitlab.gnome.org/GNOME/gimp/-/commit/f64c9c23ba3c37dc7b875a9fb477c23953b4666e
- hash: f64c9c23ba3c37dc7b875a9fb477c23953b4666e
- domain: gitlab.gnome.org
- domain: trendmicro.com

**Detection Artifacts:**
- GIMP JP2 File Parsing Heap-based Buffer Overflow Detection: Monitor for suspicious JP2 file parsing activity, particularly with user interaction. [Network]

[[PAGE_BREAK]]

## 45. [ZDI-26-218: GIMP ANI File Parsing Integer Overflow Remote Code Execution Vulnerability](http://www.zerodayinitiative.com/advisories/ZDI-26-218/)
_Source: https://www.zerodayinitiative.com/rss/published/ | Timestamp: 2026-03-19T05:00:00+00:00_

**Summary:** A remote code execution vulnerability exists in GIMP due to an integer overflow when parsing ANI files, allowing attackers to execute arbitrary code with user interaction.
**Technical Analysis:** The specific flaw exists within the parsing of ANI files. The issue results from the lack of proper validation of user-supplied data, which can result in an integer overflow before allocating a buffer. An attacker can leverage this vulnerability to execute code in the context of the current process.
**Classification:** vulnerability
**Threat Actor:** commit
**Vulnerabilities:** CVE-2026-4151

**IOCs:**
- url: https://gitlab.gnome.org/GNOME/gimp/-/commit/09e5459de913172fc51da3bd6b6adc533acd368e
- hash: 09e5459de913172fc51da3bd6b6adc533acd368e
- domain: gitlab.gnome.org
- domain: trendmicro.com

**Detection Artifacts:**
- GIMP ANI file parsing anomaly detection: Monitor network traffic for suspicious ANI file uploads or downloads, and analyze the parsing behavior of GIMP to detect potential integer overflows. [Network]

[[PAGE_BREAK]]

## 46. [ZDI-26-217: GIMP PSD File Parsing Integer Overflow Remote Code Execution Vulnerability](http://www.zerodayinitiative.com/advisories/ZDI-26-217/)
_Source: https://www.zerodayinitiative.com/rss/published/ | Timestamp: 2026-03-19T05:00:00+00:00_

**Summary:** A remote code execution vulnerability exists in GIMP due to an integer overflow when parsing PSD files, allowing attackers to execute arbitrary code with user interaction.
**Technical Analysis:** The specific flaw exists within the parsing of PSD files. The issue results from the lack of proper validation of user-supplied data, which can result in an integer overflow before allocating a buffer. An attacker can leverage this vulnerability to execute code in the context of the current process.
**Classification:** vulnerability
**Threat Actor:** commit
**Vulnerabilities:** CVE-2026-4150

**IOCs:**
- url: https://gitlab.gnome.org/GNOME/gimp/-/commit/00afdabdadeb5457fd897878b1e5aebc3780af10
- hash: 00afdabdadeb5457fd897878b1e5aebc3780af10
- domain: gitlab.gnome.org
- domain: trendmicro.com

**Detection Artifacts:**
- PSD file parsing anomaly detection: Monitor network traffic for suspicious PSD file parsing activity, particularly if it involves user-supplied data that can result in an integer overflow. [Network]

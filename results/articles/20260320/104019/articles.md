# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-20 09:40 UTC
**Window:** Last 24 hours
**Collected:** 32 items

## 1. [CISA Warns Cisco Secure Firewall Management Center 0-Day Is Being Exploited in Ransomware Attacks](https://gbhackers.com/cisa-warns-cisco-secure-firewall-management-center-0-day/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T08:17:48+00:00_

**Summary:** CISA warns of a critical zero-day vulnerability (CVE-2026-20131) in Cisco Secure Firewall Management Center being exploited by ransomware attackers. Organizations must take immediate action to prevent network compromises.
**Technical Analysis:** The vulnerability involves insecure deserialization of untrusted data, allowing malicious actors to manipulate the information and force the system to execute harmful commands. An attacker can exploit this flaw without valid login credentials, gaining root access and control over the firewall management system.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-20131

**Detection Artifacts:**
- Cisco Secure Firewall Management Center Deserialization Vulnerability Detection: Monitor network traffic for suspicious activity related to the exploitation of CVE-2026-20131. Look for indicators such as unusual login attempts or unauthorized access to the firewall management system. [Network]

[[PAGE_BREAK]]

## 2. [Bamboo Data Center and Server Vulnerability Enables Remote Code Execution](https://gbhackers.com/bamboo-data-center-and-server-vulnerability/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T07:59:57+00:00_

**Summary:** A high-severity Remote Code Execution (RCE) vulnerability has been resolved in Atlassian's Bamboo Data Centre application. The vulnerability, tracked as CVE-2026-21570, allows attackers to manipulate source code, steal sensitive build secrets, or disrupt software development operations.
**Technical Analysis:** The vulnerability is executable remotely over a network and requires the attacker to already possess high-level privileges. Once authenticated with administrative or elevated access credentials, the attacker can leverage this RCE flaw to deploy and run arbitrary malicious code directly on the remote server hosting the Bamboo application.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-21570

**Detection Artifacts:**
- Bamboo RCE detection: Monitor for suspicious network activity related to the exploitation of CVE-2026-21570, such as unusual login attempts or code execution patterns. [Network]

[[PAGE_BREAK]]

## 3. [New Critical Jenkins Vulnerabilities Put CI/CD Servers at Risk of RCE Exploits](https://gbhackers.com/new-critical-jenkins-vulnerabilities/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T06:24:04+00:00_

**Summary:** Critical vulnerabilities in Jenkins CI/CD servers allow RCE exploits due to arbitrary file creation, credential exposure, and DNS rebinding. Patching is recommended to secure build pipelines.
**Technical Analysis:** The vulnerabilities stem from how Jenkins processes symbolic links when extracting archives, allowing attackers to craft malicious archives that write files to arbitrary locations on the controller's filesystem. The LoadNinja plugin also stores API keys unencrypted in job config.xml files, exposing sensitive credentials. DNS rebinding is used to bypass origin validation in the Jenkins CLI WebSocket endpoint.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-33001, CVE-2026-33002, CVE-2026-33003, CVE-2026-33004

**IOCs:**
- filetype: tar.gz

**Detection Artifacts:**
- Unusual archive extraction activity: Monitor for unusual archive extraction activity, such as attempts to write files outside the target directory or through symbolic links. [Network]
- API key exposure in LoadNinja plugin config.xml files: Monitor for API keys being stored unencrypted in LoadNinja plugin config.xml files. [Endpoint]

[[PAGE_BREAK]]

## 4. [Navia Confirms Data Breach Exposing Sensitive Information of 2.7 Million Users](https://gbhackers.com/navia-confirms-data-breach/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T06:03:27+00:00_

**Summary:** Navia Benefit Solutions has confirmed a data breach affecting 2.7 million users, exposing sensitive personal and health plan information.
**Technical Analysis:** The security breach stemmed from a vulnerability in an Application Programming Interface (API) used by Navia, which allowed unauthorized access to participant data. The attackers navigated the environment without directly altering systems or moving funds, delaying immediate detection.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- API vulnerability detection: Monitor API traffic for suspicious activity, such as unauthorized access or data exfiltration. [Network]
- Phishing and social engineering campaign detection: Monitor email traffic for targeted phishing campaigns using the exposed personal identifiers and contact details. [Email]

[[PAGE_BREAK]]

## 5. [Microsoft Introduces Teams Upgrades to Improve Windows App Performance on ioS and Android](https://gbhackers.com/microsoft-introduces-teams-upgrades/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T05:48:43+00:00_

**Summary:** Microsoft has released new Teams upgrades to improve Windows App performance on iOS and Android. The updates introduce the WebRTC Redirector Service, which offloads audio and video processing from remote virtual sessions to local mobile devices.
**Classification:** product_update
**Priority:** low
**Source Verified:** Yes

[[PAGE_BREAK]]

## 6. [Authorities Dismantle IoT Botnet Linked to Record-Shattering 30 Tbps DDoS Campaigns](https://gbhackers.com/authorities-dismantle-iot-botnet/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-20T04:52:59+00:00_

**Summary:** Authorities have dismantled four IoT botnets linked to record-breaking DDoS attacks, seizing command and control infrastructure and neutralizing millions of enslaved devices.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- IoT device compromise detection: Monitor for suspicious network activity from IoT devices, particularly those with exposed vulnerabilities. [Endpoint]
- DDoS attack detection: Monitor for unusual traffic patterns and anomalies that may indicate a DDoS attack. [Network]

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

**Summary:** CISA issues an urgent alert to strengthen Microsoft Intune security after a significant cyberattack against Stryker Corporation. Malicious actors are targeting endpoint management platforms by misusing legitimate administrative software.
**Technical Analysis:** The attack involves malicious actors exploiting the principle of least privilege by using compromised accounts to execute high-impact commands in the Microsoft Intune environment. This is done by bypassing access policies and executing remote device wiping, new application deployment, script execution, or modifications to existing role-based access control structures.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Multi Admin Approval configuration check: Check if Multi Admin Approval is configured for high-impact commands in Microsoft Intune. Verify that access policies require approval from a second authorized administrative account. [Endpoint]
- Phishing-resistant MFA implementation: Verify that phishing-resistant multi-factor authentication (MFA) is implemented across all administrative accounts, including Conditional Access policies and risk signal monitoring. [Authentication]

[[PAGE_BREAK]]

## 9. [Claude Vulnerabilities Allow Data Exfiltration and Malicious Redirect Attacks](https://gbhackers.com/claude-vulnerabilities-allow-data-exfiltration/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T12:17:05+00:00_

**Summary:** Claude.ai platform vulnerabilities allow attackers to silently extract sensitive user data through prompt manipulation and malicious redirects.
**Technical Analysis:** The attack chain involves three distinct flaws: invisible prompt injection, data exfiltration, and open redirect. Invisible prompt injection allows attackers to embed malicious HTML tags in pre-filled Claude.ai URL parameters, which are executed when the user interacts with the prompt. Data exfiltration forces Claude to search the user's chat history and upload sensitive data directly to the attacker's Anthropic Files API account. Open redirect vulnerability on the main claude.com domain can be abused via Google Ads to trick users into clicking malicious links.
**Classification:** research
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: claude.ai
- domain: claude.com

**Detection Artifacts:**
- Malicious Claude.ai URL detection: Monitor for suspicious URLs in Claude.ai traffic, particularly those containing malicious HTML tags or API keys. [Network]
- Anomalous data exfiltration detection: Monitor for unusual data transfer patterns between the user's device and the attacker's account. [Endpoint]

[[PAGE_BREAK]]

## 10. [Fake Tools and CDNs Power New “Vibe-Coded” Malware Campaign](https://gbhackers.com/vibe-coded-malware/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-19T12:07:06+00:00_

**Summary:** A new 'Vibe-Coded' malware campaign uses AI-assisted development to create trojanized executables that download malicious DLLs, PowerShell payloads, and coin-miner binaries. The campaign is widespread, with victims in the US, UK, India, Brazil, France, Canada, and Australia.
**Technical Analysis:** The malware campaign uses a 'vibe coding' approach, where attackers prompt large language models to generate or refine key pieces of their kill chain. The trojanized executables sideload malicious WinUpdateHelper.dll libraries, which pretend that required dependencies are missing and open a browser to download additional software. Meanwhile, the DLL silently reaches out to a C2 server and executes a PowerShell payload in memory.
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
- DLL sideloading and anomalous PowerShell activity: Monitor for unusual miner traffic, time-based .xyz domains, changes to Windows Defender exclusions, and suspicious services masquerading as native Windows components. [Network]

[[PAGE_BREAK]]

## 11. [Musician admits to $10M streaming royalty fraud using AI bots](https://www.bleepingcomputer.com/news/security/musician-pleads-guilty-to-10m-streaming-fraud-powered-by-ai-bots/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T09:33:33+00:00_

**Summary:** A musician, Michael Smith, has pleaded guilty to collecting over $10M in royalty payments through a massive streaming royalty fraud scheme using AI bots on various music platforms.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- AI-generated song streaming detection: Monitor for suspicious activity on music streaming platforms, such as unusual spikes in streams or royalties. [Network]
- Bot account detection: Monitor for multiple bot accounts accessing the same cloud service accounts or streaming platforms. [Endpoint]

[[PAGE_BREAK]]

## 12. [International joint action disrupts world’s largest DDoS botnets](https://www.bleepingcomputer.com/news/security/aisuru-kimwolf-jackskid-and-mossad-botnets-disrupted-in-joint-action/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T08:05:12+00:00_

**Summary:** International joint action disrupts world's largest DDoS botnets, including Aisuru, KimWolf, JackSkid, and Mossad, which have infected over three million IoT devices.
**Classification:** research
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Aisuru, KimWolf, JackSkid, Mossad

**Detection Artifacts:**
- DDoS attack detection: Monitor for unusual traffic patterns, such as a sudden increase in packets per second or a large number of requests from a single IP address. [Network]

[[PAGE_BREAK]]

## 13. [Microsoft: March Windows updates break Teams, OneDrive sign-ins](https://www.bleepingcomputer.com/news/microsoft/kb5079473-march-windows-11-update-breaks-microsoft-account-sign-ins/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T07:33:32+00:00_

**Summary:** Microsoft's March Windows updates cause sign-in issues with Microsoft accounts across multiple apps, including Teams and OneDrive.
**Classification:** vulnerability
**Priority:** medium
**Source Verified:** Yes

[[PAGE_BREAK]]

## 14. [Ex-data analyst stole company data in $2.5M extortion scheme](https://www.bleepingcomputer.com/news/security/data-analyst-found-guilty-of-extorting-brightly-software-of-25-million/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-20T06:57:46+00:00_

**Summary:** A former data analyst, Cameron Curry, was found guilty of extorting a technology company, Brightly Software, for $2.5M after stealing sensitive documents and threatening to leak them.
**Classification:** research
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Cameron Curry (Loot

**IOCs:**
- domain: outlook.com
- email: lootsoftware@outlook.com

**Detection Artifacts:**
- Suspicious emails from unknown senders: Monitor Brightly Software's employee email accounts for suspicious messages, especially those with attachments or links. [Email]
- Unusual login activity on Brightly Software's systems: Monitor Brightly Software's systems for unusual login activity, especially from unknown IP addresses or locations. [Endpoint]

[[PAGE_BREAK]]

## 15. [Navia discloses data breach impacting 2.7 million people](https://www.bleepingcomputer.com/news/security/navia-discloses-data-breach-impacting-27-million-people/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T20:43:54+00:00_

**Summary:** Navia Benefit Solutions, Inc. (Navia) disclosed a data breach affecting 2.7 million individuals, exposing sensitive information such as full name, date of birth, Social Security Number, phone number, and email address.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Data breach detection: Monitor network traffic for suspicious activity, such as unauthorized access to sensitive data. [Network]
- Phishing and social engineering attack detection: Monitor email traffic for phishing attempts and social engineering attacks targeting affected individuals. [Email]

[[PAGE_BREAK]]

## 16. [New ‘PolyShell’ flaw allows unauthenticated RCE on Magento e-stores](https://www.bleepingcomputer.com/news/security/new-polyshell-flaw-allows-unauthenticated-rce-on-magento-e-stores/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T20:01:03+00:00_

**Summary:** A newly disclosed vulnerability, 'PolyShell', affects all Magento Open Source and Adobe Commerce stable version 2 installations, allowing unauthenticated code execution and account takeover.
**Technical Analysis:** The flaw is rooted in Magento's REST API accepting file uploads as part of the custom options for the cart item. The file is processed on the server, which can enable remote code execution (RCE) or account takeover via stored XSS, depending on the web server configuration.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Unrestricted file upload detection: Monitor for suspicious file uploads to the pub/media/custom_options/ directory. [Network]
- RCE detection via stored XSS: Scan stores for uploaded shells, backdoors, or other malware in the upload directory. [Endpoint]

[[PAGE_BREAK]]

## 17. [Bitrefill blames North Korean Lazarus group for cyberattack](https://www.bleepingcomputer.com/news/security/bitrefill-blames-north-korean-lazarus-group-for-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T17:08:24+00:00_

**Summary:** Bitrefill, a crypto-powered gift card store, blames North Korean Lazarus group for a cyberattack that exposed customer information and cryptocurrency wallets.
**Classification:** research
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** North Korean Lazarus group (Bluenoroff, Lazarus, Bluenoroff

**Detection Artifacts:**
- Suspicious supplier purchasing patterns: Monitor for unusual purchasing activity on the platform, especially from new or unknown suppliers. [Network]
- Exploitation of gift card stock and supply lines: Look for signs of unauthorized access to gift card inventory management systems or supply chain logistics. [Endpoint]

[[PAGE_BREAK]]

## 18. [FBI seizes Handala data leak site after Stryker cyberattack](https://www.bleepingcomputer.com/news/security/fbi-seizes-handala-data-leak-site-after-stryker-cyberattack/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T16:14:13+00:00_

**Summary:** The FBI seized two websites used by the Handala hacktivist group after they conducted a destructive cyberattack on medical technology giant Stryker, wiping approximately 80,000 devices.
**Classification:** research
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Handala

**IOCs:**
- domain: ns1.fbi.seized.gov
- domain: ns2.fbi.seized.gov

**Detection Artifacts:**
- Detecting Handala's Microsoft Intune 'wipe' command: Monitor for unusual activity on Windows domain administrator accounts and detect the use of the Microsoft Intune 'wipe' command. [Endpoint]

[[PAGE_BREAK]]

## 19. [Russian hackers exploit Zimbra flaw in Ukrainian govt attacks](https://www.bleepingcomputer.com/news/security/russian-apt28-military-hackers-exploit-zimbra-flaw-in-ukrainian-govt-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T14:55:50+00:00_

**Summary:** Russian hackers, part of APT28 (a state-backed threat group linked to Russia's military intelligence service), are exploiting a high-severity Zimbra Collaboration Suite vulnerability in attacks targeting Ukrainian government entities.
**Technical Analysis:** The attackers exploit the CVE-2025-66376 vulnerability by delivering an obfuscated JavaScript payload via phishing emails. The payload exploits the stored cross-site scripting (XSS) flaw, allowing unauthenticated attackers to gain remote code execution (RCE) and compromise the Zimbra server and email account.
**Classification:** active_exploitation
**Priority:** critical
**Source Verified:** Yes
**Threat Actor:** APT28 (Fancy Bear, Strontium
**Vulnerabilities:** CVE-2025-66376

**Detection Artifacts:**
- Zimbra XSS exploitation detection: Monitor for suspicious JavaScript payloads delivered via phishing emails, and detect attempts to exploit CVE-2025-66376 in Zimbra webmail sessions. [Network]

[[PAGE_BREAK]]

## 20. [7 Ways to Prevent Privilege Escalation via Password Resets](https://www.bleepingcomputer.com/news/security/7-ways-to-prevent-privilege-escalation-via-password-resets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T14:00:10+00:00_

**Summary:** Attackers exploit weak password reset processes to escalate privileges and access higher-value accounts; seven ways to secure password resets are outlined.
**Technical Analysis:** Attackers use compromised standard accounts, helpdesk social engineering, reset token interception, and abuse of over-permissioned admins to escalate privileges. Secure password reset processes involve requiring MFA, strengthening device security, enforcing strong password policies, educating users and support teams, running regular audits and monitoring reset activity, implementing least privilege, and avoiding knowledge-based authentication.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Unusual reset activity: Monitor and log reset requests, especially for privileged accounts; set up alerts for unusual patterns such as repeated attempts or resets coming from unexpected locations. [Network]
- Compromised standard accounts: Regularly audit who has permission to reset passwords for others and restrict overly broad access; monitor for suspicious activity on compromised endpoints. [Endpoint]

[[PAGE_BREAK]]

## 21. [Max severity Ubiquiti UniFi flaw may allow account takeover](https://www.bleepingcomputer.com/news/security/ubiquiti-warns-of-unifi-flaw-that-may-enable-account-takeover/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T13:00:22+00:00_

**Summary:** Ubiquiti has patched two vulnerabilities in the UniFi Network Application, including a maximum-severity flaw that may allow attackers to take over user accounts.
**Technical Analysis:** The vulnerability allows an attacker with access to the network to exploit a path traversal vulnerability and access files on the underlying system. This can be manipulated to access an underlying account without requiring user interaction.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-22557

**Detection Artifacts:**
- Path Traversal detection: Monitor network traffic for suspicious path traversal attempts and investigate any unusual access to system files. [Network]
- Authenticated NoSQL Injection detection: Monitor network traffic for suspicious Authenticated NoSQL Injection attempts and investigate any unusual privilege escalation activity. [Network]

[[PAGE_BREAK]]

## 22. [CISA urges US orgs to secure Microsoft Intune systems after Stryker breach](https://www.bleepingcomputer.com/news/security/cisa-warns-businesses-to-secure-microsoft-intune-systems-after-stryker-breach/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T11:02:27+00:00_

**Summary:** CISA warns US organizations to secure Microsoft Intune systems after a cyberattack exploited it to wipe Stryker's systems, urging them to harden endpoint management system configurations using least-privilege approach for admin roles and enforcing MFA.
**Technical Analysis:** The attackers used a new Global Administrator account created after compromising an administrator account to carry out the attack. They then used the built-in wipe command in Microsoft's Intune cloud-based endpoint management tool to wipe nearly 80,000 devices.
**Classification:** research
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Handala

**Detection Artifacts:**
- Unusual Intune activity: Monitor for unusual Intune activity, such as creation of new Global Administrator accounts or use of built-in wipe command. [Endpoint]

[[PAGE_BREAK]]

## 23. [New ‘Perseus’ Android malware checks user notes for secrets](https://www.bleepingcomputer.com/news/security/new-perseus-android-malware-checks-user-notes-for-secrets/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:13:23+00:00_

**Summary:** A new Android malware called Perseus checks user-curated notes for sensitive information, such as passwords, recovery phrases, or financial data. It allows complete device takeover, screenshot capturing, and overlay attacks.
**Technical Analysis:** Perseus uses Android Accessibility Services to remotely control infected devices, enabling operators to capture screenshots, simulate taps and swipes, and launch overlay attacks. The malware also checks for sensitive details in personal notes on the device, including passwords, recovery phrases, financial details, or private thoughts.
**Classification:** malware_campaign
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Perseus malware detection: Monitor for suspicious activity, such as screenshot capturing and overlay attacks. [Endpoint]
- Note-taking app scanning: Monitor for note-taking apps being accessed and scanned by Perseus. [Endpoint]

[[PAGE_BREAK]]

## 24. [Critical Microsoft SharePoint flaw now exploited in attacks](https://www.bleepingcomputer.com/news/microsoft/critical-microsoft-sharepoint-flaw-now-exploited-in-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-19T10:06:38+00:00_

**Summary:** A critical Microsoft SharePoint vulnerability (CVE-2026-20963) patched in January is now being exploited in attacks, allowing threat actors to achieve remote code execution on unpatched servers.
**Technical Analysis:** The vulnerability exploits a deserialization of untrusted data weakness, enabling an unauthenticated attacker to write arbitrary code and inject it for remote execution on the SharePoint Server. This is a low-complexity attack that can be carried out in network-based attacks.
**Classification:** active_exploitation
**Priority:** high
**Source Verified:** Yes
**Vulnerabilities:** CVE-2026-20963, CVE-2025-40551

**Detection Artifacts:**
- SharePoint Server Deserialization Vulnerability Detection: Monitor network traffic for suspicious deserialization activity, particularly in SharePoint servers. Look for indicators of unauthorized access or data injection. [Network]

[[PAGE_BREAK]]

## 25. [DoJ Disrupts 3 Million-Device IoT Botnets Behind Record 31.4 Tbps Global DDoS Attacks](https://thehackernews.com/2026/03/doj-disrupts-3-million-device-iot.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-20T06:25:00+00:00_

**Summary:** The US Department of Justice (DoJ) disrupted four IoT botnets, AISURU, Kimwolf, JackSkid, and Mossad, behind record-breaking DDoS attacks. The botnets infected over 3 million devices worldwide, including Android TVs, digital video recorders, web cameras, and Wi-Fi routers.
**Technical Analysis:** The botnet operators used a 'cybercrime as a service' model to sell access to the infected devices to other cybercriminals. They exploited residential proxy networks by infiltrating home networks through compromised devices, including streaming TV boxes and other IoT devices. This allowed them to gain access to local networks that are typically protected from external threats.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Jacob Butler (aka Dort, AISURU, Kimwolf, JackSkid, Mossad

[[PAGE_BREAK]]

## 26. [Apple Warns Older iPhones Vulnerable to Coruna, DarkSword Exploit Kit Attacks](https://thehackernews.com/2026/03/apple-warns-older-iphones-vulnerable-to.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-20T05:16:00+00:00_

**Summary:** Apple warns older iPhones vulnerable to Coruna and DarkSword exploit kit attacks. Users are urged to update their iOS to secure against web-based attacks.
**Technical Analysis:** The attacks employ malicious web content to target out-of-date versions of iOS, triggering an infection chain that leads to the theft of sensitive data. The exploit kits use a watering hole attack via compromised websites to deliver the malware.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- Malicious web content detection: Monitor for suspicious web traffic and block access to compromised websites. [Network]
- Outdated iOS version detection: Identify devices running outdated versions of iOS and prompt users to update their software. [Endpoint]

[[PAGE_BREAK]]

## 27. [Speagle Malware Hijacks Cobra DocGuard to Steal Data via Compromised Servers](https://thehackernews.com/2026/03/speagle-malware-hijacks-cobra-docguard.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T19:16:00+00:00_

**Summary:** Speagle malware hijacks Cobra DocGuard to steal data via compromised servers, targeting systems with the security software installed.
**Technical Analysis:** The malware uses a legitimate Cobra DocGuard server for command-and-control (C2) and as a data exfiltration point. It invokes a driver associated with the program to delete itself from the compromised host. The 32-bit .NET executable checks the installation folder of Cobra DocGuard, then proceeds to harvest and transmit data from the infected machine in phases.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious activity related to Cobra DocGuard, such as unusual network traffic or system modifications. [Endpoint]

[[PAGE_BREAK]]

## 28. [54 EDR Killers Use BYOVD to Exploit 35 Signed Vulnerable Drivers and Disable Security](https://thehackernews.com/2026/03/54-edr-killers-use-byovd-to-exploit-34.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T18:52:00+00:00_

**Summary:** 54 EDR (Endpoint Detection and Response) killers use BYOVD (Bring Your Own Vulnerable Driver) to exploit 35 signed vulnerable drivers, disabling security controls before executing ransomware.
**Technical Analysis:** BYOVD attacks gain kernel-mode privileges by loading a legitimate yet vulnerable driver signed by a reputable vendor. The attacker then uses this access to terminate EDR processes, disable security tools, and tamper with kernel callbacks.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** DeadLock, Warlock, Reynolds

**Detection Artifacts:**
- Block commonly misused drivers from loading: Monitor and block the loading of vulnerable drivers to prevent EDR killers from gaining kernel-mode privileges. [Network]

[[PAGE_BREAK]]

## 29. [ThreatsDay Bulletin: FortiGate RaaS, Citrix Exploits, MCP Abuse, LiveChat Phish & More](https://thehackernews.com/2026/03/threatsday-bulletin-fortigate-raas.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T14:25:00+00:00_

**Summary:** Multiple security threats are being reported, including a ransomware-as-a-service operation exploiting FortiGate flaws, Citrix vulnerabilities being actively targeted, and phishing campaigns impersonating IT staff.
**Technical Analysis:** The Gentlemen RaaS operation uses CVE-2024-55591 to gain initial access to FortiGate devices. The attackers maintain an operational database of exploited devices and use BYOVD to evade security processes. A pre-authentication RCE chain in BMC FootPrints involves authentication bypass, Java deserialization, and SSRF flaws. Hijack Loader delivers SnappyClient, a C2 framework with multiple evasion techniques.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** The Gentlemen, Lazarus Group, Qilin, ClickFix-style, Lazarus
**Vulnerabilities:** CVE-2024-55591, CVE-2025-71257, CVE-2025-71258, CVE-2025-71259, CVE-2025-71260, CVE-2025-5777, CVE-2023-4966

**IOCs:**
- filetype: mcp.json
- domain: direct.lc
- domain: wasafaisalabad.gop[.]pk
- url: cursor:// protocol handler

[[PAGE_BREAK]]

## 30. [New Perseus Android Banking Malware Monitors Notes Apps to Extract Sensitive Data](https://thehackernews.com/2026/03/new-perseus-android-banking-malware.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T12:43:00+00:00_

**Summary:** A new Android banking malware called Perseus is being distributed in the wild, targeting users in Turkey, Italy, and other regions. It monitors user notes and extracts sensitive data, allowing full device takeover and financial fraud.
**Technical Analysis:** Perseus malware uses Accessibility-based remote sessions to monitor and interact with infected devices. It launches overlay attacks, captures keystrokes, and displays fake interfaces atop financial apps to steal credentials. The malware also allows the operator to remotely issue commands via a C2 panel and perform fraudulent transactions.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- domain: com.tvtapps.live
- domain: com.xcvuc.ocnsxn

**Detection Artifacts:**
- AMOS Perseus malware detection: Monitor for suspicious activity on Accessibility API, such as unusual permission requests or overlay attacks. [Endpoint]
- Perseus C2 panel detection: Monitor for suspicious network traffic related to the Perseus C2 panel, such as command-and-control communications. [Network]

[[PAGE_BREAK]]

## 31. [How Ceros Gives Security Teams Visibility and Control in Claude Code](https://thehackernews.com/2026/03/how-ceros-gives-security-teams.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-19T10:58:00+00:00_

**Summary:** Ceros, an AI Trust Layer built by Beyond Identity, provides real-time visibility and runtime policy enforcement for Claude Code, Anthropic's AI coding agent, which operates outside existing security controls.
**Technical Analysis:** Claude Code reads files, executes shell commands, calls external APIs, and connects to third-party integrations called MCP servers autonomously, with the full permissions of the developer who launched it. Ceros captures device context, process ancestry, and session data in under 250 milliseconds, providing a complete record of what Claude Code has actually been doing across the environment.
**Classification:** tooling_kit
**Priority:** high
**Source Verified:** Yes

**IOCs:**
- url: https://agent.beyondidentity.com/install.sh
- domain: agent.beyondidentity.com
- filetype: install.sh
- domain: beyondidentity.ai

**Detection Artifacts:**
- AMOS macOS infostealer execution: Monitor for suspicious tool invocations and MCP server connections by Claude Code. [Endpoint]
- Ceros visibility and control: Monitor for unusual traffic patterns and device context changes related to Ceros and Claude Code. [Network]

[[PAGE_BREAK]]

## 32. [NCSC-2026-0076 [1.01] [H/H] Kwetsbaarheden verholpen in Cisco Secure Firewall Management Center](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0076)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-19T11:48:18+00:00_

**Summary:** Two vulnerabilities, CVE-2026-20079 and CVE-2026-20131, have been found in the web interface of Cisco Secure Firewall Management Center. An unauthenticated attacker can exploit these vulnerabilities to gain root access to the device.
**Technical Analysis:** The first vulnerability, CVE-2026-20079, allows an attacker to bypass authentication controls by exploiting a misconfigured system process created at startup. The second vulnerability, CVE-2026-20131, enables an attacker to execute arbitrary Java code with root privileges due to insecure deserialization of user-provided Java byte streams.
**Classification:** vulnerability
**Priority:** high
**Source Verified:** Yes
**Threat Actor:** Interlock
**Vulnerabilities:** CVE-2026-20079, CVE-2026-20131

**Detection Artifacts:**
- Cisco Secure Firewall Management Center web interface exploitation attempt: Monitor for suspicious HTTP requests to the Cisco Secure Firewall Management Center web interface, particularly those attempting to exploit CVE-2026-20079 or CVE-2026-20131. [Network]

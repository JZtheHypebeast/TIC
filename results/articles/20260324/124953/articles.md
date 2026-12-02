# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-24 11:49 UTC
**Window:** Last 25 hours
**Collected:** 27 items

## 1. [TeamPCP Unleashes Iran-Targeted CanisterWorm Kubernetes Wiper](https://gbhackers.com/canisterworm-kubernetes/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T11:43:07+00:00_

**Summary:** TeamPCP has unleashed CanisterWorm, a Kubernetes wiper targeting Iran. The campaign reuses ICP canister C2 infrastructure from previous incidents, with selective destruction logic based on timezone and locale checks.
**Technical Analysis:** The payload stages from Cloudflare-backed infrastructure, first pulling a bash stager (kamikaze.sh) that ensures kubectl is present, then fetching a Python controller script (kube.py). The script talks to the ICP canister at tdtqy-oyaaa-aaaae-af2dq-cai[.]raw[.]icp0[.]io using the same /tmp/pglog drop path and backdoor code profile documented in the initial CanisterWorm wave. The controller script begins by fingerprinting its environment to decide between espionage and destruction, detecting Kubernetes by checking for the default service account mount and KUBERNETES_SERVICE_HOST.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, CanisterWorm, WhatsApp, DaemonSets, DaemonSet, PostgreSQL, LinkedIn
**MITRE Techniques:** T1027 (Obfuscated Files or Information), T1485 (Data Destruction), T1543.002 (Systemd Service), T1609 (Container Administration Command)

**IOCs:**
- k8s_daemonset: host-provisioner-iran
- k8s_daemonset: internal-monitor
- k8s_namespace: kube-system
- command: rm -rf /
- domain: tdtqy-oyaaa-aaaae-af2dq-cai.raw.icp0.io
- filetype: kamikaze.sh
- filetype: kube.py
- filetype: prop.py
- filetype: auth.log

**Detection Artifacts:**
- Audit kube-system DaemonSets for unexpected entries: Check for hostPath: / mounts running privileged containers such as host-provisioner-iran or host-provisioner-std. [Endpoint]
- Investigate systemd services named internal-monitor or pgmonitor: Look for files under /var/lib/svc_internal/ or /var/lib/pgmon/, suspicious pglog processes in /tmp, and outbound traffic to icp0[.]io. [Endpoint]

[[PAGE_BREAK]]

## 2. [Dell Wyse Management Flaws Could Lead to Full System Compromise](https://gbhackers.com/dell-wyse-management-flaws/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T11:38:51+00:00_

**Summary:** A critical exploit chain has been discovered in Dell Wyse Management Suite, allowing unauthenticated remote code execution. The vulnerability affects both Standard and Pro editions of the On-Premises software.
**Technical Analysis:** The attack begins with an unauthenticated user registering a new device using an empty group token. This allows the attacker to interact with the system's application programming interfaces (APIs). The attacker then exploits hidden logic flaws in the Active Directory user import functions, creating a new administrator role group and assigning it to a newly imported user account. Finally, the attacker uploads a malicious script, which bypasses typical file security filters and grants full remote code execution on the server.
**Classification:** vulnerability
**Threat Actor:** WhatsApp, JavaServer, LinkedIn
**Vulnerabilities:** CVE-2026-22765, CVE-2026-22766

**Detection Artifacts:**
- Unauthenticated device registration: Monitor for unauthenticated device registrations, especially those using empty group tokens. [Network]
- Active Directory user import anomalies: Detect and investigate unusual activity related to Active Directory user imports, such as creation of new administrator accounts or password resets. [Endpoint]

[[PAGE_BREAK]]

## 3. [Multiple Vulnerabilities in TP-Link Devices Enable Arbitrary Command Execution](https://gbhackers.com/multiple-vulnerabilities-in-tp-link-devices/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T11:02:32+00:00_

**Summary:** Multiple vulnerabilities in TP-Link devices (Archer series routers) enable arbitrary command execution, allowing attackers to bypass authentication, execute OS commands, and manipulate device configuration files.
**Technical Analysis:** The vulnerabilities involve authorization bypass, command injection, and cryptographic failures. CVE-2025-15517 allows unauthenticated attackers to perform privileged actions like uploading firmware or altering configurations. CVE-2026-15518 and CVE-2026-15519 enable authenticated administrative users to inject and execute arbitrary OS commands in the wireless control CLI and modem management CLI, respectively. CVE-2025-15605 exposes a hardcoded cryptographic key in the configuration mechanism, allowing attackers to decrypt, alter, and re-encrypt device configuration data.
**Classification:** vulnerability
**Threat Actor:** WhatsApp, LinkedIn
**Vulnerabilities:** CVE-2025-15517, CVE-2026-15518, CVE-2026-15519, CVE-2025-15605
**MITRE Techniques:** T1210 (Exploitation of Remote Services)

**Detection Artifacts:**
- Verify firmware version against provided hardware list: Check the current firmware version of TP-Link devices against the provided hardware list to identify affected models. [Network]
- Apply latest firmware updates from official support portal: Download and apply the latest firmware updates directly from the official support portal to mitigate these risks. [Technical]

[[PAGE_BREAK]]

## 4. [Threat Actors Target MS-SQL Servers to Deploy ICE Cloud Scanner Malware](https://gbhackers.com/ms-sql-servers-2/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T09:47:29+00:00_

**Summary:** Threat actors are targeting MS-SQL servers to deploy ICE Cloud Scanner Malware, compromising systems through brute-force or dictionary attacks using weak credentials.
**Technical Analysis:** Attackers execute reconnaissance commands on infected environments, then use the Bulk Copy Program (BCP) utility to store malicious payloads inside database tables and extract them as executable files. The malware is written in Go and serves as a scanner and brute-force tool, communicating with a command-and-control server to authenticate and receive instructions.
**Classification:** active_exploitation
**Threat Actor:** Larva-26002, Mimic, WhatsApp, AhnLab, AnyDesk, ProgramData, PowerShell, LinkedIn
**MITRE Techniques:** T1212 (Exploitation for Credential Access), T1059.001 (PowerShell)

**IOCs:**
- k8s_daemonset: api.exe
- filetype: api.exe

**Detection Artifacts:**
- BCP Utility Abuse Detection: Monitor for suspicious use of the Bulk Copy Program (BCP) utility, which may indicate malicious activity. [Endpoint]
- Malware Execution Detection: Detect and block execution of malware, particularly ICE Cloud Client, which is written in Go and serves as a scanner and brute-force tool. [Endpoint]

[[PAGE_BREAK]]

## 5. [Gcore Radar report reveals 150% surge in DDoS attacks year-on-year](https://gbhackers.com/gcore-radar-report-reveals-150-surge-in-ddos-attacks-year-on-year/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T09:35:50+00:00_

**Summary:** A recent Gcore Radar report reveals a 150% surge in DDoS attacks year-on-year, with growing attack volumes and increasingly sophisticated tactics.
**Classification:** active_exploitation
**Threat Actor:** AISURU, CyberNewswire, WhatsApp

**IOCs:**
- url: https://gcore.com/resources/gcore-radar-attack-trends-q3-q4-2025
- domain: gcore.com

**Detection Artifacts:**
- DDoS attack detection: Monitor network traffic for sudden spikes in volume or intensity, and investigate potential DDoS attacks. [Network]

[[PAGE_BREAK]]

## 6. [Russian Access Broker Jailed for Facilitating Ransomware Attacks Targeting U.S. Companies](https://gbhackers.com/russian-access-broker-jailed/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T08:58:06+00:00_

**Summary:** A Russian national, Aleksei Volkov, was sentenced to 81 months in prison for operating as an initial access broker, facilitating ransomware attacks targeting U.S. companies, resulting in over $9 million in financial losses.
**Classification:** active_exploitation
**Threat Actor:** Yanluowang ransomware, Yanluowang, WhatsApp, LinkedIn

**Detection Artifacts:**
- Unpatched vulnerabilities in corporate infrastructure: Monitor for unusual network activity and scan for unpatched vulnerabilities. [Network]

[[PAGE_BREAK]]

## 7. [Google Forms Job Scam Spreads PureHVNC Malware](https://gbhackers.com/google-forms-job-scam/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T08:53:58+00:00_

**Summary:** A new malware campaign uses Google Forms to distribute the PureHVNC Remote Access Trojan (RAT), targeting victims with job interview or project proposal lures.
**Technical Analysis:** The attack begins with a legitimate-looking Google Form that impersonates well-known companies, requesting professional details. Victims are then directed to download a ZIP archive containing malicious executables and a DLL file used for DLL hijacking. The malware decrypts embedded strings using XOR and performs anti-analysis checks before deleting itself, launching a decoy PDF, and creating persistence through the Windows registry key.
**Classification:** active_exploitation
**Threat Actor:** PureHVNC, WhatsApp, LinkedIn, IsDebuggerPresent, CurrentVersion, ProgramData, SearchUI, PowerShell
**MITRE Techniques:** T1204 (User Execution), T1574.001 (DLL), T1547.001 (Registry Run Keys / Startup Folder), T1053.005 (Scheduled Task), T1055 (Process Injection), T1059.001 (PowerShell), T1059.006 (Python), T1622 (Debugger Evasion), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 207.148.66.14 (scope=public; details=over ports 56001–56003)
- registry_key: CurrentVersion\Run\Miroupdate
- k8s_daemonset: msimg32.dll
- domain: filedn.com
- domain: fshare.vn
- filetype: msimg32.dll
- filetype: final.zip
- filetype: config.log
- filetype: pythonw.exe
- filetype: searchui.exe

**Detection Artifacts:**
- Suspicious Google Form activity: Monitor for suspicious Google Forms activity, such as forms impersonating well-known companies or requesting professional details. [Network]
- Malicious ZIP archive downloads: Monitor for downloads of malicious ZIP archives containing executables and DLL files used for DLL hijacking. [Endpoint]

[[PAGE_BREAK]]

## 8. [Founder of CoinDCX Arrested Amid Serious Fraud and Cheating Charges](https://gbhackers.com/founder-of-coindcx-arrested/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T08:46:21+00:00_

**Summary:** CoinDCX founders arrested amid allegations of serious fraud and cheating. The company claims it's a sophisticated brand impersonation campaign.
**Classification:** active_exploitation
**Threat Actor:** CoinDCX, WhatsApp, LinkedIn
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Spoofed domains impersonating CoinDCX: Monitor network logs for suspicious activity, particularly related to domain spoofing. Investigate any unusual traffic or connections to malicious websites. [Network]

[[PAGE_BREAK]]

## 9. [Microsoft Unveils New GenAI Security Protections in Azure AI Foundry](https://gbhackers.com/azure-ai-foundry/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T07:19:13+00:00_

**Summary:** Microsoft has introduced new security protections for generative AI models hosted on Azure AI Foundry to address concerns about trust, data security, and supply chain risks.
**Classification:** product_update
**Threat Actor:** GenAI, WhatsApp, OpenAI, DeepSeek, LinkedIn

[[PAGE_BREAK]]

## 10. [NIST Releases Quick-Start Guide Linking Cybersecurity, Enterprise Risk, and Workforce Management](https://gbhackers.com/nist-releases-quick-start-guide/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T06:56:41+00:00_

**Summary:** NIST releases a quick-start guide to align cybersecurity, enterprise risk, and workforce management. The guide emphasizes the importance of integrating human capital planning with technical security mitigations to combat workforce gaps and cybersecurity vulnerabilities.
**Classification:** malware_campaign
**Threat Actor:** WhatsApp, LinkedIn

[[PAGE_BREAK]]

## 11. [OpenAI rolls out ChatGPT Library to store your personal files](https://www.bleepingcomputer.com/news/artificial-intelligence/openai-rolls-out-chatgpt-library-to-store-your-personal-files/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T23:47:14+00:00_

**Summary:** OpenAI has rolled out a 'Library' feature for ChatGPT, allowing users to store personal files on OpenAI's cloud storage.
**Classification:** product_update
**Threat Actor:** OpenAI, ChatGPT, TeamPCP, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube

[[PAGE_BREAK]]

## 12. [Mazda discloses security breach exposing employee and partner data](https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T22:12:52+00:00_

**Summary:** Mazda discloses a security breach exposing employee and partner data, including user IDs, full names, email addresses, company names, and business partner IDs. The attackers exploited a vulnerability in a warehouse management system related to parts procured from Thailand.
**Classification:** vulnerability

**IOCs:**
- domain: mazda.com
- domain: mazdausa.com

**Detection Artifacts:**
- Unusual login attempts from Thailand: Monitor login attempts from Thailand and investigate any suspicious activity. [Network]
- Phishing attacks targeting impacted individuals: Monitor email traffic for phishing attempts targeting the impacted individuals and educate them on how to identify and report suspicious emails. [Email]

[[PAGE_BREAK]]

## 13. [Tycoon2FA phishing platform returns after recent police disruption](https://www.bleepingcomputer.com/news/security/tycoon2fa-phishing-platform-returns-after-recent-police-disruption/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T21:52:58+00:00_

**Summary:** The Tycoon2FA phishing-as-a-service platform has returned to normal activity levels after a recent police disruption, with Microsoft leading the technical disruption by seizing 330 domains.
**Technical Analysis:** Tycoon2FA uses adversary-in-the-middle mechanisms to bypass two-factor authentication (2FA) protections, enabling phishing attacks on Microsoft 365 and Gmail accounts. The platform relies on cloud compromise active remediations, email thread hijacking, business email compromise (BEC), and malicious SharePoint links.
**Classification:** active_exploitation
**Threat Actor:** Tycoon2FA, TeamPCP, OpenAI, ChatGPT, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, CrowdStrike, SharePoint

**Detection Artifacts:**
- Tycoon2FA phishing platform detection: Monitor for suspicious email activity, particularly those using malicious URLs and shortener services. Look for indicators of cloud compromise active remediations, email thread hijacking, and business email compromise (BEC). [Network]

[[PAGE_BREAK]]

## 14. [TeamPCP deploys Iran-targeted wiper in Kubernetes attacks](https://www.bleepingcomputer.com/news/security/teampcp-deploys-iran-targeted-wiper-in-kubernetes-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T20:09:10+00:00_

**Summary:** TeamPCP, a hacking group, has deployed a wiper malware targeting Kubernetes clusters in Iran, using a destructive payload that wipes data on affected systems.
**Technical Analysis:** The malware uses a DaemonSet to deploy a privileged container that mounts the host root filesystem and deletes top-level directories. On Iranian systems without Kubernetes, it runs the rm -rf/ command with --no-preserve-root flag to delete all files. The malware also installs a Python backdoor on affected nodes.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, CanisterWorm, OpenAI, ChatGPT, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, DaemonSets, DaemonSet, StrictHostKeyChecking
**MITRE Techniques:** T1485 (Data Destruction), T1543.002 (Systemd Service), T1609 (Container Administration Command), T1021.004 (SSH)

**IOCs:**
- command: rm -rf/
- command: StrictHostKeyChecking+no
- domain: tdtqy-oyaaa-aaaae-af2dq-cai.raw.icp0.io

**Detection Artifacts:**
- Kubernetes cluster compromise via DaemonSet: Monitor for suspicious outbound connections to Docker API on port 2375 across the local subnet. [Network]
- Privileged Alpine container via unauthenticated Docker API: Look for privileged containers with / mounted as a hostPath in Docker API logs. [Endpoint]

[[PAGE_BREAK]]

## 15. [Crunchyroll probes breach after hacker claims to steal 6.8M users' data](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T19:21:04+00:00_

**Summary:** Crunchyroll, a popular anime streaming platform, is investigating a breach after hackers claimed to have stolen personal information for approximately 6.8 million users.
**Classification:** vulnerability
**Threat Actor:** TeamPCP, OpenAI, ChatGPT, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, BleepingComputer, MaestroQA, ShinyHunters
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Zendesk instance compromise: Monitor for unusual activity on the Zendesk instance, particularly if it involves a large number of support tickets being accessed or downloaded. [Network]

[[PAGE_BREAK]]

## 16. [Trivy supply-chain attack spreads to Docker, GitHub repos](https://www.bleepingcomputer.com/news/security/trivy-supply-chain-attack-spreads-to-docker-github-repos/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T17:40:27+00:00_

**Summary:** The Trivy supply-chain attack has spread to Docker and GitHub repositories, with hackers compromising Aqua Security's GitHub organization and publishing malicious versions of the tool.
**Technical Analysis:** The attackers gained access to Aqua Security's GitHub organization by exploiting a service account named Argon-DevOps-Mgt, which had admin permissions for both public and private repositories. They then used an automation script to add a prefix to all 44 repositories and change their descriptions. The attackers also published malicious versions of Trivy on Docker Hub.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, aquasecurity, GitHub, OpenAI, ChatGPT, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, AquaSec, OpenSourceMalware, DevOps
**MITRE Techniques:** T1210 (Exploitation of Remote Services), T1190 (Exploit Public-Facing Application)

**IOCs:**
- k8s_daemonset: Argon-DevOps-Mgt

**Detection Artifacts:**
- Trivy supply-chain attack detection: Monitor for suspicious activity in Trivy's GitHub organization and Docker Hub repositories, including unauthorized changes to repository descriptions and the publication of malicious versions of Trivy. [Endpoint]

[[PAGE_BREAK]]

## 17. [Varonis Atlas: Securing AI and the Data That Powers It](https://www.bleepingcomputer.com/news/security/varonis-atlas-securing-ai-and-the-data-that-powers-it/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T14:02:12+00:00_

**Summary:** Varonis announces the general availability of Varonis Atlas, an end-to-end AI Security Platform that helps organizations see and control AI across the enterprise.
**Classification:** product_update
**Threat Actor:** TeamPCP, OpenAI, ChatGPT, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, AllTrue, GitHub, VoidStealer, SysAdmin, BleepingComputer

[[PAGE_BREAK]]

## 18. [Microsoft Exchange Online service change causes email access issues](https://www.bleepingcomputer.com/news/microsoft/new-exchange-online-virtual-account-blocks-email-access-via-mobile-mac-apps/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T12:17:18+00:00_

**Summary:** Microsoft Exchange Online service change causes email access issues, affecting some users attempting to access their cloud-based mailboxes via Outlook mobile apps or Mac desktop clients.
**Classification:** vulnerability
**Threat Actor:** TeamPCP, OpenAI, ChatGPT, BrowserCheck, AuroraDecrypter, FilesLockerDecrypter, AdwCleaner, ComboFix, YouTube, ActiveSync

**IOCs:**
- domain: office.com

[[PAGE_BREAK]]

## 19. [The Hidden Cost of Cybersecurity Specialization: Losing Foundational Skills](https://thehackernews.com/2026/03/the-hidden-cost-of-cybersecurity.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-24T10:00:00+00:00_

**Summary:** The article discusses the hidden cost of cybersecurity specialization, where teams focus on specific skills without understanding the broader risk picture. This can lead to a lack of end-to-end visibility, disconnected teams, and ineffective security programs.
**Classification:** tooling_kit
**Threat Actor:** LinkedIn, WhatsApp, FortiGate, WebKit, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun, OpenClaw

[[PAGE_BREAK]]

## 20. [TeamPCP Hacks Checkmarx GitHub Actions Using Stolen CI Credentials](https://thehackernews.com/2026/03/teampcp-hacks-checkmarx-github-actions.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-24T09:29:00+00:00_

**Summary:** TeamPCP, a cloud-native cybercriminal operation, has compromised two GitHub Actions workflows maintained by Checkmarx using credential-stealing malware. The stolen credentials are used to poison additional actions in affected repositories.
**Technical Analysis:** The stealer payload is designed to steal credentials and secrets related to various services, including SSH keys, Git, AWS, Google Cloud, Microsoft Azure, Kubernetes, Docker, .env files, databases, and VPNs. It then exfiltrates the stolen data to a domain controlled by TeamPCP.
**Classification:** tooling_kit
**Threat Actor:** checkmarx, TeamPCP, GitHub, DevSecOps, JavaScript, McCarthy, LinkedIn, WhatsApp, FortiGate, WebKit, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun, OpenClaw
**Vulnerabilities:** CVE-2026-33634
**MITRE Techniques:** T1055 (Process Injection), T1485 (Data Destruction)

**IOCs:**
- ip: 83.142.209.11 (scope=public; details=port 443; 443) in the form of an encrypted archive ("tpcp)
- k8s_daemonset: tpcp-docs
- domain: scan.aquasecurity.org
- filetype: setup.sh
- filetype: tpcp.tar.gz

[[PAGE_BREAK]]

## 21. [U.S. Sentences Russian Hacker to 6.75 Years for Role in $9M Ransomware Damage](https://thehackernews.com/2026/03/us-sentences-russian-hacker-to-675.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-24T06:49:00+00:00_

**Summary:** The U.S. Department of Justice has sentenced a Russian hacker to 6.75 years in prison for his role in assisting major cybercrime groups, including the Yanluowang ransomware crew, in conducting numerous attacks against U.S. companies and other organizations.
**Classification:** tooling_kit
**Threat Actor:** Yanluowang ransomware crew, Yanluowang, BlackCat, DigitalMint, LinkedIn, WhatsApp, FortiGate, WebKit, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun, OpenClaw

**Detection Artifacts:**
- Ransomware attack detection: Monitor network traffic for suspicious activity, such as encrypted data being transmitted to unknown destinations. [Network]
- Malware execution detection: Monitor system logs for signs of malware execution, such as unusual process creation or file modification. [Execution]

[[PAGE_BREAK]]

## 22. [Citrix Urges Patching Critical NetScaler Flaw Allowing Unauthenticated Data Leaks](https://thehackernews.com/2026/03/citrix-urges-patching-critical.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-24T05:59:00+00:00_

**Summary:** Citrix has released security updates to address two vulnerabilities in NetScaler ADC and NetScaler Gateway, including a critical flaw that could be exploited to leak sensitive data from the application.
**Technical Analysis:** The vulnerability CVE-2026-3055 allows unauthenticated attackers to leak and read sensitive memory from NetScaler ADC deployments. This is achieved through an out-of-bounds read that can be exploited by remote attackers. The attack requires the Citrix ADC or Citrix Gateway appliance to be configured as a SAML Identity Provider (SAML IDP), which means default configurations are unaffected.
**Classification:** tooling_kit
**Threat Actor:** NetScaler, NetScalers, LinkedIn, WhatsApp, FortiGate, WebKit, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun, OpenClaw
**Vulnerabilities:** CVE-2026-3055, CVE-2026-4368, CVE-2023-4966, CVE-2025-5777, CVE-2025-6543, CVE-2025-7775

**Detection Artifacts:**
- NetScaler Configuration Inspection: Inspect the NetScaler configuration for the specified string: 'add authentication samlIdPProfile .*' or 'add vpn vserver .*' [Network]
- CVE-2026-3055 Detection: Monitor for suspicious memory read activity from unauthenticated remote attackers [Endpoint]

[[PAGE_BREAK]]

## 23. [North Korean Hackers Abuse VS Code Auto-Run Tasks to Deploy StoatWaffle Malware](https://thehackernews.com/2026/03/north-korean-hackers-abuse-vs-code-auto.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T18:09:00+00:00_

**Summary:** North Korean Hackers Abuse VS Code Auto-Run Tasks to Deploy StoatWaffle Malware
-->
#1 Trusted Cybersecurity News Platform
Followed by 5.20+ million   




  Home
  Newsletter
  Webinars
Home
Threat Intelligence
Vulnerabilities
Cyber Attacks
Webinars
Expert Insights
Awards



Resources
Webinars
Awards
Free eBooks
About Site
About THN
Jobs
Contact/Tip Us

Reach out to get featured—contact us to send your exclusive story idea, research, hacks, or ask us a question or leave a comment/feedback!
Follow Us On Social Media





  RSS Feeds
  Email Alerts
North Korean Hackers Abuse VS Code Auto-Run Tasks to Deploy StoatWaffle Malware
  Ravie Lakshmanan    Mar 23, 2026   Malware / Threat Intelligence
The North Korean threat actors behind the Contagious Interview campaign, also tracked as WaterPlum, have been attributed to a malware family tracked as  StoatWaffle  that's distributed via malicious Microsoft Visual Studio Code (VS Code) projects.
The use of VS Code "tasks.json" to distribute malware is a  relatively new tactic  adopted by the threat actor  since December 2025 , with the attacks leveraging the "runOn: folderOpen" option to automatically trigger its execution every time any file in the project folder is opened in VS Code.
"This task is configured so that it downloads data from a web application on Vercel regardless of executing OS [operating system]," NTT Security  said  in a report published last week. "Though we assume that the executing OS is Windows in this article, the essential behaviors are the same for any OS."
The downloaded payload first checks whether Node.js is installed in the executing environment. If it's absent, the malware downloads Node.js from the official website and installs it. Subsequently, it proceeds to launch a downloader, which periodically polls an external server to fetch a next-stage downloader that exhibits identical behavior by reaching out to another endpoint on the same server and executing the received response as Node.js code.
StoatWaffle has been found to deliver two different modules -
A stealer that captures credentials and extension data stored in web browsers (Chromium-based browsers and Mozilla Fi
**Classification:** tooling_kit
**Threat Actor:** Interview, UNC1069, StoatWaffle, WaterPlum, PylangGhost, PolinRider, JavaScript, GitHub, BeaverTail, GitLab, LinkedIn, AllSecure, OtterCookie, InvisibleFerret, FlexibleFerret, WeaselStore, GolangGhost, GhostCall, ClickFix, MacPaw, WhatsApp, FortiGate, WebKit, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun, OpenClaw
**MITRE Techniques:** T1204 (User Execution), T1059.006 (Python), T1027 (Obfuscated Files or Information)

**IOCs:**
- filetype: tasks.json
- filetype: node.js
- domain: allsecure.io
- filetype: settings.json

[[PAGE_BREAK]]

## 24. [⚡ Weekly Recap: CI/CD Backdoor, FBI Buys Location Data, WhatsApp Ditches Numbers & More](https://thehackernews.com/2026/03/weekly-recap-cicd-backdoor-fbi-buys.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T13:14:00+00:00_

**Summary:** Multiple security incidents have been reported, including a supply chain attack on Trivy, DDoS attacks by botnets AISURU, Kimwolf, JackSkid, and Mossad, and the exploitation of CVE-2026-33017 in Langflow. Additionally, APT28 has been linked to an exposed server leaking SquirrelMail XSS payload.
**Classification:** tooling_kit
**Threat Actor:** Interlock, Beast, APT28, UNK_VaporVibes, WhatsApp, GitHub, CanisterWorm, JackSkid, DarkSword, JavaScript, WebKit, ThreatFabric, InetUtils, LibreChat, RegPwn, FortiClient, ConnectWise, ScreenConnect, OpenCTI, OpenAEV, SquirrelMail, LaZagne, AnyDesk, PsExec, VoidStealer, ElevationKatz, OpenClaw, ClawHub, SkillsMP, ClickOnce, SloppyLemming, LinkedIn, FortiGate, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun
**Vulnerabilities:** CVE-2026-33017, CVE-2026-20131, CVE-2026-21992, CVE-2026-32746, CVE-2026-32297, CVE-2026-32298, CVE-2026-3888, CVE-2026-20643, CVE-2026-4276, CVE-2026-24291, CVE-2026-21643, CVE-2026-3864, CVE-2026-32635, CVE-2026-25769, CVE-2026-3564, CVE-2026-22557, CVE-2026-22558, CVE-2025-14986, CVE-2026-31381, CVE-2026-31382, CVE-2026-26189, CVE-2026-4439, CVE-2026-4440, CVE-2026-4441, CVE-2026-33001, CVE-2026-33002, CVE-2026-21570, CVE-2026-21884
**MITRE Techniques:** T1055 (Process Injection), T1059.006 (Python), T1027 (Obfuscated Files or Information)

**IOCs:**
- ip: 203.161.50.145 (scope=public; details=Open directory)
- ip: 5.78.84.144 (scope=public; details=Open directory)
- ip: 185.221.239.162 (scope=public; details=port 8080; 8080" has been found to contain several payloads, including a)
- filetype: ohhhh.py
- domain: hunt.io
- domain: openclaw.ai

[[PAGE_BREAK]]

## 25. [We Found Eight Attack Vectors Inside AWS Bedrock. Here's What Attackers Can Do with Them](https://thehackernews.com/2026/03/we-found-eight-attack-vectors-inside.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T11:55:00+00:00_

**Summary:** We Found Eight Attack Vectors Inside AWS Bedrock. Here's What Attackers Can Do with Them
-->
#1 Trusted Cybersecurity News Platform
Followed by 5.20+ million   




  Home
  Newsletter
  Webinars
Home
Threat Intelligence
Vulnerabilities
Cyber Attacks
Webinars
Expert Insights
Awards



Resources
Webinars
Awards
Free eBooks
About Site
About THN
Jobs
Contact/Tip Us

Reach out to get featured—contact us to send your exclusive story idea, research, hacks, or ask us a question or leave a comment/feedback!
Follow Us On Social Media





  RSS Feeds
  Email Alerts
We Found Eight Attack Vectors Inside AWS Bedrock. Here's What Attackers Can Do with Them
  The Hacker News    Mar 23, 2026   Cloud Security / SaaS Security
AWS Bedrock  is Amazon's platform for building AI-powered applications. It gives developers access to foundation models and the tools to connect those models directly to enterprise data and systems. That connectivity is what makes it powerful – but it’s also what makes Bedrock a target.
When an AI agent can query your Salesforce instance, trigger a Lambda function, or pull from a SharePoint knowledge base, it becomes a node in your infrastructure - with permissions, with reachability, and with paths that lead to critical assets. The XM Cyber threat research team mapped exactly how attackers could exploit that connectivity inside Bedrock environments. The result: eight validated attack vectors spanning log manipulation, knowledge base compromise, agent hijacking, flow injection, guardrail degradation, and prompt poisoning.
In this article, we’ll walk through each vector - what it targets, how it works, and what an attacker can reach on the other side.
The Eight Vectors
The XM Cyber threat research team analyzed the full Bedrock stack. Each attack vector we found starts with a low-level permission...and potentially ends somewhere you do  not  want an attacker to be.
1. Model Invocation Log Attacks
Bedrock logs every model interaction for compliance and auditing. This is a potential shadow attack surface. An attacker can often just read the existing S3 bucket to harvest sensitive data. If that is unavailable, they may use bedrock:PutModelI
**Classification:** tooling_kit
**Threat Actor:** SharePoint, PutModelI, PutModelInvocationLoggingConfiguration, DeleteObject, DeleteLogStream, GetObject, StorageConfiguration, GetKnowledgeBase, UpdateAgent, CreateAgent, CreateAgentActionGroup, UpdateFunctionCode, PublishLayer, UpdateFlow, UpdateGuardrail, DeleteGuardrail, UpdatePrompt, LinkedIn, WhatsApp, FortiGate, WebKit, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun, OpenClaw
**MITRE Techniques:** T1055 (Process Injection)

[[PAGE_BREAK]]

## 26. [Microsoft Warns IRS Phishing Hits 29,000 Users, Deploys RMM Malware](https://thehackernews.com/2026/03/microsoft-warns-irs-phishing-hits-29000.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T10:55:00+00:00_

**Summary:** The article discusses various cybersecurity threats, including phishing attacks, malware distribution, and exploitation of vulnerabilities in software and services.
**Classification:** tooling_kit
**Threat Actor:** ConnectWise, ScreenConnect, SimpleHelp, SneakyLog, SmartVault, LevelBlue, JavaScript, PowerShell, ClickFix, NetSupport, MeshAgent, LinkedIn, WhatsApp, FortiGate, WebKit, ThreatsDay, CrackArmor, AppArmor, AppleChris, MemFun, OpenClaw
**MITRE Techniques:** T1059.001 (PowerShell)

**IOCs:**
- domain: login.microsoftonline.com
- domain: microsoft.com

[[PAGE_BREAK]]

## 27. [NCSC-2026-0100 [1.00] [M/H] Kwetsbaarheden verholpen in Citrix Netscaler ADC en Netscaler Gateway](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0100)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-23T13:43:30+00:00_

**Summary:** Citrix has patched vulnerabilities in their Netscaler ADC and Gateway software related to insufficient input validation and a race condition in session management.
**Technical Analysis:** The vulnerability in input validation occurs because the software does not correctly check for input sizes or limits, leading to potential memory leaks. This can result in unauthorized disclosure of sensitive information or destabilization of the application. The race condition in session management leads to incorrect handling of user sessions, potentially causing session mix-ups and compromising the integrity and confidentiality of user sessions.
**Classification:** vulnerability

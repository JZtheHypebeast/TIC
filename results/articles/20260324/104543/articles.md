# LLM Unstructured Threat Intelligence Report

**Generated:** 2026-03-24 09:45 UTC
**Window:** Last 24 hours
**Collected:** 26 items

## 1. [Gcore Radar report reveals 150% surge in DDoS attacks year-on-year](https://gbhackers.com/gcore-radar-report-reveals-150-surge-in-ddos-attacks-year-on-year/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T09:35:50+00:00_

**Summary:** A recent Gcore Radar report reveals a 150% surge in DDoS attacks year-on-year, with growing attack volumes and increasingly sophisticated tactics.
**Classification:** active_exploitation
**Threat Actor:** AISURU

**IOCs:**
- url: https://gcore.com/resources/gcore-radar-attack-trends-q3-q4-2025
- domain: gcore.com

**Detection Artifacts:**
- DDoS attack detection: Monitor network traffic for sudden spikes in volume or intensity, and investigate any unusual patterns. [Network]
- Application-layer DDoS attack detection: Monitor application performance and look for signs of slow response times or errors, which could indicate an application-layer DDoS attack. [Application]

[[PAGE_BREAK]]

## 2. [Russian Access Broker Jailed for Facilitating Ransomware Attacks Targeting U.S. Companies](https://gbhackers.com/russian-access-broker-jailed/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T08:58:06+00:00_

**Summary:** A Russian national, Aleksei Volkov, has been sentenced to 81 months in prison for operating as an initial access broker, facilitating ransomware attacks targeting U.S. companies.
**Classification:** active_exploitation
**Threat Actor:** Yanluowang ransomware, Yanluowang, News
**MITRE Techniques:** T1204 (User Execution)

**Detection Artifacts:**
- Unpatched vulnerabilities in corporate infrastructure: Monitor network traffic for suspicious activity, and ensure all systems are up-to-date with the latest security patches. [Network]
- Sophisticated malware deployment: Implement advanced threat detection tools to identify and block malicious activity on endpoint devices. [Endpoint]

[[PAGE_BREAK]]

## 3. [Google Forms Job Scam Spreads PureHVNC Malware](https://gbhackers.com/google-forms-job-scam/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T08:53:58+00:00_

**Summary:** A new malware campaign uses Google Forms to distribute the PureHVNC Remote Access Trojan (RAT), tricking victims into downloading malware by impersonating well-known companies.
**Technical Analysis:** The attack begins with a legitimate-looking Google Form that requests professional details, which then directs victims to download a ZIP archive containing malicious executables and a DLL file used for DLL hijacking. The malware decrypts embedded strings using XOR and performs anti-analysis checks before deleting itself, launching a decoy PDF, and creating persistence through the Windows registry key.
**Classification:** active_exploitation
**Threat Actor:** This
**MITRE Techniques:** T1204 (User Execution)

**IOCs:**
- ip: 207.148.66.14 (scope=public; details=over ports 56001–56003)
- domain: filedn.com
- domain: fshare.vn
- filetype: msimg32.dll
- filetype: final.zip
- filetype: config.log
- filetype: pythonw.exe
- filetype: searchui.exe
- dll: msimg32.dll

**Detection Artifacts:**
- Suspicious Google Form activity: Monitor for suspicious Google Forms activity, such as unsolicited job offers or project requests. [Network]
- Malicious file download from unfamiliar source: Detect and block malicious file downloads from unfamiliar sources, especially those containing shortened URLs or ZIP archives. [Endpoint]

[[PAGE_BREAK]]

## 4. [Founder of CoinDCX Arrested Amid Serious Fraud and Cheating Charges](https://gbhackers.com/founder-of-coindcx-arrested/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T08:46:21+00:00_

**Summary:** The founder of CoinDCX was arrested amid serious fraud and cheating charges. The company claims it's a sophisticated brand impersonation campaign.
**Classification:** active_exploitation

**Detection Artifacts:**
- Spoofed domains detection: Monitor for suspicious domain activity, especially if it's impersonating a legitimate exchange or its founders. [Network]
- Phishing campaign detection: Look for phishing campaigns that promise high-yield investments and franchise opportunities. [Email/Cloud]

[[PAGE_BREAK]]

## 5. [Microsoft Unveils New GenAI Security Protections in Azure AI Foundry](https://gbhackers.com/azure-ai-foundry/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T07:19:13+00:00_

**Summary:** Microsoft has introduced new security protections for generative AI models hosted on Azure AI Foundry to address concerns about trust, data security, and supply chain risks.
**Classification:** product_update

[[PAGE_BREAK]]

## 6. [NIST Releases Quick-Start Guide Linking Cybersecurity, Enterprise Risk, and Workforce Management](https://gbhackers.com/nist-releases-quick-start-guide/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T06:56:41+00:00_

**Summary:** NIST releases a quick-start guide to link cybersecurity, enterprise risk, and workforce management. The guide aims to bridge the disconnect between technical security teams, human resources, and executive leadership.
**Classification:** malware_campaign

[[PAGE_BREAK]]

## 7. [New Leak Site Tied to Active Initial Access Broker Emerges on Underground Forums](https://gbhackers.com/new-leak-site-tied/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T06:44:06+00:00_

**Summary:** A new Tor-based leak site called ALP-001 has emerged on underground forums, tied to an active Initial Access Broker (IAB) that is now publicly naming victims and using data extortion tactics. The group's first victim is Pellenc, a French manufacturer with 543 million dollars in revenue.
**Technical Analysis:** The IAB compromises perimeter infrastructure by exploiting exposed SSH servers, VPN and remote access appliances from vendors like Fortinet, Cisco, Citrix, and Palo Alto Networks' GlobalProtect. They then establish persistent access through new admin accounts or backdoor VPN profiles before packaging the environment's details for sale or extortion.
**Classification:** active_exploitation
**Threat Actor:** ALP-001
**MITRE Techniques:** T1190 (Exploit Public-Facing Application)

**IOCs:**
- domain: pic.twitter.com

**Detection Artifacts:**
- Anomalous VPN logins: Monitor for unusual VPN login activity, especially if it matches the IAB's known tactics. [Network]
- Unfamiliar administrative accounts: Hunt for new admin accounts or backdoor VPN profiles that may indicate persistence mechanisms associated with sold access. [Endpoint]

[[PAGE_BREAK]]

## 8. [Roundcube Releases Urgent Security Update to Fix Critical Bugs](https://gbhackers.com/roundcube-releases-urgent-security-update/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T06:21:13+00:00_

**Summary:** Roundcube Webmail releases urgent security update to fix critical bugs, including pre-auth arbitrary file write, authentication bypass, IMAP injection, SSRF, XSS, and UI bypasses.
**Technical Analysis:** The vulnerabilities stem from unsafe deserialization in the session handlers, allowing remote attackers to exploit this to write malicious files directly to the server infrastructure. Attackers also evaded remote image blocking mechanisms by utilizing specific SVG animate attributes and maliciously crafted body background tags.
**Classification:** vulnerability

**Detection Artifacts:**
- Anomalous file write attempts: Monitor for suspicious file writes to the server infrastructure, particularly in areas where authentication is bypassed. [Endpoint]
- Detect and alert on unusual login: Detect and alert on unusual login attempts, especially those that bypass normal authentication mechanisms. [Network]

[[PAGE_BREAK]]

## 9. [SilentConnect Uses Fake Invites to Deploy ScreenConnect RAT](https://gbhackers.com/screenconnect-rat/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T06:16:02+00:00_

**Summary:** SilentConnect uses fake online invitations to deploy the ConnectWise ScreenConnect remote access tool on victim systems through social engineering and living-off-the-land binaries.
**Technical Analysis:** The attack starts with phishing emails posing as project invitations or proposal requests. The link redirects the victim to a Cloudflare Turnstile CAPTCHA page, which is then used to download a VBScript file from Cloudflare's object storage. This VBScript file is lightly obfuscated and uses Replace() and Chr() calls to hide its real logic. PowerShell is then used to compile this C# code in-memory as a .NET assembly and execute the HelloWorld::SayHello() entry point.
**Classification:** active_exploitation
**Threat Actor:** This

**IOCs:**
- filetype: e-invite.vbs
- filetype: proposal-03-2026.vbs
- domain: r2.dev
- filetype: curl.exe
- filetype: filer.txt
- filetype: ntdll.dll
- filetype: ole32.dll
- filetype: winhlp32.exe
- filetype: msiexec.exe

**Detection Artifacts:**
- VBScript files downloaded from the internet: Monitor for VBScript files being downloaded from the internet, especially if they are coming from Cloudflare's object storage. [Network]
- PowerShell commands combining Add-Type with remote downloads: Monitor for PowerShell commands that combine Add-Type with remote downloads, as this could indicate the use of living-off-the-land binaries. [Endpoint]

[[PAGE_BREAK]]

## 10. [Fake ChatGPT Invites Target Android Users With Malware](https://gbhackers.com/fake-chatgpt/)
_Source: https://gbhackers.com/feed/ | Timestamp: 2026-03-24T05:35:01+00:00_

**Summary:** Fake ChatGPT invites are targeting Android users with malware, stealing Facebook login credentials and potentially leading to further malicious activity.
**Technical Analysis:** The attackers use a phishing campaign that mimics legitimate testing invitations from Google's Firebase App Distribution. The emails prompt victims to click a 'Get started' or 'Install' button, which takes them to a landing page hosted on Google infrastructure. From there, the app loads a webview presenting a Facebook login screen, harvesting credentials and potentially two-factor authentication codes.
**Classification:** malware_campaign

**Detection Artifacts:**
- Unsolicited testing invitation detection: Flag Firebase distribution links in unsolicited campaigns and restrict sideloading on managed Android devices. [Email]
- Malware installation detection: Monitor for suspicious app installations and behavior, especially from unknown sources. [Endpoint]

[[PAGE_BREAK]]

## 11. [OpenAI rolls out ChatGPT Library to store your personal files](https://www.bleepingcomputer.com/news/artificial-intelligence/openai-rolls-out-chatgpt-library-to-store-your-personal-files/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T23:47:14+00:00_

**Summary:** OpenAI has rolled out a feature called 'Library' for ChatGPT, allowing users to store personal files on OpenAI's cloud storage.
**Classification:** product_update

[[PAGE_BREAK]]

## 12. [Mazda discloses security breach exposing employee and partner data](https://www.bleepingcomputer.com/news/security/mazda-discloses-security-breach-exposing-employee-and-partner-data/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T22:12:52+00:00_

**Summary:** Mazda discloses a security breach exposing employee and partner data, including user IDs, full names, email addresses, company names, and business partner IDs. No misuse of the information has been detected, but the risk of phishing attacks and scams is significant.
**Classification:** vulnerability
**Threat Actor:** Clop

**IOCs:**
- domain: mazda.com
- domain: mazdausa.com

**Detection Artifacts:**
- Unusual login attempts from Thailand-based IP addresses: Monitor login attempts from unknown IP addresses, especially those originating from Thailand. [Network]

[[PAGE_BREAK]]

## 13. [Tycoon2FA phishing platform returns after recent police disruption](https://www.bleepingcomputer.com/news/security/tycoon2fa-phishing-platform-returns-after-recent-police-disruption/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T21:52:58+00:00_

**Summary:** Tycoon2FA phishing platform returns after recent police disruption, generating 30 million phishing emails per month.
**Technical Analysis:** The Tycoon2FA phishing-as-a-service (PhaaS) platform uses adversary-in-the-middle mechanisms to bypass two-factor authentication (2FA) protections. It targets Microsoft 365 and Gmail accounts, using largely unchanged techniques, tactics, and procedures (TTPs).
**Classification:** active_exploitation
**Threat Actor:** Tycoon2FA

**Detection Artifacts:**
- Tycoon2FA phishing platform detection: Monitor for suspicious email activity, particularly those that bypass two-factor authentication (2FA) protections. [Network]

[[PAGE_BREAK]]

## 14. [TeamPCP deploys Iran-targeted wiper in Kubernetes attacks](https://www.bleepingcomputer.com/news/security/teampcp-deploys-iran-targeted-wiper-in-kubernetes-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T20:09:10+00:00_

**Summary:** TeamPCP, a threat actor group, has been targeting Kubernetes clusters with a wiper malware that deletes data on Iranian systems. The malware uses a destructive payload and installs a backdoor on nodes in other locales.
**Technical Analysis:** The malware uses a DaemonSet to deploy privileged containers that mount the host root filesystem. On Iranian systems, it wipes all top-level directories and forces a reboot. On non-Iranian systems with Kubernetes, it writes a Python backdoor onto the host filesystem and installs it as a systemd service. Without Kubernetes, it deletes every file on the machine using the rm -rf command.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, NPM-based, CanisterWorm

**IOCs:**
- domain: tdtqy-oyaaa-aaaae-af2dq-cai.raw.icp0.io

**Detection Artifacts:**
- Kubernetes cluster compromise: Monitor for outbound SSH connections with 'StrictHostKeyChecking+no' from compromised hosts, and outbound connections to the Docker API on port 2375 across the local subnet. [Network]
- Privileged container deployment: Detect privileged Alpine containers via an unauthenticated Docker API with / mounted as a hostPath. [Endpoint]

[[PAGE_BREAK]]

## 15. [Crunchyroll probes breach after hacker claims to steal 6.8M users' data](https://www.bleepingcomputer.com/news/security/crunchyroll-probes-breach-after-hacker-claims-to-steal-68m-users-data/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T19:21:04+00:00_

**Summary:** Crunchyroll, a popular anime streaming platform, is investigating a breach after hackers claimed to have stolen personal information for approximately 6.8 million users.
**Classification:** active_exploitation

**Detection Artifacts:**
- BPO employee account compromise: Monitor for suspicious login attempts from BPO employees and investigate any unusual activity on their accounts. [Endpoint]
- Unauthorized access to customer service tickets: Monitor for unauthorized access to customer service ticket data and investigate any unusual activity on the Zendesk instance. [Network]

[[PAGE_BREAK]]

## 16. [Trivy supply-chain attack spreads to Docker, GitHub repos](https://www.bleepingcomputer.com/news/security/trivy-supply-chain-attack-spreads-to-docker-github-repos/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T17:40:27+00:00_

**Summary:** The Trivy supply-chain attack has spread to Docker and GitHub repositories, with hackers compromising Aqua Security's GitHub organization and injecting infostealing malware into Trivy.
**Technical Analysis:** The attackers gained access to Aqua Security's GitHub organization by exploiting a service account named Argon-DevOps-Mgt, which had admin permissions for both public and private repositories. They used an automation script to add malicious code to 44 repositories, including the prefix 'tpcp-docs' and changing descriptions to read 'TeamPCP Owns Aqua Security.' The attackers also published new image tags on Docker Hub containing indicators of compromise related to the infostealer.
**Classification:** active_exploitation
**Threat Actor:** TeamPCP, aquasecurity

**IOCs:**
- image tag: 0.69.5

**Detection Artifacts:**
- Trivy supply-chain attack detection: Monitor for suspicious activity in Trivy repositories, including the addition of malicious code and changes to repository descriptions. [Endpoint]
- Docker image tag analysis: Analyze Docker image tags for indicators of compromise related to the infostealer payload. [Network]

[[PAGE_BREAK]]

## 17. [Varonis Atlas: Securing AI and the Data That Powers It](https://www.bleepingcomputer.com/news/security/varonis-atlas-securing-ai-and-the-data-that-powers-it/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T14:02:12+00:00_

**Summary:** Varonis Atlas is an end-to-end AI security platform that helps organizations see and control AI across the enterprise. It provides continuous discovery of all AI systems, posture management, runtime protection, and compliance reporting.
**Classification:** product_update

[[PAGE_BREAK]]

## 18. [Microsoft Exchange Online service change causes email access issues](https://www.bleepingcomputer.com/news/microsoft/new-exchange-online-virtual-account-blocks-email-access-via-mobile-mac-apps/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T12:17:18+00:00_

**Summary:** Microsoft Exchange Online service change causes email access issues, affecting some users accessing their mailboxes via Outlook mobile or Mac desktop clients.
**Classification:** vulnerability

**IOCs:**
- domain: office.com

[[PAGE_BREAK]]

## 19. [FBI warns of Handala hackers using Telegram in malware attacks](https://www.bleepingcomputer.com/news/security/fbi-warns-of-handala-hackers-using-telegram-in-malware-attacks/)
_Source: https://www.bleepingcomputer.com/feed/ | Timestamp: 2026-03-23T09:45:55+00:00_

**Summary:** The FBI warns that Iranian hackers linked to the Ministry of Intelligence and Security (MOIS) are using Telegram as command-and-control infrastructure in malware attacks targeting journalists, dissidents, and opposition groups worldwide.
**Technical Analysis:** The attackers use social engineering to infect targets' devices with Windows malware, which enables them to exfiltrate screenshots or files from compromised computers. The malware is likely using Telegram's messaging API to receive commands and instructions from the attackers.
**Classification:** active_exploitation
**Threat Actor:** Handala Hack Team, Hatef, Hamsa, Homeland Justice
**MITRE Techniques:** T1190 (Exploit Public-Facing Application)

**Detection Artifacts:**
- Telegram C2 activity: Monitor for suspicious Telegram traffic, particularly if it is used as C2 infrastructure. [Network]
- Windows malware execution: Detect and block Windows malware execution, especially if it is used to exfiltrate sensitive data. [Endpoint]

[[PAGE_BREAK]]

## 20. [U.S. Sentences Russian Hacker to 6.75 Years for Role in $9M Ransomware Damage](https://thehackernews.com/2026/03/us-sentences-russian-hacker-to-675.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-24T06:49:00+00:00_

**Summary:** The U.S. Department of Justice has sentenced a Russian hacker to 6.75 years in prison for his role in assisting cybercrime groups, including the Yanluowang ransomware crew, in conducting numerous attacks against U.S. companies and other organizations.
**Classification:** tooling_kit
**Threat Actor:** Yanluowang ransomware crew, Aleksiei Olegovich Volkov, Yanluowang, BlackCat

**Detection Artifacts:**
- Unauthorized access to computer networks and systems: Monitor network activity for suspicious login attempts or unauthorized access [Network]

[[PAGE_BREAK]]

## 21. [Citrix Urges Patching Critical NetScaler Flaw Allowing Unauthenticated Data Leaks](https://thehackernews.com/2026/03/citrix-urges-patching-critical.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-24T05:59:00+00:00_

**Summary:** Citrix has released security updates to address two vulnerabilities in NetScaler ADC and NetScaler Gateway, including a critical flaw that could be exploited to leak sensitive data from the application.
**Technical Analysis:** The vulnerability CVE-2026-3055 allows unauthenticated attackers to leak and read sensitive memory from NetScaler ADC deployments. This is achieved through an out-of-bounds read, which can be exploited by remote attackers. The attack requires the Citrix ADC or Citrix Gateway appliance to be configured as a SAML Identity Provider (SAML IDP), but default configurations are unaffected.
**Classification:** tooling_kit
**Vulnerabilities:** CVE-2026-3055, CVE-2026-4368, CVE-2023-4966, CVE-2025-5777, CVE-2025-6543, CVE-2025-7775

**Detection Artifacts:**
- NetScaler Configuration Inspection: Inspect the NetScaler configuration for the specified string: 'add authentication samlIdPProfile .*' or 'add vpn vserver .*' [Network]
- CVE-2026-3055 Detection: Monitor for suspicious memory read activity from unauthenticated remote attackers [Endpoint]

[[PAGE_BREAK]]

## 22. [North Korean Hackers Abuse VS Code Auto-Run Tasks to Deploy StoatWaffle Malware](https://thehackernews.com/2026/03/north-korean-hackers-abuse-vs-code-auto.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T18:09:00+00:00_

**Summary:** North Korean hackers, tracked as Contagious Interview/WaterPlum, abuse VS Code auto-run tasks to deploy StoatWaffle malware, targeting cryptocurrency professionals through social engineering.
**Technical Analysis:** The attackers use the 'runOn: folderOpen' option in VS Code's 'tasks.json' file to automatically trigger execution of a malicious script. The script downloads data from a web application on Vercel and checks for Node.js installation. If absent, it downloads and installs Node.js before launching a downloader that periodically fetches next-stage payloads.
**Classification:** active_exploitation
**Threat Actor:** Contagious Interview, WaterPlum, Interview

**IOCs:**
- filetype: tasks.json
- filetype: node.js
- domain: allsecure.io
- filetype: settings.json

**Detection Artifacts:**
- Monitor for suspicious node js installation: Monitor for suspicious Node.js installation and execution, particularly in VS Code workspaces. [Endpoint]
- Vercel-based domain download: Block or alert on Vercel-based domains used to download malware payloads. [Network]

[[PAGE_BREAK]]

## 23. [⚡ Weekly Recap: CI/CD Backdoor, FBI Buys Location Data, WhatsApp Ditches Numbers & More](https://thehackernews.com/2026/03/weekly-recap-cicd-backdoor-fbi-buys.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T13:14:00+00:00_

**Summary:** Multiple cyber threats have been reported, including a supply chain attack on Trivy vulnerability scanner, DDoS botnets taken down, Google's advanced flow for sideloading on Android, and various vulnerabilities exploited.
**Technical Analysis:** The Trivy vulnerability scanner breach involved injecting credential-stealing malware into official releases and GitHub Actions used by thousands of CI/CD workflows. This allowed attackers to distribute a self-propagating worm referred to as CanisterWorm. The DDoS botnets were wiped as part of a broad law enforcement operation, with authorities removing the command-and-control servers used to commandeer infected nodes.
**Classification:** active_exploitation
**Threat Actor:** threat actor, Interlock
**Vulnerabilities:** CVE-2026-33017, CVE-2026-20131

**IOCs:**
- ip: 203.161.50.145 (scope=public; details=Open directory)
- ip: 5.78.84.144 (scope=public; details=Open directory)
- ip: 185.221.239.162 (scope=public; details=8080" has been found to contain several payloads, including a)
- filetype: ohhhh.py
- domain: hunt.io
- domain: openclaw.ai

[[PAGE_BREAK]]

## 24. [We Found Eight Attack Vectors Inside AWS Bedrock. Here's What Attackers Can Do with Them](https://thehackernews.com/2026/03/we-found-eight-attack-vectors-inside.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T11:55:00+00:00_

**Summary:** Attackers can exploit eight vulnerabilities in AWS Bedrock to gain access to sensitive data, inject malicious code, or manipulate model responses. These attack vectors target permissions, configurations, and integrations surrounding the model.
**Technical Analysis:** The attack vectors work by exploiting low-level permissions and redirecting logs, hijacking agents, poisoning prompts, or reaching critical on-premises systems from a foothold inside Bedrock. Attackers can use these vulnerabilities to exfiltrate sensitive data, manipulate model responses, or inject malicious code into tool calls.
**Classification:** research

**Detection Artifacts:**
- Monitor for suspicious activity on bedrock: Monitor for suspicious activity on Bedrock agents and flows, such as unusual log manipulation or knowledge base compromise. [Endpoint]

[[PAGE_BREAK]]

## 25. [Microsoft Warns IRS Phishing Hits 29,000 Users, Deploys RMM Malware](https://thehackernews.com/2026/03/microsoft-warns-irs-phishing-hits-29000.html)
_Source: https://thehackernews.com/feeds/posts/default | Timestamp: 2026-03-23T10:55:00+00:00_

**Summary:** Microsoft warns of IRS phishing campaigns targeting 29,000 users, deploying RMM malware. Campaigns use tax-themed domains, impersonate IRS, and leverage PhaaS platforms.
**Technical Analysis:** The phishing campaigns use legitimate remote monitoring and management tools (RMMs) such as ConnectWise ScreenConnect, Datto, and SimpleHelp to gain persistent access to compromised devices. The attackers use tax-themed domains for phishing campaigns that trick users into clicking on bogus links under the pretext of accessing updated tax forms, only to distribute RMM malware.
**Classification:** active_exploitation
**Threat Actor:** SneakyLog, Kratos

**IOCs:**
- domain: login.microsoftonline.com
- domain: microsoft.com

**Detection Artifacts:**
- IRS Phishing Detection: Monitor incoming emails for phishing attempts impersonating the IRS, particularly those with tax-themed domains or attachments. [Email]
- RMM Malware Detection: Monitor endpoint devices for suspicious activity related to RMM tools such as ConnectWise ScreenConnect, Datto, and SimpleHelp. [Endpoint]

[[PAGE_BREAK]]

## 26. [NCSC-2026-0100 [1.00] [M/H] Kwetsbaarheden verholpen in Citrix Netscaler ADC en Netscaler Gateway](https://advisories.ncsc.nl/advisory?id=NCSC-2026-0100)
_Source: https://advisories.ncsc.nl/rss/advisories | Timestamp: 2026-03-23T13:43:30+00:00_

**Summary:** Citrix has patched vulnerabilities in their Netscaler ADC and Gateway software related to insufficient input validation and a race condition in session management.
**Technical Analysis:** The vulnerability in input validation occurs because the software does not correctly check for input size or limits, leading to potential memory leaks. This could result in unauthorized disclosure of sensitive information or destabilization of the application. The race condition in session management leads to incorrect handling of user sessions, potentially causing session mix-ups and compromising the integrity and confidentiality of user sessions.
**Classification:** vulnerability

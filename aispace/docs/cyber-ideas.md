# Cyber security project ideas

50 new ideas, not repeating the 7 guides already on the Cyber security page. All are defensive or lab-only: test only on your own systems, sample data or deliberately vulnerable practice apps.

## Web and application security

1. **Website Security Header Checker** - Scan your own site's HTTP headers and give a grade with fixes for each missing one.
2. **SSL/TLS Certificate Expiry Monitor** - Track certificates across domains and send alerts before they expire.
3. **SQL Injection Demo and Defence Lab** - A deliberately weak practice app that shows the flaw side by side with the parameterised fix.
4. **XSS Prevention Playground** - Try payloads in a sandbox page and see how output encoding and Content Security Policy stop them.
5. **Secure Login System with Rate Limiting** - Authentication with password hashing, lockouts, CAPTCHA and session expiry.
6. **Web Application Firewall Lite** - A reverse proxy that blocks suspicious requests using simple rules and logs each one.
7. **Secret Leak Scanner for Git Repositories** - Find API keys and passwords committed by mistake and block them with a pre-commit hook.
8. **Dependency Vulnerability Dashboard** - Read a project's package files and list libraries with known CVEs.
9. **API Security Test Suite** - Check your own REST API for broken access control, missing authentication and excessive data exposure.

## Phishing, fraud and social engineering

10. **Phishing URL Detector** - A machine learning model that classifies links as safe or suspicious and explains why.
11. **Email Phishing Analyzer** - Upload an email file and check sender spoofing, SPF, DKIM, DMARC and risky links.
12. **QR Code Safety Scanner** - Preview and risk-check the link inside a QR code before opening it.
13. **UPI and SMS Scam Message Classifier** - Flag fraudulent payment and KYC messages in English and Hindi.
14. **Fake Website Look-alike Finder** - Generate typo variants of a brand's domain and report which ones are registered.
15. **Security Awareness Quiz Game** - Players spot scams in realistic mock screens and earn scores and badges.
16. **Deepfake Audio Detector** - Classify voice clips as real or synthetic to help catch impersonation calls.
17. **Fake Profile Detector** - Score social media accounts for bot or impersonation signs using public sample datasets.

## Network security

18. **Home Network Device Scanner** - List every device on your Wi-Fi and alert when an unknown one joins.
19. **Honeypot with Attack Dashboard** - Run a decoy SSH or web server and map who tries to get in.
20. **Intrusion Detection System with Snort or Suricata** - Write detection rules and view alerts on a live dashboard.
21. **Raspberry Pi DNS Ad and Malware Blocker** - Block known bad domains for the whole home network.
22. **VPN Server Setup and Monitor** - Deploy a WireGuard VPN with user management and connection logs.
23. **ARP Spoofing Detector** - Watch the local network for forged ARP replies and warn the user.
24. **Firewall Rule Analyzer** - Find duplicate, conflicting and overly open rules in an exported rule set.
25. **DDoS Traffic Detection Model** - Train a classifier on public datasets to separate attack traffic from normal traffic.

## Endpoint, logs and incident response

26. **File Integrity Monitor** - Hash important files and alert when any of them changes.
27. **Ransomware Early Warning Agent** - Detect sudden mass file encryption or renaming using decoy files.
28. **Mini SIEM Log Analyzer** - Collect logs from several machines, correlate events and raise alerts.
29. **USB Device Access Controller** - Allow only approved USB drives and keep a record of every insertion.
30. **Linux Hardening Audit Script** - Check a server against a security checklist and produce a scored report.
31. **Incident Response Playbook Tracker** - Guide a team through each step of an incident with a timeline and evidence notes.
32. **Digital Forensics Metadata Extractor** - Pull timestamps, location and device details from files into one report.
33. **Backup and Recovery Verifier** - Make encrypted backups and test automatically that they can be restored.

## Cryptography and privacy

34. **Encrypted File Vault** - A desktop app that locks files with AES encryption and a master password.
35. **Image Steganography Tool** - Hide and recover encrypted messages inside pictures.
36. **Digital Signature and Document Verifier** - Sign PDFs and confirm later that nothing was altered.
37. **Self-Destructing Secret Sharing** - Share a password through an encrypted link that opens only once.
38. **Zero-Knowledge Notes App** - Notes are encrypted in the browser, so the server never sees the text.
39. **Image Metadata Privacy Cleaner** - Strip location and camera data from photos before sharing.
40. **Data Breach Exposure Checker** - Check whether a password appears in known breaches without sending the password itself.
41. **PII Detector and Redactor** - Find Aadhaar, PAN, phone and email details in documents and mask them.
42. **Certificate Verification on Blockchain** - Issue college certificates whose authenticity anyone can check.

## IoT, mobile and cloud

43. **IoT Device Security Auditor** - Check your own devices for default passwords, open ports and old firmware.
44. **RFID Access Control with Anti-Cloning Checks** - Door entry using encrypted card data, logs and tamper alerts.
45. **Face and OTP Two-Step Door Lock** - Unlock only after face recognition and a one-time code both pass.
46. **Android App Permission Auditor** - Rank installed apps by risky permissions and explain each in plain words.
47. **Anti-Theft Mobile Tracker** - Record location and SIM changes on your own phone and lock it remotely.
48. **Cloud Storage Misconfiguration Scanner** - Find publicly exposed buckets and weak access rules in your own cloud account.

## Small business and compliance

49. **Small Shop Cyber Hygiene Scorecard** - A short questionnaire that gives a shop owner a risk score and a to-do list.
50. **Role-Based Access Control Manager** - Manage who can see what, with approval requests and a full audit trail.

"""D40 pre-review (6 Dec 2026): cyber wording fixes and IT/cyber tag corrections from section E of
curriculum/Catalogue_Review_List.md. Done in-house ahead of the named cyber specialist, who signs it off (D40).
No level changes and no moves here: those stay with the counsel pass.
"""
N = "Cyber wording aligned to current practice and Indian rules"

P = {
    # Volatile evidence: an L1 auditor must not attempt memory capture (877 against 1630).
    877: ("Verify the incident plan preserves memory, logs and network traffic for forensics: a trained examiner "
          "captures volatile data before any shutdown; others isolate the device from the network and leave it powered",
          "Preserving memory and forensic logs"),
    # Pulling the plug on a running, encrypted laptop loses the key; current practice checks for encryption first.
    1630: ("Handle standalone computers per current forensic practice: if on, a trained examiner captures volatile memory "
           "and checks for active encryption before power-off; if none is available, isolate it from networks, photograph "
           "the screen and seek advice rather than pulling the plug; if off, leave it off",
           "Forensic handling of standalone computers"),
    # TLS 1.3-only fails most installed security devices; the defensible floor is TLS 1.2.
    1536: ("Encrypt data in transit (TLS 1.2 minimum, TLS 1.3 preferred; no SSL, TLS 1.0 or 1.1) and at rest (AES-128 or "
           "AES-256) for security systems, video streams, admin credentials, public portals and electronic transactions",
           "TLS and AES encryption"),
    # Degaussing does nothing to SSDs and flash (as INFO 806).
    1575: ("Sanitise storage media before reuse or disposal by a method suited to the media (cryptographic or secure "
           "erase, or physical destruction, for SSDs and flash; overwrite or degauss only magnetic media)",
           "Sanitise media before reuse"),
    1676: ("Verify cable lengths and media meet distance and bandwidth limits (copper Ethernet and PoE to a 100 m "
           "channel, 90 m fixed link; fibre or extenders beyond that)", "Cable distance and fibre limits"),
    1534: ("Replace Wiegand reader links with encrypted, mutually authenticated protocols (e.g. OSDP v2 Secure Channel, "
           "AES-128; IEC 60839-11-5) that resist sniffing, splicing and falsified credentials",
           "Replace Wiegand with OSDP AES"),
    # PCI DSS v3.2.1 retired in 2024; v4.0.1 renamed requirement 1 and added MFA and others.
    1600: ("Where card data is handled, verify the 12 PCI DSS v4.0.1 requirements (network security controls, secure "
           "configuration, protected stored account data, strong cryptography in transit, anti-malware, secure systems "
           "and software, need-to-know, unique IDs and MFA, physical access, logging and monitoring, regular testing, "
           "policy) and RBI card-data storage and tokenisation rules", "PCI DSS and RBI card-data rules"),
    # CERT-In Directions 2022: clocks to NIC or NPL NTP; ICT logs kept 180 days in India.
    1611: ("Synchronise clocks to NIC or NPL NTP servers, or sources traceable to them (CERT-In Directions 2022), so "
           "physical alarm, video, firewall and access logs correlate for forensic use; verify device time stamps are "
           "accurate", "NTP time sync for logs"),
    1613: ("Aggregate and monitor firewall, IDS, host and access logs in real time (SIEM or PSIM) to detect "
           "unauthorised access, and keep ICT logs for at least 180 days in India (CERT-In Directions 2022)",
           "SIEM monitoring and log retention"),
    1912: ("Notify within the legal windows: CERT-In within 6 hours of noticing a reportable incident (CERT-In "
           "Directions 2022); the Data Protection Board and affected persons without delay, with a detailed report to "
           "the Board within 72 hours, once the DPDP Rules 2025 breach provisions apply; sector regulators (RBI, SEBI, "
           "IRDAI) as their rules require", "Breach notification within legal windows"),
    # The "unencrypted data" trigger is US state law; DPDP has no such exemption.
    2915: ("Notify affected individuals of a personal data breach as the DPDP Rules 2025 require once in force (the law "
           "gives no exemption for encrypted data), and earlier where a contract or sector rule requires",
           "Notifying individuals of a breach"),
    2227: ("Define incident reporting protocols to internal functions, CERT-In (within 6 hours), sector regulators and "
           "law enforcement", "Incident reporting to regulators, police"),
    3676: ("Track incident response KPIs such as mean time to detect, mean time to contain and reporting to CERT-In "
           "within 6 hours", "Detect, contain and report times"),
    3598: ("Quantify productivity loss and breach cost per compromised record (DPDP intimation to each affected person, "
           "Board penalties, CERT-In reporting), using current published India breach-cost figures, to build the ISS "
           "business case", "Breach cost per record"),
    # D40: at L1 and L2 the auditor checks the control exists; the specialist does the technical work.
    1911: ("Verify restored systems are scanned and validated for residual malware or backdoors before return to "
           "production", "Restored systems scanned for backdoors"),
    2530: ("Provide training to counter insider and phishing risks; phishing tests are run by the client's IT or the "
           "cyber specialist under written authorisation, and RAIVAN checks the results", "Insider risk and phishing tests"),
    3522: ("Run simulated phishing exercises (with the cyber specialist, under written client authorisation) and "
           "physical egress drills", "Phishing and egress drills"),
    2987: ("Search surface, deep and dark web sources only where lawful, with approved tools on isolated systems, "
           "without buying data or engaging sellers, and with counsel's approval", "Dark web searches, approved tools"),
    3371: ("Verify whether access-control records can be spoofed, cloned or used by another card holder (e.g. 125 kHz "
           "proximity cards), and corroborate them with video, biometric or PIN records before relying on them as "
           "evidence", "Verify access records against card-sharing"),
}

# The tag means: checking this task needs IT or cyber-security competence (D40).
IT_OFF = {593, 441, 1283, 1609, 1645, 2011, 2043, 2067, 2274, 2275, 2473, 2538, 2735, 2839, 2885, 3464, 3645, 3692,
          3970, 4012, 4031, 4063}
IT_ON = {806, 823, 836, 841, 846, 872, 1506, 1536, 1537, 1538, 1539, 1541, 1542, 1545, 1569, 1575, 1583, 1584, 1585,
         1587, 1588, 1589, 1598, 1612, 1614, 1620, 1627, 1659, 1660, 1662, 1663, 1669, 1688, 1802, 1912, 1913,
         2220, 2221, 2222, 2223, 2224, 2225, 2226, 2227, 2228, 2987, 3371, 3513, 3515}

EXTRA_LEGAL = {2915}

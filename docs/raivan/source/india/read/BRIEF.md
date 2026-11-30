# Task: find US-specific content in an Indian security audit catalogue

The input file has one audit task per line in the form `id|task text`. The catalogue is being used by an Indian security firm, for clients in India (and some overseas).

Read EVERY line. Flag a line if it contains anything specific to the United States that an Indian reader would not use as written, including:
- US federal or state laws, rules, regulations, cases or doctrines (e.g. COPPA, Red Flags Rule, FACTA, HIPAA, Sarbanes-Oxley, at-will employment, Weingarten, Miranda, Fourth Amendment, "under-13" children's privacy, state statutes)
- US government agencies, courts, offices or programmes (FBI, FTC, DHS, county clerk, sheriff, Secretary of State, grand jury, jury)
- US institutions or practices (Social Security numbers, credit bureaus as US, 401k, workers' compensation, unions under NLRA, ACH)
- US units in measurements (feet, inches, pounds, gallons, Fahrenheit, miles, square feet is acceptable)
- US dollar amounts
- US-only hazards or geography (hurricanes, tornadoes, specific US states/cities)

Do NOT flag:
- International standards (ISO, IEC, EN, BS, ASTM, NFPA/UL when shown "as reference" next to an Indian code, NIST/CIS frameworks used globally, PCI DSS, GDPR, UK Bribery Act, FCPA/OFAC when stated "for foreign exposure")
- Indian law or bodies (DPDP, CERT-In, PSARA, BNS, NBC, IS codes, MCA21, eCourts, RBI, SEBI etc.)
- Generic security practice with no country-specific element
- Words that merely contain letters like "SEC" in "OPSEC", or "foot patrol"

Output to the file path you are given, one flagged line per line, in the form:
`id|the US-specific element|one-line reason`

If nothing in the file is US-specific, write `NONE`. Then report back: the number of lines you read (should equal the input line count), the number of flags, and the first and last id you read.

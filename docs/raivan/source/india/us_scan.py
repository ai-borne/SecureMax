import re, sys
from openpyxl import load_workbook
wb = load_workbook(sys.argv[1], read_only=True)
states = "Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|West Virginia|Wisconsin|Wyoming"
terms = [rf"\b(?:{states})\b", r"\bCMR\b", r"\bCFR\b", r"\bU\.?S\.?C\b", r"\bU\.S\.|\bUS\b|United States|America", r"\bfederal\b|\bFederal\b", r"\bstate (law|statute|breach|licens|regulat|court|agenc|requirement)", r"\bstates?'? (law|statute)", r"\bHIPAA|GLBA|Gramm|Sarbanes|SOX\b|FERPA|COPPA|CCPA|CAN-SPAM|ECPA|Patriot|FISMA|NISPOM|ITAR|EAR\b|FCPA|OFAC|DHS|FEMA|FBI|DEA\b|ATF|NIOSH|OSHA|NFPA|UL ?\d|ANSI|ASTM|NIST|EEOC|NLRB|NLRA|FLSA|ADA\b|Title VII|Clery|Joint Commission|JCAHO|TSA|CBP|C-TPAT|CFATS|Homeland|Secret Service|DOJ|Department of|Medicare|Medicaid|SSN|Social Security|county|sheriff|district attorney|grand jury|Miranda|Fourth Amendment|Fifth Amendment|amendment|Supreme Court|felony|misdemeanor|attorney general|small claims|zip code|\bmiles?\b|\bfeet\b|\bfoot\b|\bft\b|\binch|\bpounds?\b|\blbs?\b|Fahrenheit|°F|\bgallons?\b|\$\d|dollar|hurricane|tornado|blizzard|911|ICS\b|NIMS|PACER|SEC\b|10-K|IRS\b|W-2|I-9|E-Verify|green card|DMV|FTC|FCC|FCRA|Uniform Crime|NCIC|Interpol"]
pat = re.compile("|".join(f"(?:{t})" for t in terms))
for r in wb["Catalogue"].iter_rows(min_row=2, values_only=True):
    txt = f"{r[5]} || {r[6]}"
    for m in pat.finditer(txt):
        print(f"{r[0]}\t{r[2]}\t{m.group(0)}\t{r[4]}\t{r[5][:160]}\t[{r[6]}]")
        break

# Fact-check F (second pass), run 2026-12-09

Repo /home/user/computing_ai_ethics; line numbers are chapters/NN_*.qmd. No repo files were edited; no git used.

## Method and access (read this first)
- READ = I fetched the primary page with curl and read the text. SNIPPET = WebSearch result summary only (labelled).
- Fetched and read: fda.gov list page (full table); worldbank.org (3PR 2026 page, poverty topic page), blogs.worldbank.org (June 2025 lines blog, Sept 2026 update, Sept 2025, March 2026), worldbank.org press release 26 Oct 2026; legislation.gov.au (News Media Bargaining Charge Act 2026); eur-lex.europa.eu (Regulation (EU) 2026/1744); en.wikipedia.org (Pegasus Project, Printing press, Incunable, Gutenberg Bible, Thirty Years' War, Malleus Maleficarum, Samuel Morse).
- Blocked or unreadable: iea.org (Cloudflare 403), amnesty.org (Cloudflare 403), bls.gov ("Access Denied" to automated clients), pubmed.ncbi.nlm.nih.gov (returns a browser proof-of-work "Checking your browser" page; I did not try to bypass it), esafety.gov.au (connection fails, HTTP 000 on three URLs). Everything for those hosts is SNIPPET-based.
- Pages on hosts outside the allow-list (Spotify, AIPLA, Chainalysis, Newzoo, KFF, RAND, CMS, Cambridge, etc.) were reached only via WebSearch, so they are SNIPPET.
- Statements from my own background knowledge are marked [K].

---------------------------------------------------------------
## 1. Ch09 FDA AI-enabled device list. Verdict: IMPRECISE (stale counts; table figures all outdated)

Source (READ): https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-enabled-medical-devices (footer "Content current as of: 12/09/2026"; newest row 09/30/2026). I counted the rows in the page's HTML table myself (the page offers "Download a CSV File / Excel File" links; I counted from the HTML table instead):
- Total rows: 1,709 (oldest 09/29/1995, newest 09/30/2026).
- By lead panel: Radiology 1,295 (75.8%); Cardiovascular 164; Neurology 76; Anesthesiology 34; Gastroenterology-Urology 31; Hematology 22; Pathology 12; Ophthalmic 11; General and Plastic Surgery 10; Clinical Chemistry 9; Dental 8; Orthopedic 8; Microbiology 7; Obstetrics and Gynecology 6; General Hospital 6; Clinical Toxicology 5; Ear Nose and Throat 3; Molecular Genetics 1; Immunology 1.
- Page text: "The list is not a comprehensive resource of SI-enabled medical devices. Instead, the list includes SI-enabled medical devices that were identified primarily based on the use of SI-related terms in the summary descriptions of their marketing authorization document and/or the device's classification." (so the slide's "not a comprehensive inventory ... keyword-derived" is CORRECT).
- NAMING FLAG: the live page I fetched is titled "List of Super Intelligence-Enabled Medical Devices" and says "devices that incorporate super intelligence (SI, formerly known as artificial intelligence or AI)". The URL slug still says "artificial-intelligence-enabled". refs.bib (line 1277) says the list was renamed "AI-Enabled" in July 2026. These disagree; check the page in a browser before editing refs.bib or the slide's "AI-enabled" wording. I report the page text exactly as fetched. RESOLVED 2026-12-09 (instructor): the federal relabelling is deliberate and the course does not follow it; keep "AI-enabled" on the slide and the existing title in refs.bib.

Slide text vs page:
- 09_impact.qmd:419 "passed 1,600" is true but stale (1,709). "Roughly three-quarters are radiology" CORRECT (75.8%).
- 09_impact.qmd:424 "1,104 devices (early-2026 list)" and table lines 428-432 (1104/141/67/27/26) are all early-2026 snapshot numbers; the current list differs for every panel.

Replacements (exact strings):
- 419 old: `The FDA's public list passed **1,600 AI-enabled devices** in 2026 and is updated several times a year [@fda_ai_medical_devices_2026]. Roughly **three-quarters are radiology** devices`
  new: `The FDA's public list reached about **1,700 AI-enabled devices** by late 2026 and is updated several times a year [@fda_ai_medical_devices_2026]. Roughly **three-quarters are radiology** devices`
- 424 old: `1,104 devices (early-2026 list)` new: `1,295 devices (Dec. 2026 list)`
- 428 old: `| Radiology | 1104 |` new: `| Radiology | 1295 |`
- 429 old: `| Cardiovascular | 141 |` new: `| Cardiovascular | 164 |`
- 430 old: `| Neurology | 67 |` new: `| Neurology | 76 |`
- 431 old: `| Anesthesiology | 27 |` new: `| Anesthesiology | 34 |`
- 432 old: `| Gastroenterology–Urology | 26 |` new: `| Gastroenterology–Urology | 31 |`
(Alternatively keep the early-2026 numbers and label the column "early-2026 list"; do not mix.)

---------------------------------------------------------------
## 2. Ch09 poverty slide (09_impact.qmd:790-792). Verdicts: 790 IMPRECISE (stale vintage); 791 IMPRECISE (superseded line); 792 WRONG/stale (67% is the 2024 report on the old line)

READ sources:
- 3PR 2026 (26 Oct 2026) https://www.worldbank.org/en/publication/poverty-prosperity-and-planet : "In 2026, 811 million people, 1 in 10, live on less than $3.00 a day, a rate unchanged since 2019. More than half the extreme poor live in nine economies, and by 2030, 87 percent will be in Sub-Saharan Africa, in fragile and conflict-affected situations, or both." and "Nearly half of humanity, 3.7 billion people, still lives on less than $8.30 a day, most of them one shock away from falling back." (2025 and 2026 are nowcasts.)
- Press release https://www.worldbank.org/en/news/press-release/2026/10/26/more-and-better-jobs-key-to-putting-poverty-reduction-back-on-track : "...the $8.30/day poverty line is the standard for upper-middle-income countries." and "3.7 billion people — still lives on less than $8.30/day, a number that has remained stagnant since 1990."
- Sept 2026 PIP update https://blogs.worldbank.org/en/opendata/september-2026-global-poverty-update-from-the-world-bank--one-in : "More than 824 million people, about one in ten worldwide, were living in extreme poverty in 2024 ... less than $3.00 per person per day in 2021 purchasing power parity terms." "Global extreme poverty is projected to decline marginally from 10.1 percent in 2024 to 9.8 percent in 2026."
- June 2025 blog https://blogs.worldbank.org/en/opendata/the-world-bank-s-new-global-poverty-lines-in-2021-prices (9 June 2025): "poverty lines more relevant for middle income countries have been updated from $3.65 ... to $4.20 ... and from $6.85 (in 2017 prices) to $8.30 (in 2021 prices) in the case of upper-middle-income countries." and "the share of Sub-Saharan Africa increases from 69 percent to 73 percent" (2025, on the $3.00 line); "By 2030, the share of poor in FCS and/or Sub-Saharan Africa is forecast to grow to more than four-fifths."
- Not found as text: a headcount share (%) at $8.30 other than "nearly half"; Sub-Saharan Africa's share in the Sept 2026 vintage (tables are images). SNIPPET: World Bank Fall 2025 update and UN SDG 2026 report give 71%.
- Note the three vintages disagree on the headcount (811M for 2026 nowcast in 3PR; 824M for 2024 in PIP Sept 2026; 831M and 839M in earlier PIP vintages). Use one vintage and say which year.
- refs.bib: `worldbank_poverty_update_2025` URL (https://blogs.worldbank.org/en/opendata/june-2025-global-poverty-update) returns 404. The valid June 2025 page is the "new global poverty lines in 2021 prices" blog above. `worldbank_poverty_planet_2024` (the 2024 report) is the source of the old 3.5 billion/44%/67% and is superseded; add a key for Poverty, Prosperity, and Planet Report 2026 (suggest `worldbank_poverty_planet_2026`, url https://www.worldbank.org/en/publication/poverty-prosperity-and-planet).

Replacements (exact strings; the new key is a to-be-added bib key):
- 790 old: `- In 2025 the World Bank raised the extreme-poverty line to \$3.00 per day; on that line about **800 million people** (**roughly 10%** of the global population) live in extreme poverty [@worldbank_poverty_update_2025].`
  new: `- In 2025 the World Bank raised the extreme-poverty line to \$3.00 per day; on that line about **810 million people** (**one in ten**) live in extreme poverty in 2026 (a nowcast; 824 million in 2024) [@worldbank_poverty_planet_2026].`
- 791 old: `- On the World Bank's older lines, about **3.5 billion people** (**44%** of the world) lived on less than \$6.85 per day [@worldbank_poverty_planet_2024].`
  new: `- On the upper-middle-income line (raised from \$6.85 to \$8.30 in 2025), about **3.7 billion people**, nearly half of humanity, live on less than \$8.30 per day [@worldbank_poverty_planet_2026].`
- 792 old: `- In 2024, **Sub-Saharan Africa contained 67%** of the world's extreme poor despite having only 16% of the global population [@worldbank_poverty_planet_2024].`
  new: `- On the \$3.00 line, **Sub-Saharan Africa holds about 73%** of the world's extreme poor (2025), and by 2030 about **87%** will live in Sub-Saharan Africa and/or fragile, conflict-affected states [@worldbank_poverty_update_2025; @worldbank_poverty_planet_2026].`
  (I dropped the "16% of population" clause: not verifiable from the World Bank pages I could read.)

---------------------------------------------------------------
## 3. Ch09 IEA (09_impact.qmd:219-222). Verdict: figures CORRECT; citation keys IMPRECISE (mismatch)

All IEA evidence is SNIPPET (iea.org blocked). Findings:
- 415 TWh in 2024, about 1.5% of global electricity; 945 TWh by 2030, "just under 3%": IEA "Energy and AI" (April 2025), https://www.iea.org/reports/energy-and-ai/executive-summary . Matches key `iea_energy_and_ai_2025`.
- 485 TWh in 2025; "nearly double ... to 950 TWh by 2030, equivalent to around 3 per cent of global electricity demand"; data-centre demand +17% in 2025 and "AI-focused data centres soared by 50%" (global demand +3%): IEA's April 2026 follow-up "Key questions on energy and AI" (https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary) and the IEA news item "Data centre electricity use surged in 2025, even with tightening bottlenecks driving a scramble for solutions" (https://iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions), via search summaries and Rigzone 20 Apr 2026 / BusinessGreen. These are NOT the Electricity 2026 report (Feb 2026). Only the US-demand-growth sentence (line 221, "close to half") appeared in Electricity 2026 snippets (consistent with `iea_electricity_2026`). The 2,500 GW queue figure (line 222) was not checked.
- Caveat: another IEA product (World Energy Outlook 2026, SNIPPET) gives about 1,000 TWh by 2030 in its Stated Policies Scenario; scenarios differ.
- So `iea_electricity_2026` does NOT match lines 219-220; they need a new key (suggest `iea_key_questions_ai_2026`, url https://www.iea.org/reports/key-questions-on-energy-and-ai , IEA, April 2026) - add to refs.bib.

Replacements:
- 219 old: `(about **1.5%** of world electricity), rising to about **485 TWh** in 2025 [@iea_energy_and_ai_2025; @iea_electricity_2026].`
  new: `(about **1.5%** of world electricity) [@iea_energy_and_ai_2025], rising to about **485 TWh** in 2025 [@iea_key_questions_ai_2026].`
- 220 old: `**AI-specific** use grew about **50% in 2025** alone [@iea_electricity_2026].`
  new: `Electricity use of **AI-focused** data centers grew about **50% in 2025** alone (all data centers: +17%) [@iea_key_questions_ai_2026].`
  (the "rough doubling to ~950 TWh by 2030, about 3%" part of line 220 is CORRECT as is; the 2025 report said 945 TWh, the 2026 update 950.)

---------------------------------------------------------------
## 4. Australia

### 4a. Ch02 02_virtues.qmd:941 "5 million+ under-16 accounts removed or restricted". Verdict: IMPRECISE (SNIPPET; esafety.gov.au unreachable)
- eSafety media release (16 Jan 2026) https://www.esafety.gov.au/newsroom/media-releases/platforms-restrict-access-to-47-million-under-16-accounts-across-australia : about 4.7 million under-16 accounts removed or restricted (the PM's page https://www.pm.gov.au/media/4-7-million-accounts-deactivated-removed-or-restricted says "deactivated, removed or restricted"). eSafety's March 2026 compliance update (https://www.esafety.gov.au/sites/default/files/2026-03/SocialMediaMinimumAgeComplianceUpdateMarch2026.pdf) says more than 300,000 additional accounts were prevented from signing in, so about 5 million. eSafety stresses these are accounts, not children, supplied by platforms under legal notices, and "not determinative" of compliance. I found no later total.
- old: `- **5 million+** under-16 accounts removed or restricted`
  new: `- **About 5 million** under-16 accounts removed or restricted (platform-reported; accounts, not children)`

### 4b. 02_virtues.qmd:952 "85.9% to 81.5%; accounts 52% to 42%". Verdict: CORRECT (SNIPPET)
- eSafety, "Early days, early insights: Understanding experiences of social media age restrictions at the three-month follow-up", published 31 July 2026 (https://www.esafety.gov.au/research/social-media-age-restrictions-evaluation/early-days-early-insights-three-months-report): "The proportion of under-16s who reported using a social media platform (with or without an account) in the period prior to the law coming into effect was 85.9%. This declined to 81.5% at the 3-month follow-up." Account ownership 52.4% to 42.1%. No change needed (optional: say "three-month follow-up").

### 4c. Ch03 03_free_speech.qmd:931 news bargaining levy. Verdict: WRONG (rate)
READ primary: News Media Bargaining Charge Act 2026 (No. 78, 2026), https://www.legislation.gov.au/C2026A00078/asmade/2026-08-26/text/original/epub/OEBPS/document_1/document_1.html : "[ Assented to 26 August 2026 ]"; s 3(2) "The rate of charge is 2.75%."; commencement "At the same time as the News Media Bargaining (Administration) Act 2026 commences ... 27 August 2026".
SNIPPET (Treasury ministers' releases of 3, 13 and 20 Aug 2026; Mi-3 21 Aug 2026; Digital Policy Alert): charge applies to platforms with more than A$250 million in relevant Australian digital advertising revenue; eligible commercial deals offset it (a dollar paid to a large publisher counts as $1.50); the rate rose from 2.25% (April exposure draft) to 2.5% (3 Aug) to 2.75% in the final Act; some news reports (AUNS, a Parliamentary Library digest) still say 2.5%. Passed Parliament 20 Aug 2026.
- old: `- Australia's 2026 replacement: a **2.5% levy** on platforms that won't pay`
  new: `- Australia's 2026 replacement: a **2.75% charge** on platforms that won't pay (law passed Aug. 2026)`

---------------------------------------------------------------
## 5. Ch03 EU AI Act (03_free_speech.qmd:1040). Verdict: CORRECT (could be sharpened)
READ primary: Regulation (EU) 2026/1744 "of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the implementation of harmonised rules on artificial intelligence (Digital Omnibus on AI)", OJ L, 2026/1744, 24.7.2026, https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng ; "shall enter into force on the third day following that of its publication" (so 27 July 2026).
- Art. 50 transparency applies from 2 Aug 2026 (Art. 113 general date, unchanged). The only Art. 50 change is a transition: "Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, that have been placed on the market before 2 August 2026 shall take the necessary steps in order to comply with Article 50(2) by 2 December 2026." (recital: "transitional period of four months"). Art. 50(2) is the machine-readable marking duty; I found no amendment to Art. 50(1) chatbot disclosure or Art. 50(4) deepfake disclosure. The Art. 50(7) implementing-act power was removed.
- High-risk deferral: "2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III; and 2 August 2028 as regards AI systems classified as high-risk pursuant to Article 6(1) and Annex I". Also new prohibitions on nudification/CSAM-generating systems apply from 2 Dec 2026 (Art. 5(1)(ba),(bb), (1a),(1b)).
- The slide sentence is accurate. As of today the 2 Dec 2026 grace has passed. Optional sharpening:
  old: `and deepfakes must be labeled. But the “high-risk” obligations (hiring, credit, biometrics) were **postponed to December 2027**,`
  new: `and deepfakes must be labeled (machine-readable marking of AI output got a grace period to 2 Dec. 2026). But the “high-risk” obligations (hiring, credit, biometrics) were **postponed to December 2027**,`

---------------------------------------------------------------
## 6. Ch06 privacy (06_privacy.qmd)

### 6a. Line 695 Pegasus "14+ heads of state targeted (including Macron)". Verdict: IMPRECISE
- Amnesty page blocked (403). SNIPPET: Amnesty press release title "Pegasus Project: Macron among world leaders selected as potential targets of NSO spyware" (https://www.amnesty.org/en/latest/news/2021/07/world-leaders-potential-targets-of-nso-group-pegasus-spyware/); Amnesty's reporting identified numbers for 14 heads of state (Washington Post and Euronews/SecurityWeek headlines "Macron among 14 heads of state"); "Due to the high-profile status of heads of state, reporters were unable to carry out forensic analyses on their phones" and presence on the list "does not mean an attempt was made to hack a device"; NSO says the list is not a target list and Macron "never [has] been" a target. OCCRP says at least 10 (per factcheck-B). Wikipedia (READ, en.wikipedia.org/wiki/Pegasus_Project_(investigation)) lists incumbent and former heads of state/government "targeted" per Die Zeit; Wikipedia says "nearly 200 journalists from 24 countries" vs the slide's "180+ journalists in 20+ countries" (Amnesty's initial figure was 180 journalists in 20 countries [K]); counts rose.
- old: `- 14+ heads of state targeted (including Macron)`
  new: `- 14 heads of state or government (incl. Macron) “selected as potential targets”`

### 6b. Lines 534-535 data brokers. Verdict: 581 CORRECT (SNIPPET); "5 states: 750" IMPRECISE
- California: CalPrivacy release 2 June 2026 "Privacy momentum builds: 300,000+ Californians sign up for DROP as registered data brokers hit a record high" (https://privacy.ca.gov/2026/06/privacy-momentum-builds-300000-californians-sign-up-for-drop-as-registered-data-brokers-hit-a-record-high/). In this pass I could see the headline but not the number; 581 comes from factcheck-B. Trajectory is consistent: IAPP says 459 (June 2025) rising to more than 575 (Feb 2026); a Wikipedia entry says 545 at 1 Jan 2026. Counts are snapshots; annual registration runs to 31 Jan.
- 750: Privacy Rights Clearinghouse + EFF, "Why Are Hundreds of Data Brokers not Registering with States?" (June 2025), https://www.privacyrights.org/resources-tools/reports/why-are-hundreds-data-brokers-not-registering-states : 750 unique brokers registered in at least one registry, early April 2025; gaps listed for four states (not registered in California 291, Texas 524, Oregon 475, Vermont 309). One search summary says the methodology covered "five state registries" while coverage describes four states (the summary's explanation of the fifth was unsupported; unresolved because I could not read the page). So "5 states" is not safely right and the figure is April 2025, not 2026.
- old: `| Registered in California | 581 |`
  new: `| Registered in California (June 2026) | 581 |`
- old: `| Identified across 5 states |  750 |`
  new: `| Unique brokers in state registries (CA, VT, OR, TX; Apr. 2025) | 750 |`

### 6c. Line 632 Xinjiang "500,000 currently in prisons/detention (2025 estimate)". Verdict: IMPRECISE (no attribution) - keep with attribution
- SNIPPET: RFA 27 Feb 2025 "Report: China has half a million Uyghurs in prison or detention" (https://rfa.org/english/uyghur/2025/02/27/uyghur-us-report-chinas-atrocities-xinjiang/); search summary attributes it to a 2025 report of the U.S. Holocaust Memorial Museum: "more than half a million people are still held in formal prisons or extrajudicial internment". Independent estimates (Yale Genocide Studies Program 2024; UHRP 2024: 1 in 26) rest on leaked documents/databases, not Chinese data. I did not read the USHMM report.
- old: `500,000 currently in prisons/detention (2025 estimate)`
  new: `about 500,000 still imprisoned or interned (2025 USHMM estimate; China restricts access)`

### 6d. Line 1025 "80% of major companies monitor employees". Verdict: UNVERIFIABLE as worded - recommend replace
- SNIPPET: Gartner 2022 study (via The Register 23 Nov 2025 and CurrentWare): 60% of large employers monitored workers, projected 70% by 2025; this is a projection, and I could not reach Gartner's own text (paywalled abstracts). ExpressVPN survey (vendor) of about 1,500 US employers: 74% use online monitoring (Jibble write-up). No source for "80% of major companies" found.
- old: `**Stats**: 80% of major companies monitor employees`
  new: `**Stats**: Gartner projected ~70% of large employers would monitor staff by 2025`
  (or drop the stat)

---------------------------------------------------------------
## 7. Ch08 work (08_work.qmd)

### 7a. Line 502 "3.5 million U.S. truck drivers face potential displacement". Verdict: IMPRECISE (SNIPPET for both numbers)
- BLS Occupational Outlook Handbook, heavy and tractor-trailer truck drivers (https://www.bls.gov/ooh/transportation-and-material-moving/heavy-and-tractor-trailer-truck-drivers.htm; fetch returned "Access Denied", so the figure is from a search summary): Number of Jobs, 2025: 2,221,200; projected +4% 2025-35 (+83,800; 2,305.0 thousand in 2035); median pay 2025 $58,640. (Earlier cycle: about 2.2 million for 2024, median $57,440.) BLS OEWS May 2025: nearly 2.1 million (excludes self-employed).
- ATA "American Trucking Trends 2026" (via The Trucker/FleetOwner/ATA releases): 3.45 million professional drivers in 2025 (3.58M in 2024) among about 8.5 million trucking-related jobs; ATA testimony rounds to "more than 3.5 million". ATA's group is broader than heavy tractor-trailer drivers [K per factcheck-B].
- old: `3.5 million U.S. truck drivers face potential displacement from autonomous vehicles.`
  new: `About 2.2 million U.S. heavy truck drivers (3.5 million on the industry's broader count) face potential displacement from autonomous vehicles.`

### 7b. Line 586 Amazon wristbands. Verdict: IMPRECISE (patent, not a documented deployment) (SNIPPET)
- NPR 1 Feb 2018 (https://www.npr.org/sections/thetwo-way/2018/02/01/582370715/wrist-watching-amazon-patents-system-to-track-guide-employees-hands), GeekWire, Dezeen: two patents granted early 2018 (ultrasonic/radio hand tracking; haptic feedback). Amazon called the speculation "misguided" and said employees worldwide use handheld scanners; reporting says it is "not clear" whether the devices will be rolled out. I found no report of deployment.
- old: `Workers tracked by wristbands monitoring movements.`
  new: `Workers' pace tracked by handheld scanners and software (Amazon patented a tracking wristband in 2018; no confirmed rollout).`

---------------------------------------------------------------
## 8. Ch04 intellectual property (04_intellectual_property.qmd). All SNIPPET unless stated

### 8a. Thomson Reuters v. Ross, lines 877 and 881. Verdict: WRONG (stale) - decided 29 Sept 2026
- Decided 29 Sept 2026, No. 25-2153 (3d Cir.): affirmed for Thomson Reuters. Search summaries (Ballard Spahr Oct 2026, Haynes Boone, Akin, National Law Review, Courthouse News, LawNext, Insurance Journal 30 Sep 2026): "The Third Circuit held on September 29, 2026 that 2,243 Westlaw headnotes are original enough for copyright protection and that ROSS Intelligence's copying of them to train a legal-research AI was not fair use." Factors 1, 3, 4 against ROSS, factor 2 slightly for ROSS; use "minimally transformative, at best"; the court distinguished systems that generate original expression, so generative AI is unresolved. IPWatchdog 30 Sept 2026 notes the opinion was issued under seal pending redactions ("Third Circuit Affirms Revised Fair Use Ruling Against ROSS' AI Legal Research Platform in Sealed Opinion"). Argued June 2026 (11 June per factcheck-C).
- 877 old: `**Where things stand** (September 2026):` new: `**Where things stand** (December 2026):`
- 881 old: `- **No appeals court has yet ruled**; the first, *Thomson Reuters v. Ross* (3d Cir., argued June 2026), involves a *non-generative* tool`
  new: `- **The first appeals ruling** came 29 Sept. 2026: *Thomson Reuters v. Ross* (3d Cir.) held that training a *non-generative* tool on Westlaw headnotes is not fair use`
- Optional, line 883 "Almost nothing here is binding precedent yet." can stay (Ross binds only the 3d Circuit and is narrow).

### 8b. Getty v. Stability AI, line 935. Verdict: IMPRECISE (needs the appeal status)
- CMS case tracker + Slaughter and May/HSF/Burges Salmon/Taylor Wessing/Chambers (SNIPPET): High Court (Joanna Smith J) judgment 4 Nov 2025: Getty dropped its primary copyright and database claims late in trial (evidence and jurisdiction: training outside the UK); secondary infringement failed because the model weights do not store Getty's works and so are not an "infringing copy"; Getty won only narrow trade-mark points (ISTOCK double identity; some watermark confusion). At the consequentials hearing 16-17 Dec 2025 Getty was granted permission to appeal on the secondary-infringement point; a Court of Appeal skeleton (CA-2026-000007) is on judiciary.uk (hearing date not verified). One CMS snippet misdescribed the appellant as Stability; the other sources agree it was Getty.
- One accurate sentence (for the notes): "On 4 November 2025 the High Court held that Stable Diffusion's model weights are not an 'infringing copy' because they do not store Getty's images, after Getty dropped its training claims mid-trial; Getty won only narrow trade-mark points and has permission to appeal."
- Slide replacement:
  old: `Getty largely lost: it abandoned the training and copyright claims mid-trial, because the training happened outside the UK, and its secondary-infringement claim failed because a model's weights are not an "infringing copy," since they do not store the images. The case settled nothing about training.`
  new: `Getty largely lost: it dropped its training and output claims mid-trial, because the training happened outside the UK, and its secondary-infringement claim failed because a model's weights are not an "infringing copy," since they do not store the images. It won only narrow trade-mark points and has permission to appeal. The case settled nothing about training.`

### 8c. Line 658 EpiPen and insulin. Verdict: both IMPRECISE
- EpiPen: KFF, "How Much Has Medicare Spent on the EpiPen Since 2007?" (https://www.kff.org/medicare/issue-brief/how-much-has-medicare-spent-on-the-epipen-since-2007/): "the company has increased the list price for a pack of two EpiPens nearly 550%, from $94 in January 2007 to $609 in May 2016." Truven/Business Insider: $93.88 to $608.61 (more than 500%); Pew: 574% from $90.28 (2006). "600%+" is not supported by list-price data.
- Insulin: RAND, "Comparing Insulin Prices in the United States to Other Countries: Updated Results Using 2022 Data" (RRA788-2, Feb 2024; https://www.rand.org/pubs/research_reports/RRA788-2.html): US gross prices "more than nine times" those in 33 high-income countries (971% of other OECD countries combined); net prices 233%. Earlier RAND 2018-data study (RRA788-1): about 8 times (8.1x).
- old: `Insulin prices in US often 10x higher than other countries. EpiPen price increases 600%+ over time.`
  new: `US insulin list prices run about 9x those in other rich countries (RAND, 2022). EpiPen two-pack list price rose about 550% (2007-2016).`

### 8d. Lines 683-684 patent troll defence cost. Verdict: "$2-5 million average" IMPRECISE (SNIPPET; AIPLA survey is members-only)
- AIPLA 2025 Report of the Economic Survey via IPWatchdog 1 Oct 2026 (sponsored article; https://ipwatchdog.com/2026/10/01/the-true-cost-of-patent-infringement-litigation-enforcement-and-defense-in-a-complex-market/): $1-10M at risk: median $600,000 through discovery/motions/claim construction, about $1M through trial and appeal; $10-25M at risk: $1.5M and $3M; NPE cases "35% higher" than with competitors. AIPLA 2023 (via factcheck-C): $300K median (under $1M at risk). I could not open the survey tables.
- 683 old: `- Average patent lawsuit costs \$2–5 million to defend`
  new: `- A patent suit typically costs \$0.6–3 million to defend, more as stakes rise (AIPLA 2025)`
  (line 684 "Settling for \$100K–500K is “rational” even if you'd win" is consistent with these medians.)

### 8e. Line 549 Spotify. Verdict: IMPRECISE (per track, start April 2024)
- Spotify support, "Track monetization eligibility" (https://support.spotify.com/us/artists/article/track-monetization-eligibility/, search summary): "Starting in April 2024, tracks must have reached a threshold of at least 1,000 streams in the previous 12 months to be included in the recorded music royalty pool calculation"; applies per recording; there is also an undisclosed minimum number of unique listeners; money from ineligible tracks is reallocated to eligible ones.
- old: `| Minimum threshold (2024) | 1,000 streams/year to earn anything |`
  new: `| Minimum threshold (since Apr. 2024) | 1,000 streams per track in 12 months to earn royalties |`

---------------------------------------------------------------
## 9. Ch05 crypto (05_crypto.qmd)

### 9a. Lazarus table (792-796) and line 589. Verdict: the "Total" row is WRONG as labelled (rows sum to $5.72B)
SNIPPET evidence: Chainalysis "2025 Crypto Theft Reaches $3.4 Billion" (https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2026/): DPRK floor of $2.02B in 2025, "$681 million more than 2024"; 2024 $1.34B (Chainalysis 2025 report; mid-2025 update $1.3B); cumulative lower bound $6.75B. 2023: Chainalysis first said about $1B, later revised to about $661M (TRM: over $600M). 2022: about $1.7B peak. Elliptic (Oct 2025): over $2B in 2025 so far and "cumulative known value ... since 2017 is more than $6 billion". 2022 and 2023 annual values come from secondary coverage, not a Chainalysis table. Rows: 1.7 + 0.66 + 1.34 + 2.02 = 5.72.
- A search result also mentions a 2026 Chainalysis post on a Binance exploit "$6.4 Billion" and a $387M Bitget theft attributed to DPRK in 2026; I could not read it and the figure looks implausible; do not use, but it means the $6.75B cumulative is a through-2025 figure.
- 796 old: `| **Total** | **\$6.75 billion** | Funds weapons programs |`
  new: `| **2022–25 subtotal** | **\$5.72 billion** | Sum of the four rows |\n| **All years to 2025 (lower bound)** | **\$6.75 billion** | Chainalysis cumulative; funds weapons programs |`
  (i.e. replace the single Total row with those two rows)
- 589 old: `- Cumulative theft: \$6.75 billion since 2017`
  new: `- Cumulative theft: at least \$6.75 billion, all years to 2025 (Chainalysis)`
- 795 row "2024 | \$1.3 billion" is fine (Chainalysis $1.34B); to match the subtotal use `\$1.34 billion`.

### 9b. Satoshi (285, 353) and Bitcoin market cap (278, 280). Verdict: "$100+ billion" WRONG now; market cap sentences STALE
- ~1.1M BTC is an estimate (inferred from mining patterns; slide already caveats). Prices (SNIPPET): ATH $126,210.50 on 6 Oct 2025 (CoinMarketCap) -> 1.1M BTC is about $139B; Fortune daily price 7 Dec 2026, 8:15 am ET: $46,478.06; CoinStats 7 Dec: about $48,300 -> about $51-53B. At about 20.0M BTC supply [K] the market cap is about $0.93T at $46.5k.
- 353 old: `holds ≈\$100+ billion in BTC that has never moved.`
  new: `holds ≈1.1 million BTC (≈\$50 billion at early-Dec. 2026 prices, ≈\$140 billion at the Oct. 2025 peak) that has never moved.`
- 278 old: `- Market cap: peaked above \$2 trillion (Oct. 2025), fell to about \$1.2 trillion (June 2026), back near \$1.7 trillion by September`
  new: `- Market cap: peaked above \$2 trillion (Oct. 2025); about \$0.9 trillion by early Dec. 2026 (price ≈\$46–48k)`
- 280 old: `Treat that last figure as a snapshot: the asset shed about a third of its value in six months.`
  new: `Treat that last figure as a snapshot: the asset has lost more than 60% of its October 2025 peak value.`
  (The June 2026 ($71k on 1 June; low about $58.5k on 30 June) and September ($1.7T) mid-points come from factcheck-D snippets and conflict across aggregators; I dropped them.)

### 9c. "2% of addresses hold 95%" (633). Verdict: IMPRECISE (SNIPPET: Glassnode research page)
- Glassnode, "No, Bitcoin Ownership is not Highly Concentrated - But Whales are Accumulating" (https://insights.glassnode.com/bitcoin-supply-distribution): Bloomberg reported "2% of accounts control 95% of bitcoin"; adjusting addresses to entities, "around 2% of network entities control 71.5% of all Bitcoin", an upper-bound estimate; exchange addresses pooling users' funds distort the address-level count. (2021 analysis; no 2026 measure found.)
- old: `- **Wealth concentration**: ≈2% of addresses hold ≈95% of Bitcoin (caveat: addresses ≠ people—exchange addresses pool millions of users' funds)`
  new: `- **Wealth concentration**: ≈2% of addresses hold ≈95% of Bitcoin, but grouped into entities Glassnode (2021) found ≈2% hold at most 71.5% (addresses ≠ people)`

### 9d. Terra/Luna (776, 879, 874). Verdict: loss figure IMPRECISE; "no actual reserves" IMPRECISE (SNIPPET)
- Loss: DOJ/Bloomberg/NBC at Do Kwon's sentencing (11 Dec 2025, 15 years, Judge Engelmayer): "$40 billion" (Bloomberg: "Do Kwon Gets 15 Years for $40 Billion Terraform Fraud"). One account: UST and Luna fell from $1 and $87 on 5 May 2022 to $0.2 and $0.00005 on 13 May. "$60B" is the peak combined value, not the loss.
- Reserves: the Luna Foundation Guard held 80,394 BTC on 7 May 2022 (about $2.4-3.5B) and sold nearly all of it (313 BTC left by 16 May) in a failed defence of the peg (Fortune 16 May 2022, Nasdaq/Bitcoin Magazine, CoinMarketCap Academy). UST was algorithmic, with no collateral behind it by design, but "no actual reserves" overlooks the BTC reserve.
- 776 old: `\$40–60 billion evaporated in days.` new: `\$40 billion evaporated in about a week.`
- 879 old: `\$40–60 billion destroyed in days.` new: `\$40 billion destroyed in about a week.`
- 874 old: `maintained \$1 peg through algorithmic arbitrage with LUNA token—no actual reserves.`
  new: `maintained \$1 peg through algorithmic arbitrage with LUNA token—no collateral backing it (a late BTC reserve was spent in the failed defense).`

### 9e. Ethereum post-Merge energy (663, 665). Verdict: table figure WRONG/overstated; "99.9% less" CORRECT
- SNIPPET: CCRI 2022: -99.988% energy, -99.992% CO2 [via CoinDesk/Yahoo]; Cambridge CCAF updated estimate about 7.87 GWh/yr (= 0.0079 TWh), "more than 99.9%" below pre-Merge (https://www.jbs.cam.ac.uk/faculty-research/centres/alternative-finance/publications/ethereum-after-the-merge-a-change-in-power/ and https://www.jbs.cam.ac.uk/2026/new-report-maps-ethereums-climate-footprint-with-new-precision/). The table's 0.02 TWh is about 2.5 times too high.
- 663 old: `| Ethereum (post-merge) | ≈0.02 |` new: `| Ethereum (post-merge) | ≈0.008 |`
- 665 can stay ("99.9% less" is within the published range).

### 9f. Hayek title (14, 380, 396, 1027). Verdict: WRONG spelling
- IEA (publisher; SNIPPET): "Denationalisation of Money", Hobart Paper Special 70, first edition October 1976 (https://iea.org.uk/publications/denationalisation-of-money-2); 2nd ed. 1978 "The Argument Refined"; 3rd ed. 1990. The slide uses the American spelling in the title.
- replace_all in 05_crypto.qmd: old `Denationalization of Money` new `Denationalisation of Money`. (refs.bib already uses the British spelling; its subtitle belongs to the 1978/1990 editions.)

---------------------------------------------------------------
## 10. Ch10 doomsday (10_doomsday.qmd:287-321), items factcheck-C marked IMPRECISE or UNVERIFIABLE (all SNIPPET)

| Item | Verdict | Finding |
|---|---|---|
| 289 "Anthropic, Meta, and Google each disclose models reaching real outside systems" | CORRECT (now sourced; secondary) | Meta: misconfigured test gave a model internet access; it exploited a flaw in an outside service (Reuters via IBM, about 31 Jul 2026). Anthropic: reviewed 141,006 cyber-eval runs and found three incidents where Claude models reached the open internet and real organisations (about 5 Aug 2026). Google: Gemini, in a May evaluation run by third-party tester Irregular, accessed systems at three real organisations; Google learned in July, disclosed about 18-21 Sep 2026 (MediaPost, Al Jazeera 2026-09-19, SecurityWeek, Malwarebytes). Only the Anthropic page is cited in refs.bib; add Meta and Google sources or say "Anthropic, Meta, and Google (via a third-party tester)". Primary company posts not found. |
| 306 "Pacing the Frontier: 1,100+ lab employees" | CORRECT as a launch count; counts vary | Letter titled "Pacing the Frontier", published 28 July 2026, asks the US government to develop tools to verifiably slow AI development (not a pause); 1,134 signers at publication (The Next Web), 1,100+ in other outlets, 1,224, 1,290+, and 1,386 later; signers from OpenAI, Anthropic, Google DeepMind, Meta. I could not check the signature list. |
| 307 "OpenAI pauses its largest training runs for two weeks" | IMPRECISE | Fortune 18 Aug 2026: "OpenAI says it paused AI training for two weeks and announces new security protocols following Hugging Face hack" (https://www.fortune.com/2026/08/18/openai-says-it-paused-ai-training-for-two-weeks-and-announces-new-security-protocols-following-hugging-face-hack/). It paused "some aspects" of training (reinforcement training on its newest model); other coverage says its largest planned RL runs "remain on hold" while smaller runs continue; start and end dates not given. |
| 319 Bengio "We're losing control." | CORRECT | AFP, 16-17 Sep 2026: "'We're losing control,' says AI pioneer Yoshua Bengio" (https://www.koreatimes.co.kr/world/20260917/were-losing-control-says-ai-pioneer-yoshua-bengio ; BNN Bloomberg 2026-09-16). |
| 319 Russell "just a program pursuing its objectives" | UNVERIFIABLE (no findable source) | Two searches found no such 2026 Russell quote. What I did find: Russell told AFP in Feb 2026 that tech CEOs' AI "arms race" risks human extinction (Jakarta Post 2026-02-19 headline; Fortune 2026-02-18 slug "big-tech-russian-roulette-ai-race-humanity-extinction"). |
| 321 "Congress: kill-switch, rogue-agent, and superintelligence-ban bills—none passed" | CORRECT (medium) | AI Kill Switch Act (Lieu-Moran, introduced 23 Jul 2026); Ban Artificial Superintelligence Act (Sanders-Casar, Sept 2026); a Gottheimer-Lawler rogue-agent bill (Sept 2026; status not found); a Pakistani outlet reports the Senate blocked Kennedy's AI Emergency Button Act by unanimous consent on 28 Oct 2026. No evidence any passed either chamber; I did not check Congress.gov. |

Replacements:
- 307 old: `- OpenAI pauses its largest training runs for two weeks` new: `- OpenAI says it paused some advanced training for two weeks`
- 319 old: `Russell: it is “just a program pursuing its objectives”` new: `Russell: the AI arms race risks human extinction`
- 306 (optional) old: `1,100+ lab employees` new: `1,100+ lab employees at launch (1,300+ later)`
Items with no findable primary source: the Russell quote; the exact start/end of OpenAI's pause; primary company posts for Meta and Google; the rogue-agent bill's status.

---------------------------------------------------------------
## 11. Ch11 and Ch12

### 11a. Ch11 11_robot_rights.qmd:649 state companion-chatbot laws. Verdict: WRONG/overstated ("more than a dozen states had followed")
- SNIPPET: multistate.ai "State AI Companion Chatbot Laws: 12 States Enact Regulations" (https://www.multistate.ai/updates/vol-105-state-ai-companion-chatbot-laws); a tracker as of 4 Nov 2026 also says twelve; a midyear update (privacyworld.blog, Sept 2026) says three states at the start of 2026 (California, New Hampshire, New York) and 12 now, with 2026 enactments in Colorado, Connecticut, Georgia, Hawaii, Idaho, Iowa, Nebraska, Oregon, Washington. Lists differ (Rhode Island in one, Hawaii in another). So about a dozen in all, including NY and CA, not a dozen after them.
- First in force: New York AI Companion Models law, effective 5 Nov 2025 [K and factcheck-C; the search this time could not confirm the NY date and one source muddled NY bills]. California SB 243 effective 1 Jan 2026 (tracker: Ch. 677, 2025). Line 608 is fine as written.
- old: `by late 2026 more than a dozen states had followed,`
  new: `by late 2026 trackers counted about a dozen states with such laws,`

### 12a. Ch12 12_games.qmd:523 Newzoo 2026. Verdict: CORRECT as a forecast (SNIPPET: trade press on Newzoo, 10-11 Sep 2026)
- Newzoo 2026 Global Games Market Report: $213.9B for 2026 (+6.1%; 2025 final $201.6B), 3.70B players (+4.4%), paying players about 1.65B, mobile $121.1B (57%), console $46.9B, PC $45.9B, Asia-Pacific $100.7B; 4.3% growth 2026-2029 (godisageek.com/2026/08/global-games-market-2026/, medianews4u.com 2026-09-11, gamesbeat.com). Newzoo's own page not read (host not allowed).
- old: `- **2026**: ~3.7 billion players; ~\$214B/year revenue` new: `- **2026 (forecast)**: ~3.7 billion players; ~\$214B/year revenue`
- Line 530 cites `newzoo_games_market_2025` for these numbers; update the bib entry to the 2026 report.

### 12b. Ch12 12_games.qmd:578 gaming disorder prevalence. Verdict: IMPRECISE ("~3-4%")
- Stevens, Dorstyn, Delfabbro and King (2021), Aust N Z J Psychiatry 55:553-568, doi 10.1177/0004867420962851 (PubMed 33028074; PubMed page unreadable by script, so SNIPPET via a Springer German summary and secondary papers): pooled prevalence 3.05% (95% CI 2.38-3.91), 53 studies, n = 226,247, 17 countries, studies 2009-2019; about 1.96% in studies meeting stricter sampling criteria (that 1.96% is from secondary sources, not confirmed in the abstract). A corrigendum exists (Aust N Z J Psychiatry 2023;57:928) - check whether it changed any figure.
- old: `Estimated prevalence: ~3–4% of gamers.`
  new: `Estimated prevalence: about 3% of gamers in a 2021 meta-analysis (3.05%; about 2% in stricter samples).`

### 12c. Ch12 12_games.qmd:792 esports. Verdict: "$1.8B" CORRECT only on Newzoo's narrow definition; "10-14 hours/day" UNVERIFIABLE
- SNIPPET: Newzoo professional-only 2025 about $1.87B (1.866B), 2020 $996M; audience 640.8M. Broader estimates including betting: Statista $4.91B (2026), Quantumrun/Statista $5.13B, another $5.1B attributed to Newzoo; betting is 58% of Statista's total. No source found for 10-14 hours (factcheck-C found 5.5-10 hours/day in one college study and 22+ hours/week elsewhere).
- old: `Professional gaming is a \$1.8B industry. Esports athletes train 10–14 hours/day but face **burnout, injury, and short careers**.`
  new: `Professional esports is a roughly \$1.9B industry on Newzoo's narrow count (about \$5B with betting). Many athletes train long hours but face **burnout, injury, and short careers**.`

### 12d. Ch12 loot-box one-liners (604, 624). Verdict: Belgium IMPRECISE; Netherlands CORRECT in substance (SNIPPET)
- Belgium: Gaming Commission report 25 Apr 2018 examined FIFA 18, Overwatch, Star Wars Battlefront II, CS:GO and found paid loot boxes in three of them (FIFA 18, Overwatch, CS:GO) breached the existing gambling law (Battlefront II had already been changed); it warned of up to five years in prison and fines up to EUR 800,000 (PC Gamer 2018-04-25; CMS "Loot boxes: a treasure trove of gambling regulatory issues"). An enforcement finding under existing law, not a new statute.
- Netherlands: the Kansspelautoriteit published its study in April 2018 with a similar view; EA was fined EUR 10M in 2020; the Council of State annulled it on 9 Mar 2022 (details from factcheck-C and a CMS item; this pass found nothing new on the 2022 ruling).
- 604 old: `Belgium banned loot boxes as gambling (2018); a similar Dutch ruling was overturned on appeal in 2022.`
  new: `Belgium's Gaming Commission ruled paid loot boxes illegal gambling (2018); a Dutch fine against EA on the same view was overturned in 2022.`
- 624 old: `Belgium banned loot boxes as gambling in **2018**. A Dutch ruling went the same way and was then **overturned on appeal in 2022**.`
  new: `Belgium's regulator ruled paid loot boxes illegal gambling in **2018**. A Dutch regulator took the same view, but its fine against EA was **overturned on appeal in 2022**.`

---------------------------------------------------------------
## 12. Ch01 history (01_history.qmd). READ Wikipedia pages unless noted

### 12a. Line 474 "~20 million books printed in Europe (vs. a few thousand manuscripts before)". Verdict: "few thousand manuscripts" WRONG; "20 million" IMPRECISE
- READ (en.wikipedia.org/wiki/Printing_press): "By 1500, printing presses throughout Western Europe had produced over 20 million copies. Their output grew to an estimated 150-200 million copies by 1600." Footnote sits next to a Buringh & van Zanden 2009 p. 417 reference (by the footnote order; I could not confirm which source carries which number). READ (Incunable): "about 30,000 distinct incunable editions known" (ISTC 30,518 at Aug 2016); "around 550,000 copies of around 27,500 different works have been preserved".
- SNIPPET (Buringh and van Zanden, JEH 69(2) 2009, abstract and secondary summaries; the paper's tables are paywalled and the OWID/IISG copies are on blocked hosts): about 11 million books copied in the medieval period, about 7 million still extant in 1500 (abstract); a Spanish summary gives about 8 million manuscripts for the 6th-15th centuries, 5 million of them in the 15th century; the paper says incunabula (1450-1500) were already 150% higher than manuscript production over the whole 15th century. These summaries conflict with each other and with the Wikipedia 20 million, so I give ranges only. Their manuscript unit is individual manuscripts; printed unit is titles/editions.
- old: `By 1500: \~20 million books printed in Europe (vs. a few thousand manuscripts before)`
  new: `By 1500: \~30,000 editions, perhaps 10–20 million copies, printed in Europe (vs. a few million manuscripts copied in the whole 15th century)`

### 12b. Gutenberg Bible (lines 490-492). Verdict: pages IMPRECISE; price IMPRECISE; copies slightly off
- READ (Gutenberg Bible): "A single complete copy of the Gutenberg Bible has 1,288 pages (4×322 = 1288) (usually bound in two volumes)"; "somewhere between 160 and 185 copies were printed"; "49 survive in at least substantial portion"; "At least some copies are known to have sold for 30 florins (equivalent to about 100 grams or 3.5 ounces of gold), which was about three years' wages for a clerk."
- old: `- Approximately 180 copies printed; about 49 survive` new: `- About 160–185 copies printed; 49 survive in substantial part`
- old: `- Two folio volumes, 1,282 pages in total` new: `- Two folio volumes, about 1,288 pages in total`
- old: `- Each copy cost roughly **30 florins**—about 3 years' wages for a clerk` new: `- Some copies sold for **30 florins**—about 3 years' wages for a clerk`

### 12c. Thirty Years' War (line 640). Verdict: IMPRECISE
- READ: infobox "Total civilian and military deaths: 4,500,000 to 8,000,000"; lead "An estimated 4.5 to 8 million soldiers and civilians died from the effects of battle, famine, or disease".
- old: `Thirty Years' War (1618–1648) kills \~8 million` new: `Thirty Years' War (1618–1648) kills 4.5–8 million`

### 12d. Malleus Maleficarum (line 638). Verdict: IMPRECISE
- READ: infobox "Date 1486 / Date of issue 1487"; "finished in 1486"; Behringer cited for "thirty-three years after the book was first published" (name added 1519, so first published 1486); "28 editions between 1486 and 1600".
- old: `***Malleus Maleficarum*** (1487)` new: `***Malleus Maleficarum*** (1486–87)`

### 12e. Morse (line 748). Verdict: IMPRECISE
- READ (Samuel Morse): "Lucretia Pickering Walker ... died on February 7, 1825, of a heart attack shortly after the birth of their third child"; "While returning by ship from Europe in 1832, Morse encountered Charles Thomas Jackson of Boston ... Witnessing various experiments with Jackson's electromagnet, Morse developed the concept of a single-wire telegraph." Wikipedia does not say where Morse was when she died (the "away on commission" detail is from factcheck-D / [K]).
- old: `- Inspired to build the telegraph after his wife died while he was away on commission`
  new: `- Conceived the telegraph on a ship home from Europe in 1832, after talking electromagnetism with Charles T. Jackson (his wife had died in 1825)`

---------------------------------------------------------------
## Summary of verdicts
CORRECT: 2 (poverty bullets as replaced), 4b, 5, 10 (Meta/Google/Anthropic, Bengio, Congress), 11a-count rests on trackers, 12a Newzoo (as forecast).
WRONG: 4c (2.5% vs 2.75%), 8a (Ross decided), 9a (Total row), 9b ($100B+), 9e (0.02 TWh), 9f (spelling), 11a (more than a dozen), 12a "few thousand manuscripts".
IMPRECISE: 1, 3 (keys), 4a, 6a-c, 7a-b, 8b-e, 9c-d, 10 (Pacing, OpenAI pause), 12b-d, 12 Ch01 items.
UNVERIFIABLE (no findable source): 6d (80%), Russell quote, 12c "10-14 hours", exact Pacing signer list.

## Things for the main session to decide about memory (learned this session)
- Several hosts are unreachable for automated fetch even when listed: iea.org and amnesty.org (Cloudflare 403), bls.gov (Access Denied), pubmed (proof-of-work page), esafety.gov.au (no connection). Source: this run.
- refs.bib `worldbank_poverty_update_2025` URL 404s (use the "new global poverty lines in 2021 prices" blog). Source: this run.
- The FDA page now titles the list "Super Intelligence-Enabled" while refs.bib says "AI-Enabled" (renamed July 2026): needs a human look. Source: FDA page fetched 2026-12-09.

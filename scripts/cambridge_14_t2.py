"""Builder for Cambridge IELTS 14 Test 2 -> test-48 (Listening, Reading, Writing, Speaking)."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from c14_c15_helpers import (
    G,
    build_clean_passage,
    build_listening_test,
    build_reading_test,
    build_speaking_test,
    build_writing_test,
    gap,
    load_ocr_pages,
    map_label,
    matching,
    mcq,
    option_list,
    section_options,
    tfng,
    verify_lr_integrity,
)

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_14_split" / "Cambridge_14_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "219 442 9785",
    2: "10(th) October",
    3: "manager",
    4: "Cawley",
    5: "knee",
    6: "3 weeks",
    7: "tennis",
    8: "running",
    9: "shoulder",
    10: "vitamins",
    11: "B",
    12: "C",
    13: "C",
    14: "B",
    15: "A",
    16: "H",
    17: "D",
    18: "F",
    19: "A",
    20: "E",
    21: "B",
    22: "C",
    23: "A",
    24: "A",
    25: "E",
    26: "D",
    27: "A",
    28: "H",
    29: "G",
    30: "C",
    31: "dances",
    32: "survival",
    33: "clouds",
    34: "festivals",
    35: "comets",
    36: "sky",
    37: "instruments",
    38: "thermometer",
    39: "storms",
    40: "telegraph",
}

R_KEYS: dict[int, str] = {
    1: "FALSE",
    2: "TRUE",
    3: "NOT GIVEN",
    4: "FALSE",
    5: "NOT GIVEN",
    6: "TRUE",
    7: "FALSE",
    8: "TRUE",
    9: "merchant",
    10: "equipment",
    11: "gifts",
    12: "canoe",
    13: "mountains",
    14: "F",
    15: "C",
    16: "E",
    17: "D",
    18: "B",
    19: "design(s)",
    20: "pathogens",
    21: "tuberculosis",
    22: "wards",
    23: "communal",
    24: "public",
    25: "miasmas",
    26: "cholera",
    27: "vi",
    28: "i",
    29: "iii",
    30: "ii",
    31: "ix",
    32: "vii",
    33: "iv",
    34: "viii",
    35: "productive",
    36: "perfectionists",
    37: "dissatisfied",
    38: "TRUE",
    39: "FALSE",
    40: "NOT GIVEN",
}


def build_listening() -> dict[str, Any]:
    s1_content = f"""Questions 1–10
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]TOTAL HEALTH CLINIC[[/ntitle]]

**PATIENT DETAILS**
**Personal information**
*Example*
Name: Julie Anne *Garcia*
Contact phone: 1 {G}
Date of birth: 2 {G} , 1992
Occupation: works as a 3 {G}
Insurance company: 4 {G} Life Insurance

**Details of the problem**
Type of problem: pain in her left 5 {G}
When it began: 6 {G} ago
Action already taken: has taken painkillers and applied ice

**Other information**
Sports played:
[[b0]]belongs to a 7 {G} club
[[b0]]goes 8 {G} regularly
Medical history:
[[b0]]injured her 9 {G} last year
[[b0]]no allergies
[[b0]]no regular medication apart from 10 {G}
[[/box]]"""

    s1_qs = [
        gap(1, 0, "Contact phone: ________", L_KEYS[1], ["219 442 9785", "2194429785"]),
        gap(2, 1, "Date of birth: ________ , 1992", L_KEYS[2], ["10 October", "10th October", "October 10", "October 10th"]),
        gap(3, 2, "works as a ________", L_KEYS[3]),
        gap(4, 3, "Insurance company: ________ Life Insurance", L_KEYS[4]),
        gap(5, 4, "pain in her left ________", L_KEYS[5]),
        gap(6, 5, "When it began: ________ ago", L_KEYS[6], ["3 weeks", "three weeks"]),
        gap(7, 6, "belongs to a ________ club", L_KEYS[7]),
        gap(8, 7, "goes ________ regularly", L_KEYS[8]),
        gap(9, 8, "injured her ________ last year", L_KEYS[9]),
        gap(10, 9, "no regular medication apart from ________", L_KEYS[10]),
    ]

    q11_15_specs = [
        (11, "Before Queen Elizabeth I visited the castle in 1576,", [
            ("A", "repairs were carried out to the guest rooms."),
            ("B", "a new building was constructed for her."),
            ("C", "a fire damaged part of the main hall."),
        ]),
        (12, "In 1982, the castle was sold to", [
            ("A", "the government."),
            ("B", "the Fenys family."),
            ("C", "an entertainment company."),
        ]),
        (13, "In some of the rooms, visitors can", [
            ("A", "speak to experts on the history of the castle."),
            ("B", "interact with actors dressed as famous characters."),
            ("C", "see models of historical figures moving and talking."),
        ]),
        (14, "In the castle park, visitors can", [
            ("A", "see an 800-year-old tree."),
            ("B", "go to an art exhibition."),
            ("C", "visit a small zoo."),
        ]),
        (15, "At the end of the visit, the group will have", [
            ("A", "afternoon tea in the conservatory."),
            ("B", "the chance to meet the castle's owners."),
            ("C", "a photograph together on the Great Staircase."),
        ]),
    ]

    map_url = "/uploads/images/test-48-map.png"
    s2_content = """Questions 11–15
Choose the correct letter, A, B or C.

Visit to Branley Castle
11 Before Queen Elizabeth I visited the castle in 1576,
A repairs were carried out to the guest rooms.
B a new building was constructed for her.
C a fire damaged part of the main hall.

12 In 1982, the castle was sold to
A the government.
B the Fenys family.
C an entertainment company.

13 In some of the rooms, visitors can
A speak to experts on the history of the castle.
B interact with actors dressed as famous characters.
C see models of historical figures moving and talking.

14 In the castle park, visitors can
A see an 800-year-old tree.
B go to an art exhibition.
C visit a small zoo.

15 At the end of the visit, the group will have
A afternoon tea in the conservatory.
B the chance to meet the castle's owners.
C a photograph together on the Great Staircase.

Questions 16–20
Label the plan below.
Write the correct letter, A–H, next to Questions 16–20.

[[title]]Branley Castle[[/title]]"""

    s2_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q11_15_specs)
    ] + [
        map_label(16, 5, "Starting point for walking the walls", map_url, L_KEYS[16], "PLAN_LABELING"),
        map_label(17, 6, "Bow and arrow display", map_url, L_KEYS[17], "PLAN_LABELING"),
        map_label(18, 7, "Hunting birds display", map_url, L_KEYS[18], "PLAN_LABELING"),
        map_label(19, 8, "Traditional dancing", map_url, L_KEYS[19], "PLAN_LABELING"),
        map_label(20, 9, "Shop", map_url, L_KEYS[20], "PLAN_LABELING"),
    ]

    q21_24_specs = [
        (21, "How will Rosie and Martin introduce their presentation?", [
            ("A", "with a drawing of woolly mammoths in their natural habitat"),
            ("B", "with a timeline showing when woolly mammoths lived"),
            ("C", "with a video clip about woolly mammoths"),
        ]),
        (22, "What was surprising about the mammoth tooth found by Russell Graham?", [
            ("A", "It was still embedded in the mammoth's jawbone."),
            ("B", "It was from an unknown species of mammoth."),
            ("C", "It was not as old as mammoth remains from elsewhere."),
        ]),
        (23, "The students will use an animated diagram to demonstrate how the mammoths", [
            ("A", "became isolated on the island."),
            ("B", "spread from the island to other areas."),
            ("C", "coexisted with other animals on the island."),
        ]),
        (24, "According to Martin, what is unusual about the date of the mammoths' extinction on the island?", [
            ("A", "how exact it is"),
            ("B", "how early it is"),
            ("C", "how it was established"),
        ]),
    ]
    q25_30_opts = option_list([
        ("A", "make it more interactive"),
        ("B", "reduce visual input"),
        ("C", "add personal opinions"),
        ("D", "contact one of the researchers"),
        ("E", "make detailed notes"),
        ("F", "find information online"),
        ("G", "check timing"),
        ("H", "organise the content more clearly"),
    ])

    s3_content = """Questions 21–24
Choose the correct letter, A, B or C.

Woolly mammoths on St Paul's Island
21 How will Rosie and Martin introduce their presentation?
A with a drawing of woolly mammoths in their natural habitat
B with a timeline showing when woolly mammoths lived
C with a video clip about woolly mammoths

22 What was surprising about the mammoth tooth found by Russell Graham?
A It was still embedded in the mammoth's jawbone.
B It was from an unknown species of mammoth.
C It was not as old as mammoth remains from elsewhere.

23 The students will use an animated diagram to demonstrate how the mammoths
A became isolated on the island.
B spread from the island to other areas.
C coexisted with other animals on the island.

24 According to Martin, what is unusual about the date of the mammoths' extinction on the island?
A how exact it is
B how early it is
C how it was established

Questions 25–30
What action will the students take for each of the following sections of their presentation?
Choose SIX answers from the box and write the correct letter, A–H, next to Questions 25–30.

Actions
A make it more interactive
B reduce visual input
C add personal opinions
D contact one of the researchers
E make detailed notes
F find information online
G check timing
H organise the content more clearly

Sections of presentation
25 Introduction
26 Discovery of the mammoth tooth
27 Initial questions asked by the researchers
28 Further research carried out on the island
29 Findings and possible explanations
30 Relevance to the present day"""

    s3_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q21_24_specs)
    ] + [
        matching(25, 4, "Introduction", q25_30_opts, L_KEYS[25]),
        matching(26, 5, "Discovery of the mammoth tooth", q25_30_opts, L_KEYS[26]),
        matching(27, 6, "Initial questions asked by the researchers", q25_30_opts, L_KEYS[27]),
        matching(28, 7, "Further research carried out on the island", q25_30_opts, L_KEYS[28]),
        matching(29, 8, "Findings and possible explanations", q25_30_opts, L_KEYS[29]),
        matching(30, 9, "Relevance to the present day", q25_30_opts, L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
[[ntitle]]The history of weather forecasting[[/ntitle]]

Ancient cultures
[[b0]]many cultures believed that floods and other disasters were involved in the creation of the world
[[b0]]many cultures invented 31 {G} and other ceremonies to make the weather gods friendly
[[b0]]people needed to observe and interpret the sky to ensure their 32 {G}
[[b0]]around 650 BC, Babylonians started forecasting, using weather phenomena such as 33 {G}
[[b0]]by 300 BC, the Chinese had a calendar made up of a number of 34 {G} connected with the weather

Ancient Greeks
[[b0]]a more scientific approach
[[b0]]Aristotle tried to explain the formation of various weather phenomena
[[b0]]Aristotle also described haloes and 35 {G}

Middle Ages
[[b0]]Aristotle's work considered accurate
[[b0]]many proverbs, e.g. about the significance of the colour of the 36 {G} , passed on accurate information.

15th–19th centuries
[[b0]]15th century: scientists recognised value of 37 {G} for the first time
[[b0]]Galileo invented the 38 {G}
[[b0]]Pascal showed relationship between atmospheric pressure and altitude
[[b0]]from the 17th century, scientists could measure atmospheric pressure and temperature
[[b0]]18th century: Franklin identified the movement of 39 {G}
[[b0]]19th century: data from different locations could be sent to the same place by 40 {G}
[[/box]]"""

    s4_qs = [
        gap(31, 0, "many cultures invented ________ and other ceremonies to make the weather gods friendly", L_KEYS[31]),
        gap(32, 1, "observe and interpret the sky to ensure their ________", L_KEYS[32]),
        gap(33, 2, "using weather phenomena such as ________", L_KEYS[33]),
        gap(34, 3, "a calendar made up of a number of ________ connected with the weather", L_KEYS[34]),
        gap(35, 4, "Aristotle also described haloes and ________", L_KEYS[35]),
        gap(36, 5, "significance of the colour of the ________ , passed on accurate information", L_KEYS[36]),
        gap(37, 6, "scientists recognised value of ________ for the first time", L_KEYS[37]),
        gap(38, 7, "Galileo invented the ________", L_KEYS[38]),
        gap(39, 8, "Franklin identified the movement of ________", L_KEYS[39]),
        gap(40, 9, "sent to the same place by ________", L_KEYS[40]),
    ]

    test = build_listening_test(
        48, 14, 2,
        [
            {"title": "Section 1", "content": s1_content, "questions": s1_qs},
            {
                "title": "Section 2",
                "content": s2_content,
                "meta": {"imageUrl": map_url, "mediaUrl": map_url},
                "questions": s2_qs,
            },
            {"title": "Section 3", "content": s3_content, "questions": s3_qs},
            {"title": "Section 4", "content": s4_content, "questions": s4_qs},
        ],
    )
    verify_lr_integrity(test, L_KEYS)
    return test


def build_reading() -> dict[str, Any]:
    pages = load_ocr_pages(OCR_PATH)
    skip_chrome = [
        re.compile(r"^Test\s+\d+$"),
        re.compile(r"^(READING|Reading)$"),
        re.compile(r"^READING\s+PASSAGE\s+\d+$"),
        re.compile(r"^You\s+should\s+spend\s+about\s+20\s+minutes"),
        re.compile(r"^(?:Reading\s+)?Passage\s+\d+\s+below\.?$", re.I),
        re.compile(r"^Passage\s+\d+\s+on\s+pages"),
        re.compile(r"^\d{1,3}$"),
    ]
    p1_skip = skip_chrome + [
        re.compile(r"^This text is taken, for the most part"),
        re.compile(r"^quotation marks have been omitted"),
        re.compile(r"^with permission\.$"),
    ]

    p1_text = build_clean_passage(
        pages, [32, 33],
        para_starts=[
            "Alexander Henderson (1831",
            "Born in Scotland, Henderson",
            "Alexander Henderson was born",
            "Even after he went to school",
            "Henderson learned photography",
            "In spite of their friendship",
            "In 1866, he gave up",
            "Henderson frequently exhibited",
            "In the 1870s and 1880s",
            "In 1892 Henderson accepted",
            "When Henderson died in 1913",
        ],
        skip_patterns=p1_skip,
        replacements=[
            ("Alexander Henderson (1831—1913)", "Alexander Henderson (1831–1913)"),
            ("ofa", "of a"),
            ("Scottish—Canadian", "Scottish–Canadian"),
            ("1 1 January 1860", "11 January 1860"),
            ("sumcient", "sufficient"),
            ("du Lievre", "du Lièvre"),
            ("Press estate", "Press Estate"),
        ],
    ) + "\n\n*Note: This text is taken, for the most part, verbatim from the Dictionary of Canadian Biography Volume XIV (1911–1920).*"

    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–8
Do the following statements agree with the information given in Reading Passage 1?
In boxes 1–8 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

1 Henderson rarely visited the area around Press estate when he was younger.
2 Henderson pursued a business career because it was what his family wanted.
3 Henderson and Notman were surprised by the results of their 1865 experiment.
4 There were many similarities between Henderson's early landscapes and those of Notman.
5 The studio that Henderson opened in 1866 was close to his home.
6 Henderson gave up portraiture so that he could focus on taking photographs of scenery.
7 When Henderson began work for the Intercolonial Railway, the Montreal to Halifax line had been finished.
8 Henderson's last work as a photographer was with the Canadian Pacific Railway.

Questions 9–13
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 9–13 on your answer sheet.

[[box]]
[[ntitle]]Alexander Henderson[[/ntitle]]

**Early life**
[[b0]]was born in Scotland in 1831 – father was a 9 {G}
[[b0]]trained as an accountant, emigrated to Canada in 1855

**Start of a photographic career**
[[b0]]opened up a photographic studio in 1866
[[b0]]took photos of city life, but preferred landscape photography
[[b0]]people bought Henderson's photos because photography took up considerable time and the 10 {G} was heavy
[[b0]]the photographs Henderson sold were 11 {G} or souvenirs

**Travelling as a professional photographer**
[[b0]]travelled widely in Quebec and Ontario in 1870s and 1880s
[[b0]]took many trips along eastern rivers in a 12 {G}
[[b0]]worked for Canadian railways between 1875 and 1897
[[b0]]worked for CPR in 1885 and photographed the 13 {G} and the railway at Rogers Pass
[[/box]]"""

    p1_qs = [
        tfng(1, 0, "Henderson rarely visited the area around Press estate when he was younger.", R_KEYS[1]),
        tfng(2, 1, "Henderson pursued a business career because it was what his family wanted.", R_KEYS[2]),
        tfng(3, 2, "Henderson and Notman were surprised by the results of their 1865 experiment.", R_KEYS[3]),
        tfng(4, 3, "There were many similarities between Henderson's early landscapes and those of Notman.", R_KEYS[4]),
        tfng(5, 4, "The studio that Henderson opened in 1866 was close to his home.", R_KEYS[5]),
        tfng(6, 5, "Henderson gave up portraiture so that he could focus on taking photographs of scenery.", R_KEYS[6]),
        tfng(7, 6, "When Henderson began work for the Intercolonial Railway, the Montreal to Halifax line had been finished.", R_KEYS[7]),
        tfng(8, 7, "Henderson's last work as a photographer was with the Canadian Pacific Railway.", R_KEYS[8]),
        gap(9, 8, "was born in Scotland in 1831 – father was a ________", R_KEYS[9]),
        gap(10, 9, "photography took up considerable time and the ________ was heavy", R_KEYS[10]),
        gap(11, 10, "the photographs Henderson sold were ________ or souvenirs", R_KEYS[11]),
        gap(12, 11, "took many trips along eastern rivers in a ________", R_KEYS[12]),
        gap(13, 12, "worked for CPR in 1885 and photographed the ________ and the railway at Rogers Pass", R_KEYS[13]),
    ]

    p2_text = """Back to the future of skyscraper design

Answers to the problem of excessive electricity use by skyscrapers and large public buildings can be found in ingenious but forgotten architectural designs of the 19th and early-20th centuries

A *The Recovery of Natural Environments in Architecture* by Professor Alan Short is the culmination of 30 years of research and award-winning green building design by Short and colleagues in Architecture, Engineering, Applied Maths and Earth Sciences at the University of Cambridge.

'The crisis in building design is already here,' said Short. 'Policy makers think you can solve energy and building problems with gadgets. You can't. As global temperatures continue to rise, we are going to continue to squander more and more energy on keeping our buildings mechanically cool until we have run out of capacity.'

B Short is calling for a sweeping reinvention of how skyscrapers and major public buildings are designed – to end the reliance on sealed buildings which exist solely via the 'life support' system of vast air conditioning units.

Instead, he shows it is entirely possible to accommodate natural ventilation and cooling in large buildings by looking into the past, before the widespread introduction of air conditioning systems, which were 'relentlessly and aggressively marketed' by their inventors.

C Short points out that to make most contemporary buildings habitable, they have to be sealed and air conditioned. The energy use and carbon emissions this generates is spectacular and largely unnecessary. Buildings in the West account for 40–50% of electricity usage, generating substantial carbon emissions, and the rest of the world is catching up at a frightening rate. Short regards glass, steel and air-conditioned skyscrapers as symbols of status, rather than practical ways of meeting our requirements.

D Short's book highlights a developing and sophisticated art and science of ventilating buildings through the 19th and earlier-20th centuries, including the design of ingeniously ventilated hospitals. Of particular interest were those built to the designs of John Shaw Billings, including the first Johns Hopkins Hospital in the US city of Baltimore (1873–1889).

'We spent three years digitally modelling Billings' final designs,' says Short. 'We put pathogens* in the airstreams, modelled for someone with tuberculosis (TB) coughing in the wards and we found the ventilation systems in the room would have kept other patients safe from harm.

* pathogens: microorganisms that can cause disease

E 'We discovered that 19th-century hospital wards could generate up to 24 air changes an hour – that's similar to the performance of a modern-day, computer-controlled operating theatre. We believe you could build wards based on these principles now. Single rooms are not appropriate for all patients. Communal wards appropriate for certain patients – older people with dementia, for example – would work just as well in today's hospitals, at a fraction of the energy cost.'

Professor Short contends the mindset and skill-sets behind these designs have been completely lost, lamenting the disappearance of expertly designed theatres, opera houses, and other buildings where up to half the volume of the building was given over to ensuring everyone got fresh air.

F Much of the ingenuity present in 19th-century hospital and building design was driven by a panicked public clamouring for buildings that could protect against what was thought to be the lethal threat of miasmas – toxic air that spread disease. Miasmas were feared as the principal agents of disease and epidemics for centuries, and were used to explain the spread of infection from the Middle Ages right through to the cholera outbreaks in London and Paris during the 1850s. Foul air, rather than germs, was believed to be the main driver of 'hospital fever', leading to disease and frequent death. The prosperous steered clear of hospitals.

While miasma theory has been long since disproved, Short has for the last 30 years advocated a return to some of the building design principles produced in its wake.

G Today, huge amounts of a building's space and construction cost are given over to air conditioning. 'But I have designed and built a series of buildings over the past three decades which have tried to reinvent some of these ideas and then measure what happens.

'To go forward into our new low-energy, low-carbon future, we would be well advised to look back at design before our high-energy, high-carbon present appeared. What is surprising is what a rich legacy we have abandoned.'

H Successful examples of Short's approach include the Queen's Building at De Montfort University in Leicester. Containing as many as 2,000 staff and students, the entire building is naturally ventilated, passively cooled and naturally lit, including the two largest auditoria, each seating more than 150 people. The award-winning building uses a fraction of the electricity of comparable buildings in the UK.

Short contends that glass skyscrapers in London and around the world will become a liability over the next 20 or 30 years if climate modelling predictions and energy price rises come to pass as expected.

I He is convinced that sufficiently cooled skyscrapers using the natural environment can be produced in almost any climate. He and his team have worked on hybrid buildings in the harsh climates of Beijing and Chicago – built with natural ventilation assisted by back-up air conditioning – which, surprisingly perhaps, can be switched off more than half the time on milder days and during the spring and autumn.

Short looks at how we might reimagine the cities, offices and homes of the future. Maybe it's time we changed our outlook."""

    p2_sec_opts = section_options("ABCDEFGHI")
    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–18
Reading Passage 2 has nine sections, A–I.
Which section contains the following information?
Write the correct letter, A–I, in boxes 14–18 on your answer sheet.

14 why some people avoided hospitals in the 19th century
15 a suggestion that the popularity of tall buildings is linked to prestige
16 a comparison between the circulation of air in a 19th-century building and modern standards
17 how Short tested the circulation of air in a 19th-century building
18 an implication that advertising led to the large increase in the use of air conditioning

Questions 19–26
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 19–26 on your answer sheet.

Ventilation in 19th-century hospital wards
Professor Alan Short examined the work of John Shaw Billings, who influenced the architectural 19 {G} of hospitals to ensure they had good ventilation. He calculated that 20 {G} in the air coming from patients suffering from 21 {G} would not have harmed other patients. He also found that the air in 22 {G} in hospitals could change as often as in a modern operating theatre. He suggests that energy use could be reduced by locating more patients in 23 {G} areas.

A major reason for improving ventilation in 19th-century hospitals was the demand from the 24 {G} for protection against bad air, known as 25 {G} . These were blamed for the spread of disease for hundreds of years, including epidemics of 26 {G} in London and Paris in the middle of the 19th century."""

    p2_qs = [
        matching(14, 0, "why some people avoided hospitals in the 19th century", p2_sec_opts, R_KEYS[14]),
        matching(15, 1, "a suggestion that the popularity of tall buildings is linked to prestige", p2_sec_opts, R_KEYS[15]),
        matching(16, 2, "a comparison between the circulation of air in a 19th-century building and modern standards", p2_sec_opts, R_KEYS[16]),
        matching(17, 3, "how Short tested the circulation of air in a 19th-century building", p2_sec_opts, R_KEYS[17]),
        matching(18, 4, "an implication that advertising led to the large increase in the use of air conditioning", p2_sec_opts, R_KEYS[18]),
        gap(19, 5, "influenced the architectural ________ of hospitals to ensure they had good ventilation", R_KEYS[19], ["design", "designs"]),
        gap(20, 6, "calculated that ________ in the air coming from patients", R_KEYS[20]),
        gap(21, 7, "suffering from ________ would not have harmed other patients", R_KEYS[21]),
        gap(22, 8, "found that the air in ________ in hospitals could change as often as in a modern operating theatre", R_KEYS[22]),
        gap(23, 9, "locating more patients in ________ areas", R_KEYS[23]),
        gap(24, 10, "the demand from the ________ for protection against bad air", R_KEYS[24]),
        gap(25, 11, "known as ________ .", R_KEYS[25]),
        gap(26, 12, "including epidemics of ________ in London and Paris", R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [41, 42],
        para_starts=[
            "Why companies should welcome disorder",
            "Organisation is big",
            "We have more strategies",
            "This rhetoric has also",
            "Ironically, however",
            "This begs the question",
            "This has been a problem",
            "New research suggests",
            "What's more, recent",
            "In fact, research shows",
            "In recent times companies",
            "For example, Oticon",
            "In similar fashion",
            "A word of warning",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-H]$")],
        replacements=[("emciency", "efficiency")],
    )
    # Attach exact A..H paragraph labels (verified against page_041.png & page_042.png)
    section_markers = {
        "Organisation is big": "A",
        "Ironically, however": "B",
        "This has been a problem": "C",
        "New research suggests": "D",
        "What's more, recent": "E",
        "In fact, research shows": "F",
        "In recent times companies": "G",
        "A word of warning": "H",
    }
    p3_paras = []
    for para in p3_text.split("\n\n"):
        lbl = next((v for k, v in section_markers.items() if para.startswith(k)), None)
        p3_paras.append(f"{lbl} {para}" if lbl else para)
    p3_formatted = "\n\n".join(p3_paras)

    headings_opts = option_list([
        ("i", "Complaints about the impact of a certain approach"),
        ("ii", "Fundamental beliefs that are in fact incorrect"),
        ("iii", "Early recommendations concerning business activities"),
        ("iv", "Organisations that put a new approach into practice"),
        ("v", "Companies that have suffered from changing their approach"),
        ("vi", "What people are increasingly expected to do"),
        ("vii", "How to achieve outcomes that are currently impossible"),
        ("viii", "Neither approach guarantees continuous improvement"),
        ("ix", "Evidence that a certain approach can have more disadvantages than advantages"),
    ])

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_formatted}

Questions 27–34
Reading Passage 3 has eight sections, A–H.
Choose the correct heading for each section from the list of headings below.
Write the correct number, i–ix, in boxes 27–34 on your answer sheet.

List of Headings
i Complaints about the impact of a certain approach
ii Fundamental beliefs that are in fact incorrect
iii Early recommendations concerning business activities
iv Organisations that put a new approach into practice
v Companies that have suffered from changing their approach
vi What people are increasingly expected to do
vii How to achieve outcomes that are currently impossible
viii Neither approach guarantees continuous improvement
ix Evidence that a certain approach can have more disadvantages than advantages

27 Section A
28 Section B
29 Section C
30 Section D
31 Section E
32 Section F
33 Section G
34 Section H

Questions 35–37
Complete the sentences below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 35–37 on your answer sheet.

35 Numerous training sessions are aimed at people who feel they are not ............... enough.
36 Being organised appeals to people who regard themselves as ............... .
37 Many people feel ............... with aspects of their work.

Questions 38–40
Do the following statements agree with the information given in Reading Passage 3?
In boxes 38–40 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

38 Both businesses and people aim at order without really considering its value.
39 Innovation is most successful if the people involved have distinct roles.
40 Google was inspired to adopt flexibility by the success of General Electric."""

    p3_qs = [
        matching(27, 0, "Section A", headings_opts, R_KEYS[27]),
        matching(28, 1, "Section B", headings_opts, R_KEYS[28]),
        matching(29, 2, "Section C", headings_opts, R_KEYS[29]),
        matching(30, 3, "Section D", headings_opts, R_KEYS[30]),
        matching(31, 4, "Section E", headings_opts, R_KEYS[31]),
        matching(32, 5, "Section F", headings_opts, R_KEYS[32]),
        matching(33, 6, "Section G", headings_opts, R_KEYS[33]),
        matching(34, 7, "Section H", headings_opts, R_KEYS[34]),
        gap(35, 8, "Numerous training sessions are aimed at people who feel they are not ________ enough.", R_KEYS[35]),
        gap(36, 9, "Being organised appeals to people who regard themselves as ________ .", R_KEYS[36]),
        gap(37, 10, "Many people feel ________ with aspects of their work.", R_KEYS[37]),
        tfng(38, 11, "Both businesses and people aim at order without really considering its value.", R_KEYS[38]),
        tfng(39, 12, "Innovation is most successful if the people involved have distinct roles.", R_KEYS[39]),
        tfng(40, 13, "Google was inspired to adopt flexibility by the success of General Electric.", R_KEYS[40]),
    ]

    test = build_reading_test(
        48, 14, 2,
        [
            {"title": "Passage 1", "content": p1_content, "questions": p1_qs},
            {"title": "Passage 2", "content": p2_content, "questions": p2_qs},
            {"title": "Passage 3", "content": p3_content, "questions": p3_qs},
        ],
    )
    verify_lr_integrity(test, R_KEYS)
    return test


def build_writing() -> dict[str, Any]:
    task1 = """You should spend about 20 minutes on this task.

The chart below shows the value of one country's exports in various categories during 2015 and 2016. The table shows the percentage change in each category of exports in 2016 compared with 2015.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

Some people say that the main environmental problem of our time is the loss of particular species of plants and animals. Others say that there are more important environmental problems.

Discuss both these views and give your own opinion.

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(48, 14, 2, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        48, 14, 2,
        part1_topic="Social media",
        part1_questions=[
            "Which social media websites do you use?",
            "How much time do you spend on social media sites? [Why/Why not?]",
            "What kind of information about yourself have you put on social media? [Why/Why not?]",
            "Is there anything you don't like about social media? [Why?]",
        ],
        part2_stem="""Describe something you liked very much which you bought for your home.

You should say:
• what you bought
• when and where you bought it
• why you chose this particular thing
and explain why you liked it so much.""",
        part3_groups=[
            ("Creating a nice home", [
                "Why do some people buy lots of things for their home?",
                "Do you think it is very expensive to make a home look nice?",
                "Why don't some people care about how their home looks?",
            ]),
            ("Different types of home", [
                "In what ways is living in a flat/apartment better than living in a house?",
                "Do you think homes will look different in the future?",
                "Do you agree that the kinds of homes people prefer change as they get older?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

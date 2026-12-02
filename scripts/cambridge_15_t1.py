"""Builder for Cambridge IELTS 15 Test 1 -> test-51 (Listening, Reading, Writing, Speaking)."""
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
    choose_two,
    gap,
    load_ocr_pages,
    matching,
    mcq,
    option_list,
    section_options,
    tfng,
    verify_lr_integrity,
)

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_15_split" / "Cambridge_15_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "Jamieson",
    2: "afternoon",
    3: "communication",
    4: "week",
    5: "10/ten",
    6: "suit",
    7: "passport",
    8: "personality",
    9: "feedback",
    10: "time",
    11: "A",
    12: "B",
    13: "A",
    14: "C",
    15: "river",
    16: "1422",
    17: "top",
    18: "pass",
    19: "steam",
    20: "capital",
    21: "G",
    22: "F",
    23: "A",
    24: "E",
    25: "B",
    26: "C",
    27: "C",
    28: "A",
    29: "B",
    30: "D",
    31: "shelter",
    32: "oil",
    33: "roads",
    34: "insects",
    35: "grass(es)",
    36: "water",
    37: "soil",
    38: "dry",
    39: "simple",
    40: "nest(s)",
}

R_KEYS: dict[int, str] = {
    1: "oval",
    2: "husk",
    3: "seed",
    4: "mace",
    5: "FALSE",
    6: "NOT GIVEN",
    7: "TRUE",
    8: "Arabs",
    9: "plague",
    10: "lime",
    11: "Run",
    12: "Mauritius",
    13: "tsunami",
    14: "C",
    15: "B",
    16: "E",
    17: "G",
    18: "D",
    19: "human error",
    20: "car (-) sharing",
    21: "ownership",
    22: "mileage",
    23: "C",
    24: "D",
    25: "A",
    26: "E",
    27: "A",
    28: "C",
    29: "C",
    30: "D",
    31: "A",
    32: "B",
    33: "E",
    34: "A",
    35: "D",
    36: "E",
    37: "B",
    38: "(unique) expeditions",
    39: "uncontacted / isolated",
    40: "(land) surface",
}


def build_listening() -> dict[str, Any]:
    s1_content = f"""Questions 1–10
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]Bankside Recruitment Agency[[/ntitle]]

[[b0]]Address of agency: 497 Eastside, Docklands
[[b0]]Name of agent: Becky 1 {G}
[[b0]]Phone number: 07866 510333
[[b0]]Best to call her in the 2 {G}

**Typical jobs**
[[b0]]Clerical and admin roles, mainly in the finance industry
[[b0]]Must have good 3 {G} skills
[[b0]]Jobs are usually for at least one 4 {G}
[[b0]]Pay is usually £ 5 {G} per hour

**Registration process**
[[b0]]Wear a 6 {G} to the interview
[[b0]]Must bring your 7 {G} to the interview
[[b0]]They will ask questions about each applicant's 8 {G}

**Advantages of using an agency**
[[b0]]The 9 {G} you receive at interview will benefit you
[[b0]]Will get access to vacancies which are not advertised
[[b0]]Less 10 {G} is involved in applying for jobs
[[/box]]"""

    s1_qs = [
        gap(1, 0, "Name of agent: Becky ________", L_KEYS[1]),
        gap(2, 1, "Best to call her in the ________", L_KEYS[2]),
        gap(3, 2, "Must have good ________ skills", L_KEYS[3]),
        gap(4, 3, "Jobs are usually for at least one ________", L_KEYS[4]),
        gap(5, 4, "Pay is usually £ ________ per hour", L_KEYS[5], ["10", "ten"]),
        gap(6, 5, "Wear a ________ to the interview", L_KEYS[6]),
        gap(7, 6, "Must bring your ________ to the interview", L_KEYS[7]),
        gap(8, 7, "They will ask questions about each applicant's ________", L_KEYS[8]),
        gap(9, 8, "The ________ you receive at interview will benefit you", L_KEYS[9]),
        gap(10, 9, "Less ________ is involved in applying for jobs", L_KEYS[10]),
    ]

    q11_14_specs = [
        (11, "According to the speaker, the company", [
            ("A", "has been in business for longer than most of its competitors."),
            ("B", "arranges holidays to more destinations than its competitors."),
            ("C", "has more customers than its competitors."),
        ]),
        (12, "Where can customers meet the tour manager before travelling to the Isle of Man?", [
            ("A", "Liverpool"),
            ("B", "Heysham"),
            ("C", "Luton"),
        ]),
        (13, "How many lunches are included in the price of the holiday?", [
            ("A", "three"),
            ("B", "four"),
            ("C", "five"),
        ]),
        (14, "Customers have to pay extra for", [
            ("A", "guaranteeing themselves a larger room."),
            ("B", "booking at short notice."),
            ("C", "transferring to another date."),
        ]),
    ]

    s2_content = f"""Questions 11–14
Choose the correct letter, A, B or C.

Matthews Island Holidays
11 According to the speaker, the company
A has been in business for longer than most of its competitors.
B arranges holidays to more destinations than its competitors.
C has more customers than its competitors.

12 Where can customers meet the tour manager before travelling to the Isle of Man?
A Liverpool
B Heysham
C Luton

13 How many lunches are included in the price of the holiday?
A three
B four
C five

14 Customers have to pay extra for
A guaranteeing themselves a larger room.
B booking at short notice.
C transferring to another date.

Questions 15–20
Complete the table below.
Write ONE WORD AND/OR A NUMBER for each answer.

Timetable for Isle of Man holiday
| Day | Activity | Notes |
| --- | --- | --- |
| Day 1 | Arrive | Introduction by manager<br>Hotel dining room has view of the 15 {G} |
| Day 2 | Tynwald Exhibition and Peel | Tynwald may have been founded in 16 {G} not 979. |
| Day 3 | Trip to Snaefell | Travel along promenade in a tram; train to Laxey; train to the 17 {G} of Snaefell |
| Day 4 | Free day | Company provides a 18 {G} for local transport and heritage sites. |
| Day 5 | Take the 19 {G} railway train from Douglas to Port Erin | Free time, then coach to Castletown – former 20 {G} has old castle. |
| Day 6 | Leave | Leave the island by ferry or plane |"""

    s2_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q11_14_specs)
    ] + [
        gap(15, 4, "Hotel dining room has view of the ________", L_KEYS[15]),
        gap(16, 5, "Tynwald may have been founded in ________ not 979.", L_KEYS[16]),
        gap(17, 6, "train to the ________ of Snaefell", L_KEYS[17]),
        gap(18, 7, "Company provides a ________ for local transport and heritage sites.", L_KEYS[18]),
        gap(19, 8, "Take the ________ railway train from Douglas to Port Erin", L_KEYS[19]),
        gap(20, 9, "Castletown – former ________ has old castle.", L_KEYS[20]),
    ]

    q21_26_opts = option_list([
        ("A", "outgoing"),
        ("B", "selfish"),
        ("C", "independent"),
        ("D", "attention-seeking"),
        ("E", "introverted"),
        ("F", "co-operative"),
        ("G", "caring"),
        ("H", "competitive"),
    ])
    q27_28_specs = [
        (27, "What do the speakers say about the evidence relating to birth order and academic success?", [
            ("A", "There is conflicting evidence about whether oldest children perform best in intelligence tests."),
            ("B", "There is little doubt that birth order has less influence on academic achievement than socio-economic status."),
            ("C", "Some studies have neglected to include important factors such as family size."),
        ]),
        (28, "What does Ruth think is surprising about the difference in oldest children's academic performance?", [
            ("A", "It is mainly thanks to their roles as teachers for their younger siblings."),
            ("B", "The advantages they have only lead to a slightly higher level of achievement."),
            ("C", "The extra parental attention they receive at a young age makes little difference."),
        ]),
    ]
    q29_30_opts = option_list([
        ("A", "learning to share"),
        ("B", "learning to stand up for oneself"),
        ("C", "learning to be a good loser"),
        ("D", "learning to be tolerant"),
        ("E", "learning to say sorry"),
    ])

    s3_content = """Questions 21–26
What did findings of previous research claim about the personality traits a child is likely to have because of their position in the family?
Choose SIX answers from the box and write the correct letter, A–H, next to Questions 21–26.

Personality Traits
A outgoing
B selfish
C independent
D attention-seeking
E introverted
F co-operative
G caring
H competitive

Position in family
21 the eldest child
22 a middle child
23 the youngest child
24 a twin
25 an only child
26 a child with much older siblings

Questions 27 and 28
Choose the correct letter, A, B or C.

27 What do the speakers say about the evidence relating to birth order and academic success?
A There is conflicting evidence about whether oldest children perform best in intelligence tests.
B There is little doubt that birth order has less influence on academic achievement than socio-economic status.
C Some studies have neglected to include important factors such as family size.

28 What does Ruth think is surprising about the difference in oldest children's academic performance?
A It is mainly thanks to their roles as teachers for their younger siblings.
B The advantages they have only lead to a slightly higher level of achievement.
C The extra parental attention they receive at a young age makes little difference.

Questions 29 and 30
Choose TWO letters, A–E.
Which TWO experiences of sibling rivalry do the speakers agree has been valuable for them?
A learning to share
B learning to stand up for oneself
C learning to be a good loser
D learning to be tolerant
E learning to say sorry"""

    s3_qs = [
        matching(21, 0, "the eldest child", q21_26_opts, L_KEYS[21]),
        matching(22, 1, "a middle child", q21_26_opts, L_KEYS[22]),
        matching(23, 2, "the youngest child", q21_26_opts, L_KEYS[23]),
        matching(24, 3, "a twin", q21_26_opts, L_KEYS[24]),
        matching(25, 4, "an only child", q21_26_opts, L_KEYS[25]),
        matching(26, 5, "a child with much older siblings", q21_26_opts, L_KEYS[26]),
        mcq(27, 6, q27_28_specs[0][1], option_list(q27_28_specs[0][2]), L_KEYS[27]),
        mcq(28, 7, q27_28_specs[1][1], option_list(q27_28_specs[1][2]), L_KEYS[28]),
        *choose_two(29, 8, "Which TWO experiences of sibling rivalry do the speakers agree has been valuable for them?", q29_30_opts, L_KEYS[29], L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
[[ntitle]]The Eucalyptus Tree in Australia[[/ntitle]]

**Importance**
[[b0]]it provides 31 {G} and food for a wide range of species
[[b0]]its leaves provide 32 {G} which is used to make a disinfectant

**Reasons for present decline in number**

**A) Diseases**
(i) 'Mundulla Yellows'
[[b0]]Cause – lime used for making 33 {G} was absorbed
– trees were unable to take in necessary iron through their roots
(ii) 'Bell-miner Associated Die-back'
[[b0]]Cause – 34 {G} feed on eucalyptus leaves
– they secrete a substance containing sugar
– bell-miner birds are attracted by this and keep away other species

**B) Bushfires**
William Jackson's theory:
[[b0]]high-frequency bushfires have impact on vegetation, resulting in the growth of 35 {G}
[[b0]]mid-frequency bushfires result in the growth of eucalyptus forests, because they:
[[b1]]– make more 36 {G} available to the trees
[[b1]]– maintain the quality of the 37 {G}
[[b0]]low-frequency bushfires result in the growth of '38 {G} rainforest', which is:
[[b1]]– a 39 {G} ecosystem
[[b1]]– an ideal environment for the 40 {G} of the bell-miner
[[/box]]"""

    s4_qs = [
        gap(31, 0, "it provides ________ and food for a wide range of species", L_KEYS[31]),
        gap(32, 1, "its leaves provide ________ which is used to make a disinfectant", L_KEYS[32]),
        gap(33, 2, "lime used for making ________ was absorbed", L_KEYS[33]),
        gap(34, 3, "________ feed on eucalyptus leaves", L_KEYS[34]),
        gap(35, 4, "resulting in the growth of ________", L_KEYS[35], ["grass", "grasses"]),
        gap(36, 5, "make more ________ available to the trees", L_KEYS[36]),
        gap(37, 6, "maintain the quality of the ________", L_KEYS[37]),
        gap(38, 7, "result in the growth of '________ rainforest'", L_KEYS[38]),
        gap(39, 8, "a ________ ecosystem", L_KEYS[39]),
        gap(40, 9, "an ideal environment for the ________ of the bell-miner", L_KEYS[40], ["nest", "nests"]),
    ]

    test = build_listening_test(
        51, 15, 1,
        [
            {"title": "Part 1", "content": s1_content, "questions": s1_qs},
            {"title": "Part 2", "content": s2_content, "questions": s2_qs},
            {"title": "Part 3", "content": s3_content, "questions": s3_qs},
            {"title": "Part 4", "content": s4_content, "questions": s4_qs},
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
        re.compile(r"^Passage\s+\d+\s+below"),
        re.compile(r"FB\.co|Zalo", re.I),
        re.compile(r"^\d{1,3}$"),
    ]

    p1_text = build_clean_passage(
        pages, [17, 18],
        para_starts=[
            "Nutmeg",
            "The nutmeg tree,",
            "Nutmeg was a highly",
            "Always in danger",
            "In 1602, Dutch merchants",
            "The Banda Islands were",
            "Then, in 1770,",
            "Today, nutmeg is",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("Nutmeg — a valuable spice", "Nutmeg – a valuable spice"),
            ("Myristica fragrans", "*Myristica fragrans*"),
            ("periocL", "period"),
            ("anny", "army"),
            ("nutrneg", "nutmeg"),
            ("I km", "1 km"),
            ("I (),000", "10,000"),
            ("2—3 cm", "2–3 cm"),
        ],
    )

    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–4
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 1–4 on your answer sheet.

[[box]]
[[ntitle]]The nutmeg tree and fruit[[/ntitle]]

[[b0]]the leaves of the tree are 1 {G} in shape
[[b0]]the 2 {G} surrounds the fruit and breaks open when the fruit is ripe
[[b0]]the 3 {G} is used to produce the spice nutmeg
[[b0]]the covering known as the aril is used to produce 4 {G}
[[b0]]the tree has yellow flowers and fruit
[[/box]]

Questions 5–7
Do the following statements agree with the information given in Reading Passage 1?
In boxes 5–7 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

5 In the Middle Ages, most Europeans knew where nutmeg was grown.
6 The VOC was the world's first major trading company.
7 Following the Treaty of Breda, the Dutch had control of all the islands where nutmeg grew.

Questions 8–13
Complete the table below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 8–13 on your answer sheet.

History of the nutmeg trade
| Period | Events |
| --- | --- |
| Middle Ages | Nutmeg was brought to Europe by the 8 {G} |
| 16th century | European nations took control of the nutmeg trade |
| 17th century | Demand for nutmeg grew, as it was believed to be effective against the disease known as the 9 {G}<br>The Dutch<br>– took control of the Banda Islands<br>– restricted nutmeg production to a few areas<br>– put 10 {G} on nutmeg to avoid it being cultivated outside the islands<br>– finally obtained the island of 11 {G} from the British |
| Late 18th century | 1770 – nutmeg plants were secretly taken to 12 {G}<br>1778 – half the Banda Islands' nutmeg plantations were destroyed by a 13 {G} |"""

    p1_qs = [
        gap(1, 0, "the leaves of the tree are ________ in shape", R_KEYS[1]),
        gap(2, 1, "the ________ surrounds the fruit and breaks open when the fruit is ripe", R_KEYS[2]),
        gap(3, 2, "the ________ is used to produce the spice nutmeg", R_KEYS[3]),
        gap(4, 3, "the covering known as the aril is used to produce ________", R_KEYS[4]),
        tfng(5, 4, "In the Middle Ages, most Europeans knew where nutmeg was grown.", R_KEYS[5]),
        tfng(6, 5, "The VOC was the world's first major trading company.", R_KEYS[6]),
        tfng(7, 6, "Following the Treaty of Breda, the Dutch had control of all the islands where nutmeg grew.", R_KEYS[7]),
        gap(8, 7, "Nutmeg was brought to Europe by the ________", R_KEYS[8]),
        gap(9, 8, "effective against the disease known as the ________", R_KEYS[9]),
        gap(10, 9, "put ________ on nutmeg to avoid it being cultivated outside the islands", R_KEYS[10]),
        gap(11, 10, "finally obtained the island of ________ from the British", R_KEYS[11]),
        gap(12, 11, "1770 – nutmeg plants were secretly taken to ________", R_KEYS[12]),
        gap(13, 12, "half the Banda Islands' nutmeg plantations were destroyed by a ________", R_KEYS[13]),
    ]

    p2_raw = build_clean_passage(
        pages, [21, 22],
        para_starts=[
            "Driverless cars",
            "The automotive sector",
            "Research projects on",
            "There are many reasons",
            "Another aim is",
            "Beyond these direct",
            "The Massachusetts Institute",
            "However, the number",
            "Modelling work by",
            "Automation may prompt",
            "Since, for most",
            "There are a number",
            "It's clear that",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-G]$")],
        replacements=[
            ("selfdriving", "self-driving"),
            ("self-\ndriving", "self-driving"),
            ("car-sharing", "car-sharing"),
        ],
    )
    p2_markers = {
        "The automotive sector": "A",
        "There are many reasons": "B",
        "Beyond these direct": "C",
        "The Massachusetts Institute": "D",
        "Automation may prompt": "E",
        "There are a number": "F",
        "It's clear that": "G",
    }
    p2_paras = []
    for para in p2_raw.split("\n\n"):
        lbl = next((v for k, v in p2_markers.items() if para.startswith(k)), None)
        p2_paras.append(f"{lbl} {para}" if lbl else para)
    p2_text = "\n\n".join(p2_paras)

    p2_sec_opts = section_options("ABCDEFG")
    q23_24_opts = option_list([
        ("A", "Car travellers could enjoy considerable cost savings."),
        ("B", "It would be easier to find parking spaces in urban areas."),
        ("C", "Travellers could spend journeys doing something other than driving."),
        ("D", "People who find driving physically difficult could travel independently."),
        ("E", "A reduction in the number of cars would mean a reduction in pollution."),
    ])
    q25_26_opts = option_list([
        ("A", "making sure the general public has confidence in automated vehicles"),
        ("B", "managing the pace of transition from conventional to automated vehicles"),
        ("C", "deciding how to compensate professional drivers who become redundant"),
        ("D", "setting up the infrastructure to make roads suitable for automated vehicles"),
        ("E", "getting automated vehicles to adapt to various different driving conditions"),
    ])

    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–18
Reading Passage 2 has seven sections, A–G.
Which section contains the following information?
Write the correct letter, A–G, in boxes 14–18 on your answer sheet.

14 reference to the amount of time when a car is not in use
15 mention of several advantages of driverless vehicles for individual road-users
16 reference to the opportunity of choosing the most appropriate vehicle for each trip
17 an estimate of how long it will take to overcome a number of problems
18 a suggestion that the use of driverless cars may have no effect on the number of vehicles manufactured

Questions 19–22
Complete the summary below.
Choose NO MORE THAN TWO WORDS from the passage for each answer.
Write your answers in boxes 19–22 on your answer sheet.

The impact of driverless cars
Figures from the Transport Research Laboratory indicate that most motor accidents are partly due to 19 {G} , so the introduction of driverless vehicles will result in greater safety. In addition to the direct benefits of automation, it may bring other advantages. For example, schemes for 20 {G} will be more workable, especially in towns and cities, resulting in fewer cars on the road. According to the University of Michigan Transportation Research Institute, there could be a 43 percent drop in 21 {G} of cars. However, this would mean that the yearly 22 {G} of each car would, on average, be twice as high as it currently is. This would lead to a higher turnover of vehicles, and therefore no reduction in automotive manufacturing.

Questions 23 and 24
Choose TWO letters, A–E.
Write the correct letters in boxes 23 and 24 on your answer sheet.
Which TWO benefits of automated vehicles does the writer mention?
A Car travellers could enjoy considerable cost savings.
B It would be easier to find parking spaces in urban areas.
C Travellers could spend journeys doing something other than driving.
D People who find driving physically difficult could travel independently.
E A reduction in the number of cars would mean a reduction in pollution.

Questions 25 and 26
Choose TWO letters, A–E.
Write the correct letters in boxes 25 and 26 on your answer sheet.
Which TWO challenges to automated vehicle development does the writer mention?
A making sure the general public has confidence in automated vehicles
B managing the pace of transition from conventional to automated vehicles
C deciding how to compensate professional drivers who become redundant
D setting up the infrastructure to make roads suitable for automated vehicles
E getting automated vehicles to adapt to various different driving conditions"""

    p2_qs = [
        matching(14, 0, "reference to the amount of time when a car is not in use", p2_sec_opts, R_KEYS[14]),
        matching(15, 1, "mention of several advantages of driverless vehicles for individual road-users", p2_sec_opts, R_KEYS[15]),
        matching(16, 2, "reference to the opportunity of choosing the most appropriate vehicle for each trip", p2_sec_opts, R_KEYS[16]),
        matching(17, 3, "an estimate of how long it will take to overcome a number of problems", p2_sec_opts, R_KEYS[17]),
        matching(18, 4, "a suggestion that the use of driverless cars may have no effect on the number of vehicles manufactured", p2_sec_opts, R_KEYS[18]),
        gap(19, 5, "most motor accidents are partly due to ________", R_KEYS[19]),
        gap(20, 6, "schemes for ________ will be more workable", R_KEYS[20], ["car-sharing", "car sharing", "carsharing"]),
        gap(21, 7, "a 43 percent drop in ________ of cars", R_KEYS[21]),
        gap(22, 8, "the yearly ________ of each car would, on average, be twice as high", R_KEYS[22]),
        *choose_two(23, 9, "Which TWO benefits of automated vehicles does the writer mention?", q23_24_opts, R_KEYS[23], R_KEYS[24]),
        *choose_two(25, 11, "Which TWO challenges to automated vehicle development does the writer mention?", q25_26_opts, R_KEYS[25], R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [25, 26],
        para_starts=[
            "What is exploration?",
            "We are all explorers.",
            "Over the years,",
            "Thomas Hardy set",
            "In this book",
            "Here is how some",
            "Each definition is",
            "I'd best declare",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("makes us human indeed,", "makes us human – indeed,"),
            ("more than IO million", "more than 10 million"),
            ("there *is* a type", "there *is* a type"),
            ("there is a type", "there *is* a type"),
            ("but an explorer changes the world.", "but an explorer *changes* the world."),
            ("isolated groups of people all around the world", "isolated groups of people all around the world"),
        ],
    )

    q27_32_specs = [
        (27, "The writer refers to visitors to New York to illustrate the point that", [
            ("A", "exploration is an intrinsic element of being human."),
            ("B", "most people are enthusiastic about exploring."),
            ("C", "exploration can lead to surprising results."),
            ("D", "most people find exploration daunting."),
        ]),
        (28, "According to the second paragraph, what is the writer's view of explorers?", [
            ("A", "Their discoveries have brought both benefits and disadvantages."),
            ("B", "Their main value is in teaching others."),
            ("C", "They act on an urge that is common to everyone."),
            ("D", "They tend to be more attracted to certain professions than to others."),
        ]),
        (29, "The writer refers to a description of Egdon Heath to suggest that", [
            ("A", "Hardy was writing about his own experience of exploration."),
            ("B", "Hardy was mistaken about the nature of exploration."),
            ("C", "Hardy's aim was to investigate people's emotional states."),
            ("D", "Hardy's aim was to show the attraction of isolation."),
        ]),
        (30, "In the fourth paragraph, the writer refers to 'a golden age' to suggest that", [
            ("A", "the amount of useful information produced by exploration has decreased."),
            ("B", "fewer people are interested in exploring than in the 19th century."),
            ("C", "recent developments have made exploration less exciting."),
            ("D", "we are wrong to think that exploration is no longer necessary."),
        ]),
        (31, "In the sixth paragraph, when discussing the definition of exploration, the writer argues that", [
            ("A", "people tend to relate exploration to their own professional interests."),
            ("B", "certain people are likely to misunderstand the nature of exploration."),
            ("C", "the generally accepted definition has changed over time."),
            ("D", "historians and scientists have more valid definitions than the general public."),
        ]),
        (32, "In the last paragraph, the writer explains that he is interested in", [
            ("A", "how someone's personality is reflected in their choice of places to visit."),
            ("B", "the human ability to cast new light on places that may be familiar."),
            ("C", "how travel writing has evolved to meet changing demands."),
            ("D", "the feelings that writers develop about the places that they explore."),
        ]),
    ]
    explorer_opts = option_list([
        ("A", "Peter Fleming"),
        ("B", "Ran Fiennes"),
        ("C", "Chris Bonington"),
        ("D", "Robin Hanbury-Tenison"),
        ("E", "Wilfred Thesiger"),
    ])

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_text}

Questions 27–32
Choose the correct letter, A, B, C or D.
Write the correct letter in boxes 27–32 on your answer sheet.

27 The writer refers to visitors to New York to illustrate the point that
A exploration is an intrinsic element of being human.
B most people are enthusiastic about exploring.
C exploration can lead to surprising results.
D most people find exploration daunting.

28 According to the second paragraph, what is the writer's view of explorers?
A Their discoveries have brought both benefits and disadvantages.
B Their main value is in teaching others.
C They act on an urge that is common to everyone.
D They tend to be more attracted to certain professions than to others.

29 The writer refers to a description of Egdon Heath to suggest that
A Hardy was writing about his own experience of exploration.
B Hardy was mistaken about the nature of exploration.
C Hardy's aim was to investigate people's emotional states.
D Hardy's aim was to show the attraction of isolation.

30 In the fourth paragraph, the writer refers to 'a golden age' to suggest that
A the amount of useful information produced by exploration has decreased.
B fewer people are interested in exploring than in the 19th century.
C recent developments have made exploration less exciting.
D we are wrong to think that exploration is no longer necessary.

31 In the sixth paragraph, when discussing the definition of exploration, the writer argues that
A people tend to relate exploration to their own professional interests.
B certain people are likely to misunderstand the nature of exploration.
C the generally accepted definition has changed over time.
D historians and scientists have more valid definitions than the general public.

32 In the last paragraph, the writer explains that he is interested in
A how someone's personality is reflected in their choice of places to visit.
B the human ability to cast new light on places that may be familiar.
C how travel writing has evolved to meet changing demands.
D the feelings that writers develop about the places that they explore.

Questions 33–37
Look at the following statements (Questions 33–37) and the list of explorers below.
Match each statement with the correct explorer, A–E.
Write the correct letter, A–E, in boxes 33–37 on your answer sheet.
NB You may use any letter more than once.

33 He referred to the relevance of the form of transport used.
34 He described feelings on coming back home after a long journey.
35 He worked for the benefit of specific groups of people.
36 He did not consider learning about oneself an essential part of exploration.
37 He defined exploration as being both unique and of value to others.

List of Explorers
A Peter Fleming
B Ran Fiennes
C Chris Bonington
D Robin Hanbury-Tenison
E Wilfred Thesiger

Questions 38–40
Complete the summary below.
Choose NO MORE THAN TWO WORDS from the passage for each answer.
Write your answers in boxes 38–40 on your answer sheet.

The writer's own bias
The writer has experience of a large number of 38 {G} , and was the first stranger that certain previously 39 {G} people had encountered. He believes there is no need for further exploration of Earth's 40 {G} , except to answer specific questions such as how buffalo eat."""

    p3_qs = [
        mcq(num, idx, stem, option_list(opts), R_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q27_32_specs)
    ] + [
        matching(33, 6, "He referred to the relevance of the form of transport used.", explorer_opts, R_KEYS[33]),
        matching(34, 7, "He described feelings on coming back home after a long journey.", explorer_opts, R_KEYS[34]),
        matching(35, 8, "He worked for the benefit of specific groups of people.", explorer_opts, R_KEYS[35]),
        matching(36, 9, "He did not consider learning about oneself an essential part of exploration.", explorer_opts, R_KEYS[36]),
        matching(37, 10, "He defined exploration as being both unique and of value to others.", explorer_opts, R_KEYS[37]),
        gap(38, 11, "The writer has experience of a large number of ________", R_KEYS[38], ["expeditions", "unique expeditions"]),
        gap(39, 12, "certain previously ________ people had encountered", R_KEYS[39], ["uncontacted", "isolated"]),
        gap(40, 13, "no need for further exploration of Earth's ________", R_KEYS[40], ["surface", "land surface"]),
    ]

    test = build_reading_test(
        51, 15, 1,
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

The chart below shows the results of a survey about people's coffee and tea buying and drinking habits in five Australian cities.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

In some countries, owning a home rather than renting one is very important for people.

Why might this be the case?

Do you think this is a positive or negative situation?

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(51, 15, 1, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        51, 15, 1,
        part1_topic="Email",
        part1_questions=[
            "What kinds of emails do you receive about your work or studies?",
            "Do you prefer to email, phone or text your friends? [Why?]",
            "Do you reply to emails and messages as soon as you receive them? [Why/Why not?]",
            "Are you happy to receive emails that are advertising things? [Why/Why not?]",
        ],
        part2_stem="""Describe a hotel that you know.

You should say:
• where this hotel is
• what this hotel looks like
• what facilities this hotel has
and explain whether you think this is a nice hotel to stay in.""",
        part3_groups=[
            ("Staying in hotels", [
                "What things are important when people are choosing a hotel?",
                "Why do some people not like staying in hotels?",
                "Do you think staying in a luxury hotel is a waste of money?",
            ]),
            ("Working in a hotel", [
                "Do you think hotel work is a good career for life?",
                "How does working in a big hotel compare with working in a small hotel?",
                "What skills are needed to be a successful hotel manager?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

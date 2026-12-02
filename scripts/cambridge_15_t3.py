"""Builder for Cambridge IELTS 15 Test 3 -> test-53 (Listening, Reading, Writing, Speaking)."""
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
    tfng,
    verify_lr_integrity,
)

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_15_split" / "Cambridge_15_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "furniture",
    2: "meetings",
    3: "diary",
    4: "detail(s)",
    5: "1 / one year",
    6: "deliveries",
    7: "tidy",
    8: "team",
    9: "heavy",
    10: "customer",
    11: "B",
    12: "A",
    13: "C",
    14: "B",
    15: "C",
    16: "B",
    17: "B",
    18: "D",
    19: "A",
    20: "E",
    21: "page",
    22: "size",
    23: "graphic(s)",
    24: "structure",
    25: "purpose",
    26: "assumption(s)",
    27: "A",
    28: "C",
    29: "C",
    30: "B",
    31: "mud",
    32: "clay",
    33: "metal",
    34: "hair",
    35: "bath(s)",
    36: "disease(s)",
    37: "perfume",
    38: "salt",
    39: "science",
    40: "tax",
}

R_KEYS: dict[int, str] = {
    1: "TRUE",
    2: "FALSE",
    3: "NOT GIVEN",
    4: "TRUE",
    5: "NOT GIVEN",
    6: "FALSE",
    7: "TRUE",
    8: "resignation",
    9: "materials",
    10: "miners",
    11: "family",
    12: "collectors",
    13: "income",
    14: "iii",
    15: "vi",
    16: "v",
    17: "x",
    18: "iv",
    19: "viii",
    20: "i",
    21: "wheels",
    22: "film",
    23: "filter",
    24: "waste",
    25: "performance",
    26: "servicing",
    27: "C",
    28: "B",
    29: "F",
    30: "A",
    31: "E",
    32: "D",
    33: "F",
    34: "B",
    35: "C",
    36: "G",
    37: "B",
    38: "D",
    39: "A",
    40: "A",
}


def build_listening() -> dict[str, Any]:
    s1_content = f"""Questions 1–10
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]Employment Agency: Possible Jobs[[/ntitle]]

**First Job**
Administrative assistant in a company that produces 1 {G} (North London)

Responsibilities
[[b0]]data entry
[[b0]]go to 2 {G} and take notes
[[b0]]general admin
[[b0]]management of 3 {G}

Requirements
[[b0]]good computer skills including spreadsheets
[[b0]]good interpersonal skills
[[b0]]attention to 4 {G}

Experience
[[b0]]need a minimum of 5 {G} of experience of teleconferencing

**Second Job**
Warehouse assistant in South London

Responsibilities
[[b0]]stock management
[[b0]]managing 6 {G}

Requirements
[[b0]]ability to work with numbers
[[b0]]good computer skills
[[b0]]very organised and 7 {G}
[[b0]]good communication skills
[[b0]]used to working in a 8 {G}
[[b0]]able to cope with items that are 9 {G}

Need experience of
[[b0]]driving in London
[[b0]]warehouse work
[[b0]]10 {G} service
[[/box]]"""

    s1_qs = [
        gap(1, 0, "Administrative assistant in a company that produces ________ (North London)", L_KEYS[1]),
        gap(2, 1, "go to ________ and take notes", L_KEYS[2]),
        gap(3, 2, "management of ________", L_KEYS[3]),
        gap(4, 3, "attention to ________", L_KEYS[4], ["detail", "details"]),
        gap(5, 4, "need a minimum of ________ of experience of teleconferencing", L_KEYS[5], ["1 year", "one year"]),
        gap(6, 5, "managing ________", L_KEYS[6]),
        gap(7, 6, "very organised and ________", L_KEYS[7]),
        gap(8, 7, "used to working in a ________", L_KEYS[8]),
        gap(9, 8, "able to cope with items that are ________", L_KEYS[9]),
        gap(10, 9, "Need experience of ________ service", L_KEYS[10]),
    ]

    q11_16_specs = [
        (11, "When did the Street Play Scheme first take place?", [
            ("A", "two years ago"),
            ("B", "three years ago"),
            ("C", "six years ago"),
        ]),
        (12, "How often is Beechwood Road closed to traffic now?", [
            ("A", "once a week"),
            ("B", "on Saturdays and Sundays"),
            ("C", "once a month"),
        ]),
        (13, "Who is responsible for closing the road?", [
            ("A", "a council official"),
            ("B", "the police"),
            ("C", "local wardens"),
        ]),
        (14, "Residents who want to use their cars", [
            ("A", "have to park in another street."),
            ("B", "must drive very slowly."),
            ("C", "need permission from a warden."),
        ]),
        (15, "Alice says that Street Play Schemes are most needed in", [
            ("A", "wealthy areas."),
            ("B", "quiet suburban areas."),
            ("C", "areas with heavy traffic."),
        ]),
        (16, "What has been the reaction of residents who are not parents?", [
            ("A", "Many of them were unhappy at first."),
            ("B", "They like seeing children play in the street."),
            ("C", "They are surprised by the lack of noise."),
        ]),
    ]
    q17_18_opts = option_list([
        ("A", "increased physical activity"),
        ("B", "increased sense of independence"),
        ("C", "opportunity to learn new games"),
        ("D", "opportunity to be part of a community"),
        ("E", "opportunity to make new friends"),
    ])
    q19_20_opts = option_list([
        ("A", "more shoppers"),
        ("B", "improved safety"),
        ("C", "less air pollution"),
        ("D", "more relaxed atmosphere"),
        ("E", "less noise pollution"),
    ])

    s2_content = """Questions 11–16
Choose the correct letter, A, B or C.

Street Play Scheme
11 When did the Street Play Scheme first take place?
A two years ago
B three years ago
C six years ago

12 How often is Beechwood Road closed to traffic now?
A once a week
B on Saturdays and Sundays
C once a month

13 Who is responsible for closing the road?
A a council official
B the police
C local wardens

14 Residents who want to use their cars
A have to park in another street.
B must drive very slowly.
C need permission from a warden.

15 Alice says that Street Play Schemes are most needed in
A wealthy areas.
B quiet suburban areas.
C areas with heavy traffic.

16 What has been the reaction of residents who are not parents?
A Many of them were unhappy at first.
B They like seeing children play in the street.
C They are surprised by the lack of noise.

Questions 17 and 18
Choose TWO letters, A–E.
Which TWO benefits for children does Alice think are the most important?
A increased physical activity
B increased sense of independence
C opportunity to learn new games
D opportunity to be part of a community
E opportunity to make new friends

Questions 19 and 20
Choose TWO letters, A–E.
Which TWO results of the King Street experiment surprised Alice?
A more shoppers
B improved safety
C less air pollution
D more relaxed atmosphere
E less noise pollution"""

    s2_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q11_16_specs)
    ] + [
        *choose_two(17, 6, "Which TWO benefits for children does Alice think are the most important?", q17_18_opts, L_KEYS[17], L_KEYS[18]),
        *choose_two(19, 8, "Which TWO results of the King Street experiment surprised Alice?", q19_20_opts, L_KEYS[19], L_KEYS[20]),
    ]

    q27_30_opts = option_list([
        ("A", "She will definitely look for a suitable article."),
        ("B", "She may look for a suitable article."),
        ("C", "She definitely won't look for an article."),
    ])

    s3_content = f"""Questions 21–26
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
What Hazel should analyse about items in newspapers:
[[b0]]what 21 {G} the item is on
[[b0]]the 22 {G} of the item, including the headline
[[b0]]any 23 {G} accompanying the item
[[b0]]the 24 {G} of the item, e.g. what's made prominent
[[b0]]the writer's main 25 {G}
[[b0]]the 26 {G} the writer may make about the reader
[[/box]]

Questions 27–30
What does Hazel decide to do about each of the following types of articles?
Write the correct letter, A, B or C, next to Questions 27–30.

A She will definitely look for a suitable article.
B She may look for a suitable article.
C She definitely won't look for an article.

Types of articles
27 national news item
28 editorial
29 human interest
30 arts"""

    s3_qs = [
        gap(21, 0, "what ________ the item is on", L_KEYS[21]),
        gap(22, 1, "the ________ of the item, including the headline", L_KEYS[22]),
        gap(23, 2, "any ________ accompanying the item", L_KEYS[23], ["graphic", "graphics"]),
        gap(24, 3, "the ________ of the item, e.g. what's made prominent", L_KEYS[24]),
        gap(25, 4, "the writer's main ________", L_KEYS[25]),
        gap(26, 5, "the ________ the writer may make about the reader", L_KEYS[26], ["assumption", "assumptions"]),
        matching(27, 6, "national news item", q27_30_opts, L_KEYS[27]),
        matching(28, 7, "editorial", q27_30_opts, L_KEYS[28]),
        matching(29, 8, "human interest", q27_30_opts, L_KEYS[29]),
        matching(30, 9, "arts", q27_30_opts, L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
[[ntitle]]Early history of keeping clean[[/ntitle]]

Prehistoric times:
[[b0]]water was used to wash off 31 {G}

Ancient Babylon:
[[b0]]soap-like material found in 32 {G} cylinders

Ancient Greece:
[[b0]]people cleaned themselves with sand and other substances
[[b0]]used a strigil – scraper made of 33 {G}
[[b0]]washed clothes in streams

Ancient Germany and Gaul:
[[b0]]used soap to colour their 34 {G}

Ancient Rome:
[[b0]]animal fat, ashes and clay mixed through action of rain, used for washing clothes
[[b0]]from about 312 BC, water carried to Roman 35 {G} by aqueducts

Europe in Middle Ages:
[[b0]]decline in bathing contributed to occurrence of 36 {G}
[[b0]]37 {G} began to be added to soap

Europe from 17th century:
[[b0]]1600s: cleanliness and bathing started becoming usual
[[b0]]1791: Leblanc invented a way of making soda ash from 38 {G}
[[b0]]early 1800s: Chevreul turned soapmaking into a 39 {G}
[[b0]]from 1800s, there was no longer a 40 {G} on soap
[[/box]]"""

    s4_qs = [
        gap(31, 0, "water was used to wash off ________", L_KEYS[31]),
        gap(32, 1, "soap-like material found in ________ cylinders", L_KEYS[32]),
        gap(33, 2, "used a strigil – scraper made of ________", L_KEYS[33]),
        gap(34, 3, "used soap to colour their ________", L_KEYS[34]),
        gap(35, 4, "water carried to Roman ________ by aqueducts", L_KEYS[35], ["bath", "baths"]),
        gap(36, 5, "decline in bathing contributed to occurrence of ________", L_KEYS[36], ["disease", "diseases"]),
        gap(37, 6, "________ began to be added to soap", L_KEYS[37]),
        gap(38, 7, "Leblanc invented a way of making soda ash from ________", L_KEYS[38]),
        gap(39, 8, "Chevreul turned soapmaking into a ________", L_KEYS[39]),
        gap(40, 9, "from 1800s, there was no longer a ________ on soap", L_KEYS[40]),
    ]

    test = build_listening_test(
        53, 15, 3,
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
        re.compile(r"^(?:Reading\s+)?Passage\s+\d+\s+below\.?$", re.I),
        re.compile(r"^Passage\s+\d+\s+on\s+pages"),
        re.compile(r"FB\.co|Zalo", re.I),
        re.compile(r"^\d{1,3}$"),
    ]

    p1_text = build_clean_passage(
        pages, [59, 60],
        para_starts=[
            "Henry Moore (1898",
            "The British sculptor",
            "Henry Moore was born",
            "After the war,",
            "Alongside the instruction",
            "After graduating,",
            "Moore's exceptional talent",
            "*Mayan:",
            "Around this time,",
            "Throughout the 1930s,",
            "In 1940, during",
            "In 1944, Harlow,",
            "Critics who had begun",
            "In his final years,",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("Henry Moore (1898—1986)", "Henry Moore (1898–1986)"),
            ("20th-centuo,' art", "20th-century art"),
            ("1--1e was the seventh", "He was the seventh"),
            ("member ofa group", "member of a group"),
            ("Mayan sculpture of the rain", "Mayan* sculpture of the rain"),
            ("Warrior with Shield", "*Warrior with Shield*"),
            ("Falling Warrior", "*Falling Warrior*"),
        ],
    )
    # Move *Mayan footnote to end of passage (instead of mid-passage page break)
    mayan_note = "*Mayan: belonging to an ancient civilisation that inhabited parts of current-day Mexico, Guatemala, Belize, El Salvador and Honduras."
    p1_text = "\n\n".join([p for p in p1_text.split("\n\n") if not p.startswith("*Mayan:")]) + f"\n\n{mayan_note}"

    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–7
Do the following statements agree with the information given in Reading Passage 1?
In boxes 1–7 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

1 On leaving school, Moore did what his father wanted him to do.
2 Moore began studying sculpture in his first term at the Leeds School of Art.
3 When Moore started at the Royal College of Art, its reputation for teaching sculpture was excellent.
4 Moore became aware of ancient sculpture as a result of visiting London museums.
5 The Trocadero Museum's Mayan sculpture attracted a lot of public interest.
6 Moore thought the Mayan sculpture was similar in certain respects to other stone sculptures.
7 The artists who belonged to Unit One wanted to make modern art and architecture more popular.

Questions 8–13
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 8–13 on your answer sheet.

[[box]]
[[ntitle]]Moore's career as an artist[[/ntitle]]

**1930s**
[[b0]]Moore's exhibition at the Leicester Galleries is criticised by the press
[[b0]]Moore is urged to offer his 8 {G} and leave the Royal College

**1940s**
[[b0]]Moore turns to drawing because 9 {G} for sculpting are not readily available
[[b0]]While visiting his hometown, Moore does some drawings of 10 {G}
[[b0]]Moore is employed to produce a sculpture of a 11 {G}
[[b0]]12 {G} start to buy Moore's work
[[b0]]Moore's increased 13 {G} makes it possible for him to do more ambitious sculptures

**1950s**
[[b0]]Moore's series of bronze figures marks a further change in his style
[[/box]]"""

    p1_qs = [
        tfng(1, 0, "On leaving school, Moore did what his father wanted him to do.", R_KEYS[1]),
        tfng(2, 1, "Moore began studying sculpture in his first term at the Leeds School of Art.", R_KEYS[2]),
        tfng(3, 2, "When Moore started at the Royal College of Art, its reputation for teaching sculpture was excellent.", R_KEYS[3]),
        tfng(4, 3, "Moore became aware of ancient sculpture as a result of visiting London museums.", R_KEYS[4]),
        tfng(5, 4, "The Trocadero Museum's Mayan sculpture attracted a lot of public interest.", R_KEYS[5]),
        tfng(6, 5, "Moore thought the Mayan sculpture was similar in certain respects to other stone sculptures.", R_KEYS[6]),
        tfng(7, 6, "The artists who belonged to Unit One wanted to make modern art and architecture more popular.", R_KEYS[7]),
        gap(8, 7, "Moore is urged to offer his ________ and leave the Royal College", R_KEYS[8]),
        gap(9, 8, "turns to drawing because ________ for sculpting are not readily available", R_KEYS[9]),
        gap(10, 9, "does some drawings of ________", R_KEYS[10]),
        gap(11, 10, "employed to produce a sculpture of a ________", R_KEYS[11]),
        gap(12, 11, "________ start to buy Moore's work", R_KEYS[12]),
        gap(13, 12, "increased ________ makes it possible for him to do more ambitious sculptures", R_KEYS[13]),
    ]

    p2_raw = build_clean_passage(
        pages, [64, 65],
        para_starts=[
            "The Desolenator:",
            "Travelling around Thailand",
            "The Desolenator operates",
            "Janssen saw that",
            "The Desolenator can produce",
            "A recent analysis",
            "The device is aimed",
            "Prices will vary",
            "The company itself",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-G]$")],
        replacements=[
            ("TWO decades", "Two decades"),
            ("doesn 't require", "doesn't require"),
            ("ofwater", "of water"),
            ("ofthes", "of the"),
            ("offthe", "off the"),
            ("self-sumcient", "self-sufficient"),
            ("C685", "£685"),
            ("€340,000", "£340,000"),
            ("middleincome", "middle-income"),
            ("keep in mir@", "keep in mind,'"),
        ],
    )
    p2_markers = {
        "Travelling around Thailand": "A",
        "The Desolenator operates": "B",
        "The Desolenator can produce": "C",
        "A recent analysis": "D",
        "The device is aimed": "E",
        "Prices will vary": "F",
        "The company itself": "G",
    }
    p2_paras = []
    for para in p2_raw.split("\n\n"):
        lbl = next((v for k, v in p2_markers.items() if para.startswith(k)), None)
        p2_paras.append(f"{lbl} {para}" if lbl else para)
    p2_text = "\n\n".join(p2_paras)

    headings_opts = option_list([
        ("i", "Getting the finance for production"),
        ("ii", "An unexpected benefit"),
        ("iii", "From initial inspiration to new product"),
        ("iv", "The range of potential customers for the device"),
        ("v", "What makes the device different from alternatives"),
        ("vi", "Cleaning water from a range of sources"),
        ("vii", "Overcoming production difficulties"),
        ("viii", "Profit not the primary goal"),
        ("ix", "A warm welcome for the device"),
        ("x", "The number of people affected by water shortages"),
    ])

    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–20
Reading Passage 2 has seven sections, A–G.
Choose the correct heading for each section from the list of headings below.
Write the correct number, i–x, in boxes 14–20 on your answer sheet.

List of Headings
i Getting the finance for production
ii An unexpected benefit
iii From initial inspiration to new product
iv The range of potential customers for the device
v What makes the device different from alternatives
vi Cleaning water from a range of sources
vii Overcoming production difficulties
viii Profit not the primary goal
ix A warm welcome for the device
x The number of people affected by water shortages

14 Section A
15 Section B
16 Section C
17 Section D
18 Section E
19 Section F
20 Section G

Questions 21–26
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 21–26 on your answer sheet.

How the Desolenator works
The energy required to operate the Desolenator comes from sunlight. The device can be used in different locations, as it has 21 {G} . Water is fed into a pipe, and a 22 {G} of water flows over a solar panel. The water then enters a boiler, where it turns into steam. Any particles in the water are caught in a 23 {G} . The purified water comes out through one tube, and all types of 24 {G} come out through another. A screen displays the 25 {G} of the device, and transmits the information to the company so that they know when the Desolenator requires 26 {G} ."""

    p2_qs = [
        matching(14, 0, "Section A", headings_opts, R_KEYS[14]),
        matching(15, 1, "Section B", headings_opts, R_KEYS[15]),
        matching(16, 2, "Section C", headings_opts, R_KEYS[16]),
        matching(17, 3, "Section D", headings_opts, R_KEYS[17]),
        matching(18, 4, "Section E", headings_opts, R_KEYS[18]),
        matching(19, 5, "Section F", headings_opts, R_KEYS[19]),
        matching(20, 6, "Section G", headings_opts, R_KEYS[20]),
        gap(21, 7, "can be used in different locations, as it has ________ .", R_KEYS[21]),
        gap(22, 8, "a ________ of water flows over a solar panel", R_KEYS[22]),
        gap(23, 9, "particles in the water are caught in a ________ .", R_KEYS[23]),
        gap(24, 10, "all types of ________ come out through another", R_KEYS[24]),
        gap(25, 11, "A screen displays the ________ of the device", R_KEYS[25]),
        gap(26, 12, "know when the Desolenator requires ________ .", R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [67, 68],
        para_starts=[
            "Why fairy tales are really",
            "Some people think that fairy",
            "People of every culture",
            "The universal appeal",
            "To work out the evolutionary",
            "Tehrani's analysis focused",
            "First he tested some",
            "However, Tehrani found",
            "But the really big surprise",
            "The answer, it would appear,",
            "Jack Zipes at the University",
            "Mathias Clasen at Aarhus",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^'Folklorists:")],
        replacements=[
            ("fimdamental", "fundamental"),
            ("survivalrelevant", "survival-relevant"),
            ("folklorists*", "folklorists*"),
            ("folklorists and", "folklorists* and"),
            ("Little Red Riding Hood", "*Little Red Riding Hood*"),
            ("The Wolf and the Kids", "*The Wolf and the Kids*"),
            ("The Tiger Grandmother", "*The Tiger Grandmother*"),
        ],
    ) + "\n\n*Folklorists: those who study traditional stories"

    q27_31_opts = option_list([
        ("A", "may be provided through methods used in biological research."),
        ("B", "are the reason for their survival."),
        ("C", "show considerable global variation."),
        ("D", "contain animals which transform to become humans."),
        ("E", "were originally spoken rather than written."),
        ("F", "have been developed without factual basis."),
    ])
    q32_36_opts = option_list([
        ("A", "ending"),
        ("B", "events"),
        ("C", "warning"),
        ("D", "links"),
        ("E", "records"),
        ("F", "variations"),
        ("G", "horror"),
        ("H", "people"),
        ("I", "plot"),
    ])
    q37_40_specs = [
        (37, "What method did Jamie Tehrani use to test his ideas about fairy tales?", [
            ("A", "He compared oral and written forms of the same stories."),
            ("B", "He looked at many different forms of the same basic story."),
            ("C", "He looked at unrelated stories from many different countries."),
            ("D", "He contrasted the development of fairy tales with that of living creatures."),
        ]),
        (38, "When discussing Tehrani's views, Jack Zipes suggests that", [
            ("A", "Tehrani ignores key changes in the role of women."),
            ("B", "stories which are too horrific are not always taken seriously."),
            ("C", "Tehrani overemphasises the importance of violence in stories."),
            ("D", "features of stories only survive if they have a deeper significance."),
        ]),
        (39, "Why does Tehrani refer to Chinese and Japanese fairy tales?", [
            ("A", "to indicate that Jack Zipes' theory is incorrect"),
            ("B", "to suggest that crime is a global problem"),
            ("C", "to imply that all fairy tales have a similar meaning"),
            ("D", "to add more evidence for Jack Zipes' ideas"),
        ]),
        (40, "What does Mathias Clasen believe about fairy tales?", [
            ("A", "They are a safe way of learning to deal with fear."),
            ("B", "They are a type of entertainment that some people avoid."),
            ("C", "They reflect the changing values of our society."),
            ("D", "They reduce our ability to deal with real-world problems."),
        ]),
    ]

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_text}

Questions 27–31
Complete each sentence with the correct ending, A–F, below.
Write the correct letter, A–F, in boxes 27–31 on your answer sheet.

27 In fairy tales, details of the plot
28 Tehrani rejects the idea that the useful lessons for life in fairy tales
29 Various theories about the social significance of fairy tales
30 Insights into the development of fairy tales
31 All the fairy tales analysed by Tehrani

Sentence endings
A may be provided through methods used in biological research.
B are the reason for their survival.
C show considerable global variation.
D contain animals which transform to become humans.
E were originally spoken rather than written.
F have been developed without factual basis.

Questions 32–36
Complete the summary using the list of words, A–I, below.
Write the correct letter, A–I, in boxes 32–36 on your answer sheet.

Phylogenetic analysis of *Little Red Riding Hood*
Tehrani used techniques from evolutionary biology to find out if 32 {G} existed among 58 stories from around the world. He also wanted to know which aspects of the stories had fewest 33 {G} , as he believed these aspects would be the most important ones. Contrary to other beliefs, he found that some 34 {G} that were included in a story tended to change over time, and that the middle of a story seemed no more important than the other parts. He was also surprised that parts of a story which seemed to provide some sort of 35 {G} were unimportant. The aspect that he found most important in a story's survival was 36 {G} .

List of Options
A ending
B events
C warning
D links
E records
F variations
G horror
H people
I plot

Questions 37–40
Choose the correct letter, A, B, C or D.
Write the correct letter in boxes 37–40 on your answer sheet.

37 What method did Jamie Tehrani use to test his ideas about fairy tales?
A He compared oral and written forms of the same stories.
B He looked at many different forms of the same basic story.
C He looked at unrelated stories from many different countries.
D He contrasted the development of fairy tales with that of living creatures.

38 When discussing Tehrani's views, Jack Zipes suggests that
A Tehrani ignores key changes in the role of women.
B stories which are too horrific are not always taken seriously.
C Tehrani overemphasises the importance of violence in stories.
D features of stories only survive if they have a deeper significance.

39 Why does Tehrani refer to Chinese and Japanese fairy tales?
A to indicate that Jack Zipes' theory is incorrect
B to suggest that crime is a global problem
C to imply that all fairy tales have a similar meaning
D to add more evidence for Jack Zipes' ideas

40 What does Mathias Clasen believe about fairy tales?
A They are a safe way of learning to deal with fear.
B They are a type of entertainment that some people avoid.
C They reflect the changing values of our society.
D They reduce our ability to deal with real-world problems."""

    p3_qs = [
        matching(27, 0, "In fairy tales, details of the plot", q27_31_opts, R_KEYS[27], variant="MATCHING_SENTENCE_ENDINGS"),
        matching(28, 1, "Tehrani rejects the idea that the useful lessons for life in fairy tales", q27_31_opts, R_KEYS[28], variant="MATCHING_SENTENCE_ENDINGS"),
        matching(29, 2, "Various theories about the social significance of fairy tales", q27_31_opts, R_KEYS[29], variant="MATCHING_SENTENCE_ENDINGS"),
        matching(30, 3, "Insights into the development of fairy tales", q27_31_opts, R_KEYS[30], variant="MATCHING_SENTENCE_ENDINGS"),
        matching(31, 4, "All the fairy tales analysed by Tehrani", q27_31_opts, R_KEYS[31], variant="MATCHING_SENTENCE_ENDINGS"),
        matching(32, 5, "find out if ________ existed among 58 stories", q32_36_opts, R_KEYS[32]),
        matching(33, 6, "which aspects of the stories had fewest ________", q32_36_opts, R_KEYS[33]),
        matching(34, 7, "found that some ________ that were included in a story tended to change", q32_36_opts, R_KEYS[34]),
        matching(35, 8, "parts of a story which seemed to provide some sort of ________", q32_36_opts, R_KEYS[35]),
        matching(36, 9, "most important in a story's survival was ________ .", q32_36_opts, R_KEYS[36]),
        *[mcq(num, 10 + idx, stem, option_list(opts), R_KEYS[num]) for idx, (num, stem, opts) in enumerate(q37_40_specs)],
    ]

    test = build_reading_test(
        53, 15, 3,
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

The diagram below shows how instant noodles are manufactured.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

Some people say that advertising is extremely successful at persuading us to buy things. Other people think that advertising is so common that we no longer pay attention to it.

Discuss both these views and give your own opinion.

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(53, 15, 3, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        53, 15, 3,
        part1_topic="Swimming",
        part1_questions=[
            "Did you learn to swim when you were a child? [Why/Why not?]",
            "How often do you go swimming now? [Why/Why not?]",
            "What places are there for swimming where you live? [Why?]",
            "Do you think it would be more enjoyable to go swimming outdoors or at an indoor pool? [Why?]",
        ],
        part2_stem="""Describe a famous business person that you know about.

You should say:
• who this person is
• what kind of business this person is involved in
• what you know about this business person
and explain what you think of this business person.""",
        part3_groups=[
            ("Famous people today", [
                "What kinds of people are most famous in your country today?",
                "Why are there so many stories about famous people in the news?",
                "Do you agree or disagree that many young people today want to be famous?",
            ]),
            ("Advantages of being famous", [
                "Do you think it is easy for famous people to earn a lot of money?",
                "Why might famous people enjoy having fans?",
                "In what ways could famous people use their influence to do good things in the world?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

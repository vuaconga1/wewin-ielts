"""Builder for Cambridge IELTS 15 Test 2 -> test-52 (Listening, Reading, Writing, Speaking)."""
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
    map_label,
    matching,
    mcq,
    option_list,
    section_options,
    verify_lr_integrity,
    ynng,
)

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_15_split" / "Cambridge_15_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "Eustatis",
    2: "review",
    3: "dance",
    4: "Chat",
    5: "healthy",
    6: "posters",
    7: "wood",
    8: "lake",
    9: "insects",
    10: "blog",
    11: "C",
    12: "A",
    13: "B",
    14: "C",
    15: "E",
    16: "C",
    17: "B",
    18: "A",
    19: "G",
    20: "D",
    21: "B",
    22: "D",
    23: "B",
    24: "C",
    25: "G",
    26: "B",
    27: "D",
    28: "C",
    29: "H",
    30: "F",
    31: "Irrigation",
    32: "women",
    33: "wire(s)",
    34: "seed(s)",
    35: "posts",
    36: "transport",
    37: "preservation",
    38: "fish(es)",
    39: "bees",
    40: "design",
}

R_KEYS: dict[int, str] = {
    1: "B",
    2: "C",
    3: "F",
    4: "D",
    5: "E",
    6: "A",
    7: "safety",
    8: "traffic",
    9: "carriageway",
    10: "mobile",
    11: "dangerous",
    12: "communities",
    13: "healthy",
    14: "F",
    15: "A",
    16: "D",
    17: "A",
    18: "genetic traits",
    19: "heat loss",
    20: "ears",
    21: "(insulating) fat",
    22: "(carbon) emissions",
    23: "B",
    24: "C",
    25: "A",
    26: "C",
    27: "C",
    28: "A",
    29: "B",
    30: "B",
    31: "D",
    32: "F",
    33: "H",
    34: "C",
    35: "D",
    36: "E",
    37: "NOT GIVEN",
    38: "YES",
    39: "NO",
    40: "NO",
}


def build_listening() -> dict[str, Any]:
    s1_content = f"""Questions 1–4
Complete the table below.
Write ONE WORD ONLY for each answer.

Festival information
| Date | Type of event | Details |
| --- | --- | --- |
| 17th | a concert | performers from Canada |
| 18th | a ballet | company called 1 {G} |
| 19th–20th (afternoon) | a play | type of play: a comedy called *Jemima*<br>has had a good 2 {G} |
| 20th (evening) | a 3 {G} show | show is called 4 {G} |

Questions 5–10
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
**Workshops**
[[b0]]Making 5 {G} food
[[b0]](children only) Making 6 {G}
[[b0]](adults only) Making toys from 7 {G} using various tools

**Outdoor activities**
[[b0]]Swimming in the 8 {G}
[[b0]]Walking in the woods, led by an expert on 9 {G}

See the festival organiser's 10 {G} for more information
[[/box]]"""

    s1_qs = [
        gap(1, 0, "a ballet: company called ________", L_KEYS[1]),
        gap(2, 1, "has had a good ________", L_KEYS[2]),
        gap(3, 2, "a ________ show", L_KEYS[3]),
        gap(4, 3, "show is called ________", L_KEYS[4]),
        gap(5, 4, "Making ________ food", L_KEYS[5]),
        gap(6, 5, "(children only) Making ________", L_KEYS[6]),
        gap(7, 6, "(adults only) Making toys from ________ using various tools", L_KEYS[7]),
        gap(8, 7, "Swimming in the ________", L_KEYS[8]),
        gap(9, 8, "Walking in the woods, led by an expert on ________", L_KEYS[9]),
        gap(10, 9, "See the festival organiser's ________ for more information", L_KEYS[10]),
    ]

    q11_14_specs = [
        (11, "The park was originally established", [
            ("A", "as an amenity provided by the city council."),
            ("B", "as land belonging to a private house."),
            ("C", "as a shared area set up by the local community."),
        ]),
        (12, "Why is there a statue of Diane Gosforth in the park?", [
            ("A", "She was a resident who helped to lead a campaign."),
            ("B", "She was a council member responsible for giving the public access."),
            ("C", "She was a senior worker at the park for many years."),
        ]),
        (13, "During the First World War, the park was mainly used for", [
            ("A", "exercises by troops."),
            ("B", "growing vegetables."),
            ("C", "public meetings."),
        ]),
        (14, "When did the physical transformation of the park begin?", [
            ("A", "2013"),
            ("B", "2015"),
            ("C", "2016"),
        ]),
    ]

    map_url = "/uploads/images/test-52-map.png"
    s2_content = """Questions 11–14
Choose the correct letter, A, B or C.

Minster Park
11 The park was originally established
A as an amenity provided by the city council.
B as land belonging to a private house.
C as a shared area set up by the local community.

12 Why is there a statue of Diane Gosforth in the park?
A She was a resident who helped to lead a campaign.
B She was a council member responsible for giving the public access.
C She was a senior worker at the park for many years.

13 During the First World War, the park was mainly used for
A exercises by troops.
B growing vegetables.
C public meetings.

14 When did the physical transformation of the park begin?
A 2013
B 2015
C 2016

Questions 15–20
Label the map below.
Write the correct letter, A–I, next to Questions 15–20.

[[title]]Minster Park[[/title]]"""

    s2_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q11_14_specs)
    ] + [
        map_label(15, 4, "statue of Diane Gosforth", map_url, L_KEYS[15]),
        map_label(16, 5, "wooden sculptures", map_url, L_KEYS[16]),
        map_label(17, 6, "playground", map_url, L_KEYS[17]),
        map_label(18, 7, "maze", map_url, L_KEYS[18]),
        map_label(19, 8, "tennis courts", map_url, L_KEYS[19]),
        map_label(20, 9, "fitness area", map_url, L_KEYS[20]),
    ]

    q21_22_opts = option_list([
        ("A", "students from the English department"),
        ("B", "residents of the local area"),
        ("C", "the university's teaching staff"),
        ("D", "potential new students"),
        ("E", "students from other departments"),
    ])
    q23_24_opts = option_list([
        ("A", "His speeches inspired others to try to improve society."),
        ("B", "He used his publications to draw attention to social problems."),
        ("C", "His novels are well-known now."),
        ("D", "He was consulted on a number of social issues."),
        ("E", "His reputation has changed in recent times."),
    ])
    q25_30_opts = option_list([
        ("A", "poverty"),
        ("B", "education"),
        ("C", "Dickens's travels"),
        ("D", "entertainment"),
        ("E", "crime and the law"),
        ("F", "wealth"),
        ("G", "medicine"),
        ("H", "a woman's life"),
    ])

    s3_content = """Questions 21 and 22
Choose TWO letters, A–E.
Which TWO groups of people is the display primarily intended for?
A students from the English department
B residents of the local area
C the university's teaching staff
D potential new students
E students from other departments

Questions 23 and 24
Choose TWO letters, A–E.
What are Cathy and Graham's TWO reasons for choosing the novelist Charles Dickens?
A His speeches inspired others to try to improve society.
B He used his publications to draw attention to social problems.
C His novels are well-known now.
D He was consulted on a number of social issues.
E His reputation has changed in recent times.

Questions 25–30
What topic do Cathy and Graham choose to illustrate with each novel?
Choose SIX answers from the box and write the correct letter, A–H, next to Questions 25–30.

Topics
A poverty
B education
C Dickens's travels
D entertainment
E crime and the law
F wealth
G medicine
H a woman's life

Novels by Dickens
25 *The Pickwick Papers*
26 *Oliver Twist*
27 *Nicholas Nickleby*
28 *Martin Chuzzlewit*
29 *Bleak House*
30 *Little Dorrit*"""

    s3_qs = [
        *choose_two(21, 0, "Which TWO groups of people is the display primarily intended for?", q21_22_opts, L_KEYS[21], L_KEYS[22]),
        *choose_two(23, 2, "What are Cathy and Graham's TWO reasons for choosing the novelist Charles Dickens?", q23_24_opts, L_KEYS[23], L_KEYS[24]),
        matching(25, 4, "The Pickwick Papers", q25_30_opts, L_KEYS[25]),
        matching(26, 5, "Oliver Twist", q25_30_opts, L_KEYS[26]),
        matching(27, 6, "Nicholas Nickleby", q25_30_opts, L_KEYS[27]),
        matching(28, 7, "Martin Chuzzlewit", q25_30_opts, L_KEYS[28]),
        matching(29, 8, "Bleak House", q25_30_opts, L_KEYS[29]),
        matching(30, 9, "Little Dorrit", q25_30_opts, L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
[[ntitle]]Agricultural programme in Mozambique[[/ntitle]]

**How the programme was organised**
[[b0]]It focused on a dry and arid region in Chicualacuala district, near the Limpopo River.
[[b0]]People depended on the forest to provide charcoal as a source of income.
[[b0]]31 {G} was seen as the main priority to ensure the supply of water.
[[b0]]Most of the work organised by farmers' associations was done by 32 {G} .
[[b0]]Fenced areas were created to keep animals away from crops.
[[b0]]The programme provided
[[b1]]– 33 {G} for the fences
[[b1]]– 34 {G} for suitable crops
[[b1]]– water pumps.
[[b0]]The farmers provided
[[b1]]– labour
[[b1]]– 35 {G} for the fences on their land.

**Further developments**
[[b0]]The marketing of produce was sometimes difficult due to lack of 36 {G} .
[[b0]]Training was therefore provided in methods of food 37 {G} .
[[b0]]Farmers made special places where 38 {G} could be kept.
[[b0]]Local people later suggested keeping 39 {G} .

**Evaluation and lessons learned**
[[b0]]Agricultural production increased, improving incomes and food security.
[[b0]]Enough time must be allowed, particularly for the 40 {G} phase of the programme.
[[/box]]"""

    s4_qs = [
        gap(31, 0, "________ was seen as the main priority to ensure the supply of water.", L_KEYS[31]),
        gap(32, 1, "Most of the work organised by farmers' associations was done by ________ .", L_KEYS[32]),
        gap(33, 2, "The programme provided ________ for the fences", L_KEYS[33], ["wire", "wires"]),
        gap(34, 3, "The programme provided ________ for suitable crops", L_KEYS[34], ["seed", "seeds"]),
        gap(35, 4, "The farmers provided ________ for the fences on their land.", L_KEYS[35]),
        gap(36, 5, "marketing of produce was sometimes difficult due to lack of ________ .", L_KEYS[36]),
        gap(37, 6, "Training was therefore provided in methods of food ________ .", L_KEYS[37]),
        gap(38, 7, "Farmers made special places where ________ could be kept.", L_KEYS[38], ["fish", "fishes"]),
        gap(39, 8, "Local people later suggested keeping ________ .", L_KEYS[39]),
        gap(40, 9, "particularly for the ________ phase of the programme.", L_KEYS[40]),
    ]

    test = build_listening_test(
        52, 15, 2,
        [
            {"title": "Part 1", "content": s1_content, "questions": s1_qs},
            {
                "title": "Part 2",
                "content": s2_content,
                "meta": {"imageUrl": map_url, "mediaUrl": map_url},
                "questions": s2_qs,
            },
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
        re.compile(r"FB\.co|Zalo", re.I),
        re.compile(r"^\d{1,3}$"),
    ]

    p1_raw = build_clean_passage(
        pages, [38, 39],
        para_starts=[
            "Could urban engineers",
            "The way we travel",
            "Dance might hold",
            "Whereas medieval builders",
            "To illustrate, Sennett",
            "The same is true",
            "If their designers",
            "Observing the choreographer",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-G]$")],
        replacements=[
            ("impact of mobility But as", "impact of mobility. But as"),
            ("emciency", "efficiency"),
            ("designmg", "designing"),
            ("ofthe", "of the"),
            ("counter-intuitive", "counter-intuitive"),
        ],
    )
    p1_markers = {
        "The way we travel": "A",
        "Dance might hold": "B",
        "Whereas medieval builders": "C",
        "To illustrate, Sennett": "D",
        "The same is true": "E",
        "If their designers": "F",
        "Observing the choreographer": "G",
    }
    p1_paras = []
    for para in p1_raw.split("\n\n"):
        lbl = next((v for k, v in p1_markers.items() if para.startswith(k)), None)
        p1_paras.append(f"{lbl} {para}" if lbl else para)
    p1_text = "\n\n".join(p1_paras)

    p1_para_opts = section_options("ABCDEFG", "Paragraph ")
    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–6
Reading Passage 1 has seven paragraphs, A–G.
Which paragraph contains the following information?
Write the correct letter, A–G, in boxes 1–6 on your answer sheet.

1 reference to an appealing way of using dance that the writer is not proposing
2 an example of a contrast between past and present approaches to building
3 mention of an objective of both dance and engineering
4 reference to an unforeseen problem arising from ignoring the climate
5 why some measures intended to help people are being reversed
6 reference to how transport has an impact on human lives

Questions 7–13
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 7–13 on your answer sheet.

Guard rails
Guard rails were introduced on British roads to improve the 7 {G} of pedestrians, while ensuring that the movement of 8 {G} is not disrupted. Pedestrians are led to access points, and encouraged to cross one 9 {G} at a time.

An unintended effect is to create psychological difficulties in crossing the road, particularly for less 10 {G} people. Another result is that some people cross the road in a 11 {G} way. The guard rails separate 12 {G} , and make it more difficult to introduce forms of transport that are 13 {G} ."""

    p1_qs = [
        matching(1, 0, "reference to an appealing way of using dance that the writer is not proposing", p1_para_opts, R_KEYS[1]),
        matching(2, 1, "an example of a contrast between past and present approaches to building", p1_para_opts, R_KEYS[2]),
        matching(3, 2, "mention of an objective of both dance and engineering", p1_para_opts, R_KEYS[3]),
        matching(4, 3, "reference to an unforeseen problem arising from ignoring the climate", p1_para_opts, R_KEYS[4]),
        matching(5, 4, "why some measures intended to help people are being reversed", p1_para_opts, R_KEYS[5]),
        matching(6, 5, "reference to how transport has an impact on human lives", p1_para_opts, R_KEYS[6]),
        gap(7, 6, "to improve the ________ of pedestrians", R_KEYS[7]),
        gap(8, 7, "ensuring that the movement of ________ is not disrupted", R_KEYS[8]),
        gap(9, 8, "encouraged to cross one ________ at a time", R_KEYS[9]),
        gap(10, 9, "particularly for less ________ people", R_KEYS[10]),
        gap(11, 10, "cross the road in a ________ way", R_KEYS[11]),
        gap(12, 11, "The guard rails separate ________", R_KEYS[12]),
        gap(13, 12, "introduce forms of transport that are ________ .", R_KEYS[13]),
    ]

    p2_raw = build_clean_passage(
        pages, [41, 42],
        para_starts=[
            "Should we try",
            "The passenger pigeon",
            "In Australia, the thylacine",
            "If extinct species",
            "This complicated process",
            "Another popular candidate",
            "While the prospect",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-F]$")],
        replacements=[
            ("'l don't think", "'I don't think"),
            ("deextinction", "de-extinction"),
            ("mammothlike", "mammoth-like"),
        ],
    )
    p2_markers = {
        "The passenger pigeon": "A",
        "In Australia, the thylacine": "B",
        "If extinct species": "C",
        "This complicated process": "D",
        "Another popular candidate": "E",
        "While the prospect": "F",
    }
    p2_paras = []
    for para in p2_raw.split("\n\n"):
        lbl = next((v for k, v in p2_markers.items() if para.startswith(k)), None)
        p2_paras.append(f"{lbl} {para}" if lbl else para)
    p2_text = "\n\n".join(p2_paras)

    p2_para_opts = section_options("ABCDEF", "Paragraph ")
    people_opts = option_list([
        ("A", "Ben Novak"),
        ("B", "Michael Archer"),
        ("C", "Beth Shapiro"),
    ])

    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–17
Reading Passage 2 has six paragraphs, A–F.
Which paragraph contains the following information?
Write the correct letter, A–F, in boxes 14–17 on your answer sheet.
NB You may use any letter more than once.

14 a reference to how further disappearance of multiple species could be avoided
15 explanation of a way of reproducing an extinct animal using the DNA of only that species
16 reference to a habitat which has suffered following the extinction of a species
17 mention of the exact point at which a particular species became extinct

Questions 18–22
Complete the summary below.
Choose NO MORE THAN TWO WORDS from the passage for each answer.
Write your answers in boxes 18–22 on your answer sheet.

The woolly mammoth revival project
Professor George Church and his team are trying to identify the 18 {G} which enabled mammoths to live in the tundra. The findings could help preserve the mammoth's close relative, the endangered Asian elephant. According to Church, introducing Asian elephants to the tundra would involve certain physical adaptations to minimise 19 {G} . To survive in the tundra, the species would need to have the mammoth-like features of thicker hair, 20 {G} of a reduced size and more 21 {G} . Repopulating the tundra with mammoths or Asian elephant/mammoth hybrids would also have an impact on the environment, which could help to reduce temperatures and decrease 22 {G} .

Questions 23–26
Look at the following statements (Questions 23–26) and the list of people below.
Match each statement with the correct person, A, B or C.
Write the correct letter, A, B or C, in boxes 23–26 on your answer sheet.
NB You may use any letter more than once.

23 Reintroducing an extinct species to its original habitat could improve the health of a particular species living there.
24 It is important to concentrate on the causes of an animal's extinction.
25 A species brought back from extinction could have an important beneficial impact on the vegetation of its habitat.
26 Our current efforts at preserving biodiversity are insufficient.

List of People
A Ben Novak
B Michael Archer
C Beth Shapiro"""

    p2_qs = [
        matching(14, 0, "a reference to how further disappearance of multiple species could be avoided", p2_para_opts, R_KEYS[14]),
        matching(15, 1, "explanation of a way of reproducing an extinct animal using the DNA of only that species", p2_para_opts, R_KEYS[15]),
        matching(16, 2, "reference to a habitat which has suffered following the extinction of a species", p2_para_opts, R_KEYS[16]),
        matching(17, 3, "mention of the exact point at which a particular species became extinct", p2_para_opts, R_KEYS[17]),
        gap(18, 4, "trying to identify the ________ which enabled mammoths to live in the tundra", R_KEYS[18]),
        gap(19, 5, "physical adaptations to minimise ________ .", R_KEYS[19]),
        gap(20, 6, "features of thicker hair, ________ of a reduced size", R_KEYS[20]),
        gap(21, 7, "and more ________ .", R_KEYS[21], ["fat", "insulating fat"]),
        gap(22, 8, "reduce temperatures and decrease ________ .", R_KEYS[22], ["emissions", "carbon emissions"]),
        matching(23, 9, "Reintroducing an extinct species to its original habitat could improve the health of a particular species living there.", people_opts, R_KEYS[23]),
        matching(24, 10, "It is important to concentrate on the causes of an animal's extinction.", people_opts, R_KEYS[24]),
        matching(25, 11, "A species brought back from extinction could have an important beneficial impact on the vegetation of its habitat.", people_opts, R_KEYS[25]),
        matching(26, 12, "Our current efforts at preserving biodiversity are insufficient.", people_opts, R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [45, 46],
        para_starts=[
            "Having a laugh",
            "The findings of psychological",
            "Humans start developing",
            "Theories focusing on",
            "In one study conducted",
            "Researchers have also",
            "A random group",
            "Another study, conducted",
            "The students then",
            "Cheng and Wang then",
            "'Although humour has",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("IO correct assessments", "10 correct assessments"),
            ("achieve 1 consecutive", "achieve 10 consecutive"),
            ("Mr. Bean", "*Mr. Bean*"),
        ],
    )

    q27_31_specs = [
        (27, "When referring to laughter in the first paragraph, the writer emphasises", [
            ("A", "its impact on language."),
            ("B", "its function in human culture."),
            ("C", "its value to scientific research."),
            ("D", "its universality in animal societies."),
        ]),
        (28, "What does the writer suggest about Charley Douglass?", [
            ("A", "He understood the importance of enjoying humour in a group setting."),
            ("B", "He believed that TV viewers at home needed to be told when to laugh."),
            ("C", "He wanted his shows to appeal to audiences across the social spectrum."),
            ("D", "He preferred shows where audiences were present in the recording studio."),
        ]),
        (29, "What makes the Santa Cruz study particularly significant?", [
            ("A", "the various different types of laughter that were studied"),
            ("B", "the similar results produced by a wide range of cultures"),
            ("C", "the number of different academic disciplines involved"),
            ("D", "the many kinds of people whose laughter was recorded"),
        ]),
        (30, "Which of the following happened in the San Diego study?", [
            ("A", "Some participants became very upset."),
            ("B", "Participants exchanged roles."),
            ("C", "Participants who had not met before became friends."),
            ("D", "Some participants were unable to laugh."),
        ]),
        (31, "In the fifth paragraph, what did the results of the San Diego study suggest?", [
            ("A", "It is clear whether a dominant laugh is produced by a high- or low-status person."),
            ("B", "Low-status individuals in a position of power will still produce submissive laughs."),
            ("C", "The submissive laughs of low- and high-status individuals are surprisingly similar."),
            ("D", "High-status individuals can always be identified by their way of laughing."),
        ]),
    ]
    q32_36_opts = option_list([
        ("A", "laughter"),
        ("B", "relaxing"),
        ("C", "boring"),
        ("D", "anxiety"),
        ("E", "stimulating"),
        ("F", "emotion"),
        ("G", "enjoyment"),
        ("H", "amusing"),
    ])

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_text}

Questions 27–31
Choose the correct letter, A, B, C or D.
Write the correct letter in boxes 27–31 on your answer sheet.

27 When referring to laughter in the first paragraph, the writer emphasises
A its impact on language.
B its function in human culture.
C its value to scientific research.
D its universality in animal societies.

28 What does the writer suggest about Charley Douglass?
A He understood the importance of enjoying humour in a group setting.
B He believed that TV viewers at home needed to be told when to laugh.
C He wanted his shows to appeal to audiences across the social spectrum.
D He preferred shows where audiences were present in the recording studio.

29 What makes the Santa Cruz study particularly significant?
A the various different types of laughter that were studied
B the similar results produced by a wide range of cultures
C the number of different academic disciplines involved
D the many kinds of people whose laughter was recorded

30 Which of the following happened in the San Diego study?
A Some participants became very upset.
B Participants exchanged roles.
C Participants who had not met before became friends.
D Some participants were unable to laugh.

31 In the fifth paragraph, what did the results of the San Diego study suggest?
A It is clear whether a dominant laugh is produced by a high- or low-status person.
B Low-status individuals in a position of power will still produce submissive laughs.
C The submissive laughs of low- and high-status individuals are surprisingly similar.
D High-status individuals can always be identified by their way of laughing.

Questions 32–36
Complete the summary using the list of words, A–H, below.
Write the correct letter, A–H, in boxes 32–36 on your answer sheet.

The benefits of humour
In one study at Australian National University, randomly chosen groups of participants were shown one of three videos, each designed to generate a different kind of 32 {G} . When all participants were then given a deliberately frustrating task to do, it was found that those who had watched the 33 {G} video persisted with the task for longer and tried harder to accomplish the task than either of the other two groups.

A second study in which participants were asked to perform a particularly 34 {G} task produced similar results. According to researchers David Cheng and Lu Wang, these findings suggest that humour not only reduces 35 {G} and helps build social connections but it may also have a 36 {G} effect on the body and mind.

List of Options
A laughter
B relaxing
C boring
D anxiety
E stimulating
F emotion
G enjoyment
H amusing

Questions 37–40
Do the following statements agree with the claims of the writer in Reading Passage 3?
In boxes 37–40 on your answer sheet, write
YES if the statement agrees with the claims of the writer
NO if the statement contradicts the claims of the writer
NOT GIVEN if it is impossible to say what the writer thinks about this

37 Participants in the Santa Cruz study were more accurate at identifying the laughs of friends than those of strangers.
38 The researchers in the San Diego study were correct in their predictions regarding the behaviour of the high-status individuals.
39 The participants in the Australian National University study were given a fixed amount of time to complete the task focusing on employee profiles.
40 Cheng and Wang's conclusions were in line with established notions regarding task performance."""

    p3_qs = [
        mcq(num, idx, stem, option_list(opts), R_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q27_31_specs)
    ] + [
        matching(32, 5, "designed to generate a different kind of ________", q32_36_opts, R_KEYS[32]),
        matching(33, 6, "watched the ________ video", q32_36_opts, R_KEYS[33]),
        matching(34, 7, "perform a particularly ________ task", q32_36_opts, R_KEYS[34]),
        matching(35, 8, "humour not only reduces ________", q32_36_opts, R_KEYS[35]),
        matching(36, 9, "may also have a ________ effect on the body and mind", q32_36_opts, R_KEYS[36]),
        ynng(37, 10, "Participants in the Santa Cruz study were more accurate at identifying the laughs of friends than those of strangers.", R_KEYS[37]),
        ynng(38, 11, "The researchers in the San Diego study were correct in their predictions regarding the behaviour of the high-status individuals.", R_KEYS[38]),
        ynng(39, 12, "The participants in the Australian National University study were given a fixed amount of time to complete the task focusing on employee profiles.", R_KEYS[39]),
        ynng(40, 13, "Cheng and Wang's conclusions were in line with established notions regarding task performance.", R_KEYS[40]),
    ]

    test = build_reading_test(
        52, 15, 2,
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

The graph below shows the number of tourists visiting a particular Caribbean island between 2010 and 2017.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

In the future, nobody will buy printed newspapers or books because they will be able to read everything they want online without paying.

To what extent do you agree or disagree with this statement?

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(52, 15, 2, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        52, 15, 2,
        part1_topic="Languages",
        part1_questions=[
            "How many languages can you speak? [Why/Why not?]",
            "How useful will English be to you in your future? [Why/Why not?]",
            "What do you remember about learning languages at school? [Why/Why not?]",
            "What do you think would be the hardest language for you to learn? [Why?]",
        ],
        part2_stem="""Describe a website that you bought something from.

You should say:
• what the website is
• what you bought from this website
• how satisfied you were with what you bought
and explain what you liked or disliked about using this website.""",
        part3_groups=[
            ("Shopping online", [
                "What kinds of things do people in your country often buy from online shops?",
                "Why do you think online shopping has become so popular nowadays?",
                "What are some possible disadvantages of buying things from online shops?",
            ]),
            ("The culture of consumerism", [
                "Why do many people today keep buying things which they do not need?",
                "Do you believe the benefits of a consumer society outweigh the disadvantages?",
                "How possible is it to avoid the culture of consumerism?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

"""Builder for Cambridge IELTS 15 Test 4 -> test-54 (Listening, Reading, Writing, Speaking)."""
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
    tfng,
    verify_lr_integrity,
    ynng,
)

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_15_split" / "Cambridge_15_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "journalist",
    2: "shopping",
    3: "Staunfirth",
    4: "return",
    5: "23.70",
    6: "online",
    7: "delay",
    8: "information",
    9: "platform(s)",
    10: "parking",
    11: "D",
    12: "C",
    13: "G",
    14: "H",
    15: "A",
    16: "E",
    17: "B",
    18: "D",
    19: "A",
    20: "C",
    21: "B",
    22: "A",
    23: "B",
    24: "A",
    25: "A",
    26: "A",
    27: "B",
    28: "B",
    29: "A",
    30: "C",
    31: "wealth",
    32: "technology",
    33: "power",
    34: "textile(s)",
    35: "machines",
    36: "newspapers",
    37: "local",
    38: "lighting",
    39: "windows",
    40: "Advertising",
}

R_KEYS: dict[int, str] = {
    1: "water",
    2: "diet",
    3: "drought",
    4: "erosion",
    5: "desert",
    6: "(its / huarango / the) branches",
    7: "leaves (and) bark",
    8: "(its / huarango / the) trunk",
    9: "NOT GIVEN",
    10: "FALSE",
    11: "TRUE",
    12: "FALSE",
    13: "NOT GIVEN",
    14: "NOT GIVEN",
    15: "FALSE",
    16: "TRUE",
    17: "FALSE",
    18: "FALSE",
    19: "TRUE",
    20: "words",
    21: "finger",
    22: "direction",
    23: "commands",
    24: "fires",
    25: "technology",
    26: "award",
    27: "D",
    28: "E",
    29: "F",
    30: "H",
    31: "B",
    32: "C",
    33: "D",
    34: "B",
    35: "YES",
    36: "NOT GIVEN",
    37: "NO",
    38: "YES",
    39: "NOT GIVEN",
    40: "D",
}


def build_listening() -> dict[str, Any]:
    s1_content = f"""Questions 1–10
Complete the form below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]Customer Satisfaction Survey[[/ntitle]]

**Customer details**
Name: Sophie Bird
Occupation: 1 {G}
Reason for travel today: 2 {G}

**Journey information**
Name of station returning to: 3 {G}
Type of ticket purchased: standard 4 {G} ticket
Cost of ticket: £ 5 {G}
When ticket was purchased: yesterday
Where ticket was bought: 6 {G}

**Satisfaction with journey**
Most satisfied with: the wifi
Least satisfied with: the 7 {G} this morning

**Satisfaction with station facilities**
Most satisfied with: how much 8 {G} was provided
Least satisfied with: lack of seats, particularly on the 9 {G}
Neither satisfied nor dissatisfied with: the 10 {G} available
[[/box]]"""

    s1_qs = [
        gap(1, 0, "Occupation: ________", L_KEYS[1]),
        gap(2, 1, "Reason for travel today: ________", L_KEYS[2]),
        gap(3, 2, "Name of station returning to: ________", L_KEYS[3]),
        gap(4, 3, "Type of ticket purchased: standard ________ ticket", L_KEYS[4]),
        gap(5, 4, "Cost of ticket: £ ________", L_KEYS[5], ["23.70"]),
        gap(6, 5, "Where ticket was bought: ________", L_KEYS[6]),
        gap(7, 6, "Least satisfied with: the ________ this morning", L_KEYS[7]),
        gap(8, 7, "Most satisfied with: how much ________ was provided", L_KEYS[8]),
        gap(9, 8, "lack of seats, particularly on the ________", L_KEYS[9], ["platform", "platforms"]),
        gap(10, 9, "Neither satisfied nor dissatisfied with: the ________ available", L_KEYS[10]),
    ]

    map_url = "/uploads/images/test-54-map.png"
    q17_18_opts = option_list([
        ("A", "Children must be supervised."),
        ("B", "It costs more in winter."),
        ("C", "Some activities are only for younger children."),
        ("D", "No payment is required."),
        ("E", "It was recently expanded."),
    ])
    q19_20_opts = option_list([
        ("A", "They are closed at weekends."),
        ("B", "Volunteers are needed to work there."),
        ("C", "They were badly damaged by fire."),
        ("D", "More money is needed to repair some of the glass."),
        ("E", "Visitors can see palm trees from tropical regions."),
    ])

    s2_content = """Questions 11–16
Label the map below.
Write the correct letter, A–H, next to Questions 11–16.

[[title]]Croft Valley Park[[/title]]

Questions 17 and 18
Choose TWO letters, A–E.
What does the speaker say about the adventure playground?
A Children must be supervised.
B It costs more in winter.
C Some activities are only for younger children.
D No payment is required.
E It was recently expanded.

Questions 19 and 20
Choose TWO letters, A–E.
What does the speaker say about the glass houses?
A They are closed at weekends.
B Volunteers are needed to work there.
C They were badly damaged by fire.
D More money is needed to repair some of the glass.
E Visitors can see palm trees from tropical regions."""

    s2_qs = [
        map_label(11, 0, "café", map_url, L_KEYS[11]),
        map_label(12, 1, "toilets", map_url, L_KEYS[12]),
        map_label(13, 2, "formal gardens", map_url, L_KEYS[13]),
        map_label(14, 3, "outdoor gym", map_url, L_KEYS[14]),
        map_label(15, 4, "skateboard ramp", map_url, L_KEYS[15]),
        map_label(16, 5, "wild flowers", map_url, L_KEYS[16]),
        *choose_two(17, 6, "What does the speaker say about the adventure playground?", q17_18_opts, L_KEYS[17], L_KEYS[18]),
        *choose_two(19, 8, "What does the speaker say about the glass houses?", q19_20_opts, L_KEYS[19], L_KEYS[20]),
    ]

    q21_24_specs = [
        (21, "What did Annie discover from reading about icehouses?", [
            ("A", "why they were first created"),
            ("B", "how the ice was kept frozen"),
            ("C", "where they were located"),
        ]),
        (22, "What point does Annie make about refrigeration in ancient Rome?", [
            ("A", "It became a commercial business."),
            ("B", "It used snow from nearby."),
            ("C", "It took a long time to become popular."),
        ]),
        (23, "In connection with modern refrigerators, both Annie and Jack are worried about", [
            ("A", "the complexity of the technology."),
            ("B", "the fact that some are disposed of irresponsibly."),
            ("C", "the large number that quickly break down."),
        ]),
        (24, "What do Jack and Annie agree regarding domestic fridges?", [
            ("A", "They are generally good value for money."),
            ("B", "There are plenty of useful variations."),
            ("C", "They are more useful than other domestic appliances."),
        ]),
    ]
    q25_30_opts = option_list([
        ("A", "Annie"),
        ("B", "Jack"),
        ("C", "both Annie and Jack"),
    ])

    s3_content = """Questions 21–24
Choose the correct letter, A, B or C.

Presentation about refrigeration
21 What did Annie discover from reading about icehouses?
A why they were first created
B how the ice was kept frozen
C where they were located

22 What point does Annie make about refrigeration in ancient Rome?
A It became a commercial business.
B It used snow from nearby.
C It took a long time to become popular.

23 In connection with modern refrigerators, both Annie and Jack are worried about
A the complexity of the technology.
B the fact that some are disposed of irresponsibly.
C the large number that quickly break down.

24 What do Jack and Annie agree regarding domestic fridges?
A They are generally good value for money.
B There are plenty of useful variations.
C They are more useful than other domestic appliances.

Questions 25–30
Who is going to do research into each topic?
Write the correct letter, A, B or C, next to Questions 25–30.

People
A Annie
B Jack
C both Annie and Jack

Topics
25 the goods that are refrigerated
26 the effects on health
27 the impact on food producers
28 the impact on cities
29 refrigerated transport
30 domestic fridges"""

    s3_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q21_24_specs)
    ] + [
        matching(25, 4, "the goods that are refrigerated", q25_30_opts, L_KEYS[25]),
        matching(26, 5, "the effects on health", q25_30_opts, L_KEYS[26]),
        matching(27, 6, "the impact on food producers", q25_30_opts, L_KEYS[27]),
        matching(28, 7, "the impact on cities", q25_30_opts, L_KEYS[28]),
        matching(29, 8, "refrigerated transport", q25_30_opts, L_KEYS[29]),
        matching(30, 9, "domestic fridges", q25_30_opts, L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
[[ntitle]]How the Industrial Revolution affected life in Britain[[/ntitle]]

**19th century**
[[b0]]For the first time, people's possessions were used to measure Britain's 31 {G} .
[[b0]]Developments in production of goods and in 32 {G} greatly changed lives.

**MAIN AREAS OF CHANGE**
**Manufacturing**
[[b0]]The Industrial Revolution would not have happened without the new types of 33 {G} that were used then.
[[b0]]The leading industry was 34 {G} (its products became widely available).
[[b0]]New 35 {G} made factories necessary and so more people moved into towns.

**Transport**
[[b0]]The railways took the place of canals.
[[b0]]Because of the new transport:
[[b1]]– greater access to 36 {G} made people more aware of what they could buy in shops.
[[b1]]– when shopping, people were not limited to buying 37 {G} goods.

**Retailing**
[[b0]]The first department stores were opened.
[[b0]]The displays of goods were more visible:
[[b1]]– inside stores because of better 38 {G} .
[[b1]]– outside stores, because 39 {G} were bigger.
[[b0]]40 {G} that was persuasive became much more common.
[[/box]]"""

    s4_qs = [
        gap(31, 0, "used to measure Britain's ________ .", L_KEYS[31]),
        gap(32, 1, "Developments in production of goods and in ________ greatly changed lives.", L_KEYS[32]),
        gap(33, 2, "new types of ________ that were used then", L_KEYS[33]),
        gap(34, 3, "The leading industry was ________ (its products became widely available).", L_KEYS[34], ["textile", "textiles"]),
        gap(35, 4, "New ________ made factories necessary", L_KEYS[35]),
        gap(36, 5, "greater access to ________ made people more aware", L_KEYS[36]),
        gap(37, 6, "not limited to buying ________ goods", L_KEYS[37]),
        gap(38, 7, "inside stores because of better ________ .", L_KEYS[38]),
        gap(39, 8, "outside stores, because ________ were bigger", L_KEYS[39]),
        gap(40, 9, "________ that was persuasive became much more common.", L_KEYS[40]),
    ]

    test = build_listening_test(
        54, 15, 4,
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

    p1_text = build_clean_passage(
        pages, [81, 82],
        para_starts=[
            "The return of the huarango",
            "The arid valleys of southern",
            "The south coast of Peru",
            "Dr David Beresford-Jones",
            "For centuries the huarango",
            "'Of the forests that were",
            "'In order to get people",
            "And some farmers are",
            "But even if Whaley",
            "'If we can record",
        ],
        skip_patterns=skip_chrome,
        replacements=[("50—80", "50–80")],
    )

    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–5
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 1–5 on your answer sheet.

[[box]]
[[ntitle]]The importance of the huarango tree[[/ntitle]]

[[b0]]– its roots can extend as far as 80 metres into the soil
[[b0]]– can access 1 {G} deep below the surface
[[b0]]– was a crucial part of local inhabitants' 2 {G} a long time ago
[[b0]]– helped people to survive periods of 3 {G}
[[b0]]– prevents 4 {G} of the soil
[[b0]]– prevents land from becoming a 5 {G}
[[/box]]

Questions 6–8
Complete the table below.
Choose NO MORE THAN TWO WORDS from the passage for each answer.
Write your answers in boxes 6–8 on your answer sheet.

Traditional uses of the huarango tree
| Part of tree | Traditional use |
| --- | --- |
| 6 {G} | fuel |
| 7 {G} | medicine |
| 8 {G} | construction |

Questions 9–13
Do the following statements agree with the information given in Reading Passage 1?
In boxes 9–13 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

9 Local families have told Whaley about some traditional uses of huarango products.
10 Farmer Alberto Benevides is now making a good profit from growing huarangos.
11 Whaley needs the co-operation of farmers to help preserve the area's wildlife.
12 For Whaley's project to succeed, it needs to be extended over a very large area.
13 Whaley has plans to go to Africa to set up a similar project."""

    p1_qs = [
        gap(1, 0, "can access ________ deep below the surface", R_KEYS[1]),
        gap(2, 1, "was a crucial part of local inhabitants' ________ a long time ago", R_KEYS[2]),
        gap(3, 2, "helped people to survive periods of ________", R_KEYS[3]),
        gap(4, 3, "prevents ________ of the soil", R_KEYS[4]),
        gap(5, 4, "prevents land from becoming a ________", R_KEYS[5]),
        gap(6, 5, "Part of tree used for fuel: ________", R_KEYS[6], ["branches", "its branches", "the branches", "huarango branches"]),
        gap(
            7, 6,
            "Parts of tree used for medicine (in either order): ________",
            R_KEYS[7],
            ["leaves and bark", "bark and leaves", "leaves, bark", "bark, leaves", "leaves / bark", "bark / leaves"],
        ),
        gap(8, 7, "Part of tree used for construction: ________", R_KEYS[8], ["trunk", "its trunk", "the trunk", "huarango trunk"]),
        tfng(9, 8, "Local families have told Whaley about some traditional uses of huarango products.", R_KEYS[9]),
        tfng(10, 9, "Farmer Alberto Benevides is now making a good profit from growing huarangos.", R_KEYS[10]),
        tfng(11, 10, "Whaley needs the co-operation of farmers to help preserve the area's wildlife.", R_KEYS[11]),
        tfng(12, 11, "For Whaley's project to succeed, it needs to be extended over a very large area.", R_KEYS[12]),
        tfng(13, 12, "Whaley has plans to go to Africa to set up a similar project.", R_KEYS[13]),
    ]

    p2_text = build_clean_passage(
        pages, [85, 86],
        para_starts=[
            "Silbo Gomero",
            "La Gomera is one",
            "This 'language', known",
            "'Science has developed",
            "Silbo is a substitute",
            "The silbadores of Gomera",
            "The study team used",
            "'Our results provide",
            "Carreiras says the origins",
            "But with modern communication",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^the Canary Islands$")],
        replacements=[
            ("Silbo Gomero — the whistle 'language' of", "Silbo Gomero – the whistle 'language' of the Canary Islands"),
            ("ofthe", "of the"),
            ("ofhuman", "of human"),
            ("survive-today", "survive today"),
            ("highand low-frequency", "high- and low-frequency"),
            ("nonSilbo", "non-Silbo"),
        ],
    )

    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–19
Do the following statements agree with the information given in Reading Passage 2?
In boxes 14–19 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

14 La Gomera is the most mountainous of all the Canary Islands.
15 Silbo is only appropriate for short and simple messages.
16 In the brain-activity study, *silbadores* and non-whistlers produced different results.
17 The Spanish introduced Silbo to the islands in the 15th century.
18 There is precise data available regarding all of the whistle languages in existence today.
19 The children of Gomera now learn Silbo.

Questions 20–26
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 20–26 on your answer sheet.

[[box]]
[[ntitle]]Silbo Gomero[[/ntitle]]

**How Silbo is produced**
[[b0]]high- and low-frequency tones represent different sounds in Spanish 20 {G}
[[b0]]pitch of whistle is controlled using silbador's 21 {G}
[[b0]]22 {G} is changed with a cupped hand

**How Silbo is used**
[[b0]]has long been used by shepherds and people living in secluded locations
[[b0]]in everyday use for the transmission of brief 23 {G}
[[b0]]can relay essential information quickly, e.g. to inform people about 24 {G}

**The future of Silbo**
[[b0]]future under threat because of new 25 {G}
[[b0]]Canaries' authorities hoping to receive a UNESCO 26 {G} to help preserve it
[[/box]]"""

    p2_qs = [
        tfng(14, 0, "La Gomera is the most mountainous of all the Canary Islands.", R_KEYS[14]),
        tfng(15, 1, "Silbo is only appropriate for short and simple messages.", R_KEYS[15]),
        tfng(16, 2, "In the brain-activity study, silbadores and non-whistlers produced different results.", R_KEYS[16]),
        tfng(17, 3, "The Spanish introduced Silbo to the islands in the 15th century.", R_KEYS[17]),
        tfng(18, 4, "There is precise data available regarding all of the whistle languages in existence today.", R_KEYS[18]),
        tfng(19, 5, "The children of Gomera now learn Silbo.", R_KEYS[19]),
        gap(20, 6, "represent different sounds in Spanish ________", R_KEYS[20]),
        gap(21, 7, "pitch of whistle is controlled using silbador's ________", R_KEYS[21]),
        gap(22, 8, "________ is changed with a cupped hand", R_KEYS[22]),
        gap(23, 9, "for the transmission of brief ________", R_KEYS[23]),
        gap(24, 10, "e.g. to inform people about ________", R_KEYS[24]),
        gap(25, 11, "future under threat because of new ________", R_KEYS[25]),
        gap(26, 12, "hoping to receive a UNESCO ________ to help preserve it", R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [89, 90],
        para_starts=[
            "Environmental practices of",
            "The environmental practices",
            "It is easy for",
            "Our blaming of businesses",
            "In turn, big businesses",
            "Some readers may be",
            "To me, the conclusion",
        ],
        skip_patterns=skip_chrome,
        replacements=[("40,000m3", "40,000m³")],
    )

    q27_31_opts = option_list([
        ("A", "funding"),
        ("B", "trees"),
        ("C", "rare species"),
        ("D", "moral standards"),
        ("E", "control"),
        ("F", "involvement"),
        ("G", "flooding"),
        ("H", "overfishing"),
        ("I", "worker support"),
    ])
    q32_34_specs = [
        (32, "The main idea of the third paragraph is that environmental damage", [
            ("A", "requires political action if it is to be stopped."),
            ("B", "is the result of ignorance on the part of the public."),
            ("C", "could be prevented by the action of ordinary people."),
            ("D", "can only be stopped by educating business leaders."),
        ]),
        (33, "In the fourth paragraph, the writer describes ways in which the public can", [
            ("A", "reduce their own individual impact on the environment."),
            ("B", "learn more about the impact of business on the environment."),
            ("C", "raise awareness of the effects of specific environmental disasters."),
            ("D", "influence the environmental policies of businesses and governments."),
        ]),
        (34, "What pressure was exerted by big business in the case of the disease BSE?", [
            ("A", "Meat packers stopped supplying hamburgers to fast-food chains."),
            ("B", "A fast-food company forced their meat suppliers to follow the law."),
            ("C", "Meat packers persuaded the government to reduce their expenses."),
            ("D", "A fast-food company encouraged the government to introduce legislation."),
        ]),
    ]
    q40_opts = option_list([
        ("A", "Will the world survive the threat caused by big businesses?"),
        ("B", "How can big businesses be encouraged to be less driven by profit?"),
        ("C", "What environmental dangers are caused by the greed of businesses?"),
        ("D", "Are big businesses to blame for the damage they cause the environment?"),
    ])

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_text}

Questions 27–31
Complete the summary using the list of words, A–I, below.
Write the correct letter, A–I, in boxes 27–31 on your answer sheet.

Big businesses
Many big businesses today are prepared to harm people and the environment in order to make money, and they appear to have no 27 {G} . Lack of 28 {G} by governments and lack of public 29 {G} can lead to environmental problems such as 30 {G} or the destruction of 31 {G} .

List of Options
A funding
B trees
C rare species
D moral standards
E control
F involvement
G flooding
H overfishing
I worker support

Questions 32–34
Choose the correct letter, A, B, C or D.
Write the correct letter in boxes 32–34 on your answer sheet.

32 The main idea of the third paragraph is that environmental damage
A requires political action if it is to be stopped.
B is the result of ignorance on the part of the public.
C could be prevented by the action of ordinary people.
D can only be stopped by educating business leaders.

33 In the fourth paragraph, the writer describes ways in which the public can
A reduce their own individual impact on the environment.
B learn more about the impact of business on the environment.
C raise awareness of the effects of specific environmental disasters.
D influence the environmental policies of businesses and governments.

34 What pressure was exerted by big business in the case of the disease BSE?
A Meat packers stopped supplying hamburgers to fast-food chains.
B A fast-food company forced their meat suppliers to follow the law.
C Meat packers persuaded the government to reduce their expenses.
D A fast-food company encouraged the government to introduce legislation.

Questions 35–39
Do the following statements agree with the claims of the writer in Reading Passage 3?
In boxes 35–39 on your answer sheet, write
YES if the statement agrees with the claims of the writer
NO if the statement contradicts the claims of the writer
NOT GIVEN if it is impossible to say what the writer thinks about this

35 The public should be prepared to fund good environmental practices.
36 There is a contrast between the moral principles of different businesses.
37 It is important to make a clear distinction between acceptable and unacceptable behaviour.
38 The public have successfully influenced businesses in the past.
39 In the future, businesses will show more concern for the environment.

Question 40
Choose the correct letter, A, B, C or D.
Write the correct letter in box 40 on your answer sheet.

40 What would be the best subheading for this passage?
A Will the world survive the threat caused by big businesses?
B How can big businesses be encouraged to be less driven by profit?
C What environmental dangers are caused by the greed of businesses?
D Are big businesses to blame for the damage they cause the environment?"""

    p3_qs = [
        matching(27, 0, "appear to have no ________ .", q27_31_opts, R_KEYS[27]),
        matching(28, 1, "Lack of ________ by governments", q27_31_opts, R_KEYS[28]),
        matching(29, 2, "and lack of public ________", q27_31_opts, R_KEYS[29]),
        matching(30, 3, "environmental problems such as ________", q27_31_opts, R_KEYS[30]),
        matching(31, 4, "or the destruction of ________ .", q27_31_opts, R_KEYS[31]),
        *[mcq(num, 5 + idx, stem, option_list(opts), R_KEYS[num]) for idx, (num, stem, opts) in enumerate(q32_34_specs)],
        ynng(35, 8, "The public should be prepared to fund good environmental practices.", R_KEYS[35]),
        ynng(36, 9, "There is a contrast between the moral principles of different businesses.", R_KEYS[36]),
        ynng(37, 10, "It is important to make a clear distinction between acceptable and unacceptable behaviour.", R_KEYS[37]),
        ynng(38, 11, "The public have successfully influenced businesses in the past.", R_KEYS[38]),
        ynng(39, 12, "In the future, businesses will show more concern for the environment.", R_KEYS[39]),
        mcq(40, 13, "What would be the best subheading for this passage?", q40_opts, R_KEYS[40]),
    ]

    test = build_reading_test(
        54, 15, 4,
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

The chart below shows what Anthropology graduates from one university did after finishing their undergraduate degree course. The table shows the salaries of the anthropologists in work after five years.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

In some cultures, children are often told that they can achieve anything if they try hard enough.

What are the advantages and disadvantages of giving children this message?

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(54, 15, 4, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        54, 15, 4,
        part1_topic="Jewellery",
        part1_questions=[
            "How often do you wear jewellery? [Why/Why not?]",
            "What type of jewellery do you like best? [Why/Why not?]",
            "When do people like to give jewellery in your country? [Why?]",
            "Have you ever given jewellery to someone as a gift? [Why/Why not?]",
        ],
        part2_stem="""Describe an interesting TV programme you watched about a science topic.

You should say:
• what science topic this TV programme was about
• when you saw this TV programme
• what you learnt from this TV programme about a science topic
and explain why you found this TV programme interesting.""",
        part3_groups=[
            ("Science and the public", [
                "How interested are most people in your country in science?",
                "Why do you think children today might be better at science than their parents?",
                "How do you suggest the public can learn more about scientific developments?",
            ]),
            ("Scientific discoveries", [
                "What do you think are the most important scientific discoveries in the last 100 years?",
                "Do you agree or disagree that there are no more major scientific discoveries left to make?",
                "Who should pay for scientific research – governments or private companies?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

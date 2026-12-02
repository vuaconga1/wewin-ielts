"""Builder for Cambridge IELTS 14 Test 4 -> test-50 (Listening, Reading, Writing, Speaking)."""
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

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_14_split" / "Cambridge_14_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "85",
    2: "roses",
    3: "trees",
    4: "stage",
    5: "speech",
    6: "support",
    7: "cabins",
    8: "C",
    9: "A",
    10: "B",
    11: "G",
    12: "D",
    13: "A",
    14: "E",
    15: "F",
    16: "B",
    17: "B",
    18: "D",
    19: "A",
    20: "D",
    21: "A",
    22: "C",
    23: "A",
    24: "B",
    25: "B",
    26: "F",
    27: "E",
    28: "C",
    29: "B",
    30: "G",
    31: "spring",
    32: "tools",
    33: "maps",
    34: "heavy",
    35: "marble",
    36: "light",
    37: "camera(s)",
    38: "medical",
    39: "eyes",
    40: "wine",
}

R_KEYS: dict[int, str] = {
    1: "four / 4",
    2: "young",
    3: "food",
    4: "light",
    5: "aggressively",
    6: "location",
    7: "neurons",
    8: "chemicals",
    9: "FALSE",
    10: "TRUE",
    11: "FALSE",
    12: "NOT GIVEN",
    13: "TRUE",
    14: "B",
    15: "E",
    16: "C",
    17: "A",
    18: "TRUE",
    19: "TRUE",
    20: "NOT GIVEN",
    21: "FALSE",
    22: "NOT GIVEN",
    23: "B",
    24: "D",
    25: "B",
    26: "E",
    27: "FALSE",
    28: "NOT GIVEN",
    29: "FALSE",
    30: "TRUE",
    31: "FALSE",
    32: "TRUE",
    33: "NOT GIVEN",
    34: "large",
    35: "microplastic",
    36: "populations",
    37: "concentrations",
    38: "predators",
    39: "disasters",
    40: "A",
}


def build_listening() -> dict[str, Any]:
    q8_10_opts = option_list([
        ("A", "included in cost of hiring room"),
        ("B", "available at extra charge"),
        ("C", "not available"),
    ])

    s1_content = f"""Questions 1–7
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]Enquiry about booking hotel room for event[[/ntitle]]

*Example*
Andrew is the *Events* Manager

**Rooms**
Adelphi Room
[[b0]]number of people who can sit down to eat: 1 {G}
[[b0]]has a gallery suitable for musicians
[[b0]]can go out and see the 2 {G} in pots on the terrace
[[b0]]terrace has a view of a group of 3 {G}
Carlton Room
[[b0]]number of people who can sit down to eat: 110
[[b0]]has a 4 {G}
[[b0]]view of the lake

**Options**
Master of Ceremonies:
[[b0]]can give a 5 {G} while people are eating
[[b0]]will provide 6 {G} if there are any problems
Accommodation:
[[b0]]in hotel rooms or 7 {G}
[[/box]]

Questions 8–10
What is said about using each of the following hotel facilities?
Choose THREE answers from the box and write the correct letter, A, B or C, next to Questions 8–10.

Availability
A included in cost of hiring room
B available at extra charge
C not available

Hotel facilities
8 outdoor swimming pool
9 gym
10 tennis courts"""

    s1_qs = [
        gap(1, 0, "number of people who can sit down to eat: ________", L_KEYS[1], ["85", "eighty-five", "eighty five"]),
        gap(2, 1, "can go out and see the ________ in pots on the terrace", L_KEYS[2]),
        gap(3, 2, "terrace has a view of a group of ________", L_KEYS[3]),
        gap(4, 3, "has a ________", L_KEYS[4]),
        gap(5, 4, "can give a ________ while people are eating", L_KEYS[5]),
        gap(6, 5, "will provide ________ if there are any problems", L_KEYS[6]),
        gap(7, 6, "in hotel rooms or ________", L_KEYS[7]),
        matching(8, 7, "outdoor swimming pool", q8_10_opts, L_KEYS[8]),
        matching(9, 8, "gym", q8_10_opts, L_KEYS[9]),
        matching(10, 9, "tennis courts", q8_10_opts, L_KEYS[10]),
    ]

    q11_16_opts = option_list([
        ("A", "all downhill"),
        ("B", "suitable for beginners"),
        ("C", "only in good weather"),
        ("D", "food included"),
        ("E", "no charge"),
        ("F", "swimming possible"),
        ("G", "fully booked today"),
        ("H", "transport not included"),
    ])
    q17_18_opts = option_list([
        ("A", "You pay extra for drinks."),
        ("B", "You must book it in advance."),
        ("C", "You get a reduction if you buy two tickets."),
        ("D", "You can meet the performers."),
        ("E", "You can take part in the show."),
    ])
    q19_20_opts = option_list([
        ("A", "Visitors can dance after the meal."),
        ("B", "There is a choice of food."),
        ("C", "Visitors wear historical costume."),
        ("D", "Knives and forks are not used."),
        ("E", "The entertainment includes horse races."),
    ])

    s2_content = """Questions 11–16
What information does the speaker give about each of the following excursions?
Choose SIX answers from the box and write the correct letter, A–H, next to Questions 11–16.

Information
A all downhill
B suitable for beginners
C only in good weather
D food included
E no charge
F swimming possible
G fully booked today
H transport not included

Excursions
11 dolphin watching
12 forest walk
13 cycle trip
14 local craft tour
15 observatory trip
16 horse riding

Questions 17 and 18
Choose TWO letters, A–E.
Which TWO things does the speaker say about the attraction called *Musical Favourites*?
A You pay extra for drinks.
B You must book it in advance.
C You get a reduction if you buy two tickets.
D You can meet the performers.
E You can take part in the show.

Questions 19 and 20
Choose TWO letters, A–E.
Which TWO things does the speaker say about the *Castle Feast*?
A Visitors can dance after the meal.
B There is a choice of food.
C Visitors wear historical costume.
D Knives and forks are not used.
E The entertainment includes horse races."""

    s2_qs = [
        matching(11, 0, "dolphin watching", q11_16_opts, L_KEYS[11]),
        matching(12, 1, "forest walk", q11_16_opts, L_KEYS[12]),
        matching(13, 2, "cycle trip", q11_16_opts, L_KEYS[13]),
        matching(14, 3, "local craft tour", q11_16_opts, L_KEYS[14]),
        matching(15, 4, "observatory trip", q11_16_opts, L_KEYS[15]),
        matching(16, 5, "horse riding", q11_16_opts, L_KEYS[16]),
        *choose_two(17, 6, "Which TWO things does the speaker say about the attraction called Musical Favourites?", q17_18_opts, L_KEYS[17], L_KEYS[18]),
        *choose_two(19, 8, "Which TWO things does the speaker say about the Castle Feast?", q19_20_opts, L_KEYS[19], L_KEYS[20]),
    ]

    q21_25_specs = [
        (21, "What does Trevor find interesting about the purpose of children's literature?", [
            ("A", "the fact that authors may not realise what values they're teaching"),
            ("B", "the fact that literature can be entertaining and educational at the same time"),
            ("C", "the fact that adults expect children to imitate characters in literature"),
        ]),
        (22, "Trevor says the module about the purpose of children's literature made him", [
            ("A", "analyse some of the stories that his niece reads."),
            ("B", "wonder how far popularity reflects good quality."),
            ("C", "decide to start writing some children's stories."),
        ]),
        (23, "Stephanie is interested in the Pictures module because", [
            ("A", "she intends to become an illustrator."),
            ("B", "she can remember beautiful illustrations from her childhood."),
            ("C", "she believes illustrations are more important than words."),
        ]),
        (24, "Trevor and Stephanie agree that comics", [
            ("A", "are inferior to books."),
            ("B", "have the potential for being useful."),
            ("C", "discourage children from using their imagination."),
        ]),
        (25, "With regard to books aimed at only boys or only girls, Trevor was surprised", [
            ("A", "how long the distinction had gone unquestioned."),
            ("B", "how few books were aimed at both girls and boys."),
            ("C", "how many children enjoyed books intended for the opposite sex."),
        ]),
    ]
    q26_30_opts = option_list([
        ("A", "translated into many other languages"),
        ("B", "hard to read"),
        ("C", "inspired a work in a different area of art"),
        ("D", "more popular than the author's other works"),
        ("E", "original title refers to another book"),
        ("F", "started a new genre"),
        ("G", "unlikely topic"),
    ])

    s3_content = """Questions 21–25
Choose the correct letter, A, B or C.

21 What does Trevor find interesting about the purpose of children's literature?
A the fact that authors may not realise what values they're teaching
B the fact that literature can be entertaining and educational at the same time
C the fact that adults expect children to imitate characters in literature

22 Trevor says the module about the purpose of children's literature made him
A analyse some of the stories that his niece reads.
B wonder how far popularity reflects good quality.
C decide to start writing some children's stories.

23 Stephanie is interested in the Pictures module because
A she intends to become an illustrator.
B she can remember beautiful illustrations from her childhood.
C she believes illustrations are more important than words.

24 Trevor and Stephanie agree that comics
A are inferior to books.
B have the potential for being useful.
C discourage children from using their imagination.

25 With regard to books aimed at only boys or only girls, Trevor was surprised
A how long the distinction had gone unquestioned.
B how few books were aimed at both girls and boys.
C how many children enjoyed books intended for the opposite sex.

Questions 26–30
What comment is made about each of these stories?
Choose FIVE answers from the box and write the correct letter, A–G, next to Questions 26–30.

Comments
A translated into many other languages
B hard to read
C inspired a work in a different area of art
D more popular than the author's other works
E original title refers to another book
F started a new genre
G unlikely topic

Stories
26 Perrault's fairy tales
27 *The Swiss Family Robinson*
28 *The Nutcracker and The Mouse King*
29 *The Lord of the Rings*
30 *War Horse*"""

    s3_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q21_25_specs)
    ] + [
        matching(26, 5, "Perrault's fairy tales", q26_30_opts, L_KEYS[26]),
        matching(27, 6, "The Swiss Family Robinson", q26_30_opts, L_KEYS[27]),
        matching(28, 7, "The Nutcracker and The Mouse King", q26_30_opts, L_KEYS[28]),
        matching(29, 8, "The Lord of the Rings", q26_30_opts, L_KEYS[29]),
        matching(30, 9, "War Horse", q26_30_opts, L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
[[ntitle]]The hunt for sunken settlements and ancient shipwrecks[[/ntitle]]

ATLIT-YAM
[[b0]]was a village on coast of eastern Mediterranean
[[b0]]thrived until about 7,000 BC
[[b0]]stone homes had a courtyard
[[b0]]had a semicircle of large stones round a 31 {G}
[[b0]]cause of destruction unknown – now under the sea
[[b0]]biggest settlement from the prehistoric period found on the seabed
[[b0]]research carried out into structures, 32 {G} and human remains

TRADITIONAL AUTONOMOUS UNDERWATER VEHICLES (AUVs)
[[b0]]used in the oil industry, e.g. to make 33 {G}
[[b0]]problems: they were expensive and 34 {G}

LATEST AUVs
[[b0]]much easier to use, relatively cheap, sophisticated
Tests:
[[b0]]Marzamemi, Sicily: found ancient Roman ships carrying architectural elements made of 35 {G}
Underwater internet:
[[b0]]36 {G} is used for short distance communication, acoustic waves for long distance
[[b0]]plans for communication with researchers by satellite
[[b0]]AUV can send data to another AUV that has better 37 {G} , for example
Planned research in Gulf of Baratti:
[[b0]]to find out more about wrecks of ancient Roman ships, including
[[b1]]– one carrying 38 {G} supplies; tablets may have been used for cleaning the 39 {G}
[[b1]]– others carrying containers of olive oil or 40 {G}
[[/box]]"""

    s4_qs = [
        gap(31, 0, "had a semicircle of large stones round a ________", L_KEYS[31]),
        gap(32, 1, "research carried out into structures, ________ and human remains", L_KEYS[32]),
        gap(33, 2, "used in the oil industry, e.g. to make ________", L_KEYS[33]),
        gap(34, 3, "problems: they were expensive and ________", L_KEYS[34]),
        gap(35, 4, "carrying architectural elements made of ________", L_KEYS[35]),
        gap(36, 5, "________ is used for short distance communication, acoustic waves for long distance", L_KEYS[36]),
        gap(37, 6, "AUV can send data to another AUV that has better ________ , for example", L_KEYS[37], ["camera", "cameras"]),
        gap(38, 7, "one carrying ________ supplies", L_KEYS[38]),
        gap(39, 8, "tablets may have been used for cleaning the ________", L_KEYS[39]),
        gap(40, 9, "others carrying containers of olive oil or ________", L_KEYS[40]),
    ]

    test = build_listening_test(
        50, 14, 4,
        [
            {"title": "Section 1", "content": s1_content, "questions": s1_qs},
            {"title": "Section 2", "content": s2_content, "questions": s2_qs},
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
        re.compile(r"^\d{1,3}$"),
    ]

    p1_text = build_clean_passage(
        pages, [76, 77],
        para_starts=[
            "The secret of staying young",
            "Pheidole dentata",
            "Such age-defying feats",
            "In the lab,",
            "Giraldo watched how",
            "Then Giraldo compared",
            "'This is the first time",
            "Also, if the ants",
            "'It will be important",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("2 dentata", "*P. dentata*"),
            ("P dentata", "*P. dentata*"),
            ("P. dentata", "*P. dentata*"),
            ("Pheidole dentata", "*Pheidole dentata*"),
            ("Proceedings of the Royal Society B", "*Proceedings of the Royal Society B*"),
            ("don 't", "don't"),
        ],
    )

    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–8
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answer in boxes 1–8 on your answer sheet.

[[box]]
[[ntitle]]Ysabel Giraldo's research[[/ntitle]]

Focused on a total of 1 {G} different age groups of ants, analysing

**Behaviour:**
[[b0]]how well ants looked after their 2 {G}
[[b0]]their ability to locate 3 {G} using a scent trail
[[b0]]the effect that 4 {G} had on them
[[b0]]how 5 {G} they attacked prey

**Brains:**
[[b0]]comparison between age and the 6 {G} of dying cells in the brains of ants
[[b0]]condition of synaptic complexes (areas in which 7 {G} meet) in the brain's 'mushroom bodies'
[[b0]]level of two 8 {G} in the brain associated with ageing
[[/box]]

Questions 9–13
Do the following statements agree with the information given in Reading Passage 1?
In boxes 9–13 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

9 *Pheidole dentata* ants are the only known animals which remain active for almost their whole lives.
10 Ysabel Giraldo was the first person to study *Pheidole dentata* ants using precise data about the insects' ages.
11 The ants in Giraldo's experiments behaved as she had predicted that they would.
12 The recent studies of bees used different methods of measuring age-related decline.
13 *Pheidole dentata* ants kept in laboratory conditions tend to live longer lives."""

    p1_qs = [
        gap(1, 0, "Focused on a total of ________ different age groups of ants", R_KEYS[1], ["four", "4"]),
        gap(2, 1, "how well ants looked after their ________", R_KEYS[2]),
        gap(3, 2, "their ability to locate ________ using a scent trail", R_KEYS[3]),
        gap(4, 3, "the effect that ________ had on them", R_KEYS[4]),
        gap(5, 4, "how ________ they attacked prey", R_KEYS[5]),
        gap(6, 5, "comparison between age and the ________ of dying cells in the brains of ants", R_KEYS[6]),
        gap(7, 6, "areas in which ________ meet in the brain's 'mushroom bodies'", R_KEYS[7]),
        gap(8, 7, "level of two ________ in the brain associated with ageing", R_KEYS[8]),
        tfng(9, 8, "Pheidole dentata ants are the only known animals which remain active for almost their whole lives.", R_KEYS[9]),
        tfng(10, 9, "Ysabel Giraldo was the first person to study Pheidole dentata ants using precise data about the insects' ages.", R_KEYS[10]),
        tfng(11, 10, "The ants in Giraldo's experiments behaved as she had predicted that they would.", R_KEYS[11]),
        tfng(12, 11, "The recent studies of bees used different methods of measuring age-related decline.", R_KEYS[12]),
        tfng(13, 12, "Pheidole dentata ants kept in laboratory conditions tend to live longer lives.", R_KEYS[13]),
    ]

    p2_raw = build_clean_passage(
        pages, [80, 81],
        para_starts=[
            "Why zoos are good",
            "Scientist David Hone",
            "In my view,",
            "Firstly, zoos aid",
            "Zoos also provide",
            "In addition to this,",
            "Zoos also play",
            "In conclusion, considering",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-F]$")],
    )
    p2_markers = {
        "In my view,": "A",
        "Firstly, zoos aid": "B",
        "Zoos also provide": "C",
        "In addition to this,": "D",
        "Zoos also play": "E",
        "In conclusion, considering": "F",
    }
    p2_paras = []
    for para in p2_raw.split("\n\n"):
        lbl = next((v for k, v in p2_markers.items() if para.startswith(k)), None)
        p2_paras.append(f"{lbl} {para}" if lbl else para)
    p2_text = "\n\n".join(p2_paras)

    p2_para_opts = section_options("ABCDEF", "Paragraph ")
    q23_24_opts = option_list([
        ("A", "Some take part in television documentaries about animals."),
        ("B", "Some travel to overseas locations to join teams in zoos."),
        ("C", "Some get experience with species in the wild before taking up zoo jobs."),
        ("D", "Some teach people who are involved with conservation projects."),
        ("E", "Some specialise in caring for species which are under threat."),
    ])
    q25_26_opts = option_list([
        ("A", "They can help children overcome their fears of wild animals."),
        ("B", "They can increase public awareness of environmental issues."),
        ("C", "They can provide employment for a range of professional people."),
        ("D", "They can generate income to support wildlife conservation projects."),
        ("E", "They can raise animals which can later be released into the wild."),
    ])

    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–17
Reading Passage 2 has six paragraphs, A–F.
Which paragraph contains the following information?
Write the correct letter, A–F, in boxes 14–17 on your answer sheet.

14 a reference to how quickly animal species can die out
15 reasons why it is preferable to study animals in captivity rather than in the wild
16 mention of two ways of learning about animals other than visiting them in zoos
17 reasons why animals in zoos may be healthier than those in the wild

Questions 18–22
Do the following statements agree with the information given in Reading Passage 2?
In boxes 18–22 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

18 An animal is likely to live longer in a zoo than in the wild.
19 There are some species in zoos which can no longer be found in the wild.
20 Improvements in the quality of TV wildlife documentaries have resulted in increased numbers of zoo visitors.
21 Zoos have always excelled at transmitting information about animals to the public.
22 Studying animals in zoos is less stressful for the animals than studying them in the wild.

Questions 23 and 24
Choose TWO letters, A–E.
Write the correct letters in boxes 23 and 24 on your answer sheet.
Which TWO of the following are stated about zoo staff in the text?
A Some take part in television documentaries about animals.
B Some travel to overseas locations to join teams in zoos.
C Some get experience with species in the wild before taking up zoo jobs.
D Some teach people who are involved with conservation projects.
E Some specialise in caring for species which are under threat.

Questions 25 and 26
Choose TWO letters, A–E.
Write the correct letters in boxes 25 and 26 on your answer sheet.
Which TWO of these beliefs about zoos does the writer mention in the text?
A They can help children overcome their fears of wild animals.
B They can increase public awareness of environmental issues.
C They can provide employment for a range of professional people.
D They can generate income to support wildlife conservation projects.
E They can raise animals which can later be released into the wild."""

    p2_qs = [
        matching(14, 0, "a reference to how quickly animal species can die out", p2_para_opts, R_KEYS[14]),
        matching(15, 1, "reasons why it is preferable to study animals in captivity rather than in the wild", p2_para_opts, R_KEYS[15]),
        matching(16, 2, "mention of two ways of learning about animals other than visiting them in zoos", p2_para_opts, R_KEYS[16]),
        matching(17, 3, "reasons why animals in zoos may be healthier than those in the wild", p2_para_opts, R_KEYS[17]),
        tfng(18, 4, "An animal is likely to live longer in a zoo than in the wild.", R_KEYS[18]),
        tfng(19, 5, "There are some species in zoos which can no longer be found in the wild.", R_KEYS[19]),
        tfng(20, 6, "Improvements in the quality of TV wildlife documentaries have resulted in increased numbers of zoo visitors.", R_KEYS[20]),
        tfng(21, 7, "Zoos have always excelled at transmitting information about animals to the public.", R_KEYS[21]),
        tfng(22, 8, "Studying animals in zoos is less stressful for the animals than studying them in the wild.", R_KEYS[22]),
        *choose_two(23, 9, "Which TWO of the following are stated about zoo staff in the text?", q23_24_opts, R_KEYS[23], R_KEYS[24]),
        *choose_two(25, 11, "Which TWO of these beliefs about zoos does the writer mention in the text?", q25_26_opts, R_KEYS[25], R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [84, 85],
        para_starts=[
            "Chelsea Rochman,",
            "Rochman is a member",
            "Often, Rochman says,",
            "Rochman and her colleagues",
            "In 83 percent",
            "Strikingly, Rochman says,",
            "While mussels may",
            "Within the studies",
            "But a lot of ocean",
            "There are also,",
            "'We need to be asking",
            "Asking the right questions",
            "'I think clearing up",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("wasn 't", "wasn't"),
            ("don 't", "don't"),
            ("Ecology", "*Ecology*"),
            ("ocean debris is bothersome", "ocean debris *is* bothersome"),
            ("slow-moving", "slow-moving"),
        ],
    )

    q40_opts = option_list([
        ("A", "Assessing the threat of marine debris"),
        ("B", "Marine debris: who is to blame?"),
        ("C", "A new solution to the problem of marine debris"),
        ("D", "Marine debris: the need for international action"),
    ])

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_text}

Questions 27–33
Do the following statements agree with the information given in Reading Passage 3?
In boxes 27–33 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

27 Rochman and her colleagues were the first people to research the problem of marine debris.
28 The creatures most in danger from ocean trash are certain seabirds.
29 The studies Rochman has reviewed have already proved that populations of some birds will soon become extinct.
30 Rochman analysed papers on the different kinds of danger caused by ocean trash.
31 Most of the research analysed by Rochman and her colleagues was badly designed.
32 One study examined by Rochman was expecting to find that mussels were harmed by eating plastic.
33 Some mussels choose to eat plastic in preference to their natural diet.

Questions 34–39
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 34–39 on your answer sheet.

[[box]]
[[ntitle]]Findings related to marine debris[[/ntitle]]

**Studies of marine debris found the biggest threats were**
[[b0]]plastic (not metal or wood)
[[b0]]bits of debris that were 34 {G} (harmful to animals)
There was little research into 35 {G} e.g. from synthetic fibres.

**Drawbacks of the studies examined**
[[b0]]most of them focused on individual animals, not entire 36 {G}
[[b0]]the 37 {G} of plastic used in the lab did not always reflect those in the ocean
[[b0]]there was insufficient information on
[[b1]]– numbers of animals which could be affected
[[b1]]– the impact of a reduction in numbers on the 38 {G} of that species
[[b1]]– the impact on the ecosystem
Rochman says more information is needed on the possible impact of future 39 {G} (e.g. involving oil).
[[/box]]

Question 40
Choose the correct letter, A, B, C or D.
Write the correct letter in box 40 on your answer sheet.

40 What would be the best title for this passage?
A Assessing the threat of marine debris
B Marine debris: who is to blame?
C A new solution to the problem of marine debris
D Marine debris: the need for international action"""

    p3_qs = [
        tfng(27, 0, "Rochman and her colleagues were the first people to research the problem of marine debris.", R_KEYS[27]),
        tfng(28, 1, "The creatures most in danger from ocean trash are certain seabirds.", R_KEYS[28]),
        tfng(29, 2, "The studies Rochman has reviewed have already proved that populations of some birds will soon become extinct.", R_KEYS[29]),
        tfng(30, 3, "Rochman analysed papers on the different kinds of danger caused by ocean trash.", R_KEYS[30]),
        tfng(31, 4, "Most of the research analysed by Rochman and her colleagues was badly designed.", R_KEYS[31]),
        tfng(32, 5, "One study examined by Rochman was expecting to find that mussels were harmed by eating plastic.", R_KEYS[32]),
        tfng(33, 6, "Some mussels choose to eat plastic in preference to their natural diet.", R_KEYS[33]),
        gap(34, 7, "bits of debris that were ________ (harmful to animals)", R_KEYS[34]),
        gap(35, 8, "There was little research into ________ e.g. from synthetic fibres.", R_KEYS[35]),
        gap(36, 9, "most of them focused on individual animals, not entire ________", R_KEYS[36]),
        gap(37, 10, "the ________ of plastic used in the lab did not always reflect those in the ocean", R_KEYS[37]),
        gap(38, 11, "the impact of a reduction in numbers on the ________ of that species", R_KEYS[38]),
        gap(39, 12, "more information is needed on the possible impact of future ________ (e.g. involving oil).", R_KEYS[39]),
        mcq(40, 13, "What would be the best title for this passage?", q40_opts, R_KEYS[40]),
    ]

    test = build_reading_test(
        50, 14, 4,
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

The plans below show a public park when it first opened in 1920 and the same park today.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

Nowadays many people choose to be self-employed, rather than to work for a company or organisation.

Why might this be the case?

What could be the disadvantages of being self-employed?

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(50, 14, 4, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        50, 14, 4,
        part1_topic="Your neighbourhood",
        part1_questions=[
            "Do you like the neighbourhood you live in? [Why/Why not?]",
            "What do you do in your neighbourhood in your free time? [Why/Why not?]",
            "What new things would you like to have in your neighbourhood? [Why/Why not?]",
            "Would you like to live in another neighbourhood in your town or city? [Why/Why not?]",
        ],
        part2_stem="""Describe a website you have bought something from.

You should say:
• what the website is
• what you bought from this website
• how satisfied you were with what you bought
and explain what you liked and disliked about using this website.""",
        part3_groups=[
            ("Shopping online", [
                "What kinds of things do people in your country often buy from online shops?",
                "Why has online shopping become so popular in many countries?",
                "What are some possible disadvantages of buying things from online shops?",
            ]),
            ("Online retail businesses", [
                "Do you agree that the prices of all goods should be lower on internet shopping sites than in shops?",
                "Will large shopping malls continue to be popular, despite the growth of internet shopping?",
                "Do you think that some businesses (e.g. banks and travel agents) will only operate online in the future?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

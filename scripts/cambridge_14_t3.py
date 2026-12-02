"""Builder for Cambridge IELTS 14 Test 3 -> test-49 (Listening, Reading, Writing, Speaking)."""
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
    option_list,
    section_options,
    verify_lr_integrity,
    ynng,
)

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_14_split" / "Cambridge_14_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "Tesla",
    2: "microphone",
    3: "exhibition",
    4: "wifi",
    5: "45",
    6: "135",
    7: "pool",
    8: "airport",
    9: "sea",
    10: "clubs",
    11: "A",
    12: "E",
    13: "B",
    14: "E",
    15: "F",
    16: "A",
    17: "E",
    18: "G",
    19: "D",
    20: "C",
    21: "50",
    22: "regional",
    23: "carnival",
    24: "drummer",
    25: "film",
    26: "parade",
    27: "D",
    28: "B",
    29: "E",
    30: "F",
    31: "violin",
    32: "energy",
    33: "complex",
    34: "opera",
    35: "disturbing",
    36: "clarinet",
    37: "diversity",
    38: "physics",
    39: "dance",
    40: "Olympics",
}

R_KEYS: dict[int, str] = {
    1: "B",
    2: "A",
    3: "D",
    4: "NOT GIVEN",
    5: "NO",
    6: "YES",
    7: "B",
    8: "C",
    9: "B",
    10: "A",
    11: "A",
    12: "C",
    13: "A",
    14: "C",
    15: "H",
    16: "A",
    17: "F",
    18: "I",
    19: "B",
    20: "E",
    21: "B",
    22: "C",
    23: "ecology",
    24: "prey",
    25: "habitats",
    26: "antibiotics",
    27: "B",
    28: "G",
    29: "F",
    30: "E",
    31: "C",
    32: "NO",
    33: "YES",
    34: "NOT GIVEN",
    35: "NO",
    36: "YES",
    37: "encouraging",
    38: "desire",
    39: "autonomy",
    40: "targeted",
}


def build_listening() -> dict[str, Any]:
    s1_content = f"""Questions 1–10
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]Flanders Conference Hotel[[/ntitle]]

*Example*
Customer Services Manager: *Angela*

Date available
[[b0]]weekend beginning February 4th

Conference facilities
[[b0]]the 1 {G} room for talks
(projector and 2 {G} available)
[[b0]]area for coffee and an 3 {G}
[[b0]]free 4 {G} throughout
[[b0]]a standard buffet lunch costs $ 5 {G} per head

Accommodation
[[b0]]Rooms will cost $ 6 {G} including breakfast.

Other facilities
[[b0]]The hotel also has a spa and rooftop 7 {G} .
[[b0]]There's a free shuttle service to the 8 {G} .

Location
[[b0]]Wilby Street (quite near the 9 {G} )
[[b0]]near to restaurants and many 10 {G}
[[/box]]"""

    s1_qs = [
        gap(1, 0, "the ________ room for talks", L_KEYS[1]),
        gap(2, 1, "projector and ________ available", L_KEYS[2]),
        gap(3, 2, "area for coffee and an ________", L_KEYS[3]),
        gap(4, 3, "free ________ throughout", L_KEYS[4], ["wifi", "wi-fi"]),
        gap(5, 4, "a standard buffet lunch costs $ ________ per head", L_KEYS[5], ["45", "forty-five", "forty five"]),
        gap(6, 5, "Rooms will cost $ ________ including breakfast.", L_KEYS[6], ["135"]),
        gap(7, 6, "The hotel also has a spa and rooftop ________ .", L_KEYS[7]),
        gap(8, 7, "There's a free shuttle service to the ________ .", L_KEYS[8]),
        gap(9, 8, "Wilby Street (quite near the ________ )", L_KEYS[9]),
        gap(10, 9, "near to restaurants and many ________", L_KEYS[10]),
    ]

    q11_12_opts = option_list([
        ("A", "decorating"),
        ("B", "cleaning"),
        ("C", "delivering meals"),
        ("D", "shopping"),
        ("E", "childcare"),
    ])
    q13_14_opts = option_list([
        ("A", "learning how to be part of a team"),
        ("B", "having a sense of purpose"),
        ("C", "realising how lucky they are"),
        ("D", "improved ability at time management"),
        ("E", "boosting their employment prospects"),
    ])
    q15_20_opts = option_list([
        ("A", "overcome physical difficulties"),
        ("B", "rediscover skills not used for a long time"),
        ("C", "improve their communication skills"),
        ("D", "solve problems independently"),
        ("E", "escape isolation"),
        ("F", "remember past times"),
        ("G", "start a new hobby"),
    ])

    s2_content = """Questions 11 and 12
Choose TWO letters, A–E.
Which TWO activities that volunteers do are mentioned?
A decorating
B cleaning
C delivering meals
D shopping
E childcare

Questions 13 and 14
Choose TWO letters, A–E.
Which TWO ways that volunteers can benefit from volunteering are mentioned?
A learning how to be part of a team
B having a sense of purpose
C realising how lucky they are
D improved ability at time management
E boosting their employment prospects

Questions 15–20
What has each of the following volunteers helped someone to do?
Choose SIX answers from the box and write the correct letter, A–G, next to Questions 15–20.

What volunteers have helped people to do
A overcome physical difficulties
B rediscover skills not used for a long time
C improve their communication skills
D solve problems independently
E escape isolation
F remember past times
G start a new hobby

Volunteers
15 Habib
16 Consuela
17 Minh
18 Tanya
19 Alexei
20 Juba"""

    s2_qs = [
        *choose_two(11, 0, "Which TWO activities that volunteers do are mentioned?", q11_12_opts, L_KEYS[11], L_KEYS[12]),
        *choose_two(13, 2, "Which TWO ways that volunteers can benefit from volunteering are mentioned?", q13_14_opts, L_KEYS[13], L_KEYS[14]),
        matching(15, 4, "Habib", q15_20_opts, L_KEYS[15]),
        matching(16, 5, "Consuela", q15_20_opts, L_KEYS[16]),
        matching(17, 6, "Minh", q15_20_opts, L_KEYS[17]),
        matching(18, 7, "Tanya", q15_20_opts, L_KEYS[18]),
        matching(19, 8, "Alexei", q15_20_opts, L_KEYS[19]),
        matching(20, 9, "Juba", q15_20_opts, L_KEYS[20]),
    ]

    q27_30_opts = option_list([
        ("A", "makes a lot of mistakes in rehearsals"),
        ("B", "keeps making unhelpful suggestions"),
        ("C", "has difficulty with rhythm"),
        ("D", "misses too many rehearsals"),
        ("E", "has a health problem"),
        ("F", "doesn't mix with other students"),
    ])

    s3_content = f"""Questions 21–26
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]Background on school marching band[[/ntitle]]

It consists of around 21 {G} students.
It is due to play in a 22 {G} band competition.
It has been invited to play in the town's 23 {G} .
They have listened to a talk by a 24 {G} .
Joe will discuss a 25 {G} with the band.
Joe hopes the band will attend a 26 {G} next month.
[[/box]]

Questions 27–30
What problem does Joe mention in connection with each of the following band members?
Choose FOUR answers from the box and write the correct letter, A–F, next to Questions 27–30.

Problems
A makes a lot of mistakes in rehearsals
B keeps making unhelpful suggestions
C has difficulty with rhythm
D misses too many rehearsals
E has a health problem
F doesn't mix with other students

Band members
27 flautist
28 trumpeter
29 trombonist
30 percussionist"""

    s3_qs = [
        gap(21, 0, "It consists of around ________ students.", L_KEYS[21], ["50", "fifty"]),
        gap(22, 1, "It is due to play in a ________ band competition.", L_KEYS[22]),
        gap(23, 2, "It has been invited to play in the town's ________ .", L_KEYS[23]),
        gap(24, 3, "They have listened to a talk by a ________ .", L_KEYS[24]),
        gap(25, 4, "Joe will discuss a ________ with the band.", L_KEYS[25]),
        gap(26, 5, "Joe hopes the band will attend a ________ next month.", L_KEYS[26]),
        matching(27, 6, "flautist", q27_30_opts, L_KEYS[27]),
        matching(28, 7, "trumpeter", q27_30_opts, L_KEYS[28]),
        matching(29, 8, "trombonist", q27_30_opts, L_KEYS[29]),
        matching(30, 9, "percussionist", q27_30_opts, L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]Concerts in university arts festival[[/ntitle]]

Concert 1
[[b0]]Australian composer: Liza Lim
[[b0]]studied piano and 31 {G} before turning to composition
[[b0]]performers and festivals around the world have given her a lot of commissions
[[b0]]compositions show a great deal of 32 {G} and are drawn from various cultural sources
[[b0]]her music is very expressive and also 33 {G}
[[b0]]festival will include her 34 {G} called *The Oresteia*
[[b0]]Lim described the sounds in *The Oresteia* as 35 {G}
[[b0]]British composers: Ralph Vaughan Williams, Frederick Delius

Concert 2
[[b0]]British composers: Benjamin Britten, Judith Weir
[[b0]]Australian composer: Ross Edwards
[[b0]]festival will include *The Tower of Remoteness*, inspired by nature
[[b0]]*The Tower of Remoteness* is performed by piano and 36 {G}
[[b0]]compositions include music for children
[[b0]]celebrates Australia's cultural 37 {G}

Concert 3
[[b0]]Australian composer: Carl Vine
[[b0]]played cornet then piano
[[b0]]studied 38 {G} before studying music
[[b0]]worked in Sydney as a pianist and composer
[[b0]]became well known as composer of music for 39 {G}
[[b0]]festival will include his music for the 1996 40 {G}
[[b0]]British composers: Edward Elgar, Thomas Adès
[[/box]]"""

    s4_qs = [
        gap(31, 0, "studied piano and ________ before turning to composition", L_KEYS[31]),
        gap(32, 1, "compositions show a great deal of ________ and are drawn from various cultural sources", L_KEYS[32]),
        gap(33, 2, "her music is very expressive and also ________", L_KEYS[33]),
        gap(34, 3, "festival will include her ________ called The Oresteia", L_KEYS[34]),
        gap(35, 4, "Lim described the sounds in The Oresteia as ________", L_KEYS[35]),
        gap(36, 5, "The Tower of Remoteness is performed by piano and ________", L_KEYS[36]),
        gap(37, 6, "celebrates Australia's cultural ________", L_KEYS[37]),
        gap(38, 7, "studied ________ before studying music", L_KEYS[38]),
        gap(39, 8, "became well known as composer of music for ________", L_KEYS[39]),
        gap(40, 9, "festival will include his music for the 1996 ________", L_KEYS[40]),
    ]

    test = build_listening_test(
        49, 14, 3,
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
        re.compile(r"^Passage\s+\d+\s+below"),
        re.compile(r"^\d{1,3}$"),
    ]

    p1_raw = build_clean_passage(
        pages, [53, 54],
        para_starts=[
            "The concept of intelligence",
            "Looked at in one way",
            "But why should we even",
            "First, implicit theories",
            "Second, the implicit theories",
            "Third, implicit theories",
            "Finally, understanding implicit",
            "I have suggested that",
            "The Hamiltonian view",
            "The Jeffersonian view",
            "The Jacksonian view",
            "Implicit theories of intelligence",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-J]$")],
        replacements=[("good offces", "good offices")],
    )
    p1_markers = {
        "Looked at in one way": "A",
        "First, implicit theories": "B",
        "Second, the implicit theories": "C",
        "Third, implicit theories": "D",
        "Finally, understanding implicit": "E",
        "I have suggested that": "F",
        "The Hamiltonian view": "G",
        "The Jeffersonian view": "H",
        "The Jacksonian view": "I",
        "Implicit theories of intelligence": "J",
    }
    p1_paras = []
    for para in p1_raw.split("\n\n"):
        lbl = next((v for k, v in p1_markers.items() if para.startswith(k)), None)
        p1_paras.append(f"{lbl} {para}" if lbl else para)
    p1_text = "\n\n".join(p1_paras)

    p1_sec_opts = section_options("ABCDEFGHIJ")
    theory_opts = option_list([
        ("A", "Hamiltonian"),
        ("B", "Jeffersonian"),
        ("C", "Jacksonian"),
    ])

    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–3
Reading Passage 1 has ten sections, A–J.
Which section contains the following information?
Write the correct letter, A–J, in boxes 1–3 on your answer sheet.

1 information about how non-scientists' assumptions about intelligence influence their behaviour towards others
2 a reference to lack of clarity over the definition of intelligence
3 the point that a researcher's implicit and explicit theories may be very different

Questions 4–6
Do the following statements agree with the claims of the writer in Reading Passage 1?
In boxes 4–6 on your answer sheet, write
YES if the statement agrees with the claims of the writer
NO if the statement contradicts the claims of the writer
NOT GIVEN if it is impossible to say what the writer thinks about this

4 Slow language development in children is likely to prove disappointing to their parents.
5 People's expectations of what children should gain from education are universal.
6 Scholars may discuss theories without fully understanding each other.

Questions 7–13
Look at the following statements (Questions 7–13) and the list of theories below.
Match each statement with the correct theory, A, B, or C.
Write the correct letter, A, B, or C, in boxes 7–13 on your answer sheet.
NB You may use any letter more than once.

7 It is desirable for the same possibilities to be open to everyone.
8 No section of society should have preferential treatment at the expense of another.
9 People should only gain benefits on the basis of what they actually achieve.
10 Variation in intelligence begins at birth.
11 The more intelligent people should be in positions of power.
12 Everyone can develop the same abilities.
13 People of low intelligence are likely to lead uncontrolled lives.

List of Theories
A Hamiltonian
B Jeffersonian
C Jacksonian"""

    p1_qs = [
        matching(1, 0, "information about how non-scientists' assumptions about intelligence influence their behaviour towards others", p1_sec_opts, R_KEYS[1]),
        matching(2, 1, "a reference to lack of clarity over the definition of intelligence", p1_sec_opts, R_KEYS[2]),
        matching(3, 2, "the point that a researcher's implicit and explicit theories may be very different", p1_sec_opts, R_KEYS[3]),
        ynng(4, 3, "Slow language development in children is likely to prove disappointing to their parents.", R_KEYS[4]),
        ynng(5, 4, "People's expectations of what children should gain from education are universal.", R_KEYS[5]),
        ynng(6, 5, "Scholars may discuss theories without fully understanding each other.", R_KEYS[6]),
        matching(7, 6, "It is desirable for the same possibilities to be open to everyone.", theory_opts, R_KEYS[7]),
        matching(8, 7, "No section of society should have preferential treatment at the expense of another.", theory_opts, R_KEYS[8]),
        matching(9, 8, "People should only gain benefits on the basis of what they actually achieve.", theory_opts, R_KEYS[9]),
        matching(10, 9, "Variation in intelligence begins at birth.", theory_opts, R_KEYS[10]),
        matching(11, 10, "The more intelligent people should be in positions of power.", theory_opts, R_KEYS[11]),
        matching(12, 11, "Everyone can develop the same abilities.", theory_opts, R_KEYS[12]),
        matching(13, 12, "People of low intelligence are likely to lead uncontrolled lives.", theory_opts, R_KEYS[13]),
    ]

    p2_raw = build_clean_passage(
        pages, [57, 58],
        para_starts=[
            "Saving bugs to find new drugs",
            "Zoologist Ross Piper",
            "More drugs than you might think",
            "Pharmaceutical science",
            "Laboratory-based drug discovery",
            "Insects are the undisputed",
            "From the tiny proportion",
            "Why is it that insects",
            "My colleagues and I",
            "Although natural history",
            "With every bit of wilderness",
        ],
        skip_patterns=skip_chrome + [re.compile(r"^[A-I]$")],
        replacements=[
            ("Polybia paulista", "*Polybia paulista*"),
            ("fauna and carcasses", "faeces and carcasses"),
        ],
    )
    p2_markers = {
        "More drugs than you might think": "A",
        "Pharmaceutical science": "B",
        "Laboratory-based drug discovery": "C",
        "Insects are the undisputed": "D",
        "From the tiny proportion": "E",
        "Why is it that insects": "F",
        "My colleagues and I": "G",
        "Although natural history": "H",
        "With every bit of wilderness": "I",
    }
    p2_paras = []
    for para in p2_raw.split("\n\n"):
        lbl = next((v for k, v in p2_markers.items() if para.startswith(k)), None)
        p2_paras.append(f"{lbl} {para}" if lbl else para)
    p2_text = "\n\n".join(p2_paras)

    p2_para_opts = section_options("ABCDEFGHI", "Paragraph ")
    q21_22_opts = option_list([
        ("A", "the huge number of individual insects in the world"),
        ("B", "the variety of substances insects have developed to protect themselves"),
        ("C", "the potential to extract and make use of insects' genetic codes"),
        ("D", "the similarities between different species of insect"),
        ("E", "the manageable size of most insects"),
    ])

    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–20
Reading Passage 2 has nine paragraphs, A–I.
Which paragraph contains the following information?
Write the correct letter, A–I, in boxes 14–20 on your answer sheet.

14 mention of factors driving a renewed interest in natural medicinal compounds
15 how recent technological advances have made insect research easier
16 examples of animals which use medicinal substances from nature
17 reasons why it is challenging to use insects in drug research
18 reference to how interest in drug research may benefit wildlife
19 a reason why nature-based medicines fell out of favour for a period
20 an example of an insect-derived medicine in use at the moment

Questions 21 and 22
Choose TWO letters, A–E.
Write the correct letters in boxes 21 and 22 on your answer sheet.
Which TWO of the following make insects interesting for drug research?
A the huge number of individual insects in the world
B the variety of substances insects have developed to protect themselves
C the potential to extract and make use of insects' genetic codes
D the similarities between different species of insect
E the manageable size of most insects

Questions 23–26
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 23–26 on your answer sheet.

Research at Aberystwyth University
Ross Piper and fellow zoologists at Aberystwyth University are using their expertise in 23 {G} when undertaking bioprospecting with insects. They are especially interested in the compounds that insects produce to overpower and preserve their 24 {G} . They are also interested in compounds which insects use to protect themselves from pathogenic bacteria and fungi found in their 25 {G} . Piper hopes that these substances will be useful in the development of drugs such as 26 {G} ."""

    p2_qs = [
        matching(14, 0, "mention of factors driving a renewed interest in natural medicinal compounds", p2_para_opts, R_KEYS[14]),
        matching(15, 1, "how recent technological advances have made insect research easier", p2_para_opts, R_KEYS[15]),
        matching(16, 2, "examples of animals which use medicinal substances from nature", p2_para_opts, R_KEYS[16]),
        matching(17, 3, "reasons why it is challenging to use insects in drug research", p2_para_opts, R_KEYS[17]),
        matching(18, 4, "reference to how interest in drug research may benefit wildlife", p2_para_opts, R_KEYS[18]),
        matching(19, 5, "a reason why nature-based medicines fell out of favour for a period", p2_para_opts, R_KEYS[19]),
        matching(20, 6, "an example of an insect-derived medicine in use at the moment", p2_para_opts, R_KEYS[20]),
        *choose_two(21, 7, "Which TWO of the following make insects interesting for drug research?", q21_22_opts, R_KEYS[21], R_KEYS[22]),
        gap(23, 9, "using their expertise in ________ when undertaking bioprospecting with insects", R_KEYS[23]),
        gap(24, 10, "overpower and preserve their ________ .", R_KEYS[24]),
        gap(25, 11, "pathogenic bacteria and fungi found in their ________ .", R_KEYS[25]),
        gap(26, 12, "useful in the development of drugs such as ________ .", R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [61, 62],
        para_starts=[
            "The power of play",
            "Virtually every child",
            "Yet, while experts",
            "Through play, children",
            "Full consensus on",
            "A majority of the contemporary",
            "Play is pleasurable:",
            "According to this view",
            "From the perspective of",
            "Critically, recent research",
            "Guided play takes two forms.",
            "Both free and guided",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("Ifa child", "If a child"),
            ("aspects ofa", "aspects of a"),
        ],
    )

    researcher_opts = option_list([
        ("A", "Elkind"),
        ("B", "Miller & Almon"),
        ("C", "Rubin et al."),
        ("D", "Stuart Brown"),
        ("E", "Pellegrini"),
        ("F", "Joan Goodman"),
        ("G", "Hirsch-Pasek et al."),
    ])

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_text}

Questions 27–31
Look at the following statements (Questions 27–31) and the list of researchers below.
Match each statement with the correct researcher, A–G.
Write the correct letter, A–G, in boxes 27–31 on your answer sheet.

27 Play can be divided into a number of separate categories.
28 Adults' intended goals affect how they play with children.
29 Combining work with play may be the best way for children to learn.
30 Certain elements of play are more significant than others.
31 Activities can be classified on a scale of playfulness.

List of Researchers
A Elkind
B Miller & Almon
C Rubin et al.
D Stuart Brown
E Pellegrini
F Joan Goodman
G Hirsch-Pasek et al.

Questions 32–36
Do the following statements agree with the claims of the writer in Reading Passage 3?
In boxes 32–36 on your answer sheet, write
YES if the statement agrees with the claims of the writer
NO if the statement contradicts the claims of the writer
NOT GIVEN if it is impossible to say what the writer thinks about this

32 Children need toys in order to play.
33 It is a mistake to treat play and learning as separate types of activities.
34 Play helps children to develop their artistic talents.
35 Researchers have agreed on a definition of play.
36 Work and play differ in terms of whether or not they have a target.

Questions 37–40
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 37–40 on your answer sheet.

Guided play
In the simplest form of guided play, an adult contributes to the environment in which the child is playing. Alternatively, an adult can play with a child and develop the play, for instance by 37 {G} the child to investigate different aspects of their game. Adults can help children to learn through play, and may make the activity rather structured, but it should still be based on the child's 38 {G} to play. Play without the intervention of adults gives children real 39 {G} ; with adults, play can be 40 {G} at particular goals. However, all forms of play should be an opportunity for children to have fun."""

    p3_qs = [
        matching(27, 0, "Play can be divided into a number of separate categories.", researcher_opts, R_KEYS[27]),
        matching(28, 1, "Adults' intended goals affect how they play with children.", researcher_opts, R_KEYS[28]),
        matching(29, 2, "Combining work with play may be the best way for children to learn.", researcher_opts, R_KEYS[29]),
        matching(30, 3, "Certain elements of play are more significant than others.", researcher_opts, R_KEYS[30]),
        matching(31, 4, "Activities can be classified on a scale of playfulness.", researcher_opts, R_KEYS[31]),
        ynng(32, 5, "Children need toys in order to play.", R_KEYS[32]),
        ynng(33, 6, "It is a mistake to treat play and learning as separate types of activities.", R_KEYS[33]),
        ynng(34, 7, "Play helps children to develop their artistic talents.", R_KEYS[34]),
        ynng(35, 8, "Researchers have agreed on a definition of play.", R_KEYS[35]),
        ynng(36, 9, "Work and play differ in terms of whether or not they have a target.", R_KEYS[36]),
        gap(37, 10, "for instance by ________ the child to investigate different aspects of their game", R_KEYS[37]),
        gap(38, 11, "should still be based on the child's ________ to play", R_KEYS[38]),
        gap(39, 12, "Play without the intervention of adults gives children real ________", R_KEYS[39]),
        gap(40, 13, "with adults, play can be ________ at particular goals", R_KEYS[40]),
    ]

    test = build_reading_test(
        49, 14, 3,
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

The diagram below shows how electricity is generated in a hydroelectric power station.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

Some people say that music is a good way of bringing people of different cultures and ages together.

To what extent do you agree or disagree with this opinion?

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(49, 14, 3, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        49, 14, 3,
        part1_topic="Neighbours",
        part1_questions=[
            "How often do you see your neighbours? [Why/Why not?]",
            "Do you invite your neighbours to your home? [Why/Why not?]",
            "Do you think you are a good neighbour? [Why/Why not?]",
            "Has a neighbour ever helped you? [Why/Why not?]",
        ],
        part2_stem="""Describe a very difficult task that you succeeded in doing as part of your work or studies.

You should say:
• what task you did
• why this task was very difficult
• how you worked on this task
and explain how you felt when you had successfully completed this task.""",
        part3_groups=[
            ("Difficult jobs", [
                "What are the most difficult jobs that people do?",
                "Why do you think some people choose to do difficult jobs?",
                "Do you agree or disagree that all jobs are difficult sometimes?",
            ]),
            ("Personal and career success", [
                "How important is it for everyone to have a goal in their personal life?",
                "Is it always necessary to work hard in order to achieve career success?",
                "Do you think that successful people are always happy people?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

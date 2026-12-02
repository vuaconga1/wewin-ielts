"""Builder for Cambridge IELTS 14 Test 1 -> test-47 (Listening, Reading, Writing, Speaking)."""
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
    ynng,
)

OCR_PATH = Path(__file__).resolve().parent.parent / "docs" / "cambridge_14_split" / "Cambridge_14_Lines_OCR.txt"

L_KEYS: dict[int, str] = {
    1: "Canadian",
    2: "furniture",
    3: "Park",
    4: "250 (sterling)",
    5: "phone",
    6: "10(th) September",
    7: "museum",
    8: "time",
    9: "blond(e)",
    10: "87954 82361",
    11: "A",
    12: "C",
    13: "B",
    14: "E",
    15: "B",
    16: "B",
    17: "C",
    18: "A",
    19: "A",
    20: "C",
    21: "B",
    22: "A",
    23: "C",
    24: "B",
    25: "A",
    26: "B",
    27: "A",
    28: "F",
    29: "G",
    30: "C",
    31: "industry",
    32: "constant",
    33: "direction",
    34: "floor",
    35: "predictable",
    36: "bay",
    37: "gates",
    38: "fuel",
    39: "jobs",
    40: "migration",
}

R_KEYS: dict[int, str] = {
    1: "creativity",
    2: "rules",
    3: "cities",
    4: "traffic",
    5: "crime",
    6: "competition",
    7: "evidence",
    8: "life",
    9: "TRUE",
    10: "TRUE",
    11: "NOT GIVEN",
    12: "FALSE",
    13: "TRUE",
    14: "E",
    15: "C",
    16: "F",
    17: "C",
    18: "A",
    19: "B",
    20: "D",
    21: "D",
    22: "E",
    23: "activists",
    24: "consumerism",
    25: "leaflets",
    26: "police",
    27: "E",
    28: "D",
    29: "B",
    30: "D",
    31: "C",
    32: "YES",
    33: "NO",
    34: "NO",
    35: "NOT GIVEN",
    36: "restaurants",
    37: "performance",
    38: "turnover",
    39: "goals",
    40: "characteristics",
}


def build_listening() -> dict[str, Any]:
    s1_content = f"""Questions 1–10
Complete the form below.
Write ONE WORD AND/OR A NUMBER for each answer.

[[box]]
[[ntitle]]CRIME REPORT FORM[[/ntitle]]

Type of crime: theft
**Personal information**
*Example*
Name: Louise *Taylor*
Nationality: 1 {G}
Date of birth: 14 December 1977
Occupation: interior designer
Reason for visit: business (to buy antique 2 {G} )
Length of stay: two months
Current address: 3 {G} Apartments (No 15)

**Details of theft**
Items stolen:
[[b0]]– a wallet containing approximately £ 4 {G}
[[b0]]– a 5 {G}
Date of theft: 6 {G}

**Possible time and place of theft**
Location: outside the 7 {G} at about 4 pm
Details of suspect:
[[b0]]– some boys asked for the 8 {G} then ran off
[[b0]]– one had a T-shirt with a picture of a tiger
[[b0]]– he was about 12, slim build with 9 {G} hair

**Crime reference number allocated**
10 {G}
[[/box]]"""

    s1_qs = [
        gap(1, 0, "Nationality: ________", L_KEYS[1]),
        gap(2, 1, "business (to buy antique ________)", L_KEYS[2]),
        gap(3, 2, "Current address: ________ Apartments (No 15)", L_KEYS[3]),
        gap(4, 3, "a wallet containing approximately £ ________", L_KEYS[4], ["250", "250 sterling"]),
        gap(5, 4, "Items stolen: a ________", L_KEYS[5]),
        gap(6, 5, "Date of theft: ________", L_KEYS[6], ["10 September", "10th September", "September 10", "September 10th"]),
        gap(7, 6, "outside the ________ at about 4 pm", L_KEYS[7]),
        gap(8, 7, "some boys asked for the ________ then ran off", L_KEYS[8]),
        gap(9, 8, "slim build with ________ hair", L_KEYS[9], ["blond", "blonde"]),
        gap(10, 9, "Crime reference number allocated: ________", L_KEYS[10], ["87954 82361", "8795482361"]),
    ]

    q11_12_opts = option_list([
        ("A", "get to know colleagues"),
        ("B", "learn from any mistakes"),
        ("C", "ask lots of questions"),
        ("D", "react positively to feedback"),
        ("E", "enjoy new challenges"),
    ])
    q13_14_opts = option_list([
        ("A", "confidence-building"),
        ("B", "making career plans"),
        ("C", "completing difficult tasks"),
        ("D", "making a weekly timetable"),
        ("E", "reviewing progress"),
    ])
    q15_20_opts = option_list([
        ("A", "It is encouraged."),
        ("B", "There are some restrictions."),
        ("C", "It is against the rules."),
    ])

    s2_content = """Induction talk for new apprentices

Questions 11 and 12
Choose TWO letters, A–E.
Which TWO pieces of advice for the first week of an apprenticeship does the manager give?
A get to know colleagues
B learn from any mistakes
C ask lots of questions
D react positively to feedback
E enjoy new challenges

Questions 13 and 14
Choose TWO letters, A–E.
Which TWO things does the manager say mentors can help with?
A confidence-building
B making career plans
C completing difficult tasks
D making a weekly timetable
E reviewing progress

Questions 15–20
What does the manager say about each of the following aspects of the company policy for apprentices?
Write the correct letter, A, B or C, next to Questions 15–20.

A It is encouraged.
B There are some restrictions.
C It is against the rules.

Company policy for apprentices
15 Using the internet
16 Flexible working
17 Booking holidays
18 Working overtime
19 Wearing trainers
20 Bringing food to work"""

    s2_qs = [
        *choose_two(
            11, 0,
            "Which TWO pieces of advice for the first week of an apprenticeship does the manager give?",
            q11_12_opts, L_KEYS[11], L_KEYS[12],
        ),
        *choose_two(
            13, 2,
            "Which TWO things does the manager say mentors can help with?",
            q13_14_opts, L_KEYS[13], L_KEYS[14],
        ),
        matching(15, 4, "Using the internet", q15_20_opts, L_KEYS[15]),
        matching(16, 5, "Flexible working", q15_20_opts, L_KEYS[16]),
        matching(17, 6, "Booking holidays", q15_20_opts, L_KEYS[17]),
        matching(18, 7, "Working overtime", q15_20_opts, L_KEYS[18]),
        matching(19, 8, "Wearing trainers", q15_20_opts, L_KEYS[19]),
        matching(20, 9, "Bringing food to work", q15_20_opts, L_KEYS[20]),
    ]

    q21_25_specs = [
        (21, "Carla and Rob were surprised to learn that coastal cities", [
            ("A", "contain nearly half the world's population."),
            ("B", "include most of the world's largest cities."),
            ("C", "are growing twice as fast as other cities."),
        ]),
        (22, "According to Rob, building coastal cities near to rivers", [
            ("A", "may bring pollution to the cities."),
            ("B", "may reduce the land available for agriculture."),
            ("C", "may mean the countryside is spoiled by industry."),
        ]),
        (23, "What mistake was made when building water drainage channels in Miami in the 1950s?", [
            ("A", "There were not enough of them."),
            ("B", "They were made of unsuitable materials."),
            ("C", "They did not allow for the effects of climate change."),
        ]),
        (24, "What do Rob and Carla think that the authorities in Miami should do immediately?", [
            ("A", "take measures to restore ecosystems"),
            ("B", "pay for a new flood prevention system"),
            ("C", "stop disposing of waste materials into the ocean"),
        ]),
        (25, "What do they agree should be the priority for international action?", [
            ("A", "greater coordination of activities"),
            ("B", "more sharing of information"),
            ("C", "agreement on shared policies"),
        ]),
    ]
    q26_30_opts = option_list([
        ("A", "use visuals"),
        ("B", "keep it short"),
        ("C", "involve other students"),
        ("D", "check the information is accurate"),
        ("E", "provide a handout"),
        ("F", "focus on one example"),
        ("G", "do online research"),
    ])

    s3_content = """Questions 21–25
Choose the correct letter, A, B or C.

Cities built by the sea
21 Carla and Rob were surprised to learn that coastal cities
A contain nearly half the world's population.
B include most of the world's largest cities.
C are growing twice as fast as other cities.

22 According to Rob, building coastal cities near to rivers
A may bring pollution to the cities.
B may reduce the land available for agriculture.
C may mean the countryside is spoiled by industry.

23 What mistake was made when building water drainage channels in Miami in the 1950s?
A There were not enough of them.
B They were made of unsuitable materials.
C They did not allow for the effects of climate change.

24 What do Rob and Carla think that the authorities in Miami should do immediately?
A take measures to restore ecosystems
B pay for a new flood prevention system
C stop disposing of waste materials into the ocean

25 What do they agree should be the priority for international action?
A greater coordination of activities
B more sharing of information
C agreement on shared policies

Questions 26–30
What decision do the students make about each of the following parts of their presentation?
Choose FIVE answers from the box and write the correct letter, A–G, next to Questions 26–30.

Decisions
A use visuals
B keep it short
C involve other students
D check the information is accurate
E provide a handout
F focus on one example
G do online research

Parts of the presentation
26 Historical background
27 Geographical factors
28 Past mistakes
29 Future risks
30 International implications"""

    s3_qs = [
        mcq(num, idx, stem, option_list(opts), L_KEYS[num])
        for idx, (num, stem, opts) in enumerate(q21_25_specs)
    ] + [
        matching(26, 5, "Historical background", q26_30_opts, L_KEYS[26]),
        matching(27, 6, "Geographical factors", q26_30_opts, L_KEYS[27]),
        matching(28, 7, "Past mistakes", q26_30_opts, L_KEYS[28]),
        matching(29, 8, "Future risks", q26_30_opts, L_KEYS[29]),
        matching(30, 9, "International implications", q26_30_opts, L_KEYS[30]),
    ]

    s4_content = f"""Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

[[box]]
[[ntitle]]Marine renewable energy (ocean energy)[[/ntitle]]

Introduction
More energy required because of growth in population and 31 {G}
What's needed:
[[b0]]renewable energy sources
[[b0]]methods that won't create pollution

Wave energy
Advantage: waves provide a 32 {G} source of renewable energy
Electricity can be generated using offshore or onshore systems
Onshore systems may use a reservoir
Problems:
[[b0]]waves can move in any 33 {G}
[[b0]]movement of sand, etc. on the 34 {G} of the ocean may be affected

Tidal energy
Tides are more 35 {G} than waves
Planned tidal lagoon in Wales:
[[b0]]will be created in a 36 {G} at Swansea
[[b0]]breakwater (dam) containing 16 turbines
[[b0]]rising tide forces water through turbines, generating electricity
[[b0]]stored water is released through 37 {G} , driving the turbines in the reverse direction
Advantages:
[[b0]]not dependent on weather
[[b0]]no 38 {G} is required to make it work
[[b0]]likely to create a number of 39 {G}
Problem:
[[b0]]may harm fish and birds, e.g. by affecting 40 {G} and building up silt

Ocean thermal energy conversion
Uses a difference in temperature between the surface and lower levels
Water brought to the surface in a pipe
[[/box]]"""

    s4_qs = [
        gap(31, 0, "More energy required because of growth in population and ________", L_KEYS[31]),
        gap(32, 1, "Advantage: waves provide a ________ source of renewable energy", L_KEYS[32]),
        gap(33, 2, "waves can move in any ________", L_KEYS[33]),
        gap(34, 3, "movement of sand, etc. on the ________ of the ocean may be affected", L_KEYS[34]),
        gap(35, 4, "Tides are more ________ than waves", L_KEYS[35]),
        gap(36, 5, "will be created in a ________ at Swansea", L_KEYS[36]),
        gap(37, 6, "stored water is released through ________ , driving the turbines in the reverse direction", L_KEYS[37]),
        gap(38, 7, "no ________ is required to make it work", L_KEYS[38]),
        gap(39, 8, "likely to create a number of ________", L_KEYS[39]),
        gap(40, 9, "may harm fish and birds, e.g. by affecting ________ and building up silt", L_KEYS[40]),
    ]

    test = build_listening_test(
        47, 14, 1,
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

    p1_text = build_clean_passage(
        pages, [10, 11],
        para_starts=[
            "THE IMPORTANCE OF CHILDREN'S PLAY",
            "Brick by brick",
            "Minutes later",
            "'Play in all its rich",
            "Recognising the importance",
            "But we live in changing",
            "International bodies",
            "'The type of play",
            "Dr Jenny Gibson",
            "Now, thanks to",
            "'A strong possibility",
            "In a study carried out",
            "If playful experiences",
            "Gibson adds:",
            "Whitebread's recent",
            "Whitebread, who directs",
            "'Somehow the importance",
            "* Lego:",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("THE IMPORTANCE OF CHILDREN'S PLAY", "The Importance of Children's Play"),
            ("ofthet", "of the"),
            ("ofthe", "of the"),
            ("ofa", "of a"),
            ("traffc", "traffic"),
            ("Lego* ,", "Lego*,"),
        ],
    )

    p1_content = f"""You should spend about 20 minutes on Questions 1–13, which are based on Reading Passage 1 below.

{p1_text}

Questions 1–8
Complete the notes below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 1–8 on your answer sheet.

[[box]]
[[ntitle]]Children's play[[/ntitle]]

**Uses of children's play**
[[b0]]building a 'magical kingdom' may help develop 1 {G}
[[b0]]board games involve 2 {G} and turn-taking

**Recent changes affecting children's play**
[[b0]]populations of 3 {G} have grown
[[b0]]opportunities for free play are limited due to
[[b1]]– fear of 4 {G}
[[b1]]– fear of 5 {G}
[[b1]]– increased 6 {G} in schools

**International policies on children's play**
[[b0]]it is difficult to find 7 {G} to support new policies
[[b0]]research needs to study the impact of play on the rest of the child's 8 {G}
[[/box]]

Questions 9–13
Do the following statements agree with the information given in Reading Passage 1?
In boxes 9–13 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

9 Children with good self-control are known to be likely to do well at school later on.
10 The way a child plays may provide information about possible medical problems.
11 Playing with dolls was found to benefit girls' writing more than boys' writing.
12 Children had problems thinking up ideas when they first created the story with Lego.
13 People nowadays regard children's play as less significant than they did in the past."""

    p1_qs = [
        gap(1, 0, "building a 'magical kingdom' may help develop ________", R_KEYS[1]),
        gap(2, 1, "board games involve ________ and turn-taking", R_KEYS[2]),
        gap(3, 2, "populations of ________ have grown", R_KEYS[3]),
        gap(4, 3, "fear of ________", R_KEYS[4], ["traffic", "crime"]),
        gap(5, 4, "fear of ________", R_KEYS[5], ["traffic", "crime"]),
        gap(6, 5, "increased ________ in schools", R_KEYS[6]),
        gap(7, 6, "it is difficult to find ________ to support new policies", R_KEYS[7]),
        gap(8, 7, "study the impact of play on the rest of the child's ________", R_KEYS[8]),
        tfng(9, 8, "Children with good self-control are known to be likely to do well at school later on.", R_KEYS[9]),
        tfng(10, 9, "The way a child plays may provide information about possible medical problems.", R_KEYS[10]),
        tfng(11, 10, "Playing with dolls was found to benefit girls' writing more than boys' writing.", R_KEYS[11]),
        tfng(12, 11, "Children had problems thinking up ideas when they first created the story with Lego.", R_KEYS[12]),
        tfng(13, 12, "People nowadays regard children's play as less significant than they did in the past.", R_KEYS[13]),
    ]

    p2_text = """The growth of bike-sharing schemes around the world

How Dutch engineer Luud Schimmelpennink helped to devise urban bike-sharing schemes

A The original idea for an urban bike-sharing scheme dates back to a summer's day in Amsterdam in 1965. Provo, the organisation that came up with the idea, was a group of Dutch activists who wanted to change society. They believed the scheme, which was known as the Witte Fietsenplan, was an answer to the perceived threats of air pollution and consumerism. In the centre of Amsterdam, they painted a small number of used bikes white. They also distributed leaflets describing the dangers of cars and inviting people to use the white bikes. The bikes were then left unlocked at various locations around the city, to be used by anyone in need of transport.

B Luud Schimmelpennink, a Dutch industrial engineer who still lives and cycles in Amsterdam, was heavily involved in the original scheme. He recalls how the scheme succeeded in attracting a great deal of attention – particularly when it came to publicising Provo's aims – but struggled to get off the ground. The police were opposed to Provo's initiatives and almost as soon as the white bikes were distributed around the city, they removed them. However, for Schimmelpennink and for bike-sharing schemes in general, this was just the beginning. 'The first Witte Fietsenplan was just a symbolic thing,' he says. 'We painted a few bikes white, that was all. Things got more serious when I became a member of the Amsterdam city council two years later.'

C Schimmelpennink seized this opportunity to present a more elaborate Witte Fietsenplan to the city council. 'My idea was that the municipality of Amsterdam would distribute 10,000 white bikes over the city, for everyone to use,' he explains. 'I made serious calculations. It turned out that a white bicycle – per person, per kilometre – would cost the municipality only 10% of what it contributed to public transport per person per kilometre.' Nevertheless, the council unanimously rejected the plan. 'They said that the bicycle belongs to the past. They saw a glorious future for the car,' says Schimmelpennink. But he was not in the least discouraged.

D Schimmelpennink never stopped believing in bike-sharing, and in the mid-90s, two Danes asked for his help to set up a system in Copenhagen. The result was the world's first large-scale bike-share programme. It worked on a deposit: 'You dropped a coin in the bike and when you returned it, you got your money back.' After setting up the Danish system, Schimmelpennink decided to try his luck again in the Netherlands – and this time he succeeded in arousing the interest of the Dutch Ministry of Transport. 'Times had changed,' he recalls. 'People had become more environmentally conscious, and the Danish experiment had proved that bike-sharing was a real possibility.' A new Witte Fietsenplan was launched in 1999 in Amsterdam. However, riding a white bike was no longer free; it cost one guilder per trip and payment was made with a chip card developed by the Dutch bank Postbank. Schimmelpennink designed conspicuous, sturdy white bikes locked in special racks which could be opened with the chip card – the plan started with 250 bikes, distributed over five stations.

E Theo Molenaar, who was a system designer for the project, worked alongside Schimmelpennink. 'I remember when we were testing the bike racks, he announced that he had already designed better ones. But of course, we had to go through with the ones we had.' The system, however, was prone to vandalism and theft. 'After every weekend there would always be a couple of bikes missing,' Molenaar says. 'I really have no idea what people did with them, because they could instantly be recognised as white bikes.' But the biggest blow came when Postbank decided to abolish the chip card, because it wasn't profitable. 'That chip card was pivotal to the system,' Molenaar says. 'To continue the project we would have needed to set up another system, but the business partner had lost interest.'

F Schimmelpennink was disappointed, but – characteristically – not for long. In 2002 he got a call from the French advertising corporation JC Decaux, who wanted to set up his bike-sharing scheme in Vienna. 'That went really well. After Vienna, they set up a system in Lyon. Then in 2007, Paris followed. That was a decisive moment in the history of bike-sharing.' The huge and unexpected success of the Parisian bike-sharing programme, which now boasts more than 20,000 bicycles, inspired cities all over the world to set up their own schemes, all modelled on Schimmelpennink's. 'It's wonderful that this happened,' he says. 'But financially I didn't really benefit from it, because I never filed for a patent.'

G In Amsterdam today, 38% of all trips are made by bike and, along with Copenhagen, it is regarded as one of the two most cycle-friendly capitals in the world – but the city never got another Witte Fietsenplan. Molenaar believes this may be because everybody in Amsterdam already has a bike. Schimmelpennink, however, cannot see that this changes Amsterdam's need for a bike-sharing scheme. 'People who travel on the underground don't carry their bikes around. But often they need additional transport to reach their final destination.' Although he thinks it is strange that a city like Amsterdam does not have a successful bike-sharing scheme, he is optimistic about the future. 'In the '60s we didn't stand a chance because people were prepared to give their lives to keep cars in the city. But that mentality has totally changed. Today everybody longs for cities that are not dominated by cars.'"""

    p2_sec_opts = section_options("ABCDEFG", "Paragraph ")
    q19_20_opts = option_list([
        ("A", "It was initially opposed by a government department."),
        ("B", "It failed when a partner in the scheme withdrew support."),
        ("C", "It aimed to be more successful than the Copenhagen scheme."),
        ("D", "It was made possible by a change in people's attitudes."),
        ("E", "It attracted interest from a range of bike designers."),
    ])
    q21_22_opts = option_list([
        ("A", "The majority of residents would like to prevent all cars from entering the city."),
        ("B", "There is little likelihood of the city having another bike-sharing scheme."),
        ("C", "More trips in the city are made by bike than by any other form of transport."),
        ("D", "A bike-sharing scheme would benefit residents who use public transport."),
        ("E", "The city has a reputation as a place that welcomes cyclists."),
    ])

    p2_content = f"""You should spend about 20 minutes on Questions 14–26, which are based on Reading Passage 2 below.

{p2_text}

Questions 14–18
Reading Passage 2 has seven paragraphs, A–G.
Which paragraph contains the following information?
Write the correct letter, A–G, in boxes 14–18 on your answer sheet.
NB You may use any letter more than once.

14 a description of how people misused a bike-sharing scheme
15 an explanation of why a proposed bike-sharing scheme was turned down
16 a reference to a person being unable to profit from their work
17 an explanation of the potential savings a bike-sharing scheme would bring
18 a reference to the problems a bike-sharing scheme was intended to solve

Questions 19 and 20
Choose TWO letters, A–E.
Write the correct letters in boxes 19 and 20 on your answer sheet.
Which TWO of the following statements are made in the text about the Amsterdam bike-sharing scheme of 1999?
A It was initially opposed by a government department.
B It failed when a partner in the scheme withdrew support.
C It aimed to be more successful than the Copenhagen scheme.
D It was made possible by a change in people's attitudes.
E It attracted interest from a range of bike designers.

Questions 21 and 22
Choose TWO letters, A–E.
Write the correct letters in boxes 21 and 22 on your answer sheet.
Which TWO of the following statements are made in the text about Amsterdam today?
A The majority of residents would like to prevent all cars from entering the city.
B There is little likelihood of the city having another bike-sharing scheme.
C More trips in the city are made by bike than by any other form of transport.
D A bike-sharing scheme would benefit residents who use public transport.
E The city has a reputation as a place that welcomes cyclists.

Questions 23–26
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 23–26 on your answer sheet.

The first urban bike-sharing scheme
The first bike-sharing scheme was the idea of the Dutch group Provo. The people who belonged to this group were 23 {G} . They were concerned about damage to the environment and about 24 {G} , and believed that the bike-sharing scheme would draw attention to these issues. As well as painting some bikes white, they handed out 25 {G} that condemned the use of cars.

However, the scheme was not a great success: almost as quickly as Provo left the bikes around the city, the 26 {G} took them away. According to Schimmelpennink, the scheme was intended to be symbolic. The idea was to get people thinking about the issues."""

    p2_qs = [
        matching(14, 0, "a description of how people misused a bike-sharing scheme", p2_sec_opts, R_KEYS[14]),
        matching(15, 1, "an explanation of why a proposed bike-sharing scheme was turned down", p2_sec_opts, R_KEYS[15]),
        matching(16, 2, "a reference to a person being unable to profit from their work", p2_sec_opts, R_KEYS[16]),
        matching(17, 3, "an explanation of the potential savings a bike-sharing scheme would bring", p2_sec_opts, R_KEYS[17]),
        matching(18, 4, "a reference to the problems a bike-sharing scheme was intended to solve", p2_sec_opts, R_KEYS[18]),
        *choose_two(
            19, 5,
            "Which TWO of the following statements are made in the text about the Amsterdam bike-sharing scheme of 1999?",
            q19_20_opts, R_KEYS[19], R_KEYS[20],
        ),
        *choose_two(
            21, 7,
            "Which TWO of the following statements are made in the text about Amsterdam today?",
            q21_22_opts, R_KEYS[21], R_KEYS[22],
        ),
        gap(23, 9, "The people who belonged to this group were ________ .", R_KEYS[23]),
        gap(24, 10, "damage to the environment and about ________", R_KEYS[24]),
        gap(25, 11, "handed out ________ that condemned the use of cars", R_KEYS[25]),
        gap(26, 12, "almost as quickly as Provo left the bikes around the city, the ________ took them away", R_KEYS[26]),
    ]

    p3_text = build_clean_passage(
        pages, [19, 20],
        para_starts=[
            "Motivational factors and the hospitality industry",
            "A critical ingredient",
            "Some hotels aim to",
            "Pfeffer (1994)",
            "Lucas also points out",
            "Ng and Sorensen",
            "While it seems likely",
            "Such conditions are particularly",
            "It is therefore essential",
            "Herzberg (1966)",
            "Employees also have",
            "The impact of fun",
            "Deery (2008)",
        ],
        skip_patterns=skip_chrome,
        replacements=[
            ("performecL", "performed"),
            ("work—life", "work–life"),
        ],
    )

    researchers_opts = option_list([
        ("A", "Pfeffer"),
        ("B", "Lucas"),
        ("C", "Maroudas et al."),
        ("D", "Ng and Sorensen"),
        ("E", "Enz and Siguaw"),
        ("F", "Deery"),
    ])

    p3_content = f"""You should spend about 20 minutes on Questions 27–40, which are based on Reading Passage 3 below.

{p3_text}

Questions 27–31
Look at the following statements (Questions 27–31) and the list of researchers below.
Match each statement with the correct researcher, A–F.
Write the correct letter, A–F, in boxes 27–31 on your answer sheet.
NB You may use any letter more than once.

27 Hotel managers need to know what would encourage good staff to remain.
28 The actions of managers may make staff feel they shouldn't move to a different employer.
29 Little is done in the hospitality industry to help workers improve their skills.
30 Staff are less likely to change jobs if cooperation is encouraged.
31 Dissatisfaction with pay is not the only reason why hospitality workers change jobs.

List of Researchers
A Pfeffer
B Lucas
C Maroudas et al.
D Ng and Sorensen
E Enz and Siguaw
F Deery

Questions 32–35
Do the following statements agree with the claims of the writer in Reading Passage 3?
In boxes 32–35 on your answer sheet, write
YES if the statement agrees with the claims of the writer
NO if the statement contradicts the claims of the writer
NOT GIVEN if it is impossible to say what the writer thinks about this

32 One reason for high staff turnover in the hospitality industry is poor morale.
33 Research has shown that staff have a tendency to dislike their workplace.
34 An improvement in working conditions and job security makes staff satisfied with their jobs.
35 Staff should be allowed to choose when they take breaks during the working day.

Questions 36–40
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 36–40 on your answer sheet.

Fun at work
Tews, Michel and Stafford carried out research on staff in an American chain of 36 {G} . They discovered that activities designed for staff to have fun improved their 37 {G} , and that management involvement led to lower staff 38 {G} . They also found that the activities needed to fit with both the company's 39 {G} and the 40 {G} of the staff. A balance was required between a degree of freedom and maintaining work standards."""

    p3_qs = [
        matching(27, 0, "Hotel managers need to know what would encourage good staff to remain.", researchers_opts, R_KEYS[27]),
        matching(28, 1, "The actions of managers may make staff feel they shouldn't move to a different employer.", researchers_opts, R_KEYS[28]),
        matching(29, 2, "Little is done in the hospitality industry to help workers improve their skills.", researchers_opts, R_KEYS[29]),
        matching(30, 3, "Staff are less likely to change jobs if cooperation is encouraged.", researchers_opts, R_KEYS[30]),
        matching(31, 4, "Dissatisfaction with pay is not the only reason why hospitality workers change jobs.", researchers_opts, R_KEYS[31]),
        ynng(32, 5, "One reason for high staff turnover in the hospitality industry is poor morale.", R_KEYS[32]),
        ynng(33, 6, "Research has shown that staff have a tendency to dislike their workplace.", R_KEYS[33]),
        ynng(34, 7, "An improvement in working conditions and job security makes staff satisfied with their jobs.", R_KEYS[34]),
        ynng(35, 8, "Staff should be allowed to choose when they take breaks during the working day.", R_KEYS[35]),
        gap(36, 9, "carried out research on staff in an American chain of ________ .", R_KEYS[36]),
        gap(37, 10, "activities designed for staff to have fun improved their ________", R_KEYS[37]),
        gap(38, 11, "management involvement led to lower staff ________ .", R_KEYS[38]),
        gap(39, 12, "needed to fit with both the company's ________", R_KEYS[39]),
        gap(40, 13, "and the ________ of the staff", R_KEYS[40]),
    ]

    test = build_reading_test(
        47, 14, 1,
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

The charts below show the average percentages in typical meals of three types of nutrients, all of which may be unhealthy if eaten too much.

Summarise the information by selecting and reporting the main features, and make comparisons where relevant.

Write at least 150 words."""
    task2 = """You should spend about 40 minutes on this task.

Write about the following topic:

Some people believe that it is best to accept a bad situation, such as an unsatisfactory job or shortage of money. Others argue that it is better to try and improve such situations.

Discuss both these views and give your own opinion.

Give reasons for your answer and include any relevant examples from your own knowledge or experience.

Write at least 250 words."""
    return build_writing_test(47, 14, 1, task1, task2)


def build_speaking() -> dict[str, Any]:
    return build_speaking_test(
        47, 14, 1,
        part1_topic="Future",
        part1_questions=[
            "What job would you like to have ten years from now? [Why?]",
            "How useful will English be for your future? [Why/Why not?]",
            "How much travelling do you hope to do in the future? [Why/Why not?]",
            "How do you think your life will change in the future? [Why/Why not?]",
        ],
        part2_stem="""Describe a book that you enjoyed reading because you had to think a lot.

You should say:
• what this book was
• why you decided to read it
• what reading this book made you think about
and explain why you enjoyed reading this book.""",
        part3_groups=[
            ("Children and reading", [
                "What are the most popular types of children's books in your country?",
                "What are the benefits of parents reading books to their children?",
                "Should parents always let children choose the books they read?",
            ]),
            ("Electronic books", [
                "How popular are electronic books are in your country?",
                "What are the advantages of parents reading electronic books (compared to printed books)?",
                "Will electronic books ever completely replace printed books in the future?",
            ]),
        ],
    )


def build_all() -> list[dict[str, Any]]:
    return [build_listening(), build_reading(), build_writing(), build_speaking()]

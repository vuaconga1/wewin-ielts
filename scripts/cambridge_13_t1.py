# Test 43: Cambridge 13 Test 1 (Test 43.C13.01)
from scripts.c13_helpers import (
    load_ocr_lines,
    build_passage,
    tfng_options,
    ynng_options,
    letter_options,
)


def get_test_43():
    pages = load_ocr_lines()

    # ==================== LISTENING ====================
    s1_content = """Questions 1–10
Complete the table below.
Write ONE WORD AND/OR A NUMBER for each answer.

COOKERY CLASSES

| Cookery Class | Focus | Other Information |
| --- | --- | --- |
| *Example*<br>The Food *Studio* | how to 1 ............... and cook with seasonal products | • small classes<br>• also offers 2 ............... classes<br>• clients who return get a 3 ............... discount |
| Bond's Cookery School | food that is 4 ............... | • includes recipes to strengthen your 5 ...............<br>• they have a free 6 ............... every Thursday |
| The 7 ............... Centre | mainly 8 ............... food | • located near the 9 ...............<br>• a special course in skills with a 10 ............... is sometimes available |"""

    s1_questions = [
        {"number": 1, "order": 0, "type": "GAP_FILL", "content": {"stem": "how to 1 ________ and cook with seasonal products", "blank": True}, "correctAnswer": "choose"},
        {"number": 2, "order": 1, "type": "GAP_FILL", "content": {"stem": "also offers 2 ________ classes", "blank": True}, "correctAnswer": "private"},
        {"number": 3, "order": 2, "type": "GAP_FILL", "content": {"stem": "clients who return get a 3 ________ discount", "blank": True}, "correctAnswer": "20 / twenty percent", "acceptableAnswers": ["20", "20%", "20 percent", "twenty percent", "20 per cent", "twenty per cent"]},
        {"number": 4, "order": 3, "type": "GAP_FILL", "content": {"stem": "food that is 4 ________", "blank": True}, "correctAnswer": "healthy"},
        {"number": 5, "order": 4, "type": "GAP_FILL", "content": {"stem": "includes recipes to strengthen your 5 ________", "blank": True}, "correctAnswer": "bones"},
        {"number": 6, "order": 5, "type": "GAP_FILL", "content": {"stem": "they have a free 6 ________ every Thursday", "blank": True}, "correctAnswer": "lecture"},
        {"number": 7, "order": 6, "type": "GAP_FILL", "content": {"stem": "The 7 ________ Centre", "blank": True}, "correctAnswer": "Arretsa"},
        {"number": 8, "order": 7, "type": "GAP_FILL", "content": {"stem": "mainly 8 ________ food", "blank": True}, "correctAnswer": "vegetarian"},
        {"number": 9, "order": 8, "type": "GAP_FILL", "content": {"stem": "located near the 9 ________", "blank": True}, "correctAnswer": "market"},
        {"number": 10, "order": 9, "type": "GAP_FILL", "content": {"stem": "a special course in skills with a 10 ________ is sometimes available", "blank": True}, "correctAnswer": "knife"},
    ]

    s2_content = """Questions 11–13
Choose the correct letter, A, B or C.

Traffic Changes in Granford
11 Why are changes needed to traffic systems in Granford?
A The number of traffic accidents has risen.
B The amount of traffic on the roads has increased.
C The types of vehicles on the roads have changed.

12 In a survey, local residents particularly complained about
A dangerous driving by parents.
B pollution from trucks and lorries.
C inconvenience from parked cars.

13 According to the speaker, one problem with the new regulations will be
A raising money to pay for them.
B finding a way to make people follow them.
C getting the support of the police.

Questions 14–20
Label the map below.
Write the correct letter, A–I, next to Questions 14–20.

Proposed traffic changes in Granford

![Proposed traffic changes in Granford](/uploads/images/test-43-map.png)

14 New traffic lights
15 Pedestrian crossing
16 Parking allowed
17 New 'No Parking' sign
18 New disabled parking spaces
19 Widened pavement
20 Lorry loading/unloading restrictions"""

    map_opts = letter_options("ABCDEFGHI", "Location ")
    s2_questions = [
        {"number": 11, "order": 10, "type": "MULTIPLE_CHOICE", "content": {"stem": "Why are changes needed to traffic systems in Granford?", "options": [{"label": "A", "text": "The number of traffic accidents has risen."}, {"label": "B", "text": "The amount of traffic on the roads has increased."}, {"label": "C", "text": "The types of vehicles on the roads have changed."}]}, "correctAnswer": "B"},
        {"number": 12, "order": 11, "type": "MULTIPLE_CHOICE", "content": {"stem": "In a survey, local residents particularly complained about", "options": [{"label": "A", "text": "dangerous driving by parents."}, {"label": "B", "text": "pollution from trucks and lorries."}, {"label": "C", "text": "inconvenience from parked cars."}]}, "correctAnswer": "C"},
        {"number": 13, "order": 12, "type": "MULTIPLE_CHOICE", "content": {"stem": "According to the speaker, one problem with the new regulations will be", "options": [{"label": "A", "text": "raising money to pay for them."}, {"label": "B", "text": "finding a way to make people follow them."}, {"label": "C", "text": "getting the support of the police."}]}, "correctAnswer": "B"},
        {"number": 14, "order": 13, "type": "MATCHING", "content": {"stem": "New traffic lights", "options": map_opts}, "correctAnswer": "E"},
        {"number": 15, "order": 14, "type": "MATCHING", "content": {"stem": "Pedestrian crossing", "options": map_opts}, "correctAnswer": "D"},
        {"number": 16, "order": 15, "type": "MATCHING", "content": {"stem": "Parking allowed", "options": map_opts}, "correctAnswer": "B"},
        {"number": 17, "order": 16, "type": "MATCHING", "content": {"stem": "New 'No Parking' sign", "options": map_opts}, "correctAnswer": "G"},
        {"number": 18, "order": 17, "type": "MATCHING", "content": {"stem": "New disabled parking spaces", "options": map_opts}, "correctAnswer": "C"},
        {"number": 19, "order": 18, "type": "MATCHING", "content": {"stem": "Widened pavement", "options": map_opts}, "correctAnswer": "H"},
        {"number": 20, "order": 19, "type": "MATCHING", "content": {"stem": "Lorry loading/unloading restrictions", "options": map_opts}, "correctAnswer": "I"},
    ]

    s3_content = """Questions 21–25
Choose the correct letter, A, B or C.

21 Why is Jack interested in investigating seed germination?
A He may do a module on a related topic later on.
B He wants to have a career in plant science.
C He is thinking of choosing this topic for his dissertation.

22 Jack and Emma agree the main advantage of their present experiment is that it can be
A described very easily.
B carried out inside the laboratory.
C completed in the time available.

23 What do they decide to check with their tutor?
A whether their aim is appropriate
B whether anyone else has chosen this topic
C whether the assignment contributes to their final grade

24 They agree that Graves' book on seed germination is disappointing because
A it fails to cover recent advances in seed science.
B the content is irrelevant for them.
C its focus is very theoretical.

25 What does Jack say about the article on seed germination by Lee Hall?
A The diagrams of plant development are useful.
B The analysis of seed germination statistics is thorough.
C The findings on seed germination after fires are surprising.

Questions 26–30
Complete the flow-chart below.
Choose FIVE answers from the box and write the correct letter, A–H, next to Questions 26–30.

A container
B soil
C weight
D condition
E height
F colour
G types
H depths

Stages in the experiment

Select seeds of different 26 ............... and sizes.
↓
Measure and record the 27 ............... and size of each one.
↓
Decide on the 28 ............... to be used.
↓
Use a different 29 ............... for each seed and label it.
↓
After about 3 weeks, record the plant's 30 ............... .
↓
Investigate the findings."""

    flow_opts = [
        {"label": "A", "text": "container"},
        {"label": "B", "text": "soil"},
        {"label": "C", "text": "weight"},
        {"label": "D", "text": "condition"},
        {"label": "E", "text": "height"},
        {"label": "F", "text": "colour"},
        {"label": "G", "text": "types"},
        {"label": "H", "text": "depths"},
    ]
    s3_questions = [
        {"number": 21, "order": 20, "type": "MULTIPLE_CHOICE", "content": {"stem": "Why is Jack interested in investigating seed germination?", "options": [{"label": "A", "text": "He may do a module on a related topic later on."}, {"label": "B", "text": "He wants to have a career in plant science."}, {"label": "C", "text": "He is thinking of choosing this topic for his dissertation."}]}, "correctAnswer": "A"},
        {"number": 22, "order": 21, "type": "MULTIPLE_CHOICE", "content": {"stem": "Jack and Emma agree the main advantage of their present experiment is that it can be", "options": [{"label": "A", "text": "described very easily."}, {"label": "B", "text": "carried out inside the laboratory."}, {"label": "C", "text": "completed in the time available."}]}, "correctAnswer": "C"},
        {"number": 23, "order": 22, "type": "MULTIPLE_CHOICE", "content": {"stem": "What do they decide to check with their tutor?", "options": [{"label": "A", "text": "whether their aim is appropriate"}, {"label": "B", "text": "whether anyone else has chosen this topic"}, {"label": "C", "text": "whether the assignment contributes to their final grade"}]}, "correctAnswer": "B"},
        {"number": 24, "order": 23, "type": "MULTIPLE_CHOICE", "content": {"stem": "They agree that Graves' book on seed germination is disappointing because", "options": [{"label": "A", "text": "it fails to cover recent advances in seed science."}, {"label": "B", "text": "the content is irrelevant for them."}, {"label": "C", "text": "its focus is very theoretical."}]}, "correctAnswer": "C"},
        {"number": 25, "order": 24, "type": "MULTIPLE_CHOICE", "content": {"stem": "What does Jack say about the article on seed germination by Lee Hall?", "options": [{"label": "A", "text": "The diagrams of plant development are useful."}, {"label": "B", "text": "The analysis of seed germination statistics is thorough."}, {"label": "C", "text": "The findings on seed germination after fires are surprising."}]}, "correctAnswer": "B"},
        {"number": 26, "order": 25, "type": "MATCHING", "content": {"stem": "Select seeds of different 26 ________ and sizes.", "options": flow_opts}, "correctAnswer": "G"},
        {"number": 27, "order": 26, "type": "MATCHING", "content": {"stem": "Measure and record the 27 ________ and size of each one.", "options": flow_opts}, "correctAnswer": "C"},
        {"number": 28, "order": 27, "type": "MATCHING", "content": {"stem": "Decide on the 28 ________ to be used.", "options": flow_opts}, "correctAnswer": "H"},
        {"number": 29, "order": 28, "type": "MATCHING", "content": {"stem": "Use a different 29 ________ for each seed and label it.", "options": flow_opts}, "correctAnswer": "A"},
        {"number": 30, "order": 29, "type": "MATCHING", "content": {"stem": "After about 3 weeks, record the plant's 30 ________ .", "options": flow_opts}, "correctAnswer": "E"},
    ]

    s4_content = """Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

Effects of urban environments on animals
Introduction
Recent urban developments represent massive environmental changes. It was previously thought that only a few animals were suitable for city life, e.g.
• the 31 ............... – because of its general adaptability
• the pigeon – because walls of city buildings are similar to 32 ...............
In fact, many urban animals are adapting with unusual 33 ............... .

Recent research
• Emilie Snell-Rood studied small urbanised mammal specimens from museums in Minnesota.
  – She found the size of their 34 ............... had increased.
  – She suggests this may be due to the need to locate new sources of 35 ............... and to deal with new dangers.
• Catarina Miranda focused on the 36 ............... of urban and rural blackbirds.
  – She found urban birds were often braver, but were afraid of situations that were 37 ............... .
• Jonathan Atwell studies how animals respond to urban environments.
  – He found that some animals respond to 38 ............... by producing lower levels of hormones.
• Sarah Partan's team found urban squirrels use their 39 ............... to help them communicate.

Long-term possibilities
Species of animals may develop which are unique to cities. However, some changes may not be 40 ............... ."""

    s4_questions = [
        {"number": 31, "order": 30, "type": "GAP_FILL", "content": {"stem": "the 31 ________ – because of its general adaptability", "blank": True}, "correctAnswer": "crow"},
        {"number": 32, "order": 31, "type": "GAP_FILL", "content": {"stem": "the pigeon – because walls of city buildings are similar to 32 ________", "blank": True}, "correctAnswer": "cliffs"},
        {"number": 33, "order": 32, "type": "GAP_FILL", "content": {"stem": "In fact, many urban animals are adapting with unusual 33 ________ .", "blank": True}, "correctAnswer": "speed"},
        {"number": 34, "order": 33, "type": "GAP_FILL", "content": {"stem": "She found the size of their 34 ________ had increased.", "blank": True}, "correctAnswer": "brain(s)", "acceptableAnswers": ["brain", "brains"]},
        {"number": 35, "order": 34, "type": "GAP_FILL", "content": {"stem": "the need to locate new sources of 35 ________ and to deal with new dangers.", "blank": True}, "correctAnswer": "food"},
        {"number": 36, "order": 35, "type": "GAP_FILL", "content": {"stem": "Catarina Miranda focused on the 36 ________ of urban and rural blackbirds.", "blank": True}, "correctAnswer": "behaviour(s)", "acceptableAnswers": ["behaviour", "behaviours", "behavior", "behaviors"]},
        {"number": 37, "order": 36, "type": "GAP_FILL", "content": {"stem": "were afraid of situations that were 37 ________ .", "blank": True}, "correctAnswer": "new"},
        {"number": 38, "order": 37, "type": "GAP_FILL", "content": {"stem": "He found that some animals respond to 38 ________ by producing lower levels of hormones.", "blank": True}, "correctAnswer": "stress"},
        {"number": 39, "order": 38, "type": "GAP_FILL", "content": {"stem": "Sarah Partan's team found urban squirrels use their 39 ________ to help them communicate.", "blank": True}, "correctAnswer": "tail(s)", "acceptableAnswers": ["tail", "tails"]},
        {"number": 40, "order": 39, "type": "GAP_FILL", "content": {"stem": "However, some changes may not be 40 ________ .", "blank": True}, "correctAnswer": "permanent"},
    ]

    t43_listening = {
        "title": "Test 43.C13.01 - Listening",
        "slug": "test-43-listening",
        "skill": "LISTENING",
        "status": "DRAFT",
        "parts": [
            {"title": "Section 1", "content": s1_content, "audioUrl": "/uploads/audio/test-43-section-1.mp3", "questions": s1_questions},
            {"title": "Section 2", "content": s2_content, "audioUrl": "/uploads/audio/test-43-section-2.mp3", "meta": {"imageUrl": "/uploads/images/test-43-map.png"}, "questions": s2_questions},
            {"title": "Section 3", "content": s3_content, "audioUrl": "/uploads/audio/test-43-section-3.mp3", "questions": s3_questions},
            {"title": "Section 4", "content": s4_content, "audioUrl": "/uploads/audio/test-43-section-4.mp3", "questions": s4_questions},
        ],
    }

    # ==================== READING ====================
    p1_text = build_passage(
        pages,
        [17, 18],
        para_starts=[
            "Case Study:",
            "New Zealand is a small",
            "A key feature of the campaign",
            "To communicate the New Zealand",
            "Later, a Travel Planner",
            "The Tourism New Zealand website won",
            "The website was set up",
            "It could be argued",
        ],
        replacements=[
            ("the +ife", "the website www.newzealand.com, which provided"),
            ("websitq was a d Äse", "website was a database"),
            ("*ces or attractions", "places or attractions"),
            ("wth the website", "with the website"),
            ("t take on the visit", "to take on the visit"),
            ("ä travell", "travel"),
            ("Pw*aland is not", "New Zealand is not"),
            ("a t ", "a "),
        ],
    )

    p1_q_content = """Questions 1–7
Complete the table below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 1–7 on your answer sheet.

| Section of website | Comments |
| --- | --- |
| Database of tourism services | • easy for tourism-related businesses to get on the list<br>• allowed businesses to 1 ............... information regularly<br>• provided a country-wide evaluation of businesses, including their impact on the 2 ............... |
| Special features on local topics | • e.g. an interview with a former sports 3 ..............., and an interactive tour of various locations used in 4 ............... |
| Information on driving routes | • varied depending on the 5 ............... |
| Travel Planner | • included a map showing selected places, details of public transport and local 6 ............... |
| 'Your Words' | • travellers could send a link to their 7 ............... |

Questions 8–13
Do the following statements agree with the information given in Reading Passage 1?
In boxes 8–13 on your answer sheet, write
TRUE if the statement agrees with the information
FALSE if the statement contradicts the information
NOT GIVEN if there is no information on this

8 The website www.newzealand.com aimed to provide ready-made itineraries and packages for travel companies and individual tourists.
9 It was found that most visitors started searching on the website by geographical location.
10 According to research, 26% of visitor satisfaction is related to their accommodation.
11 Visitors to New Zealand like to become involved in the local culture.
12 Visitors like staying in small hotels in New Zealand rather than in larger ones.
13 Many visitors feel it is unlikely that they will return to New Zealand after their visit."""

    tfng_opts = tfng_options()
    p1_questions = [
        {"number": 1, "order": 0, "type": "GAP_FILL", "content": {"stem": "allowed businesses to 1 ________ information regularly", "blank": True}, "correctAnswer": "update"},
        {"number": 2, "order": 1, "type": "GAP_FILL", "content": {"stem": "including their impact on the 2 ________", "blank": True}, "correctAnswer": "environment"},
        {"number": 3, "order": 2, "type": "GAP_FILL", "content": {"stem": "e.g. an interview with a former sports 3 ________", "blank": True}, "correctAnswer": "captain"},
        {"number": 4, "order": 3, "type": "GAP_FILL", "content": {"stem": "an interactive tour of various locations used in 4 ________", "blank": True}, "correctAnswer": "films"},
        {"number": 5, "order": 4, "type": "GAP_FILL", "content": {"stem": "varied depending on the 5 ________", "blank": True}, "correctAnswer": "season"},
        {"number": 6, "order": 5, "type": "GAP_FILL", "content": {"stem": "details of public transport and local 6 ________", "blank": True}, "correctAnswer": "accommodation"},
        {"number": 7, "order": 6, "type": "GAP_FILL", "content": {"stem": "travellers could send a link to their 7 ________", "blank": True}, "correctAnswer": "blog"},
        {"number": 8, "order": 7, "type": "TRUE_FALSE_NG", "content": {"stem": "The website www.newzealand.com aimed to provide ready-made itineraries and packages for travel companies and individual tourists.", "options": tfng_opts}, "correctAnswer": "FALSE"},
        {"number": 9, "order": 8, "type": "TRUE_FALSE_NG", "content": {"stem": "It was found that most visitors started searching on the website by geographical location.", "options": tfng_opts}, "correctAnswer": "NOT GIVEN"},
        {"number": 10, "order": 9, "type": "TRUE_FALSE_NG", "content": {"stem": "According to research, 26% of visitor satisfaction is related to their accommodation.", "options": tfng_opts}, "correctAnswer": "FALSE"},
        {"number": 11, "order": 10, "type": "TRUE_FALSE_NG", "content": {"stem": "Visitors to New Zealand like to become involved in the local culture.", "options": tfng_opts}, "correctAnswer": "TRUE"},
        {"number": 12, "order": 11, "type": "TRUE_FALSE_NG", "content": {"stem": "Visitors like staying in small hotels in New Zealand rather than in larger ones.", "options": tfng_opts}, "correctAnswer": "NOT GIVEN"},
        {"number": 13, "order": 12, "type": "TRUE_FALSE_NG", "content": {"stem": "Many visitors feel it is unlikely that they will return to New Zealand after their visit.", "options": tfng_opts}, "correctAnswer": "TRUE"},
    ]

    p2_text = build_passage(
        pages,
        [22, 23],
        para_starts=[
            "Why being bored",
            "This most common",
            "We all know how it feels",
            "By asking people",
            "Psychologist Sandi Mann",
            "Psychologist John Eastwood",
            "Eastwood's team",
            "Psychologist Francoise Wemelsfelder",
        ],
        replacements=[
            ("•nåVctivity", "passive, boring activity"),
            ("I.JK,", "UK,"),
            ("m ing things", "interesting things"),
            ("to . ystyrene", "to use a polystyrene"),
            ("Wemelsfelders", "Wemelsfelder"),
            ("We all know how it feels", "A We all know how it feels"),
            ("By asking people", "B By asking people"),
            ("Psychologist Sandi Mann", "C Psychologist Sandi Mann"),
            ("Psychologist John Eastwood", "D Psychologist John Eastwood"),
            ("Eastwood's team", "E Eastwood's team"),
            ("Psychologist Francoise Wemelsfelder", "F Psychologist Francoise Wemelsfelder"),
        ],
        skip_exact={"A", "B", "C", "D", "E", "F"},
    )

    p2_q_content = """Questions 14–19
Reading Passage 2 has six paragraphs, A–F.
Choose the correct heading for each paragraph from the list of headings below.
Write the correct number, i–viii, in boxes 14–19 on your answer sheet.

List of Headings
i The productive outcomes that may result from boredom
ii What teachers can do to prevent boredom
iii A new explanation and a new cure for boredom
iv Problems with a scientific approach to boredom
v A potential danger arising from boredom
vi Creating a system of classification for feelings of boredom
vii Age groups most affected by boredom
viii Identifying those most affected by boredom

14 Paragraph A
15 Paragraph B
16 Paragraph C
17 Paragraph D
18 Paragraph E
19 Paragraph F

Questions 20–23
Look at the following people (Questions 20–23) and the list of ideas below.
Match each person with the correct idea, A–E.
Write the correct letter, A–E, in boxes 20–23 on your answer sheet.

20 Peter Toohey
21 Thomas Goetz
22 John Eastwood
23 Francoise Wemelsfelder

List of Ideas
A The way we live today may encourage boredom.
B One sort of boredom is worse than all the others.
C Levels of boredom may fall in the future.
D Trying to cope with boredom can increase its negative effects.
E Boredom may encourage us to avoid an unpleasant experience.

Questions 24–26
Complete the summary below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 24–26 on your answer sheet.

Responses to boredom
For John Eastwood, the central feature of boredom is that people cannot 24 ..............., due to a failure in what he calls the 'attention system', and as a result they become frustrated and irritable. His team suggests that those for whom 25 ............... is an important aim in life may have problems in coping with boredom, whereas those who have the characteristic of 26 ............... can generally cope with it."""

    heading_opts = [
        {"label": "i", "text": "The productive outcomes that may result from boredom"},
        {"label": "ii", "text": "What teachers can do to prevent boredom"},
        {"label": "iii", "text": "A new explanation and a new cure for boredom"},
        {"label": "iv", "text": "Problems with a scientific approach to boredom"},
        {"label": "v", "text": "A potential danger arising from boredom"},
        {"label": "vi", "text": "Creating a system of classification for feelings of boredom"},
        {"label": "vii", "text": "Age groups most affected by boredom"},
        {"label": "viii", "text": "Identifying those most affected by boredom"},
    ]
    ideas_opts = [
        {"label": "A", "text": "The way we live today may encourage boredom."},
        {"label": "B", "text": "One sort of boredom is worse than all the others."},
        {"label": "C", "text": "Levels of boredom may fall in the future."},
        {"label": "D", "text": "Trying to cope with boredom can increase its negative effects."},
        {"label": "E", "text": "Boredom may encourage us to avoid an unpleasant experience."},
    ]
    p2_questions = [
        {"number": 14, "order": 13, "type": "MATCHING", "content": {"stem": "Paragraph A", "options": heading_opts}, "correctAnswer": "iv"},
        {"number": 15, "order": 14, "type": "MATCHING", "content": {"stem": "Paragraph B", "options": heading_opts}, "correctAnswer": "vi"},
        {"number": 16, "order": 15, "type": "MATCHING", "content": {"stem": "Paragraph C", "options": heading_opts}, "correctAnswer": "i"},
        {"number": 17, "order": 16, "type": "MATCHING", "content": {"stem": "Paragraph D", "options": heading_opts}, "correctAnswer": "v"},
        {"number": 18, "order": 17, "type": "MATCHING", "content": {"stem": "Paragraph E", "options": heading_opts}, "correctAnswer": "viii"},
        {"number": 19, "order": 18, "type": "MATCHING", "content": {"stem": "Paragraph F", "options": heading_opts}, "correctAnswer": "iii"},
        {"number": 20, "order": 19, "type": "MATCHING", "content": {"stem": "Peter Toohey", "options": ideas_opts}, "correctAnswer": "E"},
        {"number": 21, "order": 20, "type": "MATCHING", "content": {"stem": "Thomas Goetz", "options": ideas_opts}, "correctAnswer": "B"},
        {"number": 22, "order": 21, "type": "MATCHING", "content": {"stem": "John Eastwood", "options": ideas_opts}, "correctAnswer": "D"},
        {"number": 23, "order": 22, "type": "MATCHING", "content": {"stem": "Francoise Wemelsfelder", "options": ideas_opts}, "correctAnswer": "A"},
        {"number": 24, "order": 23, "type": "GAP_FILL", "content": {"stem": "For John Eastwood, the central feature of boredom is that people cannot 24 ________ , due to a failure in what he calls the 'attention system'", "blank": True}, "correctAnswer": "focus"},
        {"number": 25, "order": 24, "type": "GAP_FILL", "content": {"stem": "His team suggests that those for whom 25 ________ is an important aim in life may have problems in coping with boredom", "blank": True}, "correctAnswer": "pleasure"},
        {"number": 26, "order": 25, "type": "GAP_FILL", "content": {"stem": "whereas those who have the characteristic of 26 ________ can generally cope with it.", "blank": True}, "correctAnswer": "curiosity"},
    ]

    p3_text = build_passage(
        pages,
        [25, 26],
        para_starts=[
            "Artificial artists",
            "Can computers really",
            "The Painting Fool",
            "Human beings are",
            "To some extent,",
            "Simon Colton,",
            "Researchers like Colton",
            "But why did",
            "Where does this",
        ],
        replacements=[
            (".<frpressive pe", ". Impressive perhaps,"),
            ("prograrop±r's+", "programmer's"),
            ("ßigner of the I •ng 01,", "designer of the Painting Fool,"),
            ("tÅ y have", "they have"),
            ("peopl ouble", "people's double"),
        ],
    )

    p3_q_content = """Questions 27–31
Choose the correct letter, A, B, C or D.
Write the correct letter in boxes 27–31 on your answer sheet.

27 What is the writer suggesting about computer-produced works in the first paragraph?
A People's acceptance of them can vary considerably.
B A great deal of progress has already been attained in this field.
C They have had more success in some artistic genres than in others.
D The advances are not as significant as the public believes them to be.

28 According to Geraint Wiggins, why are many people worried by computer art?
A It is aesthetically inferior to human art.
B It may ultimately supersede human art.
C It undermines a fundamental human quality.
D It will lead to a deterioration in human ability.

29 What is a key difference between Aaron and the Painting Fool?
A its programmer's background
B public response to its work
C the source of its subject matter
D the technical standard of its output

30 What point does Simon Colton make in the fourth paragraph?
A Software-produced art is often dismissed as childish and simplistic.
B The same concepts of creativity should not be applied to all forms of art.
C It is unreasonable to expect a machine to be as imaginative as a human being.
D People tend to judge computer art and human art according to different criteria.

31 The writer refers to the paintings of a chair as an example of computer art which
A achieves a particularly striking effect.
B exhibits a certain level of genuine artistic skill.
C closely resembles that of a well-known artist.
D highlights the technical limitations of the software.

Questions 32–37
Complete each sentence with the correct ending, A–G below.
Write the correct letter, A–G, in boxes 32–37 on your answer sheet.

32 Simon Colton says it is important to consider the long-term view when
33 David Cope's EMI software surprised people by
34 Geraint Wiggins criticised Cope for not
35 Douglas Hofstadter claimed that EMI was
36 Audiences who had listened to EMI's music became angry after
37 The participants in David Moffat's study had to assess music without

List of Ideas
A generating work that was virtually indistinguishable from that of humans.
B knowing whether it was the work of humans or software.
C producing work entirely dependent on the imagination of its creator.
D comparing the artistic achievements of humans and computers.
E revealing the technical details of his program.
F persuading the public to appreciate computer art.
G discovering that it was the product of a computer program.

Questions 38–40
Do the following statements agree with the claims of the writer in Reading Passage 3?
In boxes 38–40 on your answer sheet, write
YES if the statement agrees with the claims of the writer
NO if the statement contradicts the claims of the writer
NOT GIVEN if it is impossible to say what the writer thinks about this

38 Moffat's research may help explain people's reactions to EMI.
39 The non-experts in Moffat's study all responded in a predictable way.
40 Justin Kruger's findings cast doubt on Paul Bloom's theory about people's prejudice towards computer art."""

    endings_opts = [
        {"label": "A", "text": "generating work that was virtually indistinguishable from that of humans."},
        {"label": "B", "text": "knowing whether it was the work of humans or software."},
        {"label": "C", "text": "producing work entirely dependent on the imagination of its creator."},
        {"label": "D", "text": "comparing the artistic achievements of humans and computers."},
        {"label": "E", "text": "revealing the technical details of his program."},
        {"label": "F", "text": "persuading the public to appreciate computer art."},
        {"label": "G", "text": "discovering that it was the product of a computer program."},
    ]
    ynng_opts = ynng_options()
    p3_questions = [
        {"number": 27, "order": 26, "type": "MULTIPLE_CHOICE", "content": {"stem": "What is the writer suggesting about computer-produced works in the first paragraph?", "options": [{"label": "A", "text": "People's acceptance of them can vary considerably."}, {"label": "B", "text": "A great deal of progress has already been attained in this field."}, {"label": "C", "text": "They have had more success in some artistic genres than in others."}, {"label": "D", "text": "The advances are not as significant as the public believes them to be."}]}, "correctAnswer": "B"},
        {"number": 28, "order": 27, "type": "MULTIPLE_CHOICE", "content": {"stem": "According to Geraint Wiggins, why are many people worried by computer art?", "options": [{"label": "A", "text": "It is aesthetically inferior to human art."}, {"label": "B", "text": "It may ultimately supersede human art."}, {"label": "C", "text": "It undermines a fundamental human quality."}, {"label": "D", "text": "It will lead to a deterioration in human ability."}]}, "correctAnswer": "C"},
        {"number": 29, "order": 28, "type": "MULTIPLE_CHOICE", "content": {"stem": "What is a key difference between Aaron and the Painting Fool?", "options": [{"label": "A", "text": "its programmer's background"}, {"label": "B", "text": "public response to its work"}, {"label": "C", "text": "the source of its subject matter"}, {"label": "D", "text": "the technical standard of its output"}]}, "correctAnswer": "C"},
        {"number": 30, "order": 29, "type": "MULTIPLE_CHOICE", "content": {"stem": "What point does Simon Colton make in the fourth paragraph?", "options": [{"label": "A", "text": "Software-produced art is often dismissed as childish and simplistic."}, {"label": "B", "text": "The same concepts of creativity should not be applied to all forms of art."}, {"label": "C", "text": "It is unreasonable to expect a machine to be as imaginative as a human being."}, {"label": "D", "text": "People tend to judge computer art and human art according to different criteria."}]}, "correctAnswer": "D"},
        {"number": 31, "order": 30, "type": "MULTIPLE_CHOICE", "content": {"stem": "The writer refers to the paintings of a chair as an example of computer art which", "options": [{"label": "A", "text": "achieves a particularly striking effect."}, {"label": "B", "text": "exhibits a certain level of genuine artistic skill."}, {"label": "C", "text": "closely resembles that of a well-known artist."}, {"label": "D", "text": "highlights the technical limitations of the software."}]}, "correctAnswer": "A"},
        {"number": 32, "order": 31, "type": "MATCHING", "content": {"stem": "Simon Colton says it is important to consider the long-term view when", "options": endings_opts}, "correctAnswer": "D"},
        {"number": 33, "order": 32, "type": "MATCHING", "content": {"stem": "David Cope's EMI software surprised people by", "options": endings_opts}, "correctAnswer": "A"},
        {"number": 34, "order": 33, "type": "MATCHING", "content": {"stem": "Geraint Wiggins criticised Cope for not", "options": endings_opts}, "correctAnswer": "E"},
        {"number": 35, "order": 34, "type": "MATCHING", "content": {"stem": "Douglas Hofstadter claimed that EMI was", "options": endings_opts}, "correctAnswer": "C"},
        {"number": 36, "order": 35, "type": "MATCHING", "content": {"stem": "Audiences who had listened to EMI's music became angry after", "options": endings_opts}, "correctAnswer": "G"},
        {"number": 37, "order": 36, "type": "MATCHING", "content": {"stem": "The participants in David Moffat's study had to assess music without", "options": endings_opts}, "correctAnswer": "B"},
        {"number": 38, "order": 37, "type": "TRUE_FALSE_NG", "content": {"stem": "Moffat's research may help explain people's reactions to EMI.", "options": ynng_opts}, "correctAnswer": "YES"},
        {"number": 39, "order": 38, "type": "TRUE_FALSE_NG", "content": {"stem": "The non-experts in Moffat's study all responded in a predictable way.", "options": ynng_opts}, "correctAnswer": "NOT GIVEN"},
        {"number": 40, "order": 39, "type": "TRUE_FALSE_NG", "content": {"stem": "Justin Kruger's findings cast doubt on Paul Bloom's theory about people's prejudice towards computer art.", "options": ynng_opts}, "correctAnswer": "NO"},
    ]

    t43_reading = {
        "title": "Test 43.C13.01 - Reading",
        "slug": "test-43-reading",
        "skill": "READING",
        "status": "DRAFT",
        "parts": [
            {"title": "Reading Passage 1", "content": f"{p1_text}\n\n{p1_q_content}", "questions": p1_questions},
            {"title": "Reading Passage 2", "content": f"{p2_text}\n\n{p2_q_content}", "questions": p2_questions},
            {"title": "Reading Passage 3", "content": f"{p3_text}\n\n{p3_q_content}", "questions": p3_questions},
        ],
    }

    return [t43_listening, t43_reading]

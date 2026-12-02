# Test 45: Cambridge 13 Test 3 - Listening (Test 45.C13.03)
from scripts.c13_helpers import (
    load_ocr_lines,
    clean_question_text,
    parse_mcq_questions,
    parse_choice_bank,
)


def get_test_45_listening():
    pages = load_ocr_lines()

    s1_content = """Questions 1–10
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

Moving to Banford City

Example
Linda recommends living in suburb of: Dalton

Accommodation
• Average rent: 1 £ ............... a month

Transport
• Linda travels to work by 2 ...............
• Limited 3 ............... in city centre
• Trains to London every 4 ............... minutes
• Poor train service at 5 ...............

Advantages of living in Banford
• New 6 ............... opened recently
• 7 ............... has excellent reputation
• Good 8 ............... on Bridge Street

Meet Linda
• Meet Linda on 9 ............... after 5.30 pm
• In the 10 ............... opposite the station"""

    s1_questions = [
        {"number": 1, "order": 0, "type": "GAP_FILL", "content": {"stem": "Average rent: 1 £ ________ a month", "blank": True}, "correctAnswer": "850", "acceptableAnswers": ["850", "£850"]},
        {"number": 2, "order": 1, "type": "GAP_FILL", "content": {"stem": "Linda travels to work by 2 ________", "blank": True}, "correctAnswer": "bike / bicycle", "acceptableAnswers": ["bike", "bicycle"]},
        {"number": 3, "order": 2, "type": "GAP_FILL", "content": {"stem": "Limited 3 ________ in city centre", "blank": True}, "correctAnswer": "parking"},
        {"number": 4, "order": 3, "type": "GAP_FILL", "content": {"stem": "Trains to London every 4 ________ minutes", "blank": True}, "correctAnswer": "30 / thirty", "acceptableAnswers": ["30", "thirty"]},
        {"number": 5, "order": 4, "type": "GAP_FILL", "content": {"stem": "Poor train service at 5 ________", "blank": True}, "correctAnswer": "weekend(s)", "acceptableAnswers": ["weekend", "weekends", "the weekend", "the weekends"]},
        {"number": 6, "order": 5, "type": "GAP_FILL", "content": {"stem": "New 6 ________ opened recently", "blank": True}, "correctAnswer": "cinema"},
        {"number": 7, "order": 6, "type": "GAP_FILL", "content": {"stem": "7 ________ has excellent reputation", "blank": True}, "correctAnswer": "hospital"},
        {"number": 8, "order": 7, "type": "GAP_FILL", "content": {"stem": "Good 8 ________ on Bridge Street", "blank": True}, "correctAnswer": "dentist"},
        {"number": 9, "order": 8, "type": "GAP_FILL", "content": {"stem": "Meet Linda on 9 ________ after 5.30 pm", "blank": True}, "correctAnswer": "Thursday"},
        {"number": 10, "order": 9, "type": "GAP_FILL", "content": {"stem": "In the 10 ________ opposite the station", "blank": True}, "correctAnswer": "café", "acceptableAnswers": ["café", "cafe"]},
    ]

    s2_content = """Questions 11–16
What advantage does the speaker mention for each of the following physical activities?
Choose SIX answers from the box and write the correct letter, A–G, next to Questions 11–16.

Advantages
A not dependent on season
B enjoyable
C low risk of injury
D fitness level unimportant
E sociable
F fast results
G motivating

Physical activities
11 using a gym
12 running
13 swimming
14 cycling
15 doing yoga
16 training with a personal trainer

Questions 17 and 18
Choose TWO letters, A–E.
For which TWO reasons does the speaker say people give up going to the gym?
A lack of time
B loss of confidence
C too much effort required
D high costs
E feeling less successful than others

Questions 19 and 20
Choose TWO letters, A–E.
Which TWO pieces of advice does the speaker give for setting goals?
A write goals down
B have achievable aims
C set a time limit
D give yourself rewards
E challenge yourself"""

    adv_opts = [
        {"label": "A", "text": "not dependent on season"},
        {"label": "B", "text": "enjoyable"},
        {"label": "C", "text": "low risk of injury"},
        {"label": "D", "text": "fitness level unimportant"},
        {"label": "E", "text": "sociable"},
        {"label": "F", "text": "fast results"},
        {"label": "G", "text": "motivating"},
    ]
    q17_opts = [
        {"label": "A", "text": "lack of time"},
        {"label": "B", "text": "loss of confidence"},
        {"label": "C", "text": "too much effort required"},
        {"label": "D", "text": "high costs"},
        {"label": "E", "text": "feeling less successful than others"},
    ]
    q19_opts = [
        {"label": "A", "text": "write goals down"},
        {"label": "B", "text": "have achievable aims"},
        {"label": "C", "text": "set a time limit"},
        {"label": "D", "text": "give yourself rewards"},
        {"label": "E", "text": "challenge yourself"},
    ]

    s2_questions = [
        {"number": 11, "order": 10, "type": "MATCHING", "content": {"stem": "using a gym", "options": adv_opts}, "correctAnswer": "F"},
        {"number": 12, "order": 11, "type": "MATCHING", "content": {"stem": "running", "options": adv_opts}, "correctAnswer": "D"},
        {"number": 13, "order": 12, "type": "MATCHING", "content": {"stem": "swimming", "options": adv_opts}, "correctAnswer": "A"},
        {"number": 14, "order": 13, "type": "MATCHING", "content": {"stem": "cycling", "options": adv_opts}, "correctAnswer": "B"},
        {"number": 15, "order": 14, "type": "MATCHING", "content": {"stem": "doing yoga", "options": adv_opts}, "correctAnswer": "C"},
        {"number": 16, "order": 15, "type": "MATCHING", "content": {"stem": "training with a personal trainer", "options": adv_opts}, "correctAnswer": "G"},
        {"number": 17, "order": 16, "type": "MULTIPLE_CHOICE", "content": {"stem": "For which TWO reasons does the speaker say people give up going to the gym? (Option 1)", "options": q17_opts}, "correctAnswer": "B", "acceptableAnswers": ["B", "C"]},
        {"number": 18, "order": 17, "type": "MULTIPLE_CHOICE", "content": {"stem": "For which TWO reasons does the speaker say people give up going to the gym? (Option 2)", "options": q17_opts}, "correctAnswer": "C", "acceptableAnswers": ["B", "C"]},
        {"number": 19, "order": 18, "type": "MULTIPLE_CHOICE", "content": {"stem": "Which TWO pieces of advice does the speaker give for setting goals? (Option 1)", "options": q19_opts}, "correctAnswer": "B", "acceptableAnswers": ["B", "D"]},
        {"number": 20, "order": 19, "type": "MULTIPLE_CHOICE", "content": {"stem": "Which TWO pieces of advice does the speaker give for setting goals? (Option 2)", "options": q19_opts}, "correctAnswer": "D", "acceptableAnswers": ["B", "D"]},
    ]

    s3_p58 = clean_question_text(
        pages,
        [58],
        replacements=[
            ("zestions 21—24", "Questions 21–24"),
            (">cose the correct letter", "Choose the correct letter"),
            ("What first inspired", "21 What first inspired"),
            ("Jim eventually decided", "22 Jim eventually decided"),
            ("When doing his experiments,", "23 When doing his experiments,"),
            ("What problem did Jim have with using ta", "24 What problem did Jim have with using tartrazine as a fabric dye?"),
            ("re+tibn", "reaction."),
            ("mak\n", "make the dye.\n"),
            ("on th\n", "on the internet.\n"),
            ("fabric i\n", "fabric in the dye.\n"),
        ],
    )
    s3_p59 = """Questions 25–30
What problem is identified with each of the following natural dyes?
Choose SIX answers from the box and write the correct letter, A–H, next to Questions 25–30.

Problems
A It is expensive.
B The colour is too strong.
C The colour is not long-lasting.
D It is very poisonous.
E It can damage the fabric.
F The colour may be unexpected.
G It is unsuitable for some fabrics.
H It is not generally available.

Natural dyes
25 turmeric
26 beetroot
27 Tyrian purple
28 logwood
29 cochineal
30 metal oxide"""
    s3_content = f"{s3_p58}\n\n{s3_p59}"
    mcq_21_24 = parse_mcq_questions(s3_p58, [21, 22, 23, 24], {21: "C", 22: "A", 23: "A", 24: "B"}, "ABC")
    prob_opts = [
        {"label": "A", "text": "It is expensive."},
        {"label": "B", "text": "The colour is too strong."},
        {"label": "C", "text": "The colour is not long-lasting."},
        {"label": "D", "text": "It is very poisonous."},
        {"label": "E", "text": "It can damage the fabric."},
        {"label": "F", "text": "The colour may be unexpected."},
        {"label": "G", "text": "It is unsuitable for some fabrics."},
        {"label": "H", "text": "It is not generally available."},
    ]
    s3_questions = mcq_21_24 + [
        {"number": 25, "order": 24, "type": "MATCHING", "content": {"stem": "turmeric", "options": prob_opts}, "correctAnswer": "C"},
        {"number": 26, "order": 25, "type": "MATCHING", "content": {"stem": "beetroot", "options": prob_opts}, "correctAnswer": "F"},
        {"number": 27, "order": 26, "type": "MATCHING", "content": {"stem": "Tyrian purple", "options": prob_opts}, "correctAnswer": "H"},
        {"number": 28, "order": 27, "type": "MATCHING", "content": {"stem": "logwood", "options": prob_opts}, "correctAnswer": "D"},
        {"number": 29, "order": 28, "type": "MATCHING", "content": {"stem": "cochineal", "options": prob_opts}, "correctAnswer": "A"},
        {"number": 30, "order": 29, "type": "MATCHING", "content": {"stem": "metal oxide", "options": prob_opts}, "correctAnswer": "E"},
    ]

    s4_content = """Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

The sleepy lizard (tiliqua rugosa)

Description
• They are common in Western and South Australia
• They are brown, but recognisable by their blue 31 ...............
• They are relatively large
• Their diet consists mainly of 32 ...............
• Their main predators are large birds and 33 ...............

Navigation study
• One study found that lizards can use the 34 ............... to help them navigate

Observations in the wild
• Observations show that these lizards keep the same 35 ............... for several years

What people want
• Possible reasons:
  – to improve the survival of their young
    (but little 36 ............... has been noted between parents and children)
  – to provide 37 ............... for female lizards

Tracking study
• A study was carried out using GPS systems attached to the 38 ............... of the lizards
• This provided information on the lizards' location and even the number of 39 ............... taken
• It appeared that the lizards were trying to avoid one another
• This may be in order to reduce chances of 40 ............... ."""

    s4_questions = [
        {"number": 31, "order": 30, "type": "GAP_FILL", "content": {"stem": "recognisable by their blue 31 ________", "blank": True}, "correctAnswer": "tongue(s)", "acceptableAnswers": ["tongue", "tongues"]},
        {"number": 32, "order": 31, "type": "GAP_FILL", "content": {"stem": "Their diet consists mainly of 32 ________", "blank": True}, "correctAnswer": "plants"},
        {"number": 33, "order": 32, "type": "GAP_FILL", "content": {"stem": "Their main predators are large birds and 33 ________", "blank": True}, "correctAnswer": "snakes"},
        {"number": 34, "order": 33, "type": "GAP_FILL", "content": {"stem": "lizards can use the 34 ________ to help them navigate", "blank": True}, "correctAnswer": "sky"},
        {"number": 35, "order": 34, "type": "GAP_FILL", "content": {"stem": "keep the same 35 ________ for several years", "blank": True}, "correctAnswer": "partner(s)", "acceptableAnswers": ["partner", "partners"]},
        {"number": 36, "order": 35, "type": "GAP_FILL", "content": {"stem": "(but little 36 ________ has been noted between parents and children)", "blank": True}, "correctAnswer": "contact"},
        {"number": 37, "order": 36, "type": "GAP_FILL", "content": {"stem": "to provide 37 ________ for female lizards", "blank": True}, "correctAnswer": "protection"},
        {"number": 38, "order": 37, "type": "GAP_FILL", "content": {"stem": "GPS systems attached to the 38 ________ of the lizards", "blank": True}, "correctAnswer": "tail(s)", "acceptableAnswers": ["tail", "tails"]},
        {"number": 39, "order": 38, "type": "GAP_FILL", "content": {"stem": "even the number of 39 ________ taken", "blank": True}, "correctAnswer": "steps"},
        {"number": 40, "order": 39, "type": "GAP_FILL", "content": {"stem": "reduce chances of 40 ________ .", "blank": True}, "correctAnswer": "injury / injuries", "acceptableAnswers": ["injury", "injuries"]},
    ]

    return {
        "title": "Test 45.C13.03 - Listening",
        "slug": "test-45-listening",
        "skill": "LISTENING",
        "status": "DRAFT",
        "parts": [
            {"title": "Section 1", "content": s1_content, "audioUrl": "/uploads/audio/test-45-section-1.mp3", "questions": s1_questions},
            {"title": "Section 2", "content": s2_content, "audioUrl": "/uploads/audio/test-45-section-2.mp3", "questions": s2_questions},
            {"title": "Section 3", "content": s3_content, "audioUrl": "/uploads/audio/test-45-section-3.mp3", "questions": s3_questions},
            {"title": "Section 4", "content": s4_content, "audioUrl": "/uploads/audio/test-45-section-4.mp3", "questions": s4_questions},
        ],
    }

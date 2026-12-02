# Test 46: Cambridge 13 Test 4 - Listening (Test 46.C13.04)
from scripts.c13_helpers import (
    load_ocr_lines,
    clean_question_text,
    parse_mcq_questions,
    parse_choice_bank,
)


def get_test_46_listening():
    pages = load_ocr_lines()

    s1_content = """Questions 1–10
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

Alex's Training

Example
Alex completed his training in 2014

About the applicant:
• At first, Alex did his training in the 1 ............... department.
• Alex didn't have a qualification from school in 2 ............... .
• Alex thinks he should have done the diploma in 3 ............... skills.
• Age of other trainees: the youngest was 4 ............... .

Benefits of doing training at JPNW:
• Lots of opportunities because of the size of the organisation.
• Trainees receive the same amount of 5 ............... as permanent staff.
• The training experience increases people's confidence a lot.
• Trainees go to 6 ............... one day per month.
• The company is in a convenient 7 ............... .

Advice for interview:
• Don't wear 8 ............... .
• Don't be 9 ............... .
• Make sure you 10 ............... ."""

    s1_questions = [
        {"number": 1, "order": 0, "type": "GAP_FILL", "content": {"stem": "Alex did his training in the 1 ________ department.", "blank": True}, "correctAnswer": "Finance"},
        {"number": 2, "order": 1, "type": "GAP_FILL", "content": {"stem": "Alex didn't have a qualification from school in 2 ________ .", "blank": True}, "correctAnswer": "Maths / Math / Mathematics", "acceptableAnswers": ["Maths", "Math", "Mathematics"]},
        {"number": 3, "order": 2, "type": "GAP_FILL", "content": {"stem": "Alex thinks he should have done the diploma in 3 ________ skills.", "blank": True}, "correctAnswer": "business"},
        {"number": 4, "order": 3, "type": "GAP_FILL", "content": {"stem": "Age of other trainees: the youngest was 4 ________ .", "blank": True}, "correctAnswer": "17 / seventeen", "acceptableAnswers": ["17", "seventeen"]},
        {"number": 5, "order": 4, "type": "GAP_FILL", "content": {"stem": "Trainees receive the same amount of 5 ________ as permanent staff.", "blank": True}, "correctAnswer": "holiday(s) / vacation(s)", "acceptableAnswers": ["holiday", "holidays", "vacation", "vacations"]},
        {"number": 6, "order": 5, "type": "GAP_FILL", "content": {"stem": "Trainees go to 6 ________ one day per month.", "blank": True}, "correctAnswer": "college"},
        {"number": 7, "order": 6, "type": "GAP_FILL", "content": {"stem": "The company is in a convenient 7 ________ .", "blank": True}, "correctAnswer": "location"},
        {"number": 8, "order": 7, "type": "GAP_FILL", "content": {"stem": "Don't wear 8 ________ .", "blank": True}, "correctAnswer": "jeans"},
        {"number": 9, "order": 8, "type": "GAP_FILL", "content": {"stem": "Don't be 9 ________ .", "blank": True}, "correctAnswer": "late"},
        {"number": 10, "order": 9, "type": "GAP_FILL", "content": {"stem": "Make sure you 10 ________ .", "blank": True}, "correctAnswer": "smile"},
    ]

    s2_p78 = clean_question_text(
        pages,
        [78],
        replacements=[
            ("A a sup of d rokh\\ g w»", "A a supply of drinking water."),
            ("16 If ther while th vi+re in the hut, they should", "16 If there is a storm while the visitors are in the hut, they should"),
            ("A &8nta e bu dri", "A contact the bus driver."),
            ("ergü&,' locator beacon.", "C use the emergency locator beacon."),
        ],
    )
    s2_p79 = """Questions 17–20
What information does Annie give about skiing on each of the following mountain trails?
Choose FOUR answers from the box and write the correct letter, A–F, next to Questions 17–20.

Information
A It has a good place to stop and rest.
B It is suitable for all abilities.
C It involves crossing a river.
D It demands a lot of skill.
E It may be closed in bad weather.
F It has some very narrow sections.

Mountain trails
17 Highland Trail
18 Pine Trail
19 Stony Trail
20 Loser's Trail"""
    s2_content = f"{s2_p78}\n\n{s2_p79}"
    mcq_11_16 = parse_mcq_questions(s2_p78, [11, 12, 13, 14, 15, 16], {11: "A", 12: "B", 13: "A", 14: "C", 15: "A", 16: "B"}, "ABC")
    info_opts = [
        {"label": "A", "text": "It has a good place to stop and rest."},
        {"label": "B", "text": "It is suitable for all abilities."},
        {"label": "C", "text": "It involves crossing a river."},
        {"label": "D", "text": "It demands a lot of skill."},
        {"label": "E", "text": "It may be closed in bad weather."},
        {"label": "F", "text": "It has some very narrow sections."},
    ]
    s2_questions = mcq_11_16 + [
        {"number": 17, "order": 16, "type": "MATCHING", "content": {"stem": "Highland Trail", "options": info_opts}, "correctAnswer": "B"},
        {"number": 18, "order": 17, "type": "MATCHING", "content": {"stem": "Pine Trail", "options": info_opts}, "correctAnswer": "D"},
        {"number": 19, "order": 18, "type": "MATCHING", "content": {"stem": "Stony Trail", "options": info_opts}, "correctAnswer": "A"},
        {"number": 20, "order": 19, "type": "MATCHING", "content": {"stem": "Loser's Trail", "options": info_opts}, "correctAnswer": "E"},
    ]

    s3_p80 = """Questions 21–26
Choose the correct letter, A, B or C.

Labels giving nutritional information on food packaging
21 What was Jack's attitude to nutritional food labels before this project?
A He didn't read everything on them.
B He didn't think they were important.
C He thought they were too complicated.

22 Alice says that before doing this project,
A she was unaware of what certain foods contained.
B she was too lazy to read food labels.
C she was only interested in the number of calories.

23 When discussing supermarket brands of pizza, Jack agrees with Alice that
A the list of ingredients is shocking.
B he will hesitate before buying pizza again.
C the nutritional label is misleading.

24 Jack prefers the daily value system to other labelling systems because it is
A more accessible.
B more logical.
C more comprehensive.

25 What surprised both students about one flavour of crisps?
A The percentage of artificial additives given was incorrect.
B The products did not contain any meat.
C The labels did not list all the ingredients.

26 What do the students think about research into the impact of nutritional food labelling?
A It did not produce clear results.
B It focused on the wrong people.
C It made unrealistic recommendations."""
    s3_p81 = """Questions 27 and 28
Choose TWO letters, A–E.
Which TWO things surprised the students about the traffic-light system for nutritional labels?
A its widespread use
B the fact that it is voluntary for supermarkets
C how little research was done before its introduction
D its unpopularity with food manufacturers
E the way that certain colours are used

Questions 29 and 30
Choose TWO letters, A–E.
Which TWO things are true about the participants in the study on the traffic-light system?
A They had low literacy levels.
B They were regular consumers of packaged food.
C They were selected randomly.
D They were from all socio-economic groups.
E They were interviewed face-to-face."""
    s3_content = f"{s3_p80}\n\n{s3_p81}"
    mcq_21_26 = parse_mcq_questions(s3_p80, [21, 22, 23, 24, 25, 26], {21: "A", 22: "A", 23: "C", 24: "C", 25: "B", 26: "A"}, "ABC")
    q27_opts = [
        {"label": "A", "text": "its widespread use"},
        {"label": "B", "text": "the fact that it is voluntary for supermarkets"},
        {"label": "C", "text": "how little research was done before its introduction"},
        {"label": "D", "text": "its unpopularity with food manufacturers"},
        {"label": "E", "text": "the way that certain colours are used"},
    ]
    q29_opts = [
        {"label": "A", "text": "They had low literacy levels."},
        {"label": "B", "text": "They were regular consumers of packaged food."},
        {"label": "C", "text": "They were selected randomly."},
        {"label": "D", "text": "They were from all socio-economic groups."},
        {"label": "E", "text": "They were interviewed face-to-face."},
    ]
    s3_questions = mcq_21_26 + [
        {"number": 27, "order": 26, "type": "MULTIPLE_CHOICE", "content": {"stem": "Which TWO things surprised the students about the traffic-light system for nutritional labels? (Option 1)", "options": q27_opts}, "correctAnswer": "B", "acceptableAnswers": ["B", "C"]},
        {"number": 28, "order": 27, "type": "MULTIPLE_CHOICE", "content": {"stem": "Which TWO things surprised the students about the traffic-light system for nutritional labels? (Option 2)", "options": q27_opts}, "correctAnswer": "C", "acceptableAnswers": ["B", "C"]},
        {"number": 29, "order": 28, "type": "MULTIPLE_CHOICE", "content": {"stem": "Which TWO things are true about the participants in the study on the traffic-light system? (Option 1)", "options": q29_opts}, "correctAnswer": "D", "acceptableAnswers": ["D", "E"]},
        {"number": 30, "order": 29, "type": "MULTIPLE_CHOICE", "content": {"stem": "Which TWO things are true about the participants in the study on the traffic-light system? (Option 2)", "options": q29_opts}, "correctAnswer": "E", "acceptableAnswers": ["D", "E"]},
    ]

    s4_content = """Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

The history of coffee

Coffee in the Arab world
• There was small-scale trade in wild coffee from Ethiopia.
• 1522: Coffee was approved in the Ottoman court as a type of medicine.
• 1623: In Constantinople, the ruler ordered the 31 ............... of every coffee house.

Coffee arrives in Europe (17th century)
• Coffee shops were compared to 32 ............... .
• They played an important part in social and 33 ............... changes.

Coffee and European colonisation
• European powers established coffee plantations in their colonies.
• Types of coffee were often named according to the 34 ............... they came from.
• In Brazil and the Caribbean, most cultivation depended on 35 ............... .
• In Java, coffee was used as a form of 36 ............... .
• Coffee became almost as important as 37 ............... .
• The move towards the consumption of 38 ............... in Britain did not also take place in the USA.

Coffee in the 19th century
• Prices dropped because of improvements in 39 ............... .
• Industrial workers found coffee helped them to work at 40 ............... ."""

    s4_questions = [
        {"number": 31, "order": 30, "type": "GAP_FILL", "content": {"stem": "the ruler ordered the 31 ________ of every coffee house.", "blank": True}, "correctAnswer": "destruction"},
        {"number": 32, "order": 31, "type": "GAP_FILL", "content": {"stem": "Coffee shops were compared to 32 ________ .", "blank": True}, "correctAnswer": "universities / university", "acceptableAnswers": ["universities", "university"]},
        {"number": 33, "order": 32, "type": "GAP_FILL", "content": {"stem": "They played an important part in social and 33 ________ changes.", "blank": True}, "correctAnswer": "political"},
        {"number": 34, "order": 33, "type": "GAP_FILL", "content": {"stem": "named according to the 34 ________ they came from.", "blank": True}, "correctAnswer": "port(s)", "acceptableAnswers": ["port", "ports"]},
        {"number": 35, "order": 34, "type": "GAP_FILL", "content": {"stem": "most cultivation depended on 35 ________ .", "blank": True}, "correctAnswer": "slaves / slavery", "acceptableAnswers": ["slaves", "slavery"]},
        {"number": 36, "order": 35, "type": "GAP_FILL", "content": {"stem": "In Java, coffee was used as a form of 36 ________ .", "blank": True}, "correctAnswer": "taxation"},
        {"number": 37, "order": 36, "type": "GAP_FILL", "content": {"stem": "Coffee became almost as important as 37 ________ .", "blank": True}, "correctAnswer": "sugar"},
        {"number": 38, "order": 37, "type": "GAP_FILL", "content": {"stem": "the consumption of 38 ________ in Britain did not also take place in the USA.", "blank": True}, "correctAnswer": "tea"},
        {"number": 39, "order": 38, "type": "GAP_FILL", "content": {"stem": "Prices dropped because of improvements in 39 ________ .", "blank": True}, "correctAnswer": "transportation"},
        {"number": 40, "order": 39, "type": "GAP_FILL", "content": {"stem": "Industrial workers found coffee helped them to work at 40 ________ .", "blank": True}, "correctAnswer": "night"},
    ]

    return {
        "title": "Test 46.C13.04 - Listening",
        "slug": "test-46-listening",
        "skill": "LISTENING",
        "status": "DRAFT",
        "parts": [
            {"title": "Section 1", "content": s1_content, "audioUrl": "/uploads/audio/test-46-section-1.mp3", "questions": s1_questions},
            {"title": "Section 2", "content": s2_content, "audioUrl": "/uploads/audio/test-46-section-2.mp3", "questions": s2_questions},
            {"title": "Section 3", "content": s3_content, "audioUrl": "/uploads/audio/test-46-section-3.mp3", "questions": s3_questions},
            {"title": "Section 4", "content": s4_content, "audioUrl": "/uploads/audio/test-46-section-4.mp3", "questions": s4_questions},
        ],
    }

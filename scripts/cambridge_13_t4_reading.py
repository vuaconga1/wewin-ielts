# Test 46: Cambridge 13 Test 4 - Reading (Test 46.C13.04)
from scripts.c13_helpers import (
    load_ocr_lines,
    build_passage,
    clean_question_text,
    parse_numbered_items,
    parse_mcq_questions,
    parse_choice_bank,
    tfng_options,
    ynng_options,
    letter_options,
)


def get_test_46_reading():
    pages = load_ocr_lines()

    # ==================== PASSAGE 1 ====================
    p1_text = build_passage(
        pages,
        [83, 84],
        para_starts=[
            "Cutty Sark:",
            "The nineteenth century",
            "The fastest commercial",
            "Cutty Sark's unusual",
            "Cutty Sark was built",
            "Willis's company",
            "Steam ships posed",
            "By 1878,",
            "The ship's next captain",
            "As competition from steam",
            "Badly damaged in a gale",
            "Dowman used Cutty Sark",
        ],
        replacements=[
            ("(i*ottish poet", "by the Scottish poet"),
            ("cott & Linton", "Scott & Linton"),
            ("Cutty S .p »ach", "Cutty Sark approached"),
        ],
    )

    p85_clean = clean_question_text(
        pages,
        [85],
        replacements=[
            ("bewveen the\nI-JK and China.", "between the UK and China."),
            ("Clippers were originally", "1 Clippers were originally"),
            ("Cutty Sark was given", "2 Cutty Sark was given"),
            ("The contract between", "3 The contract between"),
            ("John Willis wanted", "4 John Willis wanted"),
            ("Despite storm damage,", "5 Despite storm damage,"),
            ("The opening of the Suez", "6 The opening of the Suez"),
            ("Steam ships sometimes", "7 Steam ships sometimes"),
            ("Captain Woodget put", "8 Captain Woodget put"),
            ("„ as its main cargo during its most", "9 After 1880, Cutty Sark carried ............... as its main cargo during its most"),
        ],
    )
    p1_q_content = p85_clean
    tfng_opts = tfng_options()
    tfng_1_8 = parse_numbered_items(p85_clean, list(range(1, 9)))

    p1_gaps = [
        (9, "After 1880, Cutty Sark carried 9 ________ as its main cargo during its most successful time.", "wool"),
        (10, "As a captain and 10 ________ , Woodget was very skilled.", "navigator"),
        (11, "Ferreira went to Falmouth to repair damage that a 11 ________ had caused.", "gale"),
        (12, "Between 1923 and 1954, Cutty Sark was used for 12 ________ .", "training"),
        (13, "Cutty Sark has twice been damaged by 13 ________ in the 21st century.", "fire"),
    ]
    p1_questions = (
        [{"number": n, "order": n - 1, "type": "TRUE_FALSE_NG", "content": {"stem": tfng_1_8[n], "options": tfng_opts}, "correctAnswer": ans}
         for n, ans in [(1, "FALSE"), (2, "FALSE"), (3, "TRUE"), (4, "TRUE"), (5, "FALSE"), (6, "TRUE"), (7, "NOT GIVEN"), (8, "TRUE")]]
        + [{"number": n, "order": n - 1, "type": "GAP_FILL", "content": {"stem": st, "blank": True}, "correctAnswer": ans}
           for n, st, ans in p1_gaps]
    )

    # ==================== PASSAGE 2 ====================
    p2_text = build_passage(
        pages,
        [86, 87],
        para_starts=[
            "SAVING THE SOIL",
            "More than a third of the Earth's",
            "More than a third of the world's",
            "Peter Groffman,",
            "That means soils",
            "If the soil loses",
            "Agriculture is by far",
            "But these practices",
            "But over the past",
            "One of the people",
            "However, measures like",
            "But this is only",
            "For soils on the brink",
            "Whatever we do",
            "* Humus:",
        ],
        replacements=[
            ("ß)sourqeöarly a", "source of nearly all"),
            ("htteyihå e figh9dainst an i io", "hope in the fight against antibiotic-"),
            ("loseeqts p&-form these fu*pn", "loses its ability to perform these functions,"),
            ("g ob@l", "global"),
            ("problep)S8Péy a%jhåt's not easy.", "problems they face. That's not easy."),
            ("sy tei@fOr cl", "system for classifying"),
            ("More than a third of the world's", "A More than a third of the world's"),
            ("Peter Groffman,", "B Peter Groffman,"),
            ("If the soil loses", "C If the soil loses"),
            ("But these practices", "D But these practices"),
            ("One of the people", "E One of the people"),
            ("However, measures like", "F However, measures like"),
            ("But this is only", "G But this is only"),
        ],
        skip_exact={"A", "B", "C", "D", "E", "F", "G"},
    )

    p88_q14_17 = """Questions 14–17
Complete the summary below.
Write ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 14–17 on your answer sheet.

Why soil degradation could be a disaster for humans
Healthy soil contains a large variety of bacteria and other microorganisms, as well as plant remains and 14 ............... . It provides us with food and also with antibiotics, and its function in storing 15 ............... has a significant effect on the climate. In addition, it prevents damage to property and infrastructure because it holds 16 ............... .

If these microorganisms are lost, soil may lose its special properties. The main factor contributing to soil degradation is the 17 ............... carried out by humans."""
    p88_q18_21 = """Questions 18–21
Complete each sentence with the correct ending, A–F, below.
Write the correct letter, A–F, in boxes 18–21 on your answer sheet.

18 Nutrients contained in the unused parts of harvested crops
19 Synthetic fertilisers produced with the Haber-Bosch process
20 Addition of a mixture developed by Pius Floris to the soil
21 The idea of zero net soil degradation

A may improve the number and quality of plants growing there.
B may contain data from up to nine countries.
C may not be put back into the soil.
D may help governments to be more aware of soil-related issues.
E may cause damage to different aspects of the environment.
F may be better for use at a global level."""
    p88_clean = f"{p88_q14_17}\n\n{p88_q18_21}"
    p89_clean = clean_question_text(
        pages,
        [89],
        replacements=[
            ("Questions 22—25", "Questions 22–26"),
            ("a reference to one", "22 a reference to one"),
            ("an explanation of how", "23 an explanation of how"),
            ("examples of different", "24 examples of different"),
            ("a suggestion for a way", "25 a suggestion for a way"),
            ("a reason why it is difficult to provide an overview of soil +ation", "26 a reason why it is difficult to provide an overview of soil degradation"),
        ],
    )
    p2_q_content = f"{p88_clean}\n\n{p89_clean}"

    p2_gaps = [
        (14, "as well as plant remains and 14 ________ .", "minerals"),
        (15, "its function in storing 15 ________ has a significant effect on the climate.", "carbon"),
        (16, "it prevents damage to property and infrastructure because it holds 16 ________ .", "water"),
        (17, "The main factor contributing to soil degradation is the 17 ________ carried out by humans.", "agriculture"),
    ]
    items_18_21 = parse_numbered_items(p88_clean, [18, 19, 20, 21])
    endings_opts = [
        {"label": "A", "text": "may improve the number and quality of plants growing there."},
        {"label": "B", "text": "may contain data from up to nine countries."},
        {"label": "C", "text": "may not be put back into the soil."},
        {"label": "D", "text": "may help governments to be more aware of soil-related issues."},
        {"label": "E", "text": "may cause damage to different aspects of the environment."},
        {"label": "F", "text": "may be better for use at a global level."},
    ]
    items_22_26 = parse_numbered_items(p89_clean, [22, 23, 24, 25, 26])
    para_opts_ag = letter_options("ABCDEFG", "Paragraph ")

    p2_questions = (
        [{"number": n, "order": n - 1, "type": "GAP_FILL", "content": {"stem": st, "blank": True}, "correctAnswer": ans}
         for n, st, ans in p2_gaps]
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_18_21[n], "options": endings_opts}, "correctAnswer": ans}
           for n, ans in [(18, "C"), (19, "E"), (20, "A"), (21, "D")]]
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_22_26[n], "options": para_opts_ag}, "correctAnswer": ans}
           for n, ans in [(22, "E"), (23, "C"), (24, "F"), (25, "G"), (26, "F")]]
    )

    # ==================== PASSAGE 3 ====================
    p3_text = build_passage(
        pages,
        [90, 91],
        para_starts=[
            "Book Review",
            "The Happiness Industry:",
            "By William Davies",
            "'Happiness is the ultimate",
            "It is an astonishingly",
            "But as William Davies",
            "Bentham was also",
            "The Happiness Industry describes",
            "Modern industrial societies",
            "* 'behaviourism':",
        ],
        replacements=[
            ("importanc€>håd been!0üÅ t on the src", "importance had been thought on the subject"),
            ("encouragedÜtCthinili1)fib cost to the pu", "encouraged, at minimum cost to the public"),
            ("motiva&é •m • their lal", "motivate them in their labours."),
            ("shoul&b", "should be"),
        ],
    )

    p92_clean = clean_question_text(
        pages,
        [92],
        replacements=[
            ("What is the reviewer's", "27 What is the reviewer's"),
            ("The reviewer refers", "28 The reviewer refers"),
            ("According to Davies,", "29 According to Davies,"),
            ("tb*ffights umers•", "the rights of consumers."),
        ],
    )
    p93_clean = clean_question_text(
        pages,
        [93],
        replacements=[
            ("„ of food.", "32 ............... of food."),
        ],
    )
    p94_clean = clean_question_text(
        pages,
        [94],
        replacements=[
            ("One strength of", "35 One strength of"),
            ("It is more difficult", "36 It is more difficult"),
            ("Watson's ideas on", "37 Watson's ideas on"),
            ("Watson's ideas have", "38 Watson's ideas have"),
            ("The need for happiness", "39 The need for happiness"),
            ("oesåf tbpSlation.", "40 A main aim of government should be to increase the happiness of the population."),
        ],
    )
    p3_q_content = f"{p92_clean}\n\n{p93_clean}\n\n{p94_clean}"

    mcq_27_29 = parse_mcq_questions(p92_clean, [27, 28, 29], {27: "D", 28: "A", 29: "B"})
    word_opts = [
        {"label": "A", "text": "measurement"},
        {"label": "B", "text": "security"},
        {"label": "C", "text": "implementation"},
        {"label": "D", "text": "profits"},
        {"label": "E", "text": "observation"},
        {"label": "F", "text": "communication"},
        {"label": "G", "text": "preservation"},
    ]
    p3_sum_stems = [
        (30, "suggested a type of technology to improve 30 ________ for different Government departments.", "F"),
        (31, "developed a new way of printing banknotes to increase 31 ________", "B"),
        (32, "designed a method for the 32 ________ of food.", "G"),
        (33, "drew up plans for a prison which allowed the 33 ________ of prisoners at all times", "E"),
        (34, "investigated possibilities for its 34 ________ , and suggested some methods of doing this.", "A"),
    ]
    ynng_opts = ynng_options()
    ynng_35_40 = parse_numbered_items(p94_clean, [35, 36, 37, 38, 39, 40])

    p3_questions = (
        mcq_27_29
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": st, "options": word_opts}, "correctAnswer": ans}
           for n, st, ans in p3_sum_stems]
        + [{"number": n, "order": n - 1, "type": "TRUE_FALSE_NG", "content": {"stem": ynng_35_40[n], "options": ynng_opts}, "correctAnswer": ans}
           for n, ans in [(35, "YES"), (36, "NOT GIVEN"), (37, "NO"), (38, "NOT GIVEN"), (39, "YES"), (40, "NO")]]
    )

    return {
        "title": "Test 46.C13.04 - Reading",
        "slug": "test-46-reading",
        "skill": "READING",
        "status": "DRAFT",
        "parts": [
            {"title": "Reading Passage 1", "content": f"{p1_text}\n\n{p1_q_content}", "questions": p1_questions},
            {"title": "Reading Passage 2", "content": f"{p2_text}\n\n{p2_q_content}", "questions": p2_questions},
            {"title": "Reading Passage 3", "content": f"{p3_text}\n\n{p3_q_content}", "questions": p3_questions},
        ],
    }

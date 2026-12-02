# Test 44: Cambridge 13 Test 2 - Reading (Test 44.C13.02)
import re
from scripts.c13_helpers import (
    load_ocr_lines,
    build_passage,
    clean_question_text,
    parse_numbered_items,
    parse_mcq_questions,
    parse_choice_bank,
    tfng_options,
    letter_options,
)


def get_test_44_reading():
    pages = load_ocr_lines()

    # ==================== PASSAGE 1 ====================
    p1_text = build_passage(
        pages,
        [39, 40],
        para_starts=[
            "Bringing cinnamon",
            "Cinnamon is a sweet",
            "Toward the end",
            "Seeking the high",
            "When the Dutch",
            "In order to protect",
            "Then, in 1796",
        ],
        replacements=[
            ("ui{pti of spi", "consumption of spices."),
            ("Q9Hime, ccn@Åo", "By that time, cinnamon"),
        ],
    )

    p42_clean = clean_question_text(
        pages,
        [42],
        replacements=[
            ("Zestons 10—13", "Questions 10–13"),
            ("following statements agree", "Do the following statements agree"),
            ("nxes 10—13", "In boxes 10–13"),
            ("The Portuguese had", "10 The Portuguese had"),
            ("The Dutch took", "11 The Dutch took"),
            ("The trees planted", "12 The trees planted"),
            ("The spice trade maintained its economic importance during t", "13 The spice trade maintained its economic importance during the 19th"),
            ("entury", "century."),
            ("century\n", "century.\n"),
        ],
    )
    p1_q_content = f"{clean_question_text(pages, [41])}\n\n{p42_clean}"
    tfng_opts = tfng_options()
    tfng_10_13 = parse_numbered_items(p42_clean, [10, 11, 12, 13])

    p1_gaps = [
        (1, "added to 1 ________", "oils", None),
        (2, "used to show 2 ________ between people", "friendship", None),
        (3, "used for its sweet smell at 3 ________", "funerals", None),
        (4, "was an indication of a person's 4 ________", "wealth", None),
        (5, "known as a treatment for 5 ________ and other health problems", "indigestion", None),
        (6, "grown in 6 ________", "India", None),
        (7, "merchants used 7 ________ to bring it to the Mediterranean", "camels", None),
        (8, "arrived in the Mediterranean at 8 ________", "Alexandria", None),
        (9, "traders took it to 9 ________ and sold it to destinations around Europe", "Venice", None),
    ]
    p1_questions = [
        {"number": n, "order": n - 1, "type": "GAP_FILL", "content": {"stem": st, "blank": True}, "correctAnswer": ans}
        for n, st, ans, _ in p1_gaps
    ] + [
        {"number": n, "order": n - 1, "type": "TRUE_FALSE_NG", "content": {"stem": tfng_10_13[n], "options": tfng_opts}, "correctAnswer": ans}
        for n, ans in [(10, "TRUE"), (11, "FALSE"), (12, "NOT GIVEN"), (13, "FALSE")]
    ]

    # ==================== PASSAGE 2 ====================
    p2_text = build_passage(
        pages,
        [43, 44],
        para_starts=[
            "Oxytocin",
            "The positive and negative",
            "Oxytocin is a chemical",
            "Oxytocin's role",
            "Then, after a few years",
            "Another discovery",
            "There were signs",
            "Perhaps we should",
        ],
        replacements=[
            ("018 -'P&tudles have sh", "These follow-up studies have shown"),
            ("people who are overly sensitive@one", "people who are overly sensitive or prone"),
            ("Perhaps we ouldobi e såi", "Perhaps we should not be surprised"),
            ("Oxytocin is a chemical", "A Oxytocin is a chemical"),
            ("Oxytocin's role", "B Oxytocin's role"),
            ("Then, after a few years", "C Then, after a few years"),
            ("Another discovery", "D Another discovery"),
            ("There were signs", "E There were signs"),
            ("Perhaps we should", "F Perhaps we should"),
        ],
        skip_exact={"A", "B", "C", "D", "E", "F"},
    )

    p2_p45 = clean_question_text(
        pages,
        [45],
        replacements=[
            ("peoßle s feelings o", "people's feelings of"),
            ("18 People are more treSQiywhenGected by ox", "18 People are more trusting when affected by oxytocin."),
            ("19 Oxytocin i", "19 Oxytocin increases people's feelings of jealousy.\n20 The effect of oxytocin varies from one type of person to another."),
        ],
    )
    p2_q_content = f"{p2_p45}\n\n{clean_question_text(pages, [46], replacements=[('Questions 21-26', 'Questions 21–26')])}"
    items_14_17 = parse_numbered_items(p2_p45, [14, 15, 16, 17])
    items_18_20 = parse_numbered_items(p2_p45, [18, 19, 20])
    researcher_opts = [
        {"label": "A", "text": "Markus Heinrichs"},
        {"label": "B", "text": "Simone Shamay-Tsoory"},
        {"label": "C", "text": "Jennifer Bartz"},
        {"label": "D", "text": "Carolyn DeClerck"},
        {"label": "E", "text": "Carsten De Dreu"},
        {"label": "F", "text": "Sue Carter"},
    ]
    para_opts = letter_options("ABCDEF", "Paragraph ")

    p2_gaps = [
        (21, "came from research involving 21 ________ .", "animals"),
        (22, "humans produce oxytocin during 22 ________ .", "childbirth"),
        (23, "participants were given either oxytocin or a 23 ________ , reinforced the belief", "placebo"),
        (24, "participants took part in a 24 ________ revealed the negative emotions", "game"),
        (25, "lack of willingness to help 25 ________ while under the influence of oxytocin.", "strangers"),
        (26, "consider 26 ________ that are familiar to them in their own country", "names"),
    ]
    p2_questions = (
        [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_14_17[n], "options": para_opts}, "correctAnswer": ans}
         for n, ans in [(14, "B"), (15, "F"), (16, "B"), (17, "E")]]
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_18_20[n], "options": researcher_opts}, "correctAnswer": ans}
           for n, ans in [(18, "A"), (19, "B"), (20, "C")]]
        + [{"number": n, "order": n - 1, "type": "GAP_FILL", "content": {"stem": st, "blank": True}, "correctAnswer": ans}
           for n, st, ans in p2_gaps]
    )

    # ==================== PASSAGE 3 ====================
    p3_text = build_passage(
        pages,
        [47, 48],
        para_starts=[
            "MAKING THE MOST OF TRENDS",
            "Experts from Harvard",
            "Most managers can",
            "Many ignore trends",
            "One strategy, known",
            "A further example",
            "A more radical",
            "A third approach",
            "Once you have gained",
            "Trends – technological",
        ],
        replacements=[
            ("which the firm Coach created @xesponse", "which the firm Coach created in response"),
            ("climbin$årS).J d could use", "climbing stairs). The child could use"),
            ("tego@ asic", "category's basic"),
        ],
    )

    p3_p49 = clean_question_text(
        pages,
        [49],
        replacements=[
            ("Living q*me?", "Living programme?"),
            ("It was an extre8e]$ isky stråegy at the t'", "It was an extremely risky strategy at the time."),
            ("ME?", "ME2?"),
            ("D It was", "D It was"),
        ],
    )
    # Fix Q30-31 options if watermark broke them in OCR
    p3_p49_clean_30_31 = """Questions 27–31
Choose the correct letter, A, B, C or D.
Write the correct letter in boxes 27–31 on your answer sheet.

27 In the first paragraph, the writer says that most managers
A fail to spot the key consumer trends of the moment.
B make the mistake of focusing only on the principal consumer trends.
C misinterpret market research data relating to current consumer trends.
D are unaware of the significant impact that trends have on consumers' lives.

28 According to the third paragraph, Coach was anxious to
A follow what some of its competitors were doing.
B maintain its prices throughout its range.
C safeguard its reputation as a manufacturer of luxury goods.
D modify the entire look of its brand to suit the economic climate.

29 What point is made about Tesco's Greener Living programme?
A It did not require Tesco to modify its core business activities.
B It succeeded in attracting a more eco-conscious clientele.
C It was not the first time that Tesco had implemented such an initiative.
D Its main aim was to raise consumers' awareness of environmental issues.

30 What does the writer suggest about Nike's strategy?
A It was an extremely risky strategy at the time.
B It was a strategy that only a major company could afford to follow.
C It was the type of strategy that would not have been possible in the past.
D It was the kind of strategy which might appear to have few obvious benefits.

31 What was original about the ME2?
A It contained technology that had been developed for the sports industry.
B It appealed to young people who were keen to improve their physical fitness.
C It took advantage of a current trend for video games with colourful 3D graphics.
D It was a handheld game that addressed people's concerns about unhealthy lifestyles."""
    p3_p49 = p3_p49_clean_30_31
    p3_p50 = clean_question_text(
        pages,
        [50],
        replacements=[
            ("Zuestions 32—37", "Questions 32–37"),
            ("—20k at the following", "Look at the following"),
            ("Vetch each statement", "Match each statement"),
            ("3S\n", "NB "),
            ("It turned the notion", "32 It turned the notion"),
            ("It extended its offering", "33 It extended its offering"),
            ("It implemented an incentive", "34 It implemented an incentive"),
            ("It discovered that customers", "35 It discovered that customers"),
            ("It responded to a growing", "36 It responded to a growing"),
            ("It successfully avoided", "37 It successfully avoided"),
            ("unrelated produ\n", "unrelated product sector.\n"),
            ("charge its customer\n", "charge its customers less for its core products.\n"),
        ],
    )
    p3_p51 = clean_question_text(
        pages,
        [51],
        replacements=[
            ("Questions 3E40", "Questions 38–40"),
            ("If there are any", "38 If there are any"),
            ("If a current trend", "39 If a current trend"),
            ("If the consumers'", "40 If the consumers'"),
        ],
    )
    p3_q_content = f"{p3_p49}\n\n{p3_p50}\n\nQuestions 38–40\nComplete each sentence with the correct ending, A, B, C or D below.\nWrite the correct letter, A, B, C or D, in boxes 38–40 on your answer sheet.\n\n38 If there are any trend-related changes impacting on your category, you should\n39 If a current trend highlights a negative aspect of your category, you should\n40 If the consumers' new focus has an increasing lack of connection with your offering, you should\n\nA employ a combination of strategies to maintain your consumer base.\nB identify the most appropriate innovation strategy to use.\nC emphasise your brand's traditional values with the counteract-and-affirm strategy.\nD use the combine-and-transcend strategy to integrate the two worlds."

    mcq_27_31 = parse_mcq_questions(p3_p49, [27, 28, 29, 30, 31], {27: "D", 28: "C", 29: "A", 30: "D", 31: "D"})
    items_32_37 = parse_numbered_items(p3_p50, [32, 33, 34, 35, 36, 37])
    company_opts = [
        {"label": "A", "text": "Coach"},
        {"label": "B", "text": "Tesco"},
        {"label": "C", "text": "Nike"},
        {"label": "D", "text": "iToys"},
    ]
    items_38_40 = parse_numbered_items(p3_p51, [38, 39, 40])
    ending_opts = [
        {"label": "A", "text": "employ a combination of strategies to maintain your consumer base."},
        {"label": "B", "text": "identify the most appropriate innovation strategy to use."},
        {"label": "C", "text": "emphasise your brand's traditional values with the counteract-and-affirm strategy."},
        {"label": "D", "text": "use the combine-and-transcend strategy to integrate the two worlds."},
    ]

    p3_questions = (
        mcq_27_31
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_32_37[n], "options": company_opts}, "correctAnswer": ans}
           for n, ans in [(32, "D"), (33, "C"), (34, "B"), (35, "A"), (36, "C"), (37, "A")]]
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_38_40[n], "options": ending_opts}, "correctAnswer": ans}
           for n, ans in [(38, "B"), (39, "C"), (40, "D")]]
    )

    return {
        "title": "Test 44.C13.02 - Reading",
        "slug": "test-44-reading",
        "skill": "READING",
        "status": "DRAFT",
        "parts": [
            {"title": "Reading Passage 1", "content": f"{p1_text}\n\n{p1_q_content}", "questions": p1_questions},
            {"title": "Reading Passage 2", "content": f"{p2_text}\n\n{p2_q_content}", "questions": p2_questions},
            {"title": "Reading Passage 3", "content": f"{p3_text}\n\n{p3_q_content}", "questions": p3_questions},
        ],
    }

# Test 45: Cambridge 13 Test 3 - Reading (Test 45.C13.03)
from scripts.c13_helpers import (
    load_ocr_lines,
    build_passage,
    clean_question_text,
    parse_numbered_items,
    parse_choice_bank,
    tfng_options,
    letter_options,
)


def get_test_45_reading():
    pages = load_ocr_lines()

    # ==================== PASSAGE 1 ====================
    p1_text = build_passage(
        pages,
        [61, 62],
        para_starts=[
            "The coconut palm",
            "For millennia,",
            "Typically, we envisage",
            "Coconut palms produce",
            "Inside the shell",
            "Their biology would",
            "There have been centuries",
        ],
        replacements=[
            ("duitæs", "industries"),
            ("PaciQs-ånd w", "Pacific and"),
        ],
    )

    p1_table = """Questions 1–8
Complete the table below.
Choose ONE WORD ONLY from the passage for each answer.
Write your answers in boxes 1–8 on your answer sheet.

THE COCONUT PALM

| Part | Description | Uses |
| --- | --- | --- |
| trunk | up to 30 metres | timber for houses and the making of 1 ............... |
| leaves | up to 6 metres long | to make brushes |
| flowers | at the top of the trunk | stems provide sap, used as a drink or a source of 2 ............... |
| fruits | outer layer | |
| fruits | middle layer (coir fibres) | used for 3 ..............., etc. |
| fruits | inner layer (shell) | a source of 4 ...............<br>(when halved) for 5 ............... |
| fruits | coconut water | a drink<br>a source of 6 ............... for other plants |
| fruits | coconut flesh | oil and milk for cooking and 7 ...............<br>glycerine (an ingredient in 8 ...............) |"""

    p64_clean = clean_question_text(
        pages,
        [64],
        replacements=[
            ("Ouestions 9—13", "Questions 9–13"),
            ("boxes 9—13", "In boxes 9–13"),
            ("Coconut seeds need", "9 Coconut seeds need"),
            ("Coconuts were probably", "10 Coconuts were probably"),
            ("Coconuts found on", "11 Coconuts found on"),
            ("All the coconuts", "12 All the coconuts"),
            ("Coconuts are cultivated in different ways in America and the", "13 Coconuts are cultivated in different ways in America and the Pacific."),
        ],
    )
    p1_q_content = f"{p1_table}\n\n{p64_clean}"
    tfng_opts = tfng_options()
    tfng_9_13 = parse_numbered_items(p64_clean, [9, 10, 11, 12, 13])

    p1_gaps = [
        (1, "timber for houses and the making of 1 ________", "furniture"),
        (2, "used as a drink or a source of 2 ________", "sugar"),
        (3, "used for 3 ________ , etc.", "ropes"),
        (4, "a source of 4 ________", "charcoal"),
        (5, "(when halved) for 5 ________", "bowls"),
        (6, "a source of 6 ________ for other plants", "hormones"),
        (7, "oil and milk for cooking and 7 ________", "cosmetics"),
        (8, "glycerine (an ingredient in 8 ________ )", "dynamite"),
    ]
    p1_questions = [
        {"number": n, "order": n - 1, "type": "GAP_FILL", "content": {"stem": st, "blank": True}, "correctAnswer": ans}
        for n, st, ans in p1_gaps
    ] + [
        {"number": n, "order": n - 1, "type": "TRUE_FALSE_NG", "content": {"stem": tfng_9_13[n], "options": tfng_opts}, "correctAnswer": ans}
        for n, ans in [(9, "FALSE"), (10, "FALSE"), (11, "NOT GIVEN"), (12, "TRUE"), (13, "NOT GIVEN")]
    ]

    # ==================== PASSAGE 2 ====================
    p2_text = build_passage(
        pages,
        [65, 66],
        para_starts=[
            "How baby talk",
            "The typical way",
            "Early language exposure",
            "Fathers don't use",
            "Scientists from the University",
            "Another study suggests",
            "In a study published",
        ],
        replacements=[
            ("•as mothe* nd that's", "as mothers, and that's"),
            ("over,XVänDam expl", "over,' VanDam explains."),
            ("tÅ usands", "thousands"),
            ("Nairån", "Nairán"),
            ("ßNRati A demy", "the National Academy"),
            ("tö&tart practici", "to start practising"),
            ("The typical way", "A The typical way"),
            ("Early language exposure", "B Early language exposure"),
            ("Fathers don't use", "C Fathers don't use"),
            ("Scientists from the University", "D Scientists from the University"),
            ("Another study suggests", "E Another study suggests"),
            ("In a study published", "F In a study published"),
        ],
        skip_exact={"A", "B", "C", "D", "E", "F"},
    )

    p67_clean = clean_question_text(
        pages,
        [67],
        replacements=[
            ("Nairån Ramire eza", "Nairán Ramírez-Esparza"),
            ("Patricia Kupl", "Patricia Kuhl"),
            ("the importance of adults", "14 the importance of adults"),
            ("the connection between what", "15 the connection between what"),
            ("the advantage for the baby", "16 the advantage for the baby"),
            ("the connection between the amount", "17 the connection between the amount"),
        ],
    )
    p68_clean = clean_question_text(
        pages,
        [68],
        replacements=[
            ("of types of speech gigh ey c+Å", "of types of speech which they can practise."),
            ("th0*Who haqh rd a lot ofPb", "those who had heard a lot of baby talk"),
            ("a reference to a change", "24 a reference to a change"),
            ("an example of what some", "25 an example of what some"),
            ("a mention of babies'", "26 a mention of babies'"),
        ],
    )
    p2_q_content = f"{p67_clean}\n\n{p68_clean}"

    items_14_17 = parse_numbered_items(p67_clean, [14, 15, 16, 17])
    res_opts_14_17 = [
        {"label": "A", "text": "Mark VanDam"},
        {"label": "B", "text": "Nairán Ramírez-Esparza"},
        {"label": "C", "text": "Patricia Kuhl"},
    ]
    items_24_26 = parse_numbered_items(p68_clean, [24, 25, 26])
    para_opts_af = letter_options("ABCDEF", "Paragraph ")

    p2_gaps = [
        (18, "used 18 ________ , together with specialised computer programs", "recording devices", None),
        (19, "revealed that 19 ________ tended not to modify their ordinary speech patterns", "fathers / dads", ["fathers", "dads"]),
        (20, "According to an idea known as the 20 ________ , they may use a more adult type of speech", "bridge hypothesis", None),
        (21, "expands the baby's 21 ________ of types of speech", "repertoire", None),
        (22, "using special 22 ________ that the babies were equipped with.", "(audio-recording) vests", ["vests", "audio-recording vests", "audio recording vests"]),
        (23, "had a much larger 23 ________ than those who had not.", "vocabulary", None),
    ]
    p2_questions = (
        [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_14_17[n], "options": res_opts_14_17}, "correctAnswer": ans}
         for n, ans in [(14, "B"), (15, "C"), (16, "A"), (17, "B")]]
        + [
            {"number": n, "order": n - 1, "type": "GAP_FILL", "content": {"stem": st, "blank": True}, "correctAnswer": ans, **({"acceptableAnswers": acc} if acc else {})}
            for n, st, ans, acc in p2_gaps
        ]
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_24_26[n], "options": para_opts_af}, "correctAnswer": ans}
           for n, ans in [(24, "F"), (25, "A"), (26, "E")]]
    )

    # ==================== PASSAGE 3 ====================
    p3_text = build_passage(
        pages,
        [69, 70],
        para_starts=[
            "Whatever happened",
            "New research sheds",
            "The Harappan Civilisation",
            "'There is plenty",
            "Some have claimed",
            "A research team",
            "Now, research published",
            "It has long",
            "Petrie and Singh's",
            "Petrie believes",
        ],
        replacements=[
            ("arop@., 00 B", "around 2100 BC,"),
            ("startedqt&be", "started to be"),
            ("demi* a mille", "demise, a millennium"),
            ("e*åmln", "examining"),
            ("$>lso looking at h", "also looking at whether"),
            ("netwoö& t a ep", "networks that the population"),
            ("Petrie belie at #ehaeologists", "Petrie believes that archaeologists"),
            ("The Harappan Civilisation", "A The Harappan Civilisation"),
            ("'There is plenty", "B 'There is plenty"),
            ("Some have claimed", "C Some have claimed"),
            ("A research team", "D A research team"),
            ("Now, research published", "E Now, research published"),
            ("It has long", "F It has long"),
            ("Petrie and Singh's", "G Petrie and Singh's"),
            ("Petrie believes", "H Petrie believes"),
        ],
        skip_exact={"A", "B", "C", "D", "E", "F", "G", "H"},
    )

    p71_clean = clean_question_text(
        pages,
        [71],
        replacements=[
            ("proposed explanations", "27 proposed explanations"),
            ("reference to a present-day", "28 reference to a present-day"),
            ("a difference between", "29 a difference between"),
            ("a description of some", "30 a description of some"),
            ("reference to the discovery", "31 reference to the discovery"),
        ],
    )
    p72_clean = clean_question_text(pages, [72], replacements=[("their agri*", "their agricultural")])
    p73_clean = clean_question_text(
        pages,
        [73],
        replacements=[
            ("Finding further information", "37 Finding further information"),
            ("Examining previous patterns", "38 Examining previous patterns"),
            ("Rough calculations indicate", "39 Rough calculations indicate"),
            ("Information about the decline", "40 Information about the decline"),
        ],
    )
    p3_q_content = f"{p71_clean}\n\n{p72_clean}\n\n{p73_clean}"

    items_27_31 = parse_numbered_items(p71_clean, [27, 28, 29, 30, 31])
    para_opts_ah = letter_options("ABCDEFGH", "Paragraph ")
    items_37_40 = parse_numbered_items(p73_clean, [37, 38, 39, 40])
    res_opts_37_40 = [
        {"label": "A", "text": "Cameron Petrie"},
        {"label": "B", "text": "Ravindanath Singh"},
        {"label": "C", "text": "Yama Dixit"},
        {"label": "D", "text": "David Hodell"},
    ]

    p3_gaps = [
        (32, "By collecting the 32 ________ of snails and analysing them", "shells"),
        (33, "evidence of a change in water levels in a 33 ________ in the region.", "lake"),
        (34, "This occurred when there was less 34 ________ than evaporation", "rainfall"),
        (35, "using archaeological records to look at 35 ________ from five millennia ago", "grains"),
        (36, "examining objects including 36 ________ , so as to find out about links", "pottery"),
    ]
    p3_questions = (
        [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_27_31[n], "options": para_opts_ah}, "correctAnswer": ans}
         for n, ans in [(27, "C"), (28, "H"), (29, "A"), (30, "B"), (31, "D")]]
        + [{"number": n, "order": n - 1, "type": "GAP_FILL", "content": {"stem": st, "blank": True}, "correctAnswer": ans}
           for n, st, ans in p3_gaps]
        + [{"number": n, "order": n - 1, "type": "MATCHING", "content": {"stem": items_37_40[n], "options": res_opts_37_40}, "correctAnswer": ans}
           for n, ans in [(37, "B"), (38, "A"), (39, "D"), (40, "C")]]
    )

    return {
        "title": "Test 45.C13.03 - Reading",
        "slug": "test-45-reading",
        "skill": "READING",
        "status": "DRAFT",
        "parts": [
            {"title": "Reading Passage 1", "content": f"{p1_text}\n\n{p1_q_content}", "questions": p1_questions},
            {"title": "Reading Passage 2", "content": f"{p2_text}\n\n{p2_q_content}", "questions": p2_questions},
            {"title": "Reading Passage 3", "content": f"{p3_text}\n\n{p3_q_content}", "questions": p3_questions},
        ],
    }

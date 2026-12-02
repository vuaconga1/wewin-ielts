# Test 44: Cambridge 13 Test 2 - Listening (Test 44.C13.02)

def get_test_44_listening():
    s1_content = """Questions 1–10
Complete the notes below.
Write ONE WORD AND/OR A NUMBER for each answer.

South City Cycling Club

Example
Name of club secretary: Jim Hunter

Membership
• Full membership costs $260; this covers cycling and 1 ............... all over Australia
• Recreational membership costs $108
• Cost of membership includes the club fee and 2 ...............
• The club kit is made by a company called 3 ...............

Training rides
• Chance to improve cycling skills and fitness
• Level B: speed about 4 ............... kph
• Weekly sessions
  – Tuesdays at 5.30 am, meet at the 5 ...............
  – Thursdays at 5.30 am, meet at the entrance to the 6 ...............

Further information
• Rides are about an hour and a half
• Members often have 7 ............... together afterwards
• There is not always a 8 ............... with the group on these rides
• Check and print the 9 ............... on the website beforehand
• Bikes must have 10 ............... ."""

    s1_questions = [
        {"number": 1, "order": 0, "type": "GAP_FILL", "content": {"stem": "this covers cycling and 1 ________ all over Australia", "blank": True}, "correctAnswer": "races"},
        {"number": 2, "order": 1, "type": "GAP_FILL", "content": {"stem": "Cost of membership includes the club fee and 2 ________", "blank": True}, "correctAnswer": "insurance"},
        {"number": 3, "order": 2, "type": "GAP_FILL", "content": {"stem": "The club kit is made by a company called 3 ________", "blank": True}, "correctAnswer": "Jerriz"},
        {"number": 4, "order": 3, "type": "GAP_FILL", "content": {"stem": "Level B: speed about 4 ________ kph", "blank": True}, "correctAnswer": "25 / twenty-five", "acceptableAnswers": ["25", "twenty-five", "twenty five"]},
        {"number": 5, "order": 4, "type": "GAP_FILL", "content": {"stem": "Tuesdays at 5.30 am, meet at the 5 ________", "blank": True}, "correctAnswer": "stadium"},
        {"number": 6, "order": 5, "type": "GAP_FILL", "content": {"stem": "Thursdays at 5.30 am, meet at the entrance to the 6 ________", "blank": True}, "correctAnswer": "park"},
        {"number": 7, "order": 6, "type": "GAP_FILL", "content": {"stem": "Members often have 7 ________ together afterwards", "blank": True}, "correctAnswer": "coffee"},
        {"number": 8, "order": 7, "type": "GAP_FILL", "content": {"stem": "There is not always a 8 ________ with the group on these rides", "blank": True}, "correctAnswer": "leader"},
        {"number": 9, "order": 8, "type": "GAP_FILL", "content": {"stem": "Check and print the 9 ________ on the website beforehand", "blank": True}, "correctAnswer": "route"},
        {"number": 10, "order": 9, "type": "GAP_FILL", "content": {"stem": "Bikes must have 10 ________ .", "blank": True}, "correctAnswer": "lights"},
    ]

    s2_content = """Questions 11–16
Choose the correct letter, A, B or C.

Information on company volunteering projects
11 How much time for volunteering does the company allow per employee?
A two hours per week
B one day per month
C 8 hours per year

12 In feedback almost all employees said that volunteering improved their
A chances of promotion.
B job satisfaction.
C relationships with colleagues.

13 Last year some staff helped unemployed people with their
A literacy skills.
B job applications.
C communication skills.

14 This year the company will start a new volunteering project with a local
A school.
B park.
C charity.

15 Where will the Digital Inclusion Day be held?
A at the company's training facility
B at a college
C in a community centre

16 What should staff do if they want to take part in the Digital Inclusion Day?
A fill in a form
B attend a training workshop
C get permission from their manager

Questions 17 and 18
Choose TWO letters, A–E.
What TWO things are mentioned about the participants on the last Digital Inclusion Day?
A They were all over 70.
B They never used their computer.
C Their phones were mostly old-fashioned.
D They only used their phones for making calls.
E They initially showed little interest.

Questions 19 and 20
Choose TWO letters, A–E.
What TWO activities on the last Digital Inclusion Day did participants describe as useful?
A learning to use tablets
B communicating with family
C shopping online
D playing online games
E sending emails"""

    q17_opts = [
        {"label": "A", "text": "They were all over 70."},
        {"label": "B", "text": "They never used their computer."},
        {"label": "C", "text": "Their phones were mostly old-fashioned."},
        {"label": "D", "text": "They only used their phones for making calls."},
        {"label": "E", "text": "They initially showed little interest."},
    ]
    q19_opts = [
        {"label": "A", "text": "learning to use tablets"},
        {"label": "B", "text": "communicating with family"},
        {"label": "C", "text": "shopping online"},
        {"label": "D", "text": "playing online games"},
        {"label": "E", "text": "sending emails"},
    ]
    s2_questions = [
        {"number": 11, "order": 10, "type": "MULTIPLE_CHOICE", "content": {"stem": "How much time for volunteering does the company allow per employee?", "options": [{"label": "A", "text": "two hours per week"}, {"label": "B", "text": "one day per month"}, {"label": "C", "text": "8 hours per year"}]}, "correctAnswer": "C"},
        {"number": 12, "order": 11, "type": "MULTIPLE_CHOICE", "content": {"stem": "In feedback almost all employees said that volunteering improved their", "options": [{"label": "A", "text": "chances of promotion."}, {"label": "B", "text": "job satisfaction."}, {"label": "C", "text": "relationships with colleagues."}]}, "correctAnswer": "B"},
        {"number": 13, "order": 12, "type": "MULTIPLE_CHOICE", "content": {"stem": "Last year some staff helped unemployed people with their", "options": [{"label": "A", "text": "literacy skills."}, {"label": "B", "text": "job applications."}, {"label": "C", "text": "communication skills."}]}, "correctAnswer": "C"},
        {"number": 14, "order": 13, "type": "MULTIPLE_CHOICE", "content": {"stem": "This year the company will start a new volunteering project with a local", "options": [{"label": "A", "text": "school."}, {"label": "B", "text": "park."}, {"label": "C", "text": "charity."}]}, "correctAnswer": "B"},
        {"number": 15, "order": 14, "type": "MULTIPLE_CHOICE", "content": {"stem": "Where will the Digital Inclusion Day be held?", "options": [{"label": "A", "text": "at the company's training facility"}, {"label": "B", "text": "at a college"}, {"label": "C", "text": "in a community centre"}]}, "correctAnswer": "B"},
        {"number": 16, "order": 15, "type": "MULTIPLE_CHOICE", "content": {"stem": "What should staff do if they want to take part in the Digital Inclusion Day?", "options": [{"label": "A", "text": "fill in a form"}, {"label": "B", "text": "attend a training workshop"}, {"label": "C", "text": "get permission from their manager"}]}, "correctAnswer": "A"},
        {"number": 17, "order": 16, "type": "MULTIPLE_CHOICE", "content": {"stem": "What TWO things are mentioned about the participants on the last Digital Inclusion Day? (Option 1)", "options": q17_opts}, "correctAnswer": "C", "acceptableAnswers": ["C", "E"]},
        {"number": 18, "order": 17, "type": "MULTIPLE_CHOICE", "content": {"stem": "What TWO things are mentioned about the participants on the last Digital Inclusion Day? (Option 2)", "options": q17_opts}, "correctAnswer": "E", "acceptableAnswers": ["C", "E"]},
        {"number": 19, "order": 18, "type": "MULTIPLE_CHOICE", "content": {"stem": "What TWO activities on the last Digital Inclusion Day did participants describe as useful? (Option 1)", "options": q19_opts}, "correctAnswer": "B", "acceptableAnswers": ["B", "D"]},
        {"number": 20, "order": 19, "type": "MULTIPLE_CHOICE", "content": {"stem": "What TWO activities on the last Digital Inclusion Day did participants describe as useful? (Option 2)", "options": q19_opts}, "correctAnswer": "D", "acceptableAnswers": ["B", "D"]},
    ]

    s3_content = """Questions 21–25
Choose the correct letter, A, B or C.

Planning a presentation on nanotechnology
21 Russ says that his difficulty in planning the presentation is due to
A his lack of knowledge about the topic.
B his uncertainty about what he should try to achieve.
C the short time that he has for preparation.

22 Russ and his tutor agree that his approach in the presentation will be
A to concentrate on how nanotechnology is used in one field.
B to follow the chronological development of nanotechnology.
C to show the range of applications of nanotechnology.

23 In connection with slides, the tutor advises Russ to
A talk about things that he can find slides to illustrate.
B look for slides to illustrate the points he makes.
C consider omitting slides altogether.

24 They both agree that the best way for Russ to start his presentation is
A to encourage the audience to talk.
B to explain what Russ intends to do.
C to provide an example.

25 What does the tutor advise Russ to do next while preparing his presentation?
A summarise the main point he wants to make
B read the notes he has already made
C list the topics he wants to cover

Questions 26–30
What comments do the speakers make about each of the following aspects of Russ's previous presentation?
Choose FIVE answers from the box and write the correct letter, A–G, next to Questions 26–30.

Comments
A lacked a conclusion
B useful in the future
C not enough
D sometimes distracting
E showed originality
F covered a wide range
G not too technical

Aspects of Russ's previous presentation
26 structure
27 eye contact
28 body language
29 choice of words
30 handouts"""

    comment_opts = [
        {"label": "A", "text": "lacked a conclusion"},
        {"label": "B", "text": "useful in the future"},
        {"label": "C", "text": "not enough"},
        {"label": "D", "text": "sometimes distracting"},
        {"label": "E", "text": "showed originality"},
        {"label": "F", "text": "covered a wide range"},
        {"label": "G", "text": "not too technical"},
    ]
    s3_questions = [
        {"number": 21, "order": 20, "type": "MULTIPLE_CHOICE", "content": {"stem": "Russ says that his difficulty in planning the presentation is due to", "options": [{"label": "A", "text": "his lack of knowledge about the topic."}, {"label": "B", "text": "his uncertainty about what he should try to achieve."}, {"label": "C", "text": "the short time that he has for preparation."}]}, "correctAnswer": "B"},
        {"number": 22, "order": 21, "type": "MULTIPLE_CHOICE", "content": {"stem": "Russ and his tutor agree that his approach in the presentation will be", "options": [{"label": "A", "text": "to concentrate on how nanotechnology is used in one field."}, {"label": "B", "text": "to follow the chronological development of nanotechnology."}, {"label": "C", "text": "to show the range of applications of nanotechnology."}]}, "correctAnswer": "A"},
        {"number": 23, "order": 22, "type": "MULTIPLE_CHOICE", "content": {"stem": "In connection with slides, the tutor advises Russ to", "options": [{"label": "A", "text": "talk about things that he can find slides to illustrate."}, {"label": "B", "text": "look for slides to illustrate the points he makes."}, {"label": "C", "text": "consider omitting slides altogether."}]}, "correctAnswer": "C"},
        {"number": 24, "order": 23, "type": "MULTIPLE_CHOICE", "content": {"stem": "They both agree that the best way for Russ to start his presentation is", "options": [{"label": "A", "text": "to encourage the audience to talk."}, {"label": "B", "text": "to explain what Russ intends to do."}, {"label": "C", "text": "to provide an example."}]}, "correctAnswer": "C"},
        {"number": 25, "order": 24, "type": "MULTIPLE_CHOICE", "content": {"stem": "What does the tutor advise Russ to do next while preparing his presentation?", "options": [{"label": "A", "text": "summarise the main point he wants to make"}, {"label": "B", "text": "read the notes he has already made"}, {"label": "C", "text": "list the topics he wants to cover"}]}, "correctAnswer": "A"},
        {"number": 26, "order": 25, "type": "MATCHING", "content": {"stem": "structure", "options": comment_opts}, "correctAnswer": "A"},
        {"number": 27, "order": 26, "type": "MATCHING", "content": {"stem": "eye contact", "options": comment_opts}, "correctAnswer": "C"},
        {"number": 28, "order": 27, "type": "MATCHING", "content": {"stem": "body language", "options": comment_opts}, "correctAnswer": "D"},
        {"number": 29, "order": 28, "type": "MATCHING", "content": {"stem": "choice of words", "options": comment_opts}, "correctAnswer": "G"},
        {"number": 30, "order": 29, "type": "MATCHING", "content": {"stem": "handouts", "options": comment_opts}, "correctAnswer": "B"},
    ]

    s4_content = """Questions 31–40
Complete the notes below.
Write ONE WORD ONLY for each answer.

Episodic memory
• the ability to recall details, e.g. the time and 31 ............... of past events
• different to semantic memory – the ability to remember general information about the 32 ..............., which does not involve recalling 33 ............... information

Forming episodic memories involves three steps:
Encoding
• involves receiving and processing information
• the more 34 ............... given to an event, the more successfully it can be encoded
• to remember a 35 ..............., it is useful to have a strategy for encoding such information

Consolidation
• how memories are strengthened and stored
• most effective when memories can be added to a 36 ............... of related information
• the 37 ............... of retrieval affects the strength of memories

Retrieval
• memory retrieval often depends on using a prompt, e.g. the 38 ............... of an object near to the place where you left your car

Episodic memory impairments
• these affect people with a wide range of medical conditions
• games which stimulate the 39 ............... have been found to help people with schizophrenia
• children with autism may have difficulty forming episodic memories – possibly because their concept of the 40 ............... may be absent
• memory training may help autistic children develop social skills"""

    s4_questions = [
        {"number": 31, "order": 30, "type": "GAP_FILL", "content": {"stem": "the time and 31 ________ of past events", "blank": True}, "correctAnswer": "location"},
        {"number": 32, "order": 31, "type": "GAP_FILL", "content": {"stem": "remember general information about the 32 ________", "blank": True}, "correctAnswer": "world"},
        {"number": 33, "order": 32, "type": "GAP_FILL", "content": {"stem": "which does not involve recalling 33 ________ information", "blank": True}, "correctAnswer": "personal"},
        {"number": 34, "order": 33, "type": "GAP_FILL", "content": {"stem": "the more 34 ________ given to an event, the more successfully it can be encoded", "blank": True}, "correctAnswer": "attention"},
        {"number": 35, "order": 34, "type": "GAP_FILL", "content": {"stem": "to remember a 35 ________ , it is useful to have a strategy for encoding such information", "blank": True}, "correctAnswer": "name"},
        {"number": 36, "order": 35, "type": "GAP_FILL", "content": {"stem": "when memories can be added to a 36 ________ of related information", "blank": True}, "correctAnswer": "network"},
        {"number": 37, "order": 36, "type": "GAP_FILL", "content": {"stem": "the 37 ________ of retrieval affects the strength of memories", "blank": True}, "correctAnswer": "frequency"},
        {"number": 38, "order": 37, "type": "GAP_FILL", "content": {"stem": "e.g. the 38 ________ of an object near to the place where you left your car", "blank": True}, "correctAnswer": "colour / color", "acceptableAnswers": ["colour", "color"]},
        {"number": 39, "order": 38, "type": "GAP_FILL", "content": {"stem": "games which stimulate the 39 ________ have been found to help people with schizophrenia", "blank": True}, "correctAnswer": "brain"},
        {"number": 40, "order": 39, "type": "GAP_FILL", "content": {"stem": "possibly because their concept of the 40 ________ may be absent", "blank": True}, "correctAnswer": "self"},
    ]

    return {
        "title": "Test 44.C13.02 - Listening",
        "slug": "test-44-listening",
        "skill": "LISTENING",
        "status": "DRAFT",
        "parts": [
            {"title": "Section 1", "content": s1_content, "audioUrl": "/uploads/audio/test-44-section-1.mp3", "questions": s1_questions},
            {"title": "Section 2", "content": s2_content, "audioUrl": "/uploads/audio/test-44-section-2.mp3", "questions": s2_questions},
            {"title": "Section 3", "content": s3_content, "audioUrl": "/uploads/audio/test-44-section-3.mp3", "questions": s3_questions},
            {"title": "Section 4", "content": s4_content, "audioUrl": "/uploads/audio/test-44-section-4.mp3", "questions": s4_questions},
        ],
    }

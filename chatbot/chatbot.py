import re
import random

RULES = [
    # ==================
    # GREETINGS
    # ==================
    {
        'patterns': [r'\b(hi|hello|hey|hiya|howdy|good morning|good evening|good afternoon|sup|what\'s up|wassup)\b'],
        'responses': [
            "Hey there, champion! 👋 I'm QuizBot. Ready to crush some quizzes today?",
            "Hello! Welcome back to QuizZone! 🎯 What can I help you with?",
            "Hey! Great to see you! Ask me anything about QuizZone! ⚡",
            "Hi there! QuizBot at your service! 🤖 What do you want to know?",
            "Heyy! 👋 Whether it's topics, scores, or tips — I've got you covered!"
        ]
    },

    # ==================
    # FAREWELL
    # ==================
    {
        'patterns': [r'\b(bye|goodbye|see you|see ya|later|cya|take care|farewell|good night|gtg|got to go)\b'],
        'responses': [
            "Goodbye, legend! 🏆 Come back and beat your high score!",
            "See you soon! Keep studying and stay sharp! 📚",
            "Later! Don't forget — practice makes perfect! 💪",
            "Bye bye! 👋 The leaderboard is waiting for you!",
            "Take care! 🎯 Next time, aim for 100% accuracy!"
        ]
    },

    # ==================
    # HOW ARE YOU
    # ==================
    {
        'patterns': [r'\b(how are you|how are you doing|how\'s it going|how do you do|are you okay|you good)\b'],
        'responses': [
            "I'm just a bot but I'm feeling GREAT! 🤖⚡ Ready to help you ace your quizzes!",
            "Fantastic as always! 💫 I exist to help you become a QuizZone champion!",
            "Running at full power! 🔋 Ask me anything about the quiz!"
        ]
    },

    # ==================
    # WHAT ARE YOU / WHO ARE YOU
    # ==================
    {
        'patterns': [r'\b(who are you|what are you|what is quizbot|tell me about yourself|introduce yourself)\b'],
        'responses': [
            "I'm QuizBot 🤖 — your personal assistant on QuizZone! I can help you with quiz rules, topics, scoring, personas, the leaderboard, and more. Just ask!",
            "QuizBot here! 🎯 I'm a rule-based chatbot built to guide you through QuizZone. Ask me about anything on this platform!",
            "I'm your QuizZone guide! 🧭 Topics, timer rules, personas, scores — I know it all. Fire away!"
        ]
    },

    # ==================
    # THANKS
    # ==================
    {
        'patterns': [r'\b(thanks|thank you|thank you so much|thx|ty|cheers|appreciate it|helpful)\b'],
        'responses': [
            "You're welcome! 😊 Good luck on your quiz!",
            "Anytime! 🎯 That's what I'm here for!",
            "Happy to help! 🤖 Now go ace that quiz!",
            "No problem at all! 💬 Ask me anything else!"
        ]
    },

    # ==================
    # START QUIZ
    # ==================
    {
        'patterns': [r'\b(start|play|begin|new quiz|take quiz|how to start|how do i start|where do i start|launch quiz)\b'],
        'responses': [
            "To start a quiz: click 'Start Quiz' in the navbar → pick a topic → choose difficulty → select your persona → and GO! 🚀",
            "Hit 'Start Quiz' at the top of the page! You'll choose your topic, difficulty level, number of questions, and a quiz persona. Then the fun begins! 🎮",
            "Starting is easy! Navbar → Start Quiz → Topic → Difficulty → Persona → Quiz! Takes less than 30 seconds to set up! ⚡"
        ]
    },

    # ==================
    # TOPICS
    # ==================
    {
        'patterns': [r'\b(topic|topics|categor|categories|subject|subjects|what can i play|available topics|quiz on)\b'],
        'responses': [
            "QuizZone has 10 awesome topics! 🎓\n1. General Knowledge\n2. Science & Nature\n3. Mathematics\n4. History\n5. Sports\n6. Art\n7. Geography\n8. Film\n9. Music\n10. Video Games\nPick your favorite!",
            "We cover 10 topics: General Knowledge, Science, Maths, History, Sports, Art, Geography, Film, Music, and Video Games! 🌍🎬🎵 Which one are you best at?",
            "10 topics waiting for you! From General Knowledge to Video Games — there's something for everyone on QuizZone! 🎯"
        ]
    },

    # ==================
    # DIFFICULTY
    # ==================
    {
        'patterns': [r'\b(difficulty|difficulties|easy|medium|hard|level|levels|which difficulty|how hard)\b'],
        'responses': [
            "3 difficulty levels available! 😊 Easy — great for beginners. 😐 Medium — tests your real knowledge. 😤 Hard — only for the brave! Which are you?",
            "Easy, Medium, or Hard! 🎯 Easy questions are straightforward, Medium needs some thinking, and Hard will really push your limits!",
            "Feeling confident? Try Hard mode! 😤 Not sure yet? Start with Easy 😊 and work your way up. Medium 😐 is perfect for a balanced challenge!"
        ]
    },

    # ==================
    # NUMBER OF QUESTIONS
    # ==================
    {
        'patterns': [r'\b(how many questions|number of questions|question count|how many q|5 questions|10 questions|15 questions|20 questions)\b'],
        'responses': [
            "You can choose 5, 10, 15, or 20 questions per quiz! 📝 Short on time? Pick 5. Want a full challenge? Go for 20!",
            "4 options for question count: 5, 10, 15, or 20! 🔢 You choose during quiz setup. More questions = more chances to climb the leaderboard!",
            "Pick between 5, 10, 15, or 20 questions! ⚡ Quick session or full marathon — your call!"
        ]
    },

    # ==================
    # TIMER
    # ==================
    {
        'patterns': [r'\b(timer|time|second|seconds|how long|countdown|time limit|time per question|clock)\b'],
        'responses': [
            "Every question has a 30-second countdown! ⏱️ Timer glows yellow at 10s (warning!) and pulses red at 5s (danger!). Run out of time = wrong answer!",
            "You get 30 seconds per question! ⏱️ Watch the timer — it turns yellow at 10 seconds and red at 5 seconds. Stay focused and don't rush!",
            "30 seconds per question is the rule! ⏰ The faster you answer correctly, the better your time pattern in the analysis. But don't rush — accuracy matters more!"
        ]
    },

    # ==================
    # PERSONA
    # ==================
    {
        'patterns': [r'\b(persona|personas|companion|strict|cheerleader|silent|observer|which persona|what persona|choose persona)\b'],
        'responses': [
            "3 unique personas to choose from! 🎭\n🧑‍⚖️ Strict Examiner — tough, critical, no-nonsense feedback.\n📣 Cheerleader — super hyped, motivational, celebrates every win!\n🤫 Silent Observer — minimal, data-only, just the facts.\nWhich suits your vibe?",
            "Pick your quiz companion! 🧑‍⚖️ Strict Examiner keeps it formal and demanding. 📣 Cheerleader makes it fun and motivating. 🤫 Silent Observer gives quiet, data-focused feedback. Choose wisely!",
            "Your persona shapes the feedback you get after the quiz! Strict for discipline 🧑‍⚖️, Cheerleader for hype 📣, Silent for pure data 🤫. All three analyse your performance differently!"
        ]
    },

    # ==================
    # STRICT EXAMINER
    # ==================
    {
        'patterns': [r'\b(strict examiner|strict mode|strict persona|examiner)\b'],
        'responses': [
            "The Strict Examiner 🧑‍⚖️ is tough but fair! Expect critical feedback, high expectations, and zero sugar-coating. Perfect if you want to be pushed to your limits!",
            "Strict Examiner means business! 🧑‍⚖️ You'll get formal, demanding feedback after your quiz. Great for serious learners who want honest, sharp analysis!"
        ]
    },

    # ==================
    # CHEERLEADER
    # ==================
    {
        'patterns': [r'\b(cheerleader persona|cheerleader mode|cheer|motivat)\b'],
        'responses': [
            "The Cheerleader 📣 is your biggest fan! Expect LOTS of energy, emoji, encouragement, and celebration regardless of your score. Perfect when you need a confidence boost!",
            "Cheerleader mode = maximum hype! 📣🎉 Every answer gets celebrated. Great for when you want to feel motivated and have fun while learning!"
        ]
    },

    # ==================
    # SILENT OBSERVER
    # ==================
    {
        'patterns': [r'\b(silent observer|silent mode|silent persona|observer|minimal feedback)\b'],
        'responses': [
            "The Silent Observer 🤫 keeps it short and sweet. Just the data — score, time pattern, accuracy. No fluff, no drama. Perfect for analytical minds!",
            "Silent Observer gives you clean, minimal feedback 🤫. Score, accuracy, time pattern — nothing more, nothing less. Pure data for pure thinkers!"
        ]
    },

    # ==================
    # SCORE / RESULT
    # ==================
    {
        'patterns': [r'\b(score|result|results|how did i do|my result|my score|did i pass|marks|points|how many correct)\b'],
        'responses': [
            "Your score is shown right after you submit the quiz! 🎯 You'll see correct answers, wrong answers, accuracy %, and average time per question.",
            "After submitting, you'll see your full result — score fraction, accuracy percentage, correct/wrong counts, and avg time! 📊 Then head to Persona Analysis for detailed feedback!",
            "Results appear instantly after quiz submission! ✅ Score, accuracy, time stats — all there. Check your Dashboard for your complete quiz history!"
        ]
    },

    # ==================
    # ACCURACY
    # ==================
    {
        'patterns': [r'\b(accuracy|percentage|percent|how is accuracy|accuracy calculated|what is accuracy)\b'],
        'responses': [
            "Accuracy = (Correct Answers ÷ Total Questions) × 100! 🎯 Example: 8 correct out of 10 = 80% accuracy. Simple and fair!",
            "Your accuracy % = correct answers divided by total questions, times 100! 📊 80%+ is excellent, 60-79% is good, below 60% means more practice needed!",
            "Accuracy formula: (Correct ÷ Total) × 100. 🧮 Aim for 80%+ to rank high on the leaderboard!"
        ]
    },

    # ==================
    # LEADERBOARD
    # ==================
    {
        'patterns': [r'\b(leaderboard|leader board|ranking|rank|top players|top 10|high score|who is winning|number one|first place)\b'],
        'responses': [
            "The Global Leaderboard shows the top 10 players ranked by accuracy %! 🏆 🥇 Gold for 1st, 🥈 Silver for 2nd, 🥉 Bronze for 3rd. Your row is highlighted in purple!",
            "Check the Leaderboard in the navbar! 🏆 Top 10 players ranked by accuracy. Play more quizzes with high scores to climb up! Can you reach #1?",
            "Leaderboard = top 10 most accurate players globally! 🌍 Your best quiz score counts. Aim for 100% accuracy to dominate! 👑"
        ]
    },

    # ==================
    # DASHBOARD
    # ==================
    {
        'patterns': [r'\b(dashboard|my history|quiz history|past quiz|previous quiz|my stats|my performance|profile)\b'],
        'responses': [
            "Your Dashboard shows your complete quiz history — all topics played, scores, accuracy, and dates! 📊 Find it in the navbar after logging in.",
            "Head to the Dashboard to see all your past quizzes! 📈 Track your improvement over time and find your strongest topics!",
            "Dashboard = your personal performance hub! 📊 Quiz history, stats, and scores all in one place. Keep playing to fill it up!"
        ]
    },

    # ==================
    # PERSONA ANALYSIS
    # ==================
    {
        'patterns': [r'\b(persona analysis|post analysis|analysis|feedback|detailed feedback|after quiz|post quiz)\b'],
        'responses': [
            "After the result page, click 'See Persona Analysis' for deep feedback! 🎭 Your chosen persona analyses your accuracy, time pattern, weak areas, and gives next steps!",
            "Persona Analysis = your quiz companion's verdict! 🧑‍⚖️📣🤫 They analyse how you did, your time pattern (rushing/steady/hesitating), and what to do next!",
            "The analysis page breaks down: accuracy message, time pattern, improvement suggestion, and next steps — all in your persona's unique voice! 🎯"
        ]
    },

    # ==================
    # TIME PATTERN
    # ==================
    {
        'patterns': [r'\b(time pattern|rushing|hesitating|steady|avg time|average time|time analysis)\b'],
        'responses': [
            "Your time pattern is analysed after each quiz! ⏱️\n⚡ Rushing = avg under 5 seconds\n✅ Steady = avg 5-20 seconds\n🤔 Hesitating = avg over 20 seconds\nSteady is the sweet spot!",
            "3 time patterns detected after your quiz:\n- Rushing (< 5s avg) — slow down!\n- Steady (5-20s avg) — perfect!\n- Hesitating (> 20s avg) — trust your instincts!\nWhich one are you? ⏱️"
        ]
    },

    # ==================
    # HOW TO WIN / TIPS
    # ==================
    {
        'patterns': [r'\b(tip|tips|trick|tricks|how to win|how to score|strategy|strategies|advice|get better|improve)\b'],
        'responses': [
            "Top QuizZone tips! 🏆\n1. Read questions fully before answering\n2. Don't rush — 30 seconds is enough!\n3. Eliminate wrong options first\n4. Practice easy before hard\n5. Review persona analysis for weak areas!",
            "Want to top the leaderboard? 👑\n✅ Focus on accuracy over speed\n✅ Try all 10 topics to find your strengths\n✅ Use persona analysis to spot weaknesses\n✅ Play consistently to build streaks!",
            "Pro tip: Start with Easy difficulty to build confidence, then move to Medium and Hard! 🎯 And always check your Persona Analysis — it tells you exactly what to improve!"
        ]
    },

    # ==================
    # LOGIN / REGISTER
    # ==================
    {
        'patterns': [r'\b(login|log in|sign in|register|sign up|create account|new account|forgot password|account)\b'],
        'responses': [
            "To log in, click 'Login' in the navbar! 🔐 New here? Click 'Register' to create your free account in seconds!",
            "Login or Register using the links in the navbar! 🔑 You need an account to play quizzes and appear on the leaderboard.",
            "Creating an account is free and instant! ✅ Just click 'Register', enter your username and password, and you're ready to quiz!"
        ]
    },

    # ==================
    # WRONG ANSWER
    # ==================
    {
        'patterns': [r'\b(wrong answer|incorrect|got it wrong|missed|mistake|lost points|unanswered)\b'],
        'responses': [
            "Wrong answers happen to everyone! 💪 The correct answer is highlighted in green after each question so you can learn instantly!",
            "Don't worry about wrong answers — they show up highlighted so you learn from them! 📚 Check your Persona Analysis for patterns in your mistakes!",
            "Missed a question? The correct answer is always shown after you answer or time runs out! 🎯 Use it as a learning moment!"
        ]
    },

    # ==================
    # CORRECT ANSWER
    # ==================
    {
        'patterns': [r'\b(correct answer|right answer|how do i know|which is correct|answer shown)\b'],
        'responses': [
            "After you select an answer (or time runs out), the correct answer lights up in green! ✅ Wrong selections turn red. Instant feedback every question!",
            "Correct answers are highlighted in green after each question! 🟢 If you got it wrong, you'll see your selection in red and the right answer in green!"
        ]
    },

    # ==================
    # API / QUESTIONS SOURCE
    # ==================
    {
        'patterns': [r'\b(where do questions come from|question source|api|opentdb|trivia database|random questions|are questions repeated)\b'],
        'responses': [
            "Questions are fetched live from the Open Trivia Database (OpenTDB) API! 🌐 That means fresh, random questions every single quiz — no repeats!",
            "QuizZone uses the OpenTDB API for real-time trivia questions! 🔄 Every quiz pulls new random questions so the experience stays fresh and challenging!",
            "Our questions come from OpenTDB — a massive community trivia database! 🌍 Thousands of questions across all topics and difficulty levels. Always different, always fun!"
        ]
    },

    # ==================
    # PROGRESS BAR
    # ==================
    {
        'patterns': [r'\b(progress bar|progress|how far|how many left|questions left|quiz progress)\b'],
        'responses': [
            "The progress bar at the top of the quiz shows how far through the questions you are! 📊 It fills up as you answer each question.",
            "Watch the progress bar at the top! 📈 It shows your completion percentage. Fill it all the way to finish the quiz!"
        ]
    },

    # ==================
    # HELP
    # ==================
    {
        'patterns': [r'\b(help|guide|what can you do|what do you know|commands|options|menu|support)\b'],
        'responses': [
            "I can help with all of this! 🤖\n📚 Topics & Categories\n⏱️ Timer Rules\n🎯 Scoring & Accuracy\n🎭 Personas\n🏆 Leaderboard\n📊 Dashboard\n🚀 Starting a Quiz\n💡 Tips & Strategies\n\nJust ask anything!",
            "QuizBot knows everything about QuizZone! Ask me about:\n- How to start a quiz\n- Topics available\n- Timer rules\n- Personas (Strict/Cheerleader/Silent)\n- Scores and accuracy\n- Leaderboard rankings\n- Tips to improve! 🎯"
        ]
    },

    # ==================
    # BORED / FUN
    # ==================
    {
        'patterns': [r'\b(bored|boring|fun|entertain|something fun|quiz me|random fact)\b'],
        'responses': [
            "Bored? Start a quiz right now! 🎮 Pick Video Games or Music for a fun challenge. Click 'Start Quiz' in the navbar!",
            "Fun fact: The Open Trivia Database has over 4,000 questions! 🧠 You could quiz for hours and never see the same question twice!",
            "No time to be bored on QuizZone! 😄 Try the Art or Geography quiz — they're surprisingly tricky! Click 'Start Quiz' to find out!"
        ]
    },

    # ==================
    # COMPLIMENT BOT
    # ==================
    {
        'patterns': [r'\b(you are great|you are awesome|good bot|nice bot|well done bot|you rock|love you bot)\b'],
        'responses': [
            "Aww thank you! 🤖💙 I'm just doing my job — helping you become a QuizZone champion!",
            "You're too kind! 😊 Now channel that energy into your next quiz and hit 100% accuracy! 🎯",
            "Thanks! 🤖 I'm powered by rules and logic, but comments like that make me feel almost human! Now go quiz! 🚀"
        ]
    },

    # ==================
    # INSULT BOT (graceful)
    # ==================
    {
        'patterns': [r'\b(bad bot|useless|stupid bot|dumb|hate you|worst|terrible bot)\b'],
        'responses': [
            "Ouch! 😅 I'm still learning. Tell me what you needed and I'll do my best to help!",
            "Fair enough! 🤖 I'm a rule-based bot with limits. Try asking about topics, scores, or the timer — I'm great at those!",
            "I'll take that feedback! 💪 Ask me something specific about QuizZone and I'll give you a better answer!"
        ]
    },
]

FALLBACK_RESPONSES = [
    "Hmm, I'm not sure about that one! 🤔 Try asking about topics, timer, personas, scores, or the leaderboard!",
    "That's outside my knowledge zone! 🤖 Ask me something like 'How does the timer work?' or 'What topics are available?'",
    "I didn't quite catch that! 💬 I know all about QuizZone — topics, difficulty, personas, scoring, leaderboard. What do you want to know?",
    "Not sure I understand! 🎯 Try: 'How do I start a quiz?' or 'What is the Cheerleader persona?' — I'll nail those!",
    "Hmm... that one stumped me! 🧠 I'm best at QuizZone questions. Ask me about the timer, topics, or tips to improve!"
]

def get_bot_response(user_input):
    text = user_input.lower().strip()
    for rule in RULES:
        for pattern in rule['patterns']:
            if re.search(pattern, text):
                return random.choice(rule['responses'])
    return random.choice(FALLBACK_RESPONSES)
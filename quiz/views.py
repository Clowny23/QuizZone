from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

TOPICS = [
    ('9', 'General Knowledge'),
    ('17', 'Science & Nature'),
    ('19', 'Mathematics'),
    ('23', 'History'),
    ('21', 'Sports'),
    ('25', 'Art'),
    ('22', 'Geography'),
    ('11', 'Film'),
    ('12', 'Music'),
    ('15', 'Video Games'),
]

DIFFICULTIES = [
    ('easy', '😊 Easy'),
    ('medium', '😐 Medium'),
    ('hard', '😤 Hard'),
]

QUESTION_COUNTS = [5, 10, 15, 20]




@login_required(login_url='users:login')
def quiz_setup(request):
    if request.method == 'POST':
        topic_id = request.POST.get('topic')
        difficulty = request.POST.get('difficulty')
        num_questions = request.POST.get('amount')   # ✅ was 'num_questions', form sends 'amount'

        # Validate — show error instead of crashing
        error = None
        if not topic_id:
            error = 'Please select a topic.'
        elif not difficulty:
            error = 'Please select a difficulty level.'
        elif not num_questions:
            error = 'Please select number of questions.'

        if error:
            context = {
                'topics': TOPICS,
                'difficulties': DIFFICULTIES,
                'question_counts': QUESTION_COUNTS,
                'error': error,
            }
            return render(request, 'quiz/setup.html', context)

        topic_name = dict(TOPICS).get(topic_id, 'General Knowledge')

        request.session['topic_id'] = topic_id
        request.session['topic_name'] = topic_name
        request.session['difficulty'] = difficulty
        request.session['num_questions'] = int(num_questions)

        return redirect('quiz:persona_select')

    context = {
        'topics': TOPICS,
        'difficulties': DIFFICULTIES,
        'question_counts': QUESTION_COUNTS,
    }
    return render(request, 'quiz/setup.html', context)

@login_required(login_url='users:login')
def persona_select(request):
    if not request.session.get('topic_name'):  # ✅ fixed
        return redirect('quiz:quiz_setup')

    if request.method == 'POST':
        persona = request.POST.get('persona')
        if persona in ['strict', 'cheerleader', 'silent']:
            request.session['persona'] = persona
            return redirect('quiz:pre_quiz_message')  # ✅ fixed

    return render(request, 'quiz/persona_select.html')


@login_required(login_url='users:login')
def pre_quiz_message(request):
    persona = request.session.get('persona')
    topic = request.session.get('topic_name')      # ✅ fixed
    difficulty = request.session.get('difficulty')

    if not persona or not topic:
        return redirect('quiz:quiz_setup')

    messages_map = {
        'strict': {
            'name': 'Strict Examiner',
            'emoji': '🧑‍⚖️',
            'message': f'You have chosen {topic} at {difficulty} level. I expect nothing less than your best performance. No guessing. No hesitation. Every second counts. Prove that you are prepared.',
            'btn_text': 'Begin Examination →',
            'color': '#c0392b'
        },
        'cheerleader': {
            'name': 'Cheerleader',
            'emoji': '📣',
            'message': f'YESSS!! {topic} at {difficulty}?! You are going to ABSOLUTELY CRUSH IT today! 🔥🎉 I believe in you 1000%! Let\'s GO! Every question is a chance to SHINE! You\'ve got this, superstar! ⭐',
            'btn_text': "LET'S GOOO! 🚀",
            'color': '#e67e22'
        },
        'silent': {
            'name': 'Silent Observer',
            'emoji': '🤫',
            'message': f'Topic: {topic}. Difficulty: {difficulty}. Quiz ready. Proceed when ready.',
            'btn_text': 'Start →',
            'color': '#2c3e50'
        },
    }

    persona_data = messages_map[persona]

    return render(request, 'quiz/pre_quiz_message.html', {
        'persona': persona_data,
        'topic': topic,
        'difficulty': difficulty,
    })


def leaderboard(request):
    from .models import Score

    all_scores = Score.objects.select_related('user').all()

    TOPICS_MAP = {
        '9': 'General Knowledge', '17': 'Science & Nature',
        '19': 'Mathematics', '23': 'History', '21': 'Sports',
        '25': 'Art', '22': 'Geography', '11': 'Film',
        '12': 'Music', '15': 'Video Games',
    }

    leaderboard_data = []
    for s in all_scores:
        percentage = round((s.score / s.total) * 100) if s.total else 0
        leaderboard_data.append({
            'username': s.user.username,
            'topic': TOPICS_MAP.get(s.topic, s.topic),
            'difficulty': s.difficulty,
            'score': s.score,
            'total': s.total,
            'percentage': percentage,
            'date_played': s.date_played,
        })

    leaderboard_data = sorted(
        leaderboard_data,
        key=lambda x: x['percentage'],
        reverse=True
    )[:10]

    for i, entry in enumerate(leaderboard_data):
        entry['rank'] = i + 1

    return render(request, 'quiz/leaderboard.html', {
    'leaderboard': leaderboard_data,
    'scores': leaderboard_data,        # ← template uses 'scores'
    'topics': [],                      # ← template loops over topics
})
import requests as http_requests

@login_required(login_url='users:login')
def quiz_page(request):
    topic_id = request.session.get('topic_id')
    difficulty = request.session.get('difficulty')
    num_questions = request.session.get('num_questions', 10)

    if not topic_id:
        return redirect('quiz:quiz_setup')

    # Fetch questions from OpenTDB API
    api_url = f'https://opentdb.com/api.php?amount={num_questions}&category={topic_id}&difficulty={difficulty}&type=multiple'
    
    try:
        response = http_requests.get(api_url, timeout=10)
        data = response.json()
        questions_raw = data.get('results', [])
    except:
        questions_raw = []

    if not questions_raw:
        return render(request, 'quiz/quiz_page.html', {'error': True})

    # Process questions — combine correct + incorrect answers
    import random
    import html

    questions = []
    for q in questions_raw:
        correct = html.unescape(q['correct_answer'])
        incorrect = [html.unescape(a) for a in q['incorrect_answers']]
        all_answers = incorrect + [correct]
        random.shuffle(all_answers)

        questions.append({
            'question': html.unescape(q['question']),
            'answers': all_answers,
            'correct': correct,
        })

    # Save correct answers to session for checking later
    request.session['correct_answers'] = [q['correct'] for q in questions]
    request.session['questions'] = [q['question'] for q in questions]

    return render(request, 'quiz/quiz_page.html', {
        'questions': questions,
        'total': len(questions),
    })


@login_required(login_url='users:login')
def quiz_result(request):
    if request.method != 'POST':
        return redirect('quiz:quiz_setup')

    correct_answers = request.session.get('correct_answers', [])
    questions = request.session.get('questions', [])
    topic_id = request.session.get('topic_id')
    difficulty = request.session.get('difficulty')
    persona = request.session.get('persona', 'strict')

    submitted_answers = []
    time_data = []

    for i in range(len(correct_answers)):
        ans = request.POST.get(f'answer_{i}', '')
        time_spent = request.POST.get(f'time_{i}', '0')
        submitted_answers.append(ans)
        time_data.append(time_spent)

    # Calculate score
    score = 0
    results_detail = []
    for i, correct in enumerate(correct_answers):
        user_ans = submitted_answers[i] if i < len(submitted_answers) else ''
        is_correct = (user_ans == correct)
        if is_correct:
            score += 1
        results_detail.append({
            'question': questions[i] if i < len(questions) else '',
            'your_answer': user_ans,
            'correct_answer': correct,
            'is_correct': is_correct,
            'time_spent': time_data[i],
        })

    total = len(correct_answers)

    # Save to database
    from .models import Score
    topic_name = request.session.get('topic_name', str(topic_id))
    Score.objects.create(
        user=request.user,
        topic=topic_name,
        difficulty=difficulty,
        score=score,
        total=total,
        time_data=','.join(str(t) for t in time_data),
    )

    # Save result to session for persona analysis
    request.session['last_score'] = score
    request.session['last_total'] = total
    request.session['last_results'] = results_detail
    request.session['last_time_data'] = time_data

    accuracy = round((score / total) * 100) if total else 0
    topic_name = request.session.get('topic_name', '')

# Save to session for result page
    request.session['result_score'] = score
    request.session['result_total'] = total
    request.session['result_accuracy'] = accuracy
    request.session['result_topic'] = topic_name

    return redirect('quiz:result')


@login_required(login_url='users:login')
def post_analysis(request):
    score = request.session.get('last_score', 0)
    total = request.session.get('last_total', 0)
    results = request.session.get('last_results', [])
    time_data = request.session.get('last_time_data', [])
    persona = request.session.get('persona', 'strict')
    topic = request.session.get('topic_name', 'General Knowledge')
    difficulty = request.session.get('difficulty', 'medium')
    percentage = round((score / total) * 100) if total else 0

    # --- Time Pattern Analysis ---
    times = []
    for t in time_data:
        try:
            times.append(float(t))
        except:
            times.append(0)

    avg_time = round(sum(times) / len(times), 1) if times else 0

    if avg_time < 5:
        time_pattern = 'rushing'
    elif avg_time > 20:
        time_pattern = 'hesitating'
    else:
        time_pattern = 'steady'

    # --- Weak Questions Detection ---
    wrong_questions = [r for r in results if not r['is_correct']]
    correct_count = score
    wrong_count = total - score

    # --- Persona Analysis Messages ---
    if persona == 'strict':
        if percentage >= 80:
            accuracy_msg = f"Score: {score}/{total} ({percentage}%). Acceptable. You met the standard."
            improvement_msg = "Review the questions you missed. Complacency is the enemy of excellence."
        elif percentage >= 50:
            accuracy_msg = f"Score: {score}/{total} ({percentage}%). Below expectations. This is not good enough."
            improvement_msg = "You must revisit this topic thoroughly. Half-knowledge is dangerous."
        else:
            accuracy_msg = f"Score: {score}/{total} ({percentage}%). Unacceptable. You were not prepared."
            improvement_msg = "Start from the basics. This performance is a wake-up call."

        if time_pattern == 'rushing':
            time_msg = "You rushed through questions. Speed without accuracy is worthless."
        elif time_pattern == 'hesitating':
            time_msg = "Excessive hesitation detected. You must build confidence in your knowledge."
        else:
            time_msg = "Time management was adequate. Maintain this discipline."

        next_step = f"Attempt {topic} again at a higher difficulty. Do not repeat this performance."
        persona_name = "Strict Examiner 🧑‍⚖️"
        theme_color = "#c0392b"

    elif persona == 'cheerleader':
        if percentage >= 80:
            accuracy_msg = f"OH WOW!! {score}/{total} — {percentage}%?! YOU ARE AN ABSOLUTE LEGEND!! 🏆🎉🔥"
            improvement_msg = "You're already a star but let's make you a SUPERNOVA! Try the missed ones again! ⭐"
        elif percentage >= 50:
            accuracy_msg = f"Hey {score}/{total} — {percentage}%! That's a SOLID effort and I am SO proud of you! 💪🎊"
            improvement_msg = "You're halfway to amazing! A little more practice and you'll be UNSTOPPABLE! 🚀"
        else:
            accuracy_msg = f"{score}/{total} — {percentage}%... But hey, YOU SHOWED UP and that already makes you a WINNER! 🌟"
            improvement_msg = "Every expert was once a beginner! This is just the start of your EPIC journey! 💖"

        if time_pattern == 'rushing':
            time_msg = "Slow down a teensy bit next time — your brain needs a moment to SHINE! ✨"
        elif time_pattern == 'hesitating':
            time_msg = "Trust yourself more! Your first instinct is usually RIGHT! You've got this! 💫"
        else:
            time_msg = "Your timing was PERFECT! Cool, calm, and collected — just like a PRO! 🎯"

        next_step = f"Try {topic} again — I KNOW you'll do even better next time! Let's GOOO! 🚀🔥"
        persona_name = "Cheerleader 📣"
        theme_color = "#e67e22"

    else:  # silent
        if percentage >= 80:
            accuracy_msg = f"Score: {score}/{total}. {percentage}%. Above average."
            improvement_msg = "Review incorrect answers."
        elif percentage >= 50:
            accuracy_msg = f"Score: {score}/{total}. {percentage}%. Average."
            improvement_msg = "More practice needed."
        else:
            accuracy_msg = f"Score: {score}/{total}. {percentage}%. Below average."
            improvement_msg = "Significant improvement required."

        if time_pattern == 'rushing':
            time_msg = "Avg time low. Possible rushing."
        elif time_pattern == 'hesitating':
            time_msg = "Avg time high. Possible uncertainty."
        else:
            time_msg = "Time: normal range."

        next_step = f"Recommended: {topic}, higher difficulty."
        persona_name = "Silent Observer 🤫"
        theme_color = "#2c3e50"

    analysis = {
        'accuracy_msg': accuracy_msg,
        'time_msg': time_msg,
        'improvement_msg': improvement_msg,
        'next_step': next_step,
        'avg_time': avg_time,
        'time_pattern': time_pattern,
        'wrong_count': wrong_count,
        'correct_count': correct_count,
        'persona_name': persona_name,
        'theme_color': theme_color,
    }

    return render(request, 'quiz/post_analysis.html', {
        'score': score,
        'total': total,
        'percentage': percentage,
        'results': results,
        'persona': persona,
        'analysis': analysis,
        'topic': topic,
        'difficulty': difficulty,
    })

@login_required(login_url='users:login')
def result(request):
    score    = request.session.get('result_score', 0)
    total    = request.session.get('result_total', 0)
    accuracy = request.session.get('result_accuracy', 0)
    topic    = request.session.get('result_topic', '')
    difficulty = request.session.get('difficulty', '')
    persona  = request.session.get('persona', 'strict')

    correct = score
    wrong   = total - score
    avg_time = 0
    time_data = request.session.get('last_time_data', [])
    times = []
    for t in time_data:
        try:
            times.append(float(t))
        except:
            pass
    if times:
        avg_time = round(sum(times) / len(times), 1)

    return render(request, 'quiz/result.html', {
        'score':      score,
        'total':      total,
        'accuracy':   accuracy,
        'correct':    correct,
        'wrong':      wrong,
        'avg_time':   avg_time,
        'topic':      topic,
        'difficulty': difficulty,
        'persona':    persona,
    })
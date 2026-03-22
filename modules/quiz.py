import os 
import random
import datetime
from utils.display import (print_header, print_success, print_error, 
                        print_info, print_divider, prompt)

from utils.storage import load_json, save_json
from colorama import Fore

QUESTIONS_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "music_theory.json")
SCORES_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "quiz_scores.json")

def run_quiz():
    print_header("Music Theory Quiz")

    questions = load_json(QUESTIONS_FILE, default=[])
    if not questions:
        print_error("No quiz questions found. Please add some questions to start quizzing!")
        return
    
    random.shuffle(questions)
    
    try:
        count = int(prompt(f"How many questions would you like to answer? (1-{len(questions)}, enter for 10)") or "10")
        count = max(1, min(count, 20))
    except ValueError:
        count = 10

    questions = questions[:count]
    score = 0

    for q in questions:
        print_info(q.get("question", ""))
        options = q.get("choices", [])
        for idx, opt in enumerate(options, 1):
            print(f"  {idx}. {opt}")
        
        try:
            answer = int(prompt("Your answer (number)"))
            if answer < 1 or answer > len(options):
                raise ValueError
        except ValueError:
            print_error("Invalid input. Please enter a number corresponding to the options.")
            continue
        
        correct_idx = q.get("answer", -1) + 1
        if answer == correct_idx:
            print_success("Correct!")
            score += 1
        else:
            correct_answer = options[correct_idx - 1] if 0 <= correct_idx - 1 < len(options) else "Unknown"
            print_error(f"Wrong! The correct answer was: {correct_answer}")
        
        print_divider()
    
    total_questions = len(questions)
    print_info(f"Quiz Completed! Your score: {score}/{total_questions}")

    # Log the score with date
    scores = load_json(SCORES_FILE, default=[])
    scores.append({
        "date": datetime.date.today().strftime("%Y-%m-%d"),
        "score": score,
        "total": total_questions
    })
    save_json(SCORES_FILE, scores)

def view_scores():
    print_header("Quiz Scores")

    scores = load_json(SCORES_FILE, default=[])
    if not scores:
        print_info("No quiz scores recorded yet. Take a quiz to start tracking your progress!")
        return
    
    for s in scores:
        date = s.get("date", "Unknown Date")
        score = s.get("score", 0)
        total = s.get("total", 0)
        pct = round(score / total * 100) if total > 0 else 0
        bar = ("X" * (pct // 10)).ljust(10)
        print(f"  {date} | Score: {score}/{total} ({pct}%) [{bar}]")

    if len(scores) > 10:
        print_info(f"... and {len(scores) - 10} more scores recorded.")
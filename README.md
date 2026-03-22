#  🎺 Trumpet Practice Suite

A terminal-based practice tool for trumpet players built with Python.

## Features

- **Practice Logger** - Log yout practice sessions with duration and notes
- **Practice History** - View your past sessions and total practice time
- **Music Theory Quiz** - Test your knowlage with 18 music theory questions
- **Quiz History** - Track your quiz scores over time
- **Metronome** - Keep time with a terminal metronome with beeps

## Instalation 

1. Clone the repo:
   - git clone https://github.com/Joel-Trumpet-67/trumpet-practice-suite.git
2. Navigate to the folder:
    -cd trumpet-practice-suite
3. Install dependancies 
    -pip install -r requirements.txt

## Usage
    - Python main.py

## File Structure 

trumpet-practice-suite/
├── main.py
├── requirements.txt
├── README.md
├── data/
│ ├── sessions.json
│ ├── quiz_scores.json
│ └── music_theory.json
├── modules/
│ ├── logger.py
│ ├── metronome.py
│ └── quiz.py
└── utils/
├── display.py
└── storage.py

## Built with

- Python 3.14 
- [Colorama](https://pypi.org/project/colorama/)

## Author

Joel-Trumpet-67

---

*Built for Hack Club Terminal Craft*
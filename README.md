# Date Night Generator

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![tkinter](https://img.shields.io/badge/tkinter-4B8BBE?style=flat-square) ![Rule Based AI](https://img.shields.io/badge/Rule%20Based%20AI-FF2E88?style=flat-square)

A desktop app that picks a date idea for you based on your budget, the weather and how long you've been together.

## How it works

It's a rule based AI system. Three inputs with three choices each gives 27 rules, and every combination has its own idea.

| Input | Choices |
|---|---|
| Budget | Low, Medium, High |
| Weather | Nice, Rainy, Cold |
| Stage | New, Established, Long-term |

**Example:** IF budget is Low AND weather is Nice AND stage is New, THEN "Take a walk in the park and grab coffee or ice cream after."

## Features

* Neon marquee look with animated lights
* Ideas type themselves out on screen
* Surprise Me button that spins the choices like a slot machine
* Rules live in their own file so new ideas are easy to add

## Run it

It only uses the Python standard library, so there's nothing to install.

```bash
git clone https://github.com/papaturner/Building-a-Rule-Based-AI-System-with-Python.git
cd Building-a-Rule-Based-AI-System-with-Python
python date_night_generator.py
```

| File | What it does |
|---|---|
| `date_night_generator.py` | The app and animations |
| `rules.py` | The 27 rules |

## Author

**Maxwell Turner**, Computer Science (AI) student at Full Sail University

[LinkedIn](https://www.linkedin.com/in/maxwell-turner-081373342) | [More projects](https://github.com/papaturner)

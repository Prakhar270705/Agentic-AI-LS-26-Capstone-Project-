# StudyBuddy

Capstone project for Agentic AI Learners' Space Week 4.

**Prakhar Gupta — 23B0771**

## Problem

I wanted something that actually helps me revise instead of doing the research + quiz-making myself. You give it a topic, it looks the topic up, turns that into notes, makes a quiz from the notes, then grades your answers.

## Agents

- **research_agent** — searches the web (DuckDuckGo) for the topic and summarizes the results into notes.
- **fallback_research_agent** — kicks in if the search comes back empty or fails after retries, and just uses the model's own knowledge instead.
- **quiz_agent** — takes the notes and writes a 5 question MCQ quiz. 
- **grader_agent** — takes your answers and the quiz, grades it, and explains what you got wrong.

## Orchestration

Pipeline with a conditional retry loop. `route_after_research` checks the state after `research_agent` runs and decides whether to retry research, move on to `quiz_agent`, or fall back. Everything shares one global state dict (topic, notes, quiz, answers, feedback, retries), so each agent just reads/writes the keys it needs.

`grader_agent` isn't part of the graph itself since it needs your typed answers first, so `main.py` calls it directly after you've taken the quiz.

## Failure handling

If `research_agent` gets nothing useful back from the search (empty,too short, or the search call throws an error e.g. rate limit), it doesn't just fail — it retries up to 2 times, and if that still doesn't work it hands off to `fallback_research_agent` so the quiz still gets made.

## Running it

Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey) — just sign in with a Google account, no card needed.

```
pip install -r requirements.txt
export GOOGLE_API_KEY=your_key_here
python main.py
```

On Windows (powershell): `$env:GOOGLE_API_KEY="your_key_here"`

It'll ask for a topic, print notes + a quiz, ask for your answers, then print your score and feedback.

## Example run

```
$ python main.py
what topic do you want to study? biology

--- study notes ---
Here are exam-ready study notes on Biology, based on the provided search results:

**Biology: The Scientific Study of Life**

*   **Definition:** Scientific study of life and living organisms.
*   **Scope:** Broad natural science.
*   **Areas of Focus:**
   *   Structure
    *   Function
    *   Growth
    *   Origin
    *   Evolution
    *   Distribution
    *   Interactions
    *   Taxonomy
*   **Unifying Principles:** Explain the fundamental aspects of life.
*   **Examples of Living Things:**
    *   Animals
    *   Plants
    *   Fungi (e.g., mushrooms)
    *   Microorganisms (e.g., bacteria, archaea)
*   **Key Properties of Life (mentioned):**
    *   Adaptation
    *   Energy Processing
    *   Growth
*   **Modern Term:** The term "biology" is relatively modern, introduced in 1799.

**Branches of Biology (mentioned):**

*   **Molecular Biology:**
    *   Studies molecular structures and chemical processes of biological activity.
    *   Focuses on nucleic acids (DNA, RNA) and proteins.

--- quiz ---
Q: What is the primary definition of biology?
A) The study of rocks and minerals.
B) The scientific study of life and living organisms.
C) The exploration of outer space.
D) The analysis of historical events.
Answer: B

Q: Which of the following is NOT listed as an area of focus within biology?
A) Evolution
B) Distribution
C) Thermodynamics
D) Interactions
Answer: C

Q: According to the notes, which of these is an example of a living thing?
A) A rock
B) A mushroom
C) A cloud
D) A computer
Answer: B

Q: Which of the following is a key property of life mentioned in the notes?
A) Inertia
B) Magnetism
C) Adaptation
D) Radioactivity
Answer: C

Q: Molecular biology primarily focuses on the study of which biological molecules?
A) Carbohydrates and lipids
B) Nucleic acids (DNA, RNA) and proteins
C) Vitamins and minerals
D) Hormones and enzymes
Answer: B

enter your answers (e.g. 1A 2C 3B 4D 5A): 1A 2D 3A 4C 5B

--- results ---
Here's the grading of the quiz:

**Score: 2/5**

*   **Question 1:** Incorrect. The student answered A.
    *   **Correct Answer: B** Biology is the scientific study of life and living organisms.
*   **Question 2:** Incorrect. The student answered D.
    *   **Correct Answer: C** Thermodynamics is a branch of physics, not typically listed as a primary area of focus within biology itself.
*   **Question 3:** Incorrect. The student answered A.
    *   **Correct Answer: B** Mushrooms are living organisms, while rocks, clouds, and computers are not.
*   **Question 4:** Correct.
*   **Question 5:** Correct.
```

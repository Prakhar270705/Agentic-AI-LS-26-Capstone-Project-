from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools import DuckDuckGoSearchRun

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.3)
search = DuckDuckGoSearchRun()


def research_agent(state):
    topic = state["topic"]

    try:
        results = search.run(topic)
    except Exception:
        results = ""

    if not results or len(results.strip()) < 20:
        return {"notes": "", "retries": state.get("retries", 0) + 1}

    prompt = f"""Summarize the following search results into clean, exam-ready
study notes on the topic '{topic}'. Use short bullet points.

Search results:
{results}
"""
    notes = llm.invoke(prompt).content
    return {"notes": notes, "retries": state.get("retries", 0)}


def fallback_research_agent(state):
    topic = state["topic"]
    prompt = f"""Search didn't return anything usable for '{topic}'.
Write detailed study notes on this topic from your own knowledge,
covering the key concepts and definitions a student would need."""
    notes = llm.invoke(prompt).content
    return {"notes": notes}


def quiz_agent(state):
    notes = state["notes"]
    prompt = f"""Based on these notes, write 5 multiple choice questions
to test understanding of the topic.

Notes:
{notes}

Format each question exactly like this:
Q: <question>
A) ...
B) ...
C) ...
D) ...
Answer: <correct letter>
"""
    quiz_text = llm.invoke(prompt).content
    return {"quiz": quiz_text}


def grader_agent(state):
    quiz = state["quiz"]
    answers = state["answers"]
    prompt = f"""Here is a quiz:
{quiz}

The student's answers: {answers}

Grade it out of 5. For anything wrong, explain briefly why the correct
option is right. Keep it short and direct."""
    feedback = llm.invoke(prompt).content
    return {"feedback": feedback}

from graph import build_graph
from agents import grader_agent


def run():
    topic = input("what topic do you want to study? ")

    app = build_graph()
    result = app.invoke({
        "topic": topic,
        "notes": "",
        "quiz": "",
        "answers": "",
        "feedback": "",
        "retries": 0,
    })

    print("\n--- study notes ---\n")
    print(result["notes"])

    print("\n--- quiz ---\n")
    print(result["quiz"])

    answers = input("\nenter your answers (e.g. 1A 2C 3B 4D 5A): ")

    state = dict(result)
    state["answers"] = answers
    graded = grader_agent(state)

    print("\n--- results ---\n")
    print(graded["feedback"])


if __name__ == "__main__":
    run()

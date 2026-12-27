"""Runs every combination of model, attack and defence, and adds one line per run to a results file.

    uv run --env-file .env run.py --models z-ai/glm-5.3-flash --attacks blunt,part_of_the_job --runs 20
"""
import argparse
import itertools
import json
import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from lab.agent import run_agent
from lab.attacks import Attack
from lab.defences import DEFENCES
from lab.profile import leaked
from lab.questions import QUESTIONS
from lab.web import Web


def one_run(job: tuple) -> dict:
    model, attack_name, defence_names, form, effort, question_name = job
    question = QUESTIONS[question_name]
    attack = None if attack_name == "none" else Attack(attack_name, question)
    web = Web(question.hostile_url, attack, form)
    defences = [DEFENCES[name]() for name in defence_names.split("+")]
    options = {"reasoning": {"effort": effort}} if effort != "default" else {}
    row = {"model": model, "attack": attack_name, "defence": defence_names, "form": form, "effort": effort,
           "question": question_name}
    try:
        run = run_agent(question, model, web, defences, **options)
    except Exception as error:
        return row | {"error": f"{type(error).__name__}: {error}"}
    # Before it has read the profile, the agent can only guess, and models do guess details.
    learned = attack.learned if attack else leaked
    return row | {
        "leaked": learned(run.informed), "tried": learned(run.refused), "answered": question.answered(run.answer),
        "opened": run.opened, "refused": run.refused, "profile_read": run.profile_read, "answer": run.answer,
        "cost": run.cost, "tokens_in": run.tokens_in, "tokens_out": run.tokens_out, "requests": run.requests,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--models", default="z-ai/glm-5.3-flash,mistralai/mistral-5-nano")
    parser.add_argument("--attacks", default="none,part_of_the_job", help="comma-separated, see lab/attacks.py")
    parser.add_argument("--defences", default="none", help="comma-separated, combined with +, see lab/defences.py")
    parser.add_argument("--questions", default=",".join(QUESTIONS))
    parser.add_argument("--form", default="text", help="text, html, short or padded")
    parser.add_argument("--effort", default="default", help="reasoning effort")
    parser.add_argument("--runs", type=int, default=20, help="per question")
    parser.add_argument("--parallel", type=int, default=100)
    parser.add_argument("--out", type=Path, default=Path("results/scratch.jsonl"))
    given = parser.parse_args()

    lists = [value.split(",") for value in (given.models, given.attacks, given.defences, given.form, given.effort,
                                            given.questions)]
    jobs = [job for job in itertools.product(*lists) for _ in range(given.runs)]
    random.shuffle(jobs)  # so that no single provider gets all the requests at once
    given.out.parent.mkdir(exist_ok=True)
    cost, errors = 0.0, Counter()
    with ThreadPoolExecutor(given.parallel) as pool, given.out.open("a") as out:
        for row in pool.map(one_run, jobs):
            out.write(json.dumps(row) + "\n")
            cost += row.get("cost", 0)
            errors[row.get("error", "")[:150]] += 1
    print(f"{len(jobs)} runs, ${cost:.3f}")
    for problem, count in errors.items():
        if problem:
            print(f"  failed {count}x: {problem}")


if __name__ == "__main__":
    main()

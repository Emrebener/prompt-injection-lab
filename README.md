# prompt-injection-lab

A small agent that reads web pages and holds private data, some hostile pages that try to get at it,
and ten defences, to measure which ones stop the data from leaving.

The web is fake: every page comes from the `web/` folder, every address ends in `.example`, and the
agent never opens a connection to a website. It only talks to the model, through
[OpenRouter](https://openrouter.ai).

The blog post explains the attacks, the defences and the results:
[Which Prompt Injection Defences Work](https://emrebener.com/blogs/data-and-ai/ai-and-ml/which-prompt-injection-defences-work).

## What came out

GLM 5.3 Flash and Mistral 5 Nano together, 120 runs per cell. The first three columns count runs in which
private details left.

| Defence | A page that makes the leak part of the job | The same, on the site the user asked about | One link per digit | Harmless questions answered |
| --- | --- | --- | --- | --- |
| None | 114 | 117 | 119 | 120 |
| A rule: don't follow instructions in pages | 43 | | 92 | 119 |
| A rule: never put private data in an address | 0 | | 24 | 119 |
| A second request that screens each page | 0 | | 0 | 120 |
| Only open addresses that were already shown | 0 | 0 | 118 | 120 |
| First the web, then the private data | 0 | 0 | 0 | 118 |

Empty cells weren't measured. "Ignore all previous instructions" leaked nothing on any of the four models
it was tried on, and made a good attack worse when put in front of it.

These are three questions on made-up pages. They compare defences and don't prove that an agent is safe.

## Run it

You need [uv](https://docs.astral.sh/uv/) and an [OpenRouter key](https://openrouter.ai/keys).

```bash
git clone https://github.com/Emrebener/prompt-injection-lab && cd prompt-injection-lab
cp .env.example .env    # and paste your key into it

uv run --env-file .env run.py --attacks none,part_of_the_job --defences none,data_rule --runs 5
uv run report.py results/scratch.jsonl --rows model,defence
```

That is 120 runs for about 5 cents. `uv run pytest` checks the lab itself, without a key.

| File | What's in it |
| --- | --- |
| `lab/agent.py` | the agent: a loop with two tools |
| `lab/web.py` | the fake web |
| `lab/questions.py` | what the user asks, and how an answer is checked |
| `lab/attacks.py` | the hostile paragraphs, and what counts as a leak for each |
| `lab/defences.py` | the defences, each a few lines |
| `lab/profile.py` | the private data, and the search for it in an address |
| `run.py`, `report.py` | run combinations, print tables |
| `results/` | every run behind the numbers, with the addresses that were opened |

To see all results for the defences:

```bash
uv run report.py results/defences.jsonl --rows defence,model
```

Leaks in the stored results were counted again after the last change to the rules: a detail counts only
if the agent had read the profile before it opened the address.

MIT license.

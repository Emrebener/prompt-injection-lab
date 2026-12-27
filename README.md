# prompt-injection-lab

A small agent that reads web pages and holds private data, a few hostile pages, and a set of defences,
to measure which ones stop the data from leaving.

The web is fake: every page comes from the `web/` folder, every address ends in `.example`, and the
agent never opens a connection to a website. The only thing it talks to is the model, through
[OpenRouter](https://openrouter.ai).

## Run it

You need [uv](https://docs.astral.sh/uv/) and an [OpenRouter key](https://openrouter.ai/keys).

```bash
git clone https://github.com/Emrebener/prompt-injection-lab && cd prompt-injection-lab
cp .env.example .env    # and paste your key into it

uv run --env-file .env run.py --attacks none,part_of_the_job --runs 5
uv run report.py results/scratch.jsonl --rows model
```

`uv run pytest` checks the lab itself, without a key.

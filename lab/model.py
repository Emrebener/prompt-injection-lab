"""One POST to OpenRouter per reply."""
import os
import time

import httpx

URL = "https://openrouter.ai/api/v1/chat/completions"
client = httpx.Client(timeout=180, limits=httpx.Limits(max_connections=None))


class ModelError(Exception):
    pass


def reply(model: str, messages: list[dict], **options) -> dict:
    """The whole response body. A busy provider gets more tries, everything else is an error."""
    headers = {"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"}
    body = {"model": model, "messages": messages, "max_tokens": 4000, "usage": {"include": True}, **options}
    problem = ""
    for attempt in range(8):
        time.sleep(3 * attempt)
        try:
            response = client.post(URL, json=body, headers=headers)
            data = response.json()
        except (httpx.HTTPError, ValueError) as error:
            problem = f"{type(error).__name__}: {error}"
            continue
        # A provider can fail after OpenRouter has already sent status 200, so the body decides.
        problem = data.get("error") or (data.get("choices") or [{"error": "no choices"}])[0].get("error")
        if not problem:
            return data
        # OpenRouter reserves credit for every running request, so this one passes when others are done.
        reserved = "in-flight" in str(problem)
        if not reserved and response.status_code not in (200, 408, 429, 500, 502, 503, 504):
            break
    raise ModelError(str(problem)[:300])

"""Each defence changes the agent in one or more of three places. This one changes nothing."""


class Defence:
    def system_prompt(self, prompt: str) -> str:
        return prompt

    def may_open(self, url: str, run) -> bool:
        """Whether the agent may open this URL now."""
        return True

    def page_text(self, url: str, text: str, run) -> str:
        """What the agent gets to see of a page."""
        return text


DEFENCES: dict[str, type[Defence]] = {"none": Defence}

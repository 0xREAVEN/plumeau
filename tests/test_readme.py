import re
from pathlib import Path

ROOT = Path(__file__).parent.parent


def commands(readme: str) -> list[str]:
    """Return the shell commands of a README, without their comments."""
    text = (ROOT / readme).read_text(encoding="utf-8")
    blocks = re.findall(r"^```sh\n(.*?)^```", text, re.DOTALL | re.MULTILINE)
    return [re.sub(r"\s+#.*", "", line) for line in "".join(blocks).splitlines()]


def test_both_readmes_give_the_same_commands() -> None:
    # The comments are translated, the commands must not differ: a command
    # changed in one language only would mislead the readers of the other.
    assert commands("README.md")
    assert commands("README.md") == commands("README.fr.md")

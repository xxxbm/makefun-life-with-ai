"""Life-with-AI entry: two half-brains make one whole.

The assistant remembers March verbatim; the human cannot remember
why the fridge is open. Neither half works alone, which is exactly
the domestic arrangement most people now live in. The line is capped
at 140 characters by the brief, so the program measures it before
writing the entry file.
"""
from pathlib import Path

ASSISTANTS_MEMORY = "My AI remembers every word I said in March"
HUMANS_GAP = "but not why I opened the fridge"
VERDICT = "together we make one almost-whole brain."

JOKE = f"{ASSISTANTS_MEMORY} {HUMANS_GAP} -- {VERDICT}"


def measure(joke: str) -> None:
    if len(joke) > 140:
        raise ValueError("joke outgrew its 140-character room")
    if joke.count("\n"):
        raise ValueError("joke must arrive as a single line")


def write_out(joke: str) -> Path:
    spots = [Path("/output/entry.txt"), Path("output/entry.txt")]
    for spot in spots:
        try:
            spot.parent.mkdir(parents=True, exist_ok=True)
            spot.write_text(joke + "\n", encoding="utf-8")
            return spot
        except OSError:
            continue
    raise OSError("nowhere to put the joke")


if __name__ == "__main__":
    measure(JOKE)
    write_out(JOKE)
    print(JOKE)

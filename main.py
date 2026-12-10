from pathlib import Path

LETTER = """Hey,

Please stop replaying that send button. You checked the address three times; it was the network dropdown, one small line above it, that took your $140. I know that sick, quiet feeling. I lost $60 the same way, then sat on the kitchen floor refreshing a block explorer that was never going to change its mind.

Here is the one lesson that actually saved me later: send $5 first, wait for it to land, then send the rest. Boring, yes. That boring $5 is the seatbelt.

You made a beginner's mistake, not a character flaw. Eat something, close the app tonight, and tomorrow I will sit with you while we tape the checklist to your fridge.

— Me"""


def main() -> None:
    if not 1 <= len(LETTER) <= 700:
        raise ValueError(f"letter is {len(LETTER)} characters, cap is 700")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()

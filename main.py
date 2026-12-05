# A Poem for the Last Message You Never Sent — unsent poem entry
import os

POEM = """The blue tin sits on the top shelf,
beside tea gone dry and flat.
Four moves it rode wrapped in a dishcloth,
packed last, unpacked first, in morning light.
Inside, a letter folded small.
At the kitchen table, while the kettle sang,
I read it standing, one hand on a chair,
then folded it small again.
On the train I carried the tin inside my coat.
I opened the letter. Your name in pencil on the envelope,
and the winter road we took that year,
your glove torn at the thumb, letting the cold in.
I read the first line, then put it back.
In the garden the wind lifted a corner from my hand
and held it in the air a moment, a small white flag.
I caught it, smoothed it, and put it back in the tin.
The tin sits in its place, as always,
its lid a little loose, its tea gone stale.
Some letters are not meant to travel.
This one stays."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("ENTRY_OUTPUT") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)

if __name__ == "__main__":
    main()

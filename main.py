import os

# The joke is a gentle guilt trap: Grandma has already told Mother a call happened.
# "Now you have to" turns affection into a deadline without sounding mean.
# The sign-off sells that this is a real grandma text, not a stand-up one-liner.
ENTRY = "Honey, I told your mother you called me yesterday. Now you have to, or we're both liars. Love, Grandma"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

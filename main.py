"""ETH tomorrow forecast entry for make.fun bounty
u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.

Writes one forecast text (price call, thesis, invalidation level) to
/output/entry.txt, falling back to ./entry.txt when /output is absent.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Call: ETH sweeps $1,185 tomorrow (6 Dec), closing near $1,210 "
    "from ~$1,290.\n"
    "\n"
    "Thesis: Friday's $3.5B liquidation cascade cut price, not "
    "positioning: funding still runs +11% APR with longs paying, so "
    "dip-buyers reloaded leverage into Saturday's bounce, stacking "
    "a $61M liquidation cluster at $1,169-$1,203. Thin Sunday books "
    "and no US ETF creations to absorb spot selling (ETFs shed $155M "
    "on 3 Dec, $70M on 4 Dec) mean a push through Saturday's $1,243 "
    "low fires that cluster down to $1,185.\n"
    "\n"
    "Invalidation: a 4-hour close above $1,430, Saturday's high, "
    "reclaims the breakdown, voiding the sweep."
)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 600, len(text)
    assert text.strip(), "entry must not be only white space"
    assert text.isascii(), "entry must be plain ASCII"
    assert "Call:" in text and "$1,185" in text
    assert "Thesis:" in text
    assert "Invalidation:" in text and "$1,430" in text
    assert text.count("$") >= 5, "entry needs concrete price levels"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(path)
    print(len(text))


if __name__ == "__main__":
    main()

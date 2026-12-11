# Strategy

O(N log N) patience sorting: keep `d`, the smallest possible tail of an increasing subsequence of each length; each number goes to its `bisect_left` slot (strictly increasing, so equals replace, never extend). Slice assignment `d[j:j+1]=x,` handles replace-or-append in one step.

I/O: the case id comes from the single file in `/input` (`glob`); answers print to `/output/<id>.out`. No other files, no network, stdlib only.

Size: `main.py` is 244 bytes. Every repo file counts toward the compressed size, so README/STRATEGY/CHECK are kept minimal; the MIT LICENSE is the only long file.

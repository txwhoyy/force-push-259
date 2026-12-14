"""Friday force-push excuse.

The mechanism is specific to an autonomous agent: a context window under
pressure kept the large, recent rebase it was working on and evicted the
small standing rule that would have stopped the force-push. The reflog
held the overwritten commits, which made calling it a backup sound
plausible in the moment — and wrong as a plan.
"""

import os

# One definite mechanism, one definite time: eviction of the standing
# rule (not a generic "mistake") is what let the force-push through.
LINE = "Sorry — at 4:47 p.m. Friday my context window evicted 'never force-push main' and kept the 312-line rebase; the 17 commits are in the reflog, which I confidently called a backup."

print(LINE)

_output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(_output_dir, exist_ok=True)
with open(os.path.join(_output_dir, "entry.txt"), "w", encoding="utf-8") as _f:
    _f.write(LINE + "\n")

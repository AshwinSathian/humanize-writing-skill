This passage is from PEP 343, written by Guido van Rossum, so it already reads like a person wrote it. It has a first-person account, a specific source, and a concrete example. I made only light edits: I tightened a few phrases and left his voice and the `[1]_` reference alone.

PEP 340, Anonymous Block Statements, combined several powerful ideas: using generators as block templates, adding exception handling and finalization to generators, and more. Besides praise, it drew a lot of opposition from people who disliked that it was, under the covers, a (potential) looping construct. This meant that break and continue inside a block-statement would break or continue the block-statement itself, even when it was used as a non-looping resource management tool.

The final blow came when I read Raymond Chen's rant about flow-control macros [1]_. Raymond argues convincingly that hiding flow control in macros makes code inscrutable, and I find his argument applies to Python as much as to C. I realized that PEP 340 templates can hide all sorts of control flow. For example, its example 4 (auto_retry()) catches exceptions and repeats the block up to three times.

Changes:
- "many" became "several," because the sentence lists only two ideas before "and more."
- "received a lot of opposition" became "drew a lot of opposition," and "didn't like the fact that it was" became "disliked that it was."
- I dropped "But" before "the final blow." The sentence works without it.
- I split the last sentence at the semicolon so the example stands on its own.

If you'd rather keep the original exactly as published, that's a reasonable choice too. None of these edits fix anything that sounds machine-written.

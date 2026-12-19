This passage already reads as written by a person, so I'd leave it as is. It's specific (PEP 340, Raymond Chen's article, the `auto_retry()` example, the `break`/`continue` problem), it's in the first person with a clear opinion, and it has no filler or stock phrasing. The slightly uneven rhythm and "the final blow" are part of the author's voice. Rewriting it would make it more generic, not less.

If you want one optional tweak, "and more" at the end of the first sentence is vague. You could replace it with whatever else PEP 340 combined, if you know what that was. I didn't change it because I'd have to guess.

Here it is unchanged:

PEP 340, Anonymous Block Statements, combined many powerful ideas:
using generators as block templates, adding exception handling and
finalization to generators, and more.  Besides praise it received
a lot of opposition from people who didn't like the fact that it
was, under the covers, a (potential) looping construct.  This
meant that break and continue in a block-statement would break or
continue the block-statement, even if it was used as a non-looping
resource management tool.

But the final blow came when I read Raymond Chen's rant about
flow-control macros [1]_.  Raymond argues convincingly that hiding
flow control in macros makes your code inscrutable, and I find
that his argument applies to Python as well as to C.  I realized
that PEP 340 templates can hide all sorts of control flow; for
example, its example 4 (auto_retry()) catches exceptions and
repeats the block up to three times.

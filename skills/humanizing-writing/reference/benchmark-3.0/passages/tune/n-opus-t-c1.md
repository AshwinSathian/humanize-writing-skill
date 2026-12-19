Here's a more conversational version:

---

PEP 340 (Anonymous Block Statements) packed in a lot of good ideas: using generators as block templates, giving generators exception handling and finalization, and more. People liked it, but plenty of them pushed back too. Their main complaint was that, under the hood, a block statement could act like a loop. So `break` and `continue` inside a block statement would apply to the block statement itself, even when you were only using it to manage a resource and had no intention of looping.

What finally killed it for me was Raymond Chen's rant about flow-control macros [1]_. He makes a strong case that burying flow control inside macros makes code impossible to follow, and I think the same goes for Python, not just C. It hit me that PEP 340 templates could hide all kinds of control flow. Take example 4 from the PEP, `auto_retry()`: it catches exceptions and quietly reruns the block up to three times.

---

This passage is from PEP 343, written by Guido van Rossum, so it was human-written to begin with. If you're reusing it somewhere, you may want to credit the source.

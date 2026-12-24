List comprehensions have proved useful all over Python, but many of the places they're used don't need the whole list in memory. They only need to go through the elements one at a time.

Because generator expressions look so much like list comprehensions, it's easy to convert existing code to them when an application has to scale up.

In early timings, generators were significantly faster than list comprehensions. List comprehensions were then heavily optimized for Python 2.4, and the two now perform about the same on small to mid-sized data sets. As the data grows, generator expressions tend to do better because they don't exhaust cache memory and they let Python reuse objects between iterations.

---

This looks like the text of PEP 289, so "now" in the last paragraph means the Python 2.4 era. If you're publishing this as current advice, date that comparison or check it against a recent Python version, and credit the PEP.

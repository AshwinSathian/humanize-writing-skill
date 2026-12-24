List comprehensions have proved useful all over Python, but many of them build a full list in memory when the code only needs to go through the elements one at a time.

Because the syntax is so close to that of a list comprehension, existing code is easy to convert to a generator expression when an application needs to scale up.

In early timings, generators were significantly faster than list comprehensions. List comprehensions were then highly optimized for Python 2.4, and the two now perform about the same on small to mid-sized data sets. As data volumes grow, generator expressions tend to do better because they don't exhaust cache memory and they let Python reuse objects between iterations.

---

This passage appears to come from PEP 289, the Python proposal for generator expressions, which was written by a person in the early 2000s. If you're using it in your own work, cite the PEP, since a reworded version still needs the credit. The "now" in the performance paragraph also refers to the Python 2.4 era, so check the comparison on a current version before presenting it as true today.

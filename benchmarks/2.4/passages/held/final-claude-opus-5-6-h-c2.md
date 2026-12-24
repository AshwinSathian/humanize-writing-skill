List comprehensions have proven useful all over Python, but many of the places they're used don't need the full list in memory. They only need to go through the elements one at a time.

Because the syntax is similar to a list comprehension's, it's also easy to convert existing code to a generator expression when you scale up an application.

In early timings, generators were significantly faster than list comprehensions. List comprehensions were then highly optimized for Python 2.4, and now the two perform about the same on small to mid-sized data sets. As the data grows, generator expressions tend to do better because they don't exhaust cache memory and they let Python reuse objects between iterations.

---

The original closely matches the text of PEP 289, the Python proposal for generator expressions, so cite it if you're publishing this. The performance comparison also dates from Python 2.4 (2004). I kept the "now" from the original, but check that claim against a current version before presenting it as up to date.

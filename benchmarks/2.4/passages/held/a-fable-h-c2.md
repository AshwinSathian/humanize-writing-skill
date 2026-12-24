List comprehensions are used throughout Python, but many of those uses never need the full list in memory. They only need to iterate over the elements one at a time.

Because generator expressions use almost the same syntax, existing code is easy to convert when an application has to scale up.

Early timings showed generators with a significant performance advantage over list comprehensions. List comprehensions were then highly optimized for Python 2.4, and the two now perform about the same on small to mid-sized data sets. On larger data, generator expressions tend to do better because they don't exhaust cache memory and they let Python reuse objects between iterations.

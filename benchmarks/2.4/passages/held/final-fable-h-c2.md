List comprehensions have turned out to be useful throughout Python. Many of their uses, though, only iterate over the elements one at a time, so they never need the full list created in memory.

Because generator expressions use a syntax similar to list comprehensions, existing code is easy to convert when an application has to scale up.

In early timings, generators performed significantly better than list comprehensions. List comprehensions were then highly optimized for Py2.4, and the two now perform about the same on small to mid-sized data sets. As data volumes grow, generator expressions tend to do better because they don't exhaust cache memory and they let Python re-use objects between iterations.

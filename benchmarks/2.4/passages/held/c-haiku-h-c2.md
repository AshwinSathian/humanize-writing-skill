List comprehensions are useful all over Python. But many of their uses don't need the full list in memory. Often the code only needs to visit the elements one at a time.

A list comprehension's syntax is close to a generator expression's, so when an application needs to scale up, existing code is easy to convert.

Early timings showed generators had a significant performance advantage. But list comprehensions were heavily optimized for Python 2.4, and for small to mid-sized data sets their performance is now roughly comparable. As data sets grow, generator expressions tend to perform better. They don't use up cache memory, and they let Python reuse objects between iterations.

List comprehensions are useful all over Python, but many of the jobs people give them don't need the whole list in memory. They only need to go through the elements one at a time.

A list comprehension's syntax is close to a generator expression's, so when an application needs to scale up, existing code is easy to convert.

Early timings showed generators with a clear performance advantage. List comprehensions had been heavily optimized for Py2.4, though, so for small and mid-sized data sets the two now perform roughly the same. As data volumes grow, generator expressions tend to do better. They do not exhaust cache memory, and they let Python reuse objects between iterations.

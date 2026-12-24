List comprehensions are useful throughout Python, but many of their uses don't need the full list in memory. Often the code only needs to go through the elements one at a time.

Generator expressions share the syntax of list comprehensions, so converting existing code to one takes little effort when an application needs to scale up.

Early timings showed generators clearly ahead of list comprehensions. That gap has closed. List comprehensions were heavily optimized for Python 2.4, and for small and mid-sized data sets the two now perform about the same. With larger data, generator expressions usually perform better. They don't exhaust cache memory, and they let Python reuse objects between iterations.

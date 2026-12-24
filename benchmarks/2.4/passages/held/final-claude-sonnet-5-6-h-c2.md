Experience with list comprehensions has shown that they're useful all over Python. In many cases, though, you don't need to build the full list in memory. You only need to go through the elements one at a time.

Because the syntax is similar to that of list comprehensions, it's also easy to convert existing code to a generator expression when you're scaling up an application.

In early timings, generators were significantly faster than list comprehensions. List comprehensions were highly optimized for Py2.4, however, and now the two perform about the same on small to mid-sized data sets. As the data grows, generator expressions tend to do better because they don't exhaust cache memory and they let Python reuse objects between iterations.

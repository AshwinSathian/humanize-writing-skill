List comprehensions have proved useful all over Python. In many cases, though, you don't need the whole list in memory. You only need to go through the elements one at a time.

Generator expressions look much like list comprehensions, so it's easy to convert existing code to use them when you're scaling up an application.

In early timings, generators were much faster than list comprehensions. List comprehensions were then heavily optimized for Python 2.4, and now the two perform about the same on small to mid-sized data sets. With larger volumes of data, generator expressions tend to do better because they don't exhaust cache memory and they let Python reuse objects between iterations.

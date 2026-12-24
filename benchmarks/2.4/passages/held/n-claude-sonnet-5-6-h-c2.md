List comprehensions have proven useful all over Python. But a lot of the time, you don't actually need the whole list in memory. You just need to go through the items one by one.

Because the syntax looks so much like a list comprehension, it's also easy to turn existing code into a generator expression when your application needs to scale.

In early timings, generators were much faster than list comprehensions. List comprehensions were then heavily optimized for Py2.4, though, and now the two perform about the same on small to mid-sized data sets. With larger volumes of data, generator expressions tend to come out ahead because they don't exhaust cache memory and they let Python reuse objects from one iteration to the next.

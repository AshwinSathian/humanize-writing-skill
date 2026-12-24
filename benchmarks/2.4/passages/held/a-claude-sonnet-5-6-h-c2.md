This is PEP 289's rationale, and it already reads like a person wrote it, so I've only tightened it:

List comprehensions have proved useful all over Python. But many uses don't need the whole list in memory. They only need to loop over the elements one at a time.

Because the syntax is similar to list comprehensions, it's also easy to convert existing code to a generator expression when you scale up an application.

In early timings, generators were much faster than list comprehensions. List comprehensions were then heavily optimized for Py2.4, and now the two perform about the same on small to mid-sized data sets. As data grows, generator expressions tend to do better because they don't exhaust cache memory and they let Python reuse objects between iterations.

List comprehensions have turned out to be useful all over Python. But a lot of the time you don't actually need the whole list sitting in memory. You just want to walk through the elements one by one.

Because generator expressions look so much like list comprehensions, it's also easy to switch existing code over when your application starts to scale up.

Early timings had generators well ahead of list comprehensions on performance. List comprehensions were then heavily optimized for Py2.4, so for small to mid-sized data sets the two are now about even. With larger volumes of data, generator expressions tend to come out ahead, since they don't exhaust cache memory and they let Python reuse objects between iterations.

List comprehensions have proved useful throughout Python, but many of the places they are used never need the full list in memory. They only need to iterate over the elements one at a time.

Because generator expressions have a similar syntax, existing code is easy to convert when an application has to scale up.

In early timings, generators performed significantly better than list comprehensions. List comprehensions were then highly optimized for Py2.4, and the two are now roughly comparable on small to mid-sized data sets. As data volumes grow, generator expressions tend to perform better because they do not exhaust cache memory and they let Python re-use objects between iterations.

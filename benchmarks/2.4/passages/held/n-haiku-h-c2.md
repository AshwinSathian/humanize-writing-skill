List comprehensions are everywhere in Python, but a lot of the time you don't actually need the whole list in memory. You just want to loop through the items one at a time.

The nice thing is that generator expressions look almost exactly like list comprehensions. When your data grows and you want to scale things up, you can often switch from one to the other by changing a pair of brackets to parentheses.

Early benchmarks made generators look much faster. That changed once list comprehensions got heavily optimized around Python 2.4. For small and medium datasets, the two now perform about the same. With really large data, generator expressions pull ahead. They don't fill up memory or push everything else out of the cache, and Python can reuse the same objects from one iteration to the next.

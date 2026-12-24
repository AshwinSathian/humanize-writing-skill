List comprehensions turn up all over Python code, and for good reason. But a lot of the time you don't need the whole list sitting in memory. You just need to go through the items one by one.

Generator expressions look almost the same as list comprehensions, so when your application starts to grow, switching existing code over is easy.

In early tests, generators were a lot faster. Then list comprehensions got heavily optimized for Python 2.4, and now the two run at about the same speed on small and medium-sized data sets. With larger data, generators tend to pull ahead because they don't use up the cache, and Python can reuse objects from one iteration to the next.

---

The original wasn't written by AI, by the way. It's from [PEP 289](https://peps.python.org/pep-0289/), Raymond Hettinger's proposal that added generator expressions to Python. If you're publishing this or handing it in, cite the PEP, since this is still a close paraphrase. The performance comparison also dates from the Python 2.4 era, so I'd either say that explicitly or check it against a current version.

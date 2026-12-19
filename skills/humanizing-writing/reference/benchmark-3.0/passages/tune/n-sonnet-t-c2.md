First, the current proposal doesn't introduce any direct incompatibilities. Programs that use annotations in Python 3.4 will keep working in Python 3.5 without any changes.

We do hope type hints will eventually become the only use for annotations, but getting there will take more discussion and a deprecation period after the typing module ships in Python 3.5. Until Python 3.6 is released, this PEP will have provisional status (see PEP 411).

The fastest realistic timeline would be:

- **Python 3.6:** silent deprecation of annotations that aren't type hints
- **Python 3.7:** full deprecation
- **Python 3.8:** type hints become the only allowed use of annotations

Even if type hints catch on overnight, that leaves authors of packages that use annotations plenty of time to find another approach.

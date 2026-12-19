This is a PEP 484 passage, and it's an edit of someone else's text, so I kept the facts and the version schedule intact and only tightened the wording.

The proposal introduces no incompatibilities, so programs that use annotations in Python 3.4 will keep working in Python 3.5.

We hope type hints will eventually become the only use for annotations, but that needs more discussion and a deprecation period after the typing module ships in Python 3.5. The PEP will have provisional status (see PEP 411) until Python 3.6 is released. The fastest possible schedule would silently deprecate non-type-hint annotations in 3.6, fully deprecate them in 3.7, and make type hints the only allowed use of annotations in 3.8. Even if type hints catch on overnight, that leaves authors of packages that use annotations plenty of time to find another approach.

The current proposal introduces no direct incompatibilities. Programs that use annotations in Python 3.4 will keep working in Python 3.5.

We hope type hints will eventually be the only use of annotations. That will take more discussion and a deprecation period after the typing module ships in Python 3.5. This PEP will have provisional status (see PEP 411) until Python 3.6 is released.

The fastest conceivable schedule would silently deprecate non-type-hint annotations in 3.6, fully deprecate them in 3.7, and make type hints the only allowed use of annotations in Python 3.8. That gives package authors time to find another approach, even if type hints catch on overnight.

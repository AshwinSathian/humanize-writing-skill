We start with compatibility: the current proposal introduces no direct incompatibilities. Programs that use annotations in Python 3.4 will keep working in Python 3.5.

We hope type hints will eventually be the only use for annotations, but that will take more discussion and a deprecation period after the typing module ships in Python 3.5. The current PEP stays provisional (see PEP 411) until Python 3.6 is released.

The fastest schedule we can imagine would silently deprecate non-type-hint annotations in 3.6, fully deprecate them in 3.7, and make type hints the only allowed use in 3.8. That gives package authors who rely on annotations time to find another approach, even if type hints catch on quickly.

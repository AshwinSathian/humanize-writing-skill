This already reads as human-written, so I'd leave it alone. It makes specific claims, uses plain wording, doesn't repeat itself, and its hedges ("in any case", "only one suggested implementation") are doing real work. Rewriting it would more likely make it worse. It's unchanged:

The use of an exception to pass the return value has been criticised
as an "abuse of exceptions", without any concrete justification of
this claim.  In any case, this is only one suggested implementation;
another mechanism could be used without losing any essential features
of the proposal.

It has been suggested that a different exception, such as
GeneratorReturn, should be used instead of StopIteration to return a
value.  However, no convincing practical reason for this has been put
forward, and the addition of a value attribute to StopIteration
mitigates any difficulties in extracting a return value from a
StopIteration exception that may or may not have one.  Also, using a
different exception would mean that, unlike ordinary functions,
'return' without a value in a generator would not be equivalent to
'return None'.

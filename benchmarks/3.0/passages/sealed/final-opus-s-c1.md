This passage is from PEP 380, the 2009 Python proposal that added `yield from`, and a person wrote it. It doesn't need humanizing. The sentences are plain and specific, they name the actual alternatives (`GeneratorReturn`, the `value` attribute, `return` vs. `return None`), and nothing is padded or repeated. The formal tone is standard for a design document like this, so I've left the text unchanged:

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

If you want it more casual for something like a blog post, I can loosen it. That would change the register, though, not fix a problem.

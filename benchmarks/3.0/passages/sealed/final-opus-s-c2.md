This already reads like a person wrote it. The claims are specific (it names Twisted, Tornado, and gevent and describes the two levels of adaptation), the words are plain, nothing is said twice, and it has no filler or stock phrasing. I'd leave it as is:

The event loop is the place where most interoperability occurs.  It
should be easy for (Python 3.3 ports of) frameworks like Twisted,
Tornado, or even gevents to either adapt the default event loop
implementation to their needs using a lightweight adapter or proxy, or
to replace the default event loop implementation with an adaptation of
their own event loop implementation.  (Some frameworks, like Twisted,
have multiple event loop implementations.  This should not be a
problem since these all have the same interface.)

In most cases it should be possible for two different third-party
frameworks to interoperate, either by sharing the default event loop
implementation (each using its own adapter), or by sharing the event
loop implementation of either framework.  In the latter case two
levels of adaptation would occur (from framework A's event loop to the
standard event loop interface, and from there to framework B's event
loop).  Which event loop implementation is used should be under
control of the main program (though a default policy for event loop
selection is provided).

There are two small things you could change if you want. "gevents" is probably meant to be "gevent," the library's actual name. And the second sentence of the first paragraph is long because of its "either... or..." construction, so you could split it:

> It should be easy for (Python 3.3 ports of) frameworks like Twisted, Tornado, or even gevent to adapt the default event loop implementation to their needs using a lightweight adapter or proxy. Alternatively, they can replace the default implementation with an adaptation of their own event loop.

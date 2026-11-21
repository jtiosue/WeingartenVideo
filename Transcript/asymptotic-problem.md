Now we just plug this in to our earlier equation where we wrote out our problem in matrix indices, and we get this beast.
Here I am using tildes to denote asymptotic equality.


I'll be honest, when I first wrote this down, my immediate and overwhelming thought was, "well this is clearly impossible". 
I distinctly remember being demoralized staring at this after I wrote on the whiteboard. 
I decided that the only way for this to be solvable is if something miraculous happens.
And indeed, this is the reason this is the craziest forumla that I've ever been a part of -- I found two simple characterizations that *completely* solve this problem. 
Some weird cosmic coincidence that still makes me happy to this day.

Okay, so we chip away and look for something miraculous. 
Initially, I tried some really basic, highly optimistic guesses. 
Eventually, I arrived at a characterization that didn't really seem helpful, but figured, at least it's something.

The kronecher deltas are encoding a bunch of constraints that effectively reduce the sum away from what it would be if they were not there. 
Let's ignore the catalan numbers and the weird products and permutation, and let's just consider the power of n is the Weingarten function and the powers of n and k that we get by summing over the constraints.

Of course we can only ever get integer powers of n and integer powers of k. 
Furthermore, it is straightforward to see that the trace of W to the ell is at most n.

If you stare at this long enough, you can convice yourself that asymptotically this expression is a polynomial in r, where recall that r is just k over n.


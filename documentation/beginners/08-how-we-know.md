# 8. How we know

**The question this chapter answers:** how do we know the model's numbers are right?

## A check is a question with a known answer

A **check** runs one piece of the model and compares its output with an answer obtained another way. That other answer
is the **oracle**. A good oracle is independent of the code being tested. It might be:

- a formula worked out on paper, such as the diffusion formula in chapter 3;
- a published reference value, such as the protein model's own published equations;
- a different simulator, run on the same question.

A check passes when the model is within a stated tolerance of its oracle. It fails otherwise, and the failure names what
went wrong.

## A check must be able to fail

A check that always passes tells us nothing. So each check comes with a **broken copy**: the same check, run on a
deliberately faulty version of the model. The broken copy must fail. If it passes, the check is not testing what we
think it tests.

For example, the check that joins the protein model to the fate network compares NF-κB's nuclear fraction with a
formula. Change the model's cytoplasm-to-nucleus volume ratio from 5 to 4, and the check fails on every value it
depends on.

## What the checks cover

The checks are grouped by piece: the protein model, the field, the fate network, and the joins between them. Every layer
and every coupling built so far has a check.

The checks are scored by compose-api's own scorer. compose-api is the project that runs these models as composites. The
checks run from a local copy of it, so anyone with that copy can repeat them.

## What checks cannot tell us

A check shows that the model computes what the check asks for. It does not show that the design matches
biology. Two examples from this model:

- The fate network does not yet reproduce the experimental finding that cells with working NF-κB mostly survive TNF
  alone. Chapter 9 gives this in full.
- Most parameters come from published models, not from measurements in our own cells.

The checks protect against errors in the code. The biology is a separate question, and the chapters say where it is open.

## What to remember

- A check compares the model with an answer found another way.
- Each check has a broken copy that must fail.
- Passing the checks shows the code computes what the checks ask. It does not show the design matches biology.

Try it: chapter 8 of the notebook shows the start of one real check file, the same file described above.

*Where these numbers come from:* the check design is in `documentation/verification/index.md`, and the rule that every
layer and coupling has a check is in `documentation/design/architecture.md`. The walk-through of one check, with the
volume-ratio example, is in `documentation/tutorials/01-checks.md`.

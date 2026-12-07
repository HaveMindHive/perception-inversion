# My best guess as to what OpenAI did

**Turaq Rayn-McLean, October 31, 2026 (version 1.3)**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23827755.svg)](https://doi.org/10.5281/zenodo.23827755)

On October 26, 2026 OpenAI announced a rigorous existence proof for four-dimensional Yang-Mills theory, QCD and "a unified completion of the Standard Model." The proof has not been released. This repository is my best guess at how it works, built only from public statements, public papers and my own calculations.

- **Read it:** [best-guess-openai-method_v1.3_10-31-2026.md](best-guess-openai-method_v1.3_10-31-2026.md) (PDF in the same folder; earlier versions are kept alongside)
- **Check it:** the numbers in the piece are recomputed by the scripts in [`checks/`](checks/). Standard library Python only:

```
cd checks
python3 running_coupling.py
python3 formula_checks.py
python3 hmn_constant_check.py
```

## What this is and is not

It is a reconstruction. I have not seen OpenAI's proof or anything that is not public, and nobody at OpenAI or on the review committee gave me anything. When the proof comes out I will say plainly where I was right and where I was wrong, in this repository.

The short version: a Balaban-type lattice renormalization group run from tiny lattice spacing to a fixed physical scale, with the limits taken through uniform bounds, and the mass gap left open (the review committee says so too). OpenAI's public two-dimensional mass-gap papers suggest the missing 4D piece is an all-coupling "stiffness" estimate, not the renormalization group.

## New in version 1.3

- The infinity conjecture is sharpened: a finite map that applies at every conceivable size is a rule that can always be applied again, not an actual infinity. The position taken is that of potential infinity; the axiom of infinity is treated as an assumption, not a result.
- Space is not number theory. A mathematical infinite-volume limit is a statement about finite maps, not physical infinite space.
- My reading of why the mass gap did not follow: it is a statement about the longest distances, exactly where the finite map stands in for infinite space.

## New in version 1.2

- My conjecture on "infinite distances": an infinite-volume limit is a statement about every finite box, uniformly. There is no way to truly represent infinity, so what is called infinite volume is a finite map standing in for it. A refute test is on the list.
- An addendum that takes the standard reading on its own terms and makes the corrections it calls for, against the review committee's statement.

## Help wanted

If you know this area, please open an issue or a pull request:

- corrections to anything stated as fact
- predictions to add to the confirm/refute list
- pointers to anyone else who has written down a guess at OpenAI's method (I searched GitHub, Hacker News, Zenodo and the open web on October 30, 2026 and found none)

## How this was made

The research, checks and drafting were done with Claude (Anthropic) working as my research assistant: literature reading, the step-by-step derivations, the numerical checks and the writing of drafts, under my direction and review. The judgments and the final text are mine.

## License

Text and code: [CC BY 4.0](LICENSE). Cite as: Rayn-McLean, T. (2026). *My best guess as to what OpenAI did* (v1.3). Zenodo. https://doi.org/10.5281/zenodo.23827755

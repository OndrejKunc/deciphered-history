# Research archive

[Main result](../README.md) · [Method](../METHOD.md) · [Recorded checks](verification.txt)

For a fresh verification, run `python3 reproduce.py` from the project root. Add `--recover` to search for the keys with the shorter clues. The following commands revisit the exploratory stage with the original code. They also run from the project root and need Python, NumPy, g++ and OpenMP.

```sh
python3 experiments/replay.py
python3 experiments/replay.py --full
```

[replay.py](replay.py) works in a temporary directory. It removes the three saved results for the long-message route before running. The default takes one successful July input. The full run takes 180 selected July variants, searches 37,800 settings, tries all 19 common rotations for Bern and searches 3,380 settings for Stockholm. It compares all resulting letters and keys with the final edition. This reconstructs the successful sequence of experiments, including assumptions about the first ranks. It does not repeat every discarded run.

## Guide to the working files

The [original directory](original) preserves 146 development source files, including earlier versions of the same approach, together with working inputs and selected results. File names refer variously to the HCPortal record number, body length or experiment. The final project uses diplomatic document numbers.

| Stage | Files and purpose |
|---|---|
| Early searches | [base.hpp](original/base.hpp), [solve.cpp](original/solve.cpp), length-specific versions, [benchprefix.py](original/benchprefix.py), [blind.py](original/blind.py) and [bern.py](original/bern.py) |
| Testing old keys | [rot.py](original/rot.py), [transfer.py](original/transfer.py), [augtest.py](original/augtest.py), [map393.py](original/map393.py) and [checkpair.py](original/checkpair.py) |
| Stockholm control | [prep419.py](original/prep419.py), [re419.cpp](original/re419.cpp), [fix419.py](original/fix419.py) and [opt419.py](original/opt419.py) |
| Joint search | [Three methods and reproduction instructions](../long/pair/README.md), [output from the research run](paired-results.txt) and [earlier tests](../long/exploration.md). Unreadable strings here are failed candidates. The optional Slovak corpus is linked in the instructions. |
| July 1943 | [mk289m.py](original/mk289m.py) generates alignment variants. [ffvar.cpp](original/ffvar.cpp) searches them. [apply289.py](original/apply289.py) applies the tables. |
| September 1944 | [mk414.py](original/mk414.py) and [mk414b.py](original/mk414b.py) preserve the working Bern reading. [run455.py](original/run455.py) varies offsets and [fast455.cpp](original/fast455.cpp) searches them. |
| Preparation of reports | [Early Czech report on the short pair](short-dispatches.cs.pdf) and [its source](original/createpdf.py). The report predates the solutions of 80263 and 80267. [docsproof.py](original/docsproof.py), [beforechange.py](original/beforechange.py) and [linkdoc.py](original/linkdoc.py) are historical editing scripts. |

Numbers 410, 411, 414 and 415 correspond to 80263, 80264, 80267 and 80268. The other main inputs are 289 (75211), 311 (75261), 393 (80226) and 419 (80279). Some working transcriptions differ from the final ones. The canonical inputs are linked in the [method table](../METHOD.md). The files with no extension also include intermediate texts, frequencies and selected winning records, kept for the imports of older experiments.

The original programs are a working archive. Many expected temporary files, compiled binaries, a particular directory called `mzv-1944` or earlier versions of documents. Some rewrite their inputs. Use the replay driver or work in a disposable copy. The PDF generator used ReportLab and local fonts. Compiled programs, redundant generated candidate lists and third-party scans are omitted. Source images are linked beside each transcription.

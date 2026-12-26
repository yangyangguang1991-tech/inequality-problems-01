# Reproducing the calculations

Each [entry](indexes/Programs.md) has a local runner, input files, a file manifest and the relevant scripts. Copy any one directory under **entries** to use it independently. The same commands work from the volume root, where the runner groups repeated checks by identifier. No account, private dataset or network service is needed to run them.

## Tools

Use Python 3.11 or later with assertions enabled and Node.js 22 or later for JavaScript. The programs use their standard libraries. Run the commands from the directory containing the relevant copy of **verify.py**. The default command checks files without running the computational arguments.

~~~sh
python -B verify.py
python -B verify.py --list
python -B verify.py --run all
python -B verify.py --supplementary all
~~~

The main catalog contains 181 distinct programs, including one short example per entry. The additional collection comprises 101 programs. Individual entries contain the applicable subset. To select one program, replace **all** by a name printed by **--list**. For instance, use **--run E005** for the short example in Study 005 or **--supplementary Pair-Assignments** for the six-dimensional arithmetic. Use **--supplementary Energy-Interval** in Study 016 or **--supplementary Marked-Cut** in Study 032.

## Interpreting the evidence

The [principal calculations](indexes/Computations.md) use the inputs and expected SHA-256 digests in each **evidence.json**. The [additional calculations](indexes/Programs.md) have local text outputs. Some examples demonstrate identities used in multiple entries. Standard output is compared after normalizing CRLF to LF. Some exact enumerations may take hours. Each entry explains which steps use a finite certificate and which are analytic. Reproducing a sample does not establish a general inequality.

## Typesetting

Use a recent TeX Live with Latin Modern fonts. Compile a source from its own directory. Run the following command for a manuscript and substitute the source name for a companion proof or the volume guide.

~~~sh
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode article.tex
~~~

The TeX sources include the references needed for typesetting. The BibTeX files support citation export. Metadata and font subsets can vary with the toolchain. The file hashes refer to the distributed PDFs.

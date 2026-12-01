# This image belongs to a larger project called Bioinformatics Docker Images Project (http://pegi3s.github.io/dockerfiles)
## (Please note that the original software licenses still apply)

This image facilitates the usage of [fastaModeller](https://pypi.org/project/fastamodeller/), a command-line tool that generates random DNA, RNA and protein sequences in FASTA format from a JSON configuration file. Sequences can include configurable residue compositions, tandem repeats and inserts.

# Using the fastaModeller image in Linux

You should adapt and run the following command: `docker run --rm -v /your/data/dir:/data pegi3s/fastamodeller fastamodeller generate /data/config.json -o /data/output.fasta -r /data/report.txt`

In this command, you should replace:
- `/your/data/dir` to point to the directory that contains the configuration file and where the output files will be written.
- `config.json` to the actual name of your JSON configuration file.
- `output.fasta` to the actual name of the generated FASTA file.
- `report.txt` to the actual name of the generation report file (optional).

To create a configuration template in your data directory, run: `docker run --rm -v /your/data/dir:/data pegi3s/fastamodeller fastamodeller template /data`

To see the fastaModeller help, just run: `docker run --rm pegi3s/fastamodeller fastamodeller --help`

Please note that the command `fastaModeller` is also available as an alias of `fastamodeller`.

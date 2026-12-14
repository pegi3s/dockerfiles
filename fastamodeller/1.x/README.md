# This image belongs to a larger project called Bioinformatics Docker Images Project (http://pegi3s.github.io/dockerfiles)
## (Please note that the original software licenses still apply)

This image facilitates the usage of [fastaModeller](https://pypi.org/project/fastamodeller/), a command-line tool that generates random DNA, RNA and protein sequences in FASTA format and synthetic FASTQ reads from JSON configuration files. Sequences can include configurable residue compositions, tandem repeats and inserts. It can also generate synthetic alignments against generated or existing genomes/proteomes and export aligned FASTA files, tabular reports and GFF3/GTF annotations.

# Using the fastaModeller image in Linux

You should adapt and run the following command: `docker run --rm -v /your/data/dir:/data pegi3s/fastamodeller fastamodeller generate /data/config.json -o /data/output.fasta -r /data/report.txt`

In this command, you should replace:
- `/your/data/dir` to point to the directory that contains the configuration file and where the output files will be written.
- `config.json` to the actual name of your JSON configuration file.
- `output.fasta` to the actual name of the generated FASTA file.
- `report.txt` to the actual name of the generation report file (optional).

To create a configuration template in your data directory, run: `docker run --rm -v /your/data/dir:/data pegi3s/fastamodeller fastamodeller template /data`

To generate FASTQ reads alongside the FASTA output, add the `--fastq-out` option (and `--fastq-r2-out` for paired-end reads): `docker run --rm -v /your/data/dir:/data pegi3s/fastamodeller fastamodeller generate /data/config.json -o /data/output.fasta --fastq-out /data/reads.fastq.gz`

To generate synthetic alignments, run: `docker run --rm -v /your/data/dir:/data pegi3s/fastamodeller fastamodeller alignments /data/alignment_config.json --genome-out /data/genome.fasta --sequences-out /data/queries.fasta --aligned-dir /data/aligned --report /data/report.txt`

To see the fastaModeller help, just run: `docker run --rm pegi3s/fastamodeller fastamodeller --help`

Please note that the command `fastaModeller` is also available as an alias of `fastamodeller`.

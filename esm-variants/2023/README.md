# This image belongs to a larger project called Bioinformatics Docker Images Project (http://pegi3s.github.io/dockerfiles)
## (Please note that the original software licenses still apply)

This image facilitates the usage of [ESM Variants](https://github.com/ntranoslab/esm-variants), a missense variant effect prediction tool.

# Using the ESM Variants image in Linux

You should adapt and run the following command: `docker run --rm -v /your/data/dir:/data pegi3s/esm-variants python3 /usr/local/bin/main.py --mode missense --input-fasta-file /data/input.fasta --output-csv-file /data/output/esm_scores.csv`

In this command, you should replace:
- `/your/data/dir` to point to the directory that contains the input file(s).
- `input.fasta` to the actual name of your protein FASTA file.
- `output/esm_scores.csv` to the actual name of your output CSV file.

To see the [ESM Variants](https://github.com/ntranoslab/esm-variants) help, just run `docker run --rm pegi3s/esm-variants python3 /usr/local/bin/main.py --help`.

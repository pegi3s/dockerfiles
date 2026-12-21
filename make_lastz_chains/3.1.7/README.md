# This image belongs to a larger project called Bioinformatics Docker Images Project (http://pegi3s.github.io/dockerfiles)
## (Please note that the original software licenses still apply)

This image facilitates the usage of [make_lastz_chains](https://github.com/hillerlab/make_lastz_chains), a pairwise genome alignment pipeline.

# Using the make_lastz_chains image in Linux

This Nextflow pipeline runs every step inside the `ghcr.io/hillerlab/make_lastz_chains` container, so the Docker socket must be mounted and the working directory shared with the host.
You should adapt and run the following command: `docker run --rm --cpus=4 --memory=16g -v /var/run/docker.sock:/var/run/docker.sock -v "/your/data/dir":"$(pwd)" -w "$(pwd)" pegi3s/make_lastz_chains bash -c 'set -e; export NXF_HOME="$PWD/.nf_home"; [ -d make_lastz_chains ] || cp -r /opt/make_lastz_chains ./make_lastz_chains; nextflow run make_lastz_chains/main.nf -profile docker -params-file make_lastz_chains/params.json -ansi-log false -w work --reference_genome "$(pwd)"/test/reference.fas --query_genome "$(pwd)"/test/query.fas --reference_name ref_name --query_name query_name --outdir results'`

In this command, you should replace:
- `/your/data/dir` to the directory where the folder containing the genome FASTA files is.
- `test`  to the name of the folder containing the genome FASTA files.
- `reference.fas` and `query.fas` to the actual names of your softmasked genome FASTA files.
- `ref_name` and `query_name` to the names used to label the reference and query genomes.
- `results` to the output directory where the chain files will be created.

Note that scaffold names must not contain spaces or dots (e.g. rename `NC_00000.1` to `NC_00000_1`). The final chains are written to `<outdir>/07_final`.

To see the [make_lastz_chains](https://github.com/hillerlab/make_lastz_chains) help, just run `docker run --rm pegi3s/make_lastz_chains nextflow run /opt/make_lastz_chains/main.nf -help`.

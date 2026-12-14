# This image belongs to a larger project called Bioinformatics Docker Images Project (http://pegi3s.github.io/dockerfiles)
## (Please note that the original software licenses still apply)

# Using the SeqModeller image in Linux

Please note that the following instructions must be executed in Linux environments only.

You should adapt and run the following command: `docker run --rm -ti -e USERID=$UID -e USER=$USER -e DISPLAY=$DISPLAY -v /var/db:/var/db:Z -v /tmp/.X11-unix:/tmp/.X11-unix -v $HOME/.Xauthority:/home/developer/.Xauthority -v "/your/data/dir:/data" pegi3s/seqmodeller`

If the above command fails, try running `xhost +` first. In this command, you should replace:
- `/your/data/dir` to point to the directory that you want to have available at `SeqModeller`.

Running this command opens the [SeqModeller](https://github.com/Dannyzimmer/SeqModeller) Graphical User Interface. SeqModeller is a desktop workbench for generating, exploring and exporting synthetic DNA, RNA and protein sequences and alignments. It supports configurable composition, repeats, inserts, mutations, synthetic alignments against generated or existing genomes/proteomes, cohorts, FASTQ reads and GFF3/GTF annotations. It is suitable for bioinformatics research, testing sequence analysis tools, and creating controlled datasets.

This image includes `fastamodeller` 1.7.0 and the `SeqModeller` command is also available as an alias of `seqmodeller`.

Your data directory will be available through the file browser at `/data`.

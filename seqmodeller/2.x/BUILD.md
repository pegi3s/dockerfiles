# Building instructions

SeqModeller 2.7.1 is not yet available as a GitHub release asset, so this image installs the source code pinned to the commit corresponding to version 2.7.1. When a release asset for version 2.7.1 is published, the Dockerfile can be updated to download it.

Specify the SeqModeller version and commit in `seqmodeller_version` and `seqmodeller_commit` and run:

```bash
seqmodeller_version=2.7.1 && seqmodeller_commit=298d56873cd3bea5db341720e55046cf663ab84a && docker build ./ -t pegi3s/seqmodeller:${seqmodeller_version} --build-arg VERSION=${seqmodeller_version} --build-arg COMMIT=${seqmodeller_commit} && docker tag pegi3s/seqmodeller:${seqmodeller_version} pegi3s/seqmodeller:latest
```

# Build log

- 2.7.1 - 14/12/2026 - Hugo López Fernández

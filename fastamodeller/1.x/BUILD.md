# Building instructions

Specify the fastaModeller version in `fastamodeller_version` and run:

```bash
fastamodeller_version=1.7.0 && docker build ./ -t pegi3s/fastamodeller:${fastamodeller_version} --build-arg VERSION=${fastamodeller_version} && docker tag pegi3s/fastamodeller:${fastamodeller_version} pegi3s/fastamodeller:latest
```

# Build log

- 1.7.0 - 14/12/2026 - Hugo López Fernández
- 1.0.0 - 01/12/2026 - Hugo López Fernández

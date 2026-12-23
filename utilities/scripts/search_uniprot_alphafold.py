#!/usr/bin/env python3
import requests

UNIPROT = "https://rest.uniprot.org/uniprotkb/search"
UNIPROT_TAXONOMY = "https://rest.uniprot.org/taxonomy/search"
ALPHAFOLD = "https://alphafold.ebi.ac.uk/api/prediction/{}"

# Terminal colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
GRAY = "\033[90m"
BOLD = "\033[1m"
RESET = "\033[0m"


def resolve_taxon(taxon_input: str) -> tuple[str | None, str]:
    """
    Resolves a scientific taxon name (species, family, order, clade)
    or numeric TaxID to an NCBI Taxonomy ID via UniProt Taxonomy.
    Prefers exact name matches over the first fuzzy hit.
    """
    cleaned = taxon_input.strip()
    if cleaned.isdigit():
        return cleaned, cleaned

    try:
        r = requests.get(
            UNIPROT_TAXONOMY,
            params={"query": cleaned, "format": "json", "size": 25},
            timeout=30,
        )
        r.raise_for_status()
        results = r.json().get("results", [])
        if results:
            low = cleaned.lower()

            def score(x):
                sci = (x.get("scientificName") or "").lower()
                com = (x.get("commonName") or "").lower()
                exact = sci == low or com == low
                hybrid = " x " in sci
                return (not exact, hybrid, len(sci))

            best = sorted(results, key=score)[0]
            tax_id = best.get("taxonId")
            sci_name = best.get("scientificName") or cleaned
            if tax_id is not None:
                return str(tax_id), sci_name
    except requests.RequestException:
        pass

    return None, cleaned


def search_uniprot(query):
    params = {
        "query": query,
        "fields": "accession,gene_names,protein_name,organism_name,reviewed",
        "format": "json",
        "size": 25,
    }
    r = requests.get(UNIPROT, params=params, timeout=30)
    r.raise_for_status()
    return r.json().get("results", [])


def has_alphafold(accession):
    try:
        r = requests.get(ALPHAFOLD.format(accession), timeout=30)
        return r.status_code == 200 and len(r.json()) > 0
    except requests.RequestException:
        return False


def protein_name(hit):
    pd = hit.get("proteinDescription", {})
    for key in ("recommendedName", "submissionNames"):
        v = pd.get(key)
        if isinstance(v, list):
            v = v[0] if v else None
        if v:
            return v.get("fullName", {}).get("value", "?")
    return "?"


def gene_name(hit):
    genes = hit.get("genes", [])
    if genes and "geneName" in genes[0]:
        return genes[0]["geneName"]["value"]
    return "?"


def organism_name(hit):
    org = hit.get("organism", {})
    return org.get("scientificName") or "?"


def get_all_entries(term, species):
    tax_id, resolved_name = resolve_taxon(species)
    if tax_id:
        org = f"(taxonomy_id:{tax_id})"
    else:
        org = f'organism_name:"{resolved_name}"'

    strategies = [
        f'gene_exact:"{term}" AND {org}',
        f'protein_name:"{term}" AND {org}',
        f'"{term}" AND {org}',
    ]
    seen = {}
    for q in strategies:
        for hit in search_uniprot(q):
            acc = hit["primaryAccession"]
            if acc not in seen:
                seen[acc] = hit
        if seen:
            break

    results = []
    total = len(seen)
    for i, (acc, hit) in enumerate(seen.items(), 1):
        print(f"\r{GRAY}Checking AlphaFold... {i}/{total}{RESET}", end="", flush=True)
        results.append({
            "acc": acc,
            "gene": gene_name(hit),
            "name": protein_name(hit),
            "organism": organism_name(hit),
            "reviewed": hit.get("entryType", "").startswith("UniProtKB reviewed"),
            "alphafold": has_alphafold(acc),
        })
    print("\r" + " " * 50 + "\r", end="")  # clear progress line

    # Swiss-Prot first, then entries with AlphaFold structure
    results.sort(key=lambda x: (not x["reviewed"], not x["alphafold"]))
    return results, tax_id, resolved_name


def truncate(text, n):
    return text if len(text) <= n else text[: n - 1] + "…"


def display_results(entries, term, species, tax_id=None, resolved_name=None):
    width = 115
    line = "═" * width

    taxon_info = species
    if resolved_name and resolved_name.lower() != species.lower():
        taxon_info = f"{species} -> {resolved_name}"
    if tax_id:
        taxon_info = f"{taxon_info} (TaxID: {tax_id})"

    print(f"\n{BOLD}{line}{RESET}")
    print(f"{BOLD} Query: {term}   |   Taxon / Species: {taxon_info}{RESET}")
    print(f"{BOLD}{line}{RESET}")

    if not entries:
        print(f"\n {RED}No entries found in UniProt.{RESET}\n")
        return

    with_alphafold = [r for r in entries if r["alphafold"]]
    print(
        f"\n {len(entries)} entry/entries found, "
        f"{GREEN}{len(with_alphafold)} with an AlphaFold structure{RESET}\n"
    )

    # Table header
    print(
        f" {BOLD}{'ACCESSION':<11}{'TYPE':<13}{'ALPHAFOLD':<11}"
        f"{'GENE':<10}{'ORGANISM':<24}PROTEIN{RESET}"
    )
    print(f" {GRAY}{'─' * (width - 2)}{RESET}")

    for r in entries:
        entry_type = "Swiss-Prot" if r["reviewed"] else "TrEMBL"
        type_color = YELLOW if r["reviewed"] else GRAY
        if r["alphafold"]:
            af = f"{GREEN}{'✔ yes':<11}{RESET}"
        else:
            af = f"{RED}{'✘ no':<11}{RESET}"
        print(
            f" {BOLD}{r['acc']:<11}{RESET}"
            f"{type_color}{entry_type:<13}{RESET}"
            f"{af}"
            f"{truncate(r['gene'], 9):<10}"
            f"{truncate(r['organism'], 23):<24}"
            f"{truncate(r['name'], 42)}"
        )

    # Links
    if with_alphafold:
        print(f"\n {BOLD}Structure links:{RESET}")
        for r in with_alphafold:
            print(f"   {r['acc']:<11}https://alphafold.ebi.ac.uk/entry/{r['acc']}")

        # Suggestion
        best = with_alphafold[0]
        source = (
            "Swiss-Prot, manually curated"
            if best["reviewed"]
            else "TrEMBL, automatic annotation"
        )
        print(
            f"\n {GREEN}{BOLD}★ Suggestion: {best['acc']}{RESET}"
            f"  ({source} — {best['organism']})"
        )
    else:
        print(f"\n {RED}None of these entries have a structure in the AlphaFold DB.{RESET}")

    print(f"\n{BOLD}{line}{RESET}\n")


if __name__ == "__main__":
    term = input("Gene or protein name: ").strip()
    species = input("Species or taxon (e.g., Homo sapiens, Primates): ").strip()
    print()
    results, tax_id, resolved_name = get_all_entries(term, species)
    display_results(results, term, species, tax_id, resolved_name)

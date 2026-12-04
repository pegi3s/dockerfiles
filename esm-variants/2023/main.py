import argparse
import json
import os
import runpy
import sys

DEFAULT_MODEL = "esm1b_t33_650M_UR50S"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = {
    "missense": os.path.join(SCRIPT_DIR, "esm_score_missense_mutations.py"),
    "multi": os.path.join(SCRIPT_DIR, "esm_score_multi_residue_mutations.py"),
}


def load_config(path):
    with open(path) as fh:
        return json.load(fh)


def resolve_from_args():
    parser = argparse.ArgumentParser(
        description="Run ESM variant effect scoring.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--mode", default="missense", choices=["missense", "multi"],
                        help="Scoring mode: 'missense' for a protein FASTA file or "
                             "'multi' for a CSV of multi-residue mutations.")
    parser.add_argument("--input-fasta-file", dest="input_fasta_file",
                        help="Input protein FASTA file (missense mode).")
    parser.add_argument("--input-csv-file", dest="input_csv_file",
                        help="Input CSV file with wt_seq, mut_seq and start_pos columns (multi mode).")
    parser.add_argument("--output-csv-file", dest="output_csv_file", required=True,
                        help="Path to the output CSV file.")
    parser.add_argument("--model-name", dest="model_name", default=DEFAULT_MODEL,
                        help="Name of the ESM model to use.")
    args = parser.parse_args()
    config = {
        "mode": args.mode,
        "output_file": args.output_csv_file,
        "model_name": args.model_name,
    }
    if args.mode == "missense":
        config["input_file"] = args.input_fasta_file
    else:
        config["input_file"] = args.input_csv_file
    return config


def main():
    if len(sys.argv) == 2 and not sys.argv[1].startswith("-") and sys.argv[1].endswith(".json"):
        config = load_config(sys.argv[1])
    else:
        config = resolve_from_args()

    mode = config.get("mode", "missense").strip().lower()
    input_file = config.get("input_file")
    output_file = config.get("output_file")
    model_name = config.get("model_name", DEFAULT_MODEL)

    if mode not in SCRIPTS:
        sys.stderr.write("Invalid mode '{}'. Use 'missense' or 'multi'.\n".format(mode))
        sys.exit(1)
    if not input_file or not output_file:
        sys.stderr.write("An input file and an output file are required.\n")
        sys.exit(1)

    output_dir = os.path.dirname(os.path.abspath(output_file))
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    print("Mode: {}".format(mode))
    print("Input file: {}".format(input_file))
    print("Output file: {}".format(output_file))
    print("Model name: {}".format(model_name))

    script = SCRIPTS[mode]
    if mode == "missense":
        script_args = [script, "--input-fasta-file", input_file,
                       "--output-csv-file", output_file, "--model-name", model_name]
    else:
        script_args = [script, "--input-csv-file", input_file,
                       "--output-csv-file", output_file, "--model-name", model_name]

    sys.argv = script_args
    runpy.run_path(script, run_name="__main__")


if __name__ == "__main__":
    main()

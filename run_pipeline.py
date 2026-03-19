from src.parser import run_parser
import subprocess
import os


def run_pipeline():

    print("Starting Resume Parsing Pipeline")

    input_folder = "data/raw_resumes"

    if not os.path.exists(input_folder):

        print("Resume folder not found")

        return

    print("Step 1: Parsing resumes")

    output_file = run_parser(input_folder)

    print(f"Parser output saved: {output_file}")

    print("Step 2: Cleaning dataset")

    subprocess.run(["python", "cleanup.py"])

    print("Pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()
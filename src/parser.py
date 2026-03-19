import os
import pdfplumber
import pandas as pd
import re
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

logging.basicConfig(
    filename="logs/parser.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ----------------------------
# Extraction Functions
# ----------------------------

def extract_email(text):
    emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    return emails[0] if emails else None


def extract_phone(text):
    phones = re.findall(r"\+?\d[\d -]{8,}\d", text)
    return phones[0] if phones else None


def extract_address(text):

    patterns = [
        r"\d{1,5}\s[A-Za-z0-9\s,.-]+(?:Street|St|Road|Rd|Ave|Avenue|Lane|Ln|Drive|Dr)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group()

    return None


def extract_skills(text):

    skills_db = [
        "python","sql","excel","tableau","power bi",
        "machine learning","data analysis","pandas",
        "numpy","aws","docker","linux","cybersecurity"
    ]

    text = text.lower()

    found = [skill for skill in skills_db if skill in text]

    return ", ".join(found) if found else None


def extract_name(text):
    return text.split("\n")[0]


# ----------------------------
# Resume Parser
# ----------------------------

def parse_resume(file_path):

    try:

        with pdfplumber.open(file_path) as pdf:

            text = ""

            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return {
            "file": os.path.basename(file_path),
            "name": extract_name(text),
            "email": extract_email(text),
            "phone": extract_phone(text),
            "address": extract_address(text),
            "skills": extract_skills(text)
        }

    except Exception as e:

        logging.error(f"Failed parsing {file_path}: {e}")

        return None


# ----------------------------
# Main Pipeline
# ----------------------------

def run_parser(resume_folder):

    files = [
        os.path.join(resume_folder, f)
        for f in os.listdir(resume_folder)
        if f.endswith(".pdf")
    ]

    print(f"\nFound {len(files)} resumes\n")

    results = []

    with ThreadPoolExecutor(max_workers=4) as executor:

        futures = [executor.submit(parse_resume, f) for f in files]

        for future in tqdm(as_completed(futures), total=len(files), desc="Parsing resumes"):

            data = future.result()

            if data:
                results.append(data)

    df = pd.DataFrame(results)

    output_path = "output/parsed_resumes.csv"

    df.to_csv(output_path, index=False)

    print("\nParsing complete.")
    print(f"Results saved to {output_path}\n")

    # ----------------------------
    # Dataset Statistics
    # ----------------------------

    total = len(df)

    email_count = df["email"].notnull().sum()
    phone_count = df["phone"].notnull().sum()
    address_count = df["address"].notnull().sum()
    skills_count = df["skills"].notnull().sum()

    print("Dataset Summary")
    print("------------------------")
    print(f"Total resumes processed: {total}")
    print(f"Emails extracted: {email_count}")
    print(f"Phone numbers extracted: {phone_count}")
    print(f"Addresses extracted: {address_count}")
    print(f"Skills detected: {skills_count}")
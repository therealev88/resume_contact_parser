# Resume Contact Parser

A Python pipeline that automatically scans PDF resumes and extracts structured contact information.

The system processes multiple resumes in batch, extracts key information using regex and text parsing, and outputs a structured dataset for further analysis.

---

## Features

- Batch processing of PDF resumes
- Extracts key contact fields:
  - Name
  - Email
  - Phone number
  - Address
  - Skills
- Parallel processing for faster parsing
- Logging for debugging and monitoring
- Structured CSV output
- Dataset statistics summary after processing

---

## Project Structure

resume_contact_parser
│
├── data
│ └── raw_resumes
│
├── output
│
├── logs
│
├── src
│ └── parser.py
│
├── run_pipeline.py
├── cleanup.py
├── requirements.txt
└── README.md

---

## Installation

Clone the repository:
https://github.com/therealev88/resume_contact_parser.git

Navigate into the project:
cd resume_contact_parser

Install dependencies:
pip install -r requirements.txt


---

## Usage

Place resume PDFs inside:
data/raw_resumes/

Run the pipeline:
python run_pipeline.py


---

## Output

The parser generates:
output/parsed_resumes.csv

Example output:

| name | email | phone | address | skills |
|-----|-----|-----|-----|-----|
| John Doe | john@email.com | +1-555-4444 | 120 Main Street | python, sql |

---

## Dataset Summary

After execution the system prints summary statistics such as:

- Total resumes processed
- Emails extracted
- Phone numbers extracted
- Addresses extracted
- Skills detected

---

## Skills Demonstrated

- Python scripting
- Text extraction
- Regex pattern matching
- Data processing pipelines
- Parallel processing
- Logging and debugging
- Process automation

---

## Future Improvements (v2)

Planned upgrades include:

- CLI interface
- JSON export
- Resume analytics metrics
- Named Entity Recognition (NER) for improved extraction
- Docker containerization

---

## Author

Evans Adedotun
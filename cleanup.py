import pandas as pd

try:

    df = pd.read_csv(
        "output/parsed_resumes.csv",
        engine="python",
        on_bad_lines="skip"
    )

    df = df.drop_duplicates(subset=["email"])

    df = df.fillna("")

    df.to_csv("output/cleaned_resumes.csv", index=False)

    print("Cleanup complete → output/cleaned_resumes.csv")

except Exception as e:

    print("Cleanup failed:", e)
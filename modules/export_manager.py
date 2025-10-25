import os
import pandas as pd
from datetime import datetime

def export_shortlist_to_excel(candidates_list, export_dir="exports/shortlists"):
    """
    Takes a list of candidate dicts and writes them to an Excel file.
    Returns the file path.
    """
    os.makedirs(export_dir, exist_ok=True)

    df = pd.DataFrame(candidates_list)
    # Optional: rename columns for client-facing sheet
    df = df.rename(columns={
        "id": "ID",
        "name": "Name",
        "email": "Email",
        "job_title": "Job Title",
        "skills": "Skills",
        "experience_years": "Experience (Years)",
        "location": "Location"
    })

    filename = f"shortlist_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    path = os.path.join(export_dir, filename)

    df.to_excel(path, index=False)
    return path

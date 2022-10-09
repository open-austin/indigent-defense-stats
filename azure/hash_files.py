import xxhash
import os
import pandas as pd
from bs4 import BeautifulSoup


def hash_file(filepath: str) -> str:
    """Return the xxhash of a given file, cleaned to relevant parts"""
    with open(filepath, "r") as f:
        data = f.read()
        soup = BeautifulSoup(data)
        body = soup.find("body")
        balance_table = body.find_all("table")[-1]
        if "Balance Due" in balance_table.text:
            balance_table.decompose()
    relevant_file_str = str(body)
    filehash = xxhash.xxh64(relevant_file_str).hexdigest()
    return filehash


html_path = "/home/azureuser/Odyssey-Court-Records-to-JSON/data/hays/case_html"
out_folder = "/home/azureuser/Odyssey-Court-Records-to-JSON/data/spotcheck"
dates = os.listdir(html_path)

for read_date in dates:
    all_files = []

    date_path = os.path.join(html_path, read_date)
    html_files = os.listdir(date_path)
    print(read_date)
    for i, html_file in enumerate(html_files):
        if i % 100 == 0:
            print(f"{i} of {len(html_files)}")
        filehash = hash_file(os.path.join(date_path, html_file))
        case_id, calendar_date = html_file.split("__")
        calendar_date = os.path.splitext(calendar_date)[0]
        all_files.append([read_date, filehash, case_id, calendar_date])

    filedate_df = pd.DataFrame(
        all_files, columns=["read_date", "filepash", "case_id", "calendar_date"]
    )
    filedate_df.to_csv(f"{out_folder}/{read_date}_filehash_check.csv", index=False)

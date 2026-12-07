"""Run with python3 test_regeneration.py from this directory."""
import csv
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent


def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def write(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


with tempfile.TemporaryDirectory() as directory:
    temp = pathlib.Path(directory)
    for name in ("merge_research.py", "gen_emails.py", "companies_base.csv",
                 "company_research.csv", "contacts_research.csv",
                 "research_sources_seed.csv", "research_sources_extra.csv", "outreach_tracker.csv",
                 "companies.csv", "contacts.csv", "opportunities.csv",
                 "outreach_emails.csv", "email_rewrites.csv"):
        shutil.copy2(ROOT / name, temp / name)

    fields, rows = read(temp / "outreach_tracker.csv")
    rows[0].update(outreach_status="sent", first_contact_date="2026-12-04")
    write(temp / "outreach_tracker.csv", fields, rows)
    fields, rows = read(temp / "outreach_emails.csv")
    rows[0].update(status="sent", subject_line="Sent subject", complete_email="Sent body")
    write(temp / "outreach_emails.csv", fields, rows)

    subprocess.run(["python3", str(temp / "merge_research.py")], check=True, capture_output=True)
    subprocess.run(["python3", str(temp / "gen_emails.py")], check=True, capture_output=True)

    _, tracker = read(temp / "outreach_tracker.csv")
    _, emails = read(temp / "outreach_emails.csv")
    assert tracker[0]["outreach_status"] == "sent"
    assert tracker[0]["first_contact_date"] == "2026-12-04"
    assert emails[0]["status"] == "sent"
    assert emails[0]["subject_line"] == "Sent subject"
    assert emails[0]["complete_email"] == "Sent body"
    assert all(row["company_id"] for row in tracker)
    assert all(row["company_id"] for row in emails)
    assert len({row["email_id"] for row in emails}) == len(emails)
    print("regeneration preserves outreach history")

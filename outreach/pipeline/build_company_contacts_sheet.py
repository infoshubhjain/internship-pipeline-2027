"""Build a UIUC research outreach style view of company contacts."""

import csv
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "applications" / "online_apps"))
from tracker_io import write_csv


HERE = Path(__file__).resolve().parent
FIELDS = [
    "Priority Rank", "Priority Tier", "Priority Score", "Name", "Type", "Role",
    "Email", "Research Area", "Description", "Company", "Profile URL",
    "Additional Contacts", "Notes", "Priority Rationale", "Subject",
    "Cold Email", "Contact Status", "Last Contact Date", "Follow-up Date",
    "Response Status", "Priority Level", "Tags", "Meeting Date", "Outcome",
    "Personal Notes",
]


def read(name):
    with (HERE / name).open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def build():
    companies = {row["company_id"]: row for row in read("companies.csv")}
    trackers = {row["contact_id"]: row for row in read("outreach_tracker.csv")}
    drafts = {row["contact_id"]: row for row in read("outreach_emails.csv")}
    contacts = read("contacts.csv")
    assert len(trackers) == len(contacts) == len({r["contact_id"] for r in contacts})
    assert set(drafts) <= set(trackers)
    rows = []
    for contact in contacts:
        company = companies[contact["company_id"]]
        tracker = trackers[contact["contact_id"]]
        draft = drafts.get(contact["contact_id"], {})
        status = tracker["outreach_status"].replace("_", " ").title()
        notes = "; ".join(part for part in [
            f"Contact ID: {contact['contact_id']}",
            f"Email verification: {contact['email_verification_status']}",
            f"Channel: {contact['recommended_outreach_channel']}",
            f"Send readiness: {draft.get('send_readiness', 'no draft')}",
            draft.get("review_notes", ""),
            contact["professional_background"],
            tracker["notes"],
        ] if part)
        rows.append({
            "Priority Rank": "",
            "Priority Tier": company["priority_tier"],
            "Priority Score": company["overall_score"],
            "Name": contact["full_name"],
            "Type": contact["contact_category"].replace("_", " ").title(),
            "Role": contact["current_position"],
            "Email": contact["professional_email"],
            "Research Area": company["industry"] or company["sub_industry"],
            "Description": company["company_description"],
            "Company": contact["company_name"],
            "Profile URL": contact["linkedin_url"] or company["website"],
            "Additional Contacts": contact["other_public_contact_method"],
            "Notes": notes,
            "Priority Rationale": contact["why_contact_this_person"],
            "Subject": draft.get("subject_line", ""),
            "Cold Email": draft.get("complete_email", ""),
            "Contact Status": status,
            "Last Contact Date": tracker["first_contact_date"],
            "Follow-up Date": tracker["follow_up_date"],
            "Response Status": tracker["response_summary"] or ("Responded" if tracker["response_received"] == "true" else "None"),
            "Priority Level": tracker["outreach_priority"].title(),
            "Tags": "; ".join(part for part in [company["industry"], company["company_stage"], contact["uiuc_connection"]] if part),
            "Meeting Date": "",
            "Outcome": tracker["interview_status"] or tracker["referral_status"],
            "Personal Notes": "",
        })
    rows.sort(key=lambda row: (-int(row["Priority Score"] or 0), row["Company"].casefold(), row["Name"].casefold()))
    for rank, row in enumerate(rows, 1):
        row["Priority Rank"] = str(rank)
    write_csv(HERE / "company_contacts_sheet.csv", rows, FIELDS)
    assert len(rows) == len(contacts)


if __name__ == "__main__":
    build()

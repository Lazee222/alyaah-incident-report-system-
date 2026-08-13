VALID_INCIDENT = [
    "lost id",
    "room issue",
    "lab equipment damage",
    "bullying"
]

ALLOWED_STATUS = [
    "On Progress",
    "For Review",
    "Completed",
    "Rejected",
    "Needs Revision"
]

reports = []
report_id_counter = 1


def evaluate_initial_status(incident_type, description, priority, has_evidence):
    incident_type = incident_type.strip().lower()
    priority = priority.strip().lower()

    if incident_type not in VALID_INCIDENT:
        return "Rejected"

    if len(description.strip()) < 15:
        return "Needs Revision"

    if priority == "high" and has_evidence:
        return "For Review"

    return "On Progress"


def submit_report():
    global report_id_counter

    print("NEW REPORT")

    reporter_name = input("Reporter name: ")
    incident_type = input("Incident type lost id | room issue |lab equipment damage | bullying: ")
    priority = input("Priority (low/medium/high): ")
    description = input("Description: ")
    evidence = input("Evidence attached? (yes/no): ").lower()

    if evidence == "yes":
        has_evidence = True
    else:
        has_evidence = False

    status = evaluate_initial_status(
        incident_type,
        description,
        priority,
        has_evidence
    )

    report = {
        "id": report_id_counter,
        "reporter_name": reporter_name,
        "incident_type": incident_type,
    }

    reports.append(report)

    print("Report submitted successfully.")
    print("Report ID:", report_id_counter)
    print("Status:", status)

    report_id_counter += 1


def review_reports():
    print("ALL RECORDS")

    if len(reports) == 0:
        print("No reports submitted.")
        return

    for report in reports:
        print("\nReport ID:", report["id"])
        print("Reporter:", report["reporter_name"])
        print("Incident:", report["incident_type"])


def main():
    while True:
        print("INCIDENT REPORT")
        print("1. Submit Report")
        print("2. Review Reports")
        print("3. Update Report Status")
        print("4. Count reports by status ")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            submit_report()

        elif choice == "2":
            review_reports()

        elif choice == "3":
            ("update_report_status")

        elif choice == "4":
            print("Not Yet.")
            break

        elif choice == "5":
            print("Program ended.")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()

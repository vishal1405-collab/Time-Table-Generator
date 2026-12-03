"""Beginner-friendly weekly timetable generator using only Python basics."""

import csv
from pathlib import Path


DATA_FILE = Path(__file__).with_name("subjects.csv")
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
PERIODS = ["09:00-10:00", "10:00-11:00", "11:15-12:15", "12:15-13:15"]


def load_subjects():
    """Read subjects from CSV; create a small starter list when needed."""
    if not DATA_FILE.exists():
        save_subjects(["Python", "Mathematics", "Physics", "English", "Computing"])
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return [row[0] for row in csv.reader(file) if row]


def save_subjects(subjects):
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for subject in subjects:
            writer.writerow([subject])


def add_subject(subjects):
    name = input("Enter subject name: ").strip()
    if not name:
        print("Subject name cannot be empty.")
    elif name.lower() in [subject.lower() for subject in subjects]:
        print("That subject is already in the list.")
    else:
        subjects.append(name)
        save_subjects(subjects)
        print(name, "was saved.")


def make_timetable(subjects):
    """Place each subject once per day, avoiding duplicate slots."""
    if not subjects:
        print("Add at least one subject first.")
        return []
    timetable = []
    for day_number, day in enumerate(DAYS):
        daily_slots = []
        for period_number, period in enumerate(PERIODS):
            subject_index = (day_number + period_number) % len(subjects)
            daily_slots.append((period, subjects[subject_index]))
        timetable.append((day, daily_slots))
    return timetable


def show_timetable(timetable):
    if not timetable:
        print("No timetable to show.")
        return
    print("\nWEEKLY TIMETABLE")
    for day, slots in timetable:
        print("\n" + day)
        for period, subject in slots:
            print(" ", period, "-", subject)


def main():
    subjects = load_subjects()
    timetable = []
    while True:
        print("\n1. View subjects  2. Add subject  3. Generate timetable  4. Show timetable  5. Exit")
        choice = input("Choose 1-5: ").strip()
        if choice == "1":
            print("Subjects:", ", ".join(subjects))
        elif choice == "2":
            add_subject(subjects)
        elif choice == "3":
            timetable = make_timetable(subjects)
            print("Timetable generated.")
        elif choice == "4":
            show_timetable(timetable)
        elif choice == "5":
            print("Good luck with your project!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()

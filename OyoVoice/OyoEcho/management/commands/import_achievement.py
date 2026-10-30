import csv
from datetime import date, datetime
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from OyoEcho.models import Achievement

# csv	Reads rows and columns from a CSV file.
# date	Converts date text into a Python date object.
# Path	Helps Python locate files and folders.
# BaseCommand	Lets us create a custom Django terminal command.
# CommandError	Lets us stop the command with a useful error message.
# Achievement	Gives us access to your existing Django model and database operations.

class Command(BaseCommand):
    help='Import achievements from a CSV file'

#     (BaseCommand) means our class inherits Django's command functionality.

# help provides a short description of what the command does.

    def handle(self, *args, **options):
        csv_path=(
            Path(__file__).resolve().parents[3]/ "oyovoice_100_sourced_achievements.csv"
        )

#__file__ refers to the location of import_achievements.py.

# Path(__file__) turns that location into a path object.

# .resolve() gets the full, resolved path.

# .parents[3] moves up four parent levels from the command file's location to your project root, where manage.py lives.

# / "oyovoice_100_sourced_achievements.csv" adds the CSV filename to that folder path.

        if not csv_path.exists():
            raise CommandError(f"CSV file not found at {csv_path}")

        required_fields = {
            "title", 
            "summary",
            "description",
            "category",
            "status", 
            "date",
            "source_url"
            }

        created= 0
        skipped=0

        valid_categories = {choice[0] for choice in Achievement.CATEGORY_CHOICES}

        valid_statuses = {choice[0] for choice in Achievement.STATUS_CHOICES}

        # choice[0] selects the first value.

        with csv_path.open(
            mode="r", encoding="utf-8-sig", newline=""
        ) as file:

            #utf-8-sig automatically removes the BOM if it exists, so Python reads the first header correctly as title.
            reader= csv.DictReader(file)

            self.stdout.write(repr(reader.fieldnames))
            self.stdout.write(repr(required_fields))
            self.stdout.write(
            repr(required_fields.issubset(reader.fieldnames or []))
        ) 
            # DictReader reads each CSV row as a dictionary, using the column headers as keys.

            if not reader.fieldnames or not required_fields.issubset(reader.fieldnames):
                raise CommandError(
                    "CSV is missing one or more required columns."
                )

#reader.fieldnames contains the headers found in the CSV.

# required_columns.issubset(reader.fieldnames) checks whether every required column is present.

# - csv_path.open(...) opens the file.

# - mode="r" means read-only mode.

# - encoding="utf-8-sig" supports UTF-8 text and handles a possible byte-order mark that some spreadsheet applications add.

# - newline="" lets Python's CSV module handle line endings correctly.

# - with ensures the file is closed automatically when the block finishes, even if an error occurs.

# - as file gives the opened file the variable name file.

            for row_number, row in enumerate(reader, start=2):
                title=row.get("title", "").strip()

# row.get("title") retrieves the title if that key exists.

# reader supplies each row.

# enumerate() gives us a row number as well as the row itself.

# start=2 starts counting at row 2 because row 1 normally contains the column headers.

# row is the dictionary containing the current record.

                if not title:
                    self.stderr.write(
                        f"Row {row_number}: skipped because title is empty."
                    )
                    skipped += 1
                    continue
# 1. Displays a warning.
# 2. Increases skipped by one.
# 3. Executes continue, which skips the rest of the current loop iteration and moves to the next row.
                category=row.get("category", "").strip()
                status=row.get("status", "").strip()

                if category not in valid_categories:
                    raise CommandError(
                        f"Row {row_number}: Invalid category '{category}'."
                    )

                if status not in valid_statuses:
                    raise CommandError(
                        f"Row {row_number}: Invalid status '{status}'."
                    )

                date_value=row.get("date", "").strip()
                if date_value:
                    try:
                        achievement_date = date.fromisoformat(date_value)
                    except ValueError:
                        achievement_date = datetime.strptime( 
                            date_value,
                            "%m/%d/%Y").date()
                else:
                    achievement_date = None

# The date in a CSV is text. Your Django model expects a date value, so we convert it.

#If date_value contains a date, convert it.

#If the date is blank, use None.
                source_url = (row.get("source_url") or "").strip()

                existing = Achievement.objects.filter(
                    title=title,
                    date=achievement_date,
                    source_url=source_url,
                ).exists()

                if existing:
                    skipped += 1
                    continue

                Achievement.objects.create(
                    title=title,
                    summary=(row.get("summary") or "").strip(),
                    description=(row.get("description") or "").strip(),
                    category=category,
                    status=status,
                    date=achievement_date,
                    source_url=source_url,
                )

                created += 1

                self.stdout.write(
            self.style.SUCCESS(
                f"Import complete. Created: {created}; skipped: {skipped}."
            )
        )

# self.stdout.write(...) prints a message.

# self.style.SUCCESS(...) applies Django's success formatting.

# The f-string inserts the current counter values into the message.

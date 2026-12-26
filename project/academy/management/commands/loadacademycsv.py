import csv

from django.core.management.base import BaseCommand

from academy.models import Invite


class Command(BaseCommand):
    def handle(self, *args, **options):
        print("Loading CSV")
        csv_path = "./academy_invites_2014.csv"
        csv_file = open(csv_path, "r")  # noqa: SIM115
        csv_reader = csv.DictReader(csv_file)
        for row in csv_reader:
            obj = Invite.objects.create(name=row["Name"], branch=row["Branch"])
            print(obj)

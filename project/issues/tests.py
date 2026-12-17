from django.test import TestCase, override_settings
from django.db import transaction, IntegrityError
from django.core.management import call_command
from django.core.management.base import CommandError
from accounts.models import User
from campus.models import Equipment, ProblemType
from .models import Issue, Status, IssueConfirmation
from .services import report, confirm, change


@override_settings(DEMO_MODE=True)
class Workflow(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo")
        cls.a, cls.b, cls.tech = [
            User.objects.get(username=n) for n in ["student1", "student2", "staff1"]
        ]
        cls.e = Equipment.objects.get(room__number=204, name="Proyektor")
        cls.f = ProblemType.objects.get(name="İşə düşmür")
        cls.data = dict(
            room=cls.e.room_id,
            floor=cls.e.room.floor_id,
            category=cls.e.category_id,
            equipment=cls.e.id,
            fault=cls.f.id,
            title="Proyektor işə düşmür",
            description="Proyektor elektrik şəbəkəsinə qoşulsa da işə düşmür.",
        )

    def new(self):
        self.i = report(
            self.a, self.e, self.f, self.data["title"], self.data["description"]
        )[0]
        self.url = f"/issue/{self.i.pk}/"
        return self.i

    def post(self, u, status, note=""):
        self.client.force_login(u)
        response = self.client.post(
            self.url + "status/", dict(status=status, note=note)
        )
        self.i.refresh_from_db()
        return response

    def close(self):
        self.post(self.tech, Status.WORK)
        self.post(self.tech, Status.DONE, "Kabel yeniləndi.")

    def test_01_student(self):
        self.client.post("/login/", dict(username="student1", password="DemoStudent1!"))
        self.assertRedirects(self.client.get("/"), "/campus/")

    def test_02_staff(self):
        self.client.post("/login/", dict(username="staff1", password="DemoStaff1!"))
        self.assertRedirects(self.client.get("/"), "/dashboard/")

    def test_03_create(self):
        self.client.force_login(self.a)
        self.assertEqual(self.client.post("/new/", self.data).status_code, 302)
        self.assertEqual(Issue.objects.get(equipment=self.e).title, self.data["title"])

    def test_04_author(self):
        self.assertEqual(self.new().votes.get().user, self.a)

    def test_05_duplicate(self):
        self.new()
        self.client.force_login(self.b)
        for state in (Status.NEW, Status.WORK):
            if state == Status.WORK:
                change(self.tech, self.i.pk, state)
            self.assertContains(
                self.client.post("/new/", self.data), "Bu problem artıq bildirilib."
            )
        self.assertEqual(Issue.objects.filter(equipment=self.e).count(), 1)

    def test_06_confirm(self):
        self.new()
        self.client.force_login(self.b)
        self.client.post(self.url + "confirm/")
        self.assertEqual(self.i.votes.count(), 2)

    def test_07_once(self):
        confirm(self.b, self.new().pk)
        self.assertFalse(confirm(self.b, self.i.pk))
        self.assertEqual(self.i.votes.count(), 2)

    def test_08_self(self):
        self.assertFalse(confirm(self.a, self.new().pk))
        self.assertEqual(self.i.votes.count(), 1)

    def test_09_forbidden(self):
        self.new()
        self.assertEqual(self.post(self.b, Status.WORK).status_code, 403)
        self.assertEqual(self.post(self.a, Status.DONE, "Done").status_code, 403)
        self.assertEqual(self.i.status, Status.NEW)

    def test_10_dashboard(self):
        self.client.force_login(self.a)
        self.assertEqual(self.client.get("/dashboard/").status_code, 403)

    def test_11_work(self):
        self.new()
        self.post(self.tech, Status.WORK)
        self.assertEqual(self.i.status, Status.WORK)

    def test_12_done(self):
        self.new()
        self.close()
        self.assertEqual(
            (self.i.status, self.i.technician, self.i.note, self.i.history.count()),
            (Status.DONE, self.tech, "Kabel yeniləndi.", 3),
        )
        self.assertIsNotNone(self.i.resolved)

    def test_13_required(self):
        self.new()
        self.post(self.tech, Status.WORK)
        self.post(self.tech, Status.DONE, " ")
        self.assertEqual(self.i.status, Status.WORK)

    def test_14_visible(self):
        confirm(self.b, self.new().pk)
        self.close()
        for student in (self.a, self.b):
            self.client.force_login(student)
            self.assertContains(self.client.get(self.url), "Kabel yeniləndi.")

    def test_15_reopen(self):
        old = self.new()
        self.close()
        self.assertNotEqual(old.pk, self.new().pk)

    def test_16_rooms(self):
        self.new()
        self.assertTrue(
            report(
                self.a,
                Equipment.objects.get(room__number=202, name="Proyektor"),
                self.f,
                "Başlıq",
                "Təsvir",
            )[1]
        )

    def test_17_faults(self):
        self.new()
        self.assertTrue(
            report(
                self.a,
                self.e,
                ProblemType.objects.get(name="Səs yoxdur"),
                "Başlıq",
                "Təsvir",
            )[1]
        )

    def test_18_anonymous(self):
        for path in ["/campus/", "/dashboard/", "/floor/", "/all/", "/new/", "/check/"]:
            self.assertRedirects(
                self.client.get(path),
                "/login/?next=" + path,
                fetch_redirect_response=False,
            )

    def test_19_constraints(self):
        self.new()
        with self.assertRaises(IntegrityError), transaction.atomic():
            Issue.objects.create(equipment=self.e, fault=self.f, author=self.b)
        with self.assertRaises(IntegrityError), transaction.atomic():
            IssueConfirmation.objects.create(user=self.a, issue=self.i)

    def test_20_closed(self):
        self.new()
        self.close()
        self.assertFalse(confirm(self.b, self.i.pk))
        self.assertEqual(self.i.votes.count(), 1)

    def test_21_mismatch(self):
        self.client.force_login(self.a)
        self.client.post("/new/", dict(self.data, room=999))
        self.assertFalse(Issue.objects.filter(equipment=self.e).exists())

    @override_settings(DEMO_MODE=False)
    def test_22_disabled(self):
        self.assertFalse(self.client.login(username="staff1", password="DemoStaff1!"))
        with self.assertRaises(CommandError):
            call_command("reset_demo")

    def test_23_seed(self):
        call_command("seed_demo")
        self.assertEqual(Issue.objects.count(), 12)

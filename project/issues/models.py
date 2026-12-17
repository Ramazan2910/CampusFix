from django.db import models as m
from accounts.models import User
from campus.models import Equipment, ProblemType


class Status(m.TextChoices):
    NEW = "NEW", "Yeni"
    WORK = "IN_PROGRESS", "İcradadır"
    DONE = "RESOLVED", "Həll edildi"


class Issue(m.Model):
    title = m.CharField(max_length=120)
    description = m.TextField(max_length=2000)
    equipment = m.ForeignKey(Equipment, on_delete=m.PROTECT)
    fault = m.ForeignKey(ProblemType, on_delete=m.PROTECT)
    author = m.ForeignKey(User, on_delete=m.PROTECT)
    status = m.CharField(
        max_length=16, choices=Status, default=Status.NEW, db_index=True
    )
    created = m.DateTimeField(auto_now_add=True, db_index=True)
    updated = m.DateTimeField(auto_now=True)
    resolved = m.DateTimeField(null=True)
    technician = m.ForeignKey(
        User, on_delete=m.PROTECT, null=True, related_name="repairs"
    )
    note = m.TextField(blank=True)
    demo = m.BooleanField(default=False)

    @property
    def code(self):
        return f"CF-{self.pk:04}"

    @property
    def icon(self):
        return {
            "Proyektor": "projector",
            "Wi-Fi": "wifi",
            "Kondisioner": "snowflake",
            "Lampa": "lightbulb",
            "Masa": "table",
            "Stul": "armchair",
            "Elektrik": "plug",
        }.get(self.equipment.name.split()[0], "monitor")

    class Meta:
        ordering = ["-created"]
        constraints = [
            m.UniqueConstraint(
                fields=["equipment", "fault"],
                condition=m.Q(status__in=[Status.NEW, Status.WORK]),
                name="one_active",
            ),
            m.CheckConstraint(
                condition=(
                    m.Q(
                        status=Status.DONE,
                        resolved__isnull=False,
                        technician__isnull=False,
                    )
                    & ~m.Q(note="")
                )
                | m.Q(
                    status__in=[Status.NEW, Status.WORK],
                    resolved=None,
                    technician=None,
                    note="",
                ),
                name="valid_resolution",
            ),
        ]


class IssueConfirmation(m.Model):
    issue = m.ForeignKey(Issue, on_delete=m.CASCADE, related_name="votes")
    user = m.ForeignKey(User, on_delete=m.PROTECT)

    class Meta:
        constraints = [m.UniqueConstraint(fields=["issue", "user"], name="one_vote")]


class IssueStatusHistory(m.Model):
    issue = m.ForeignKey(Issue, on_delete=m.CASCADE, related_name="history")
    user = m.ForeignKey(User, on_delete=m.PROTECT)
    status = m.CharField(max_length=16, choices=Status)
    date = m.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["date"]

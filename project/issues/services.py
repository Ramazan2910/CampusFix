from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction, IntegrityError
from django.shortcuts import get_object_or_404
from .models import Issue, Status


def student(user):
    if not user.is_authenticated or user.is_staff:
        raise PermissionDenied


def duplicate(equipment, fault):
    return (
        Issue.objects.exclude(status=Status.DONE)
        .filter(equipment=equipment, fault=fault)
        .first()
    )


@transaction.atomic
def report(user, equipment, fault, title, description):
    student(user)
    if not equipment.faults.filter(pk=fault.pk).exists():
        raise ValidationError("Nasazlıq növü uyğun deyil.")
    existing = duplicate(equipment, fault)
    if existing:
        return existing, False
    try:
        with transaction.atomic():
            issue = Issue.objects.create(
                author=user,
                equipment=equipment,
                fault=fault,
                title=title,
                description=description,
                demo=user.demo,
            )
    except IntegrityError:
        existing = duplicate(equipment, fault)
        if existing:
            return existing, False
        raise
    issue.votes.create(user=user)
    issue.history.create(user=user, status=issue.status)
    return issue, True


@transaction.atomic
def confirm(user, pk):
    student(user)
    issue = get_object_or_404(Issue, pk=pk)
    if issue.status == Status.DONE or user == issue.author:
        return False
    return issue.votes.get_or_create(user=user)[1]


@transaction.atomic
def change(user, pk, status, note=""):
    if not user.is_authenticated or not user.is_staff:
        raise PermissionDenied
    issue = get_object_or_404(Issue, pk=pk)
    if issue.status == Status.NEW and status == Status.WORK:
        pass
    elif issue.status == Status.WORK and status == Status.DONE:
        from django.utils.timezone import now

        if not note.strip():
            raise ValidationError("Həll qeydini yazın.")
        issue.note = note.strip()
        issue.technician = user
        issue.resolved = now()
    else:
        raise ValidationError("Status dəyişikliyi mümkün deyil.")
    issue.status = status
    issue.save()
    issue.history.create(user=user, status=status)

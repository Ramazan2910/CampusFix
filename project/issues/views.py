from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.core.exceptions import ValidationError
from django.http import HttpResponse
from . import services as svc
from .models import Issue, Status
from .forms import ReportForm, ResolutionForm
from campus.models import Equipment


def voted(request, issue):
    return issue.votes.filter(user=request.user).exists()


@login_required
def create(request):
    svc.student(request.user)
    form = ReportForm(
        request.POST if request.method == "POST" else None,
        initial={"room": request.GET.get("room")},
    )
    issue = None
    if form.is_valid():
        issue, new = svc.report(
            request.user,
            **{
                k: form.cleaned_data[k]
                for k in ("equipment", "fault", "title", "description")
            }
        )
        if new:
            messages.success(request, "Müraciət qeydə alındı.")
            return redirect("detail", issue.pk)
    inventory = [
        dict(
            id=e.pk,
            name=e.name,
            room=e.room_id,
            category=e.category_id,
            faults=[f.pk for f in e.faults.all()],
        )
        for e in Equipment.objects.prefetch_related("faults")
    ]
    return render(
        request,
        "create.html",
        dict(
            form=form,
            inventory=inventory,
            i=issue,
            voted=issue and voted(request, issue),
        ),
    )


@login_required
def check(request):
    a, b = [request.GET.get(k, "") for k in ("equipment", "fault")]
    issue = (
        svc.duplicate(int(a), int(b))
        if all(x.isdecimal() and len(x) < 10 for x in (a, b))
        else None
    )
    return (
        render(request, "duplicate.html", dict(i=issue, voted=voted(request, issue)))
        if issue
        else HttpResponse()
    )


@login_required
def detail(request, pk):
    issue = get_object_or_404(Issue, pk=pk)
    return render(
        request,
        "detail.html",
        dict(i=issue, voted=voted(request, issue), form=ResolutionForm()),
    )


@login_required
@require_POST
def confirm(request, pk):
    messages.info(
        request,
        (
            "Təsdiqiniz qeydə alındı."
            if svc.confirm(request.user, pk)
            else "Bu müraciəti təsdiqləmək mümkün deyil."
        ),
    )
    return redirect("detail", pk)


@login_required
@require_POST
def change(request, pk):
    if not request.user.is_staff:
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied
    status = request.POST.get("status")
    form = ResolutionForm(request.POST)
    try:
        if status == Status.DONE and not form.is_valid():
            raise ValidationError("Həll qeydini yazın (ən çox 2000 simvol).")
        svc.change(request.user, pk, status, request.POST.get("note", ""))
        messages.success(request, "Status yeniləndi.")
    except ValidationError as error:
        messages.error(request, error.messages[0])
    return redirect("detail", pk)

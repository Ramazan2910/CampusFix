from django.shortcuts import render, redirect
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.contrib.auth.decorators import login_required
from issues.models import Status, Issue
from campus.models import Category, Room


@login_required
def index(request):
    return redirect("/dashboard/" if request.user.is_staff else "/campus/")


@login_required
def listing(request):
    page = request.resolver_match.url_name
    user = request.user
    if page in ("dashboard", "resolved") and not user.is_staff:
        raise PermissionDenied
    issues = Issue.objects.select_related("equipment__room__floor", "equipment__category")
    stats = [("Bütün müraciətlər", issues.count(), "layers")] + [
        (s.label, issues.filter(status=s).count(), icon)
        for s, icon in zip(Status, ["circle-dot", "clock", "circle-check"])
    ]
    categories = Category.objects.annotate(total=Count("equipment__issue"))
    if page == "mine":
        issues = (
            issues.filter(votes__user=user).exclude(author=user)
            if request.GET.get("confirmed")
            else issues.filter(author=user)
        )
    if page == "resolved":
        issues = issues.filter(status=Status.DONE)
    g = request.GET
    if g.get("status") in Status.values:
        issues = issues.filter(status=g["status"])
    for k in ("room", "category"):
        val = g.get(k, "")
        if val.isdecimal() and len(val) < 10:
            issues = issues.filter(**{"equipment__" + k: int(val)})
    query = g.get("q", "").strip().casefold().removeprefix("cf-")
    if query:
        # SQLite NOCASE only handles ASCII.
        ids = [
            i.pk
            for i in issues.select_related("equipment__room")
            if query
            in f"{i.code} {i.title} {i.description} {i.equipment.name} {i.equipment.room}".casefold()
        ]
        issues = issues.filter(pk__in=ids)
    issues = issues.annotate(count=Count("votes")).order_by(
        {"votes": "-count", "old": "created"}.get(g.get("sort"), "-created"), "-id"
    )
    return render(
        request,
        "list.html",
        dict(
            page=page,
            issues=issues,
            stats=stats,
            categories=categories,
            rooms=Room.objects.all(),
            statuses=Status,
            g=g,
        ),
    )

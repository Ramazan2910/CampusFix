from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import render
from issues.models import Issue, Status
from .models import Room


@login_required
def home(request):
    issues = Issue.objects.all()
    return render(
        request,
        "home.html",
        dict(
            active=issues.exclude(status=Status.DONE).count(),
            done=issues.filter(status=Status.DONE).count(),
            recent=issues[:3],
        ),
    )


@login_required
def floor(request):
    rooms = (
        Room.objects.filter(floor__number=2)
        .annotate(
            active=Count(
                "equipment__issue",
                filter=Q(equipment__issue__status__in=[Status.NEW, Status.WORK]),
            )
        )
        .order_by("number")
    )
    for index, r in enumerate(rooms):
        r.x = index % 3 * 260 + 10
        r.y = index // 3 * 300 + 10
        r.issues = Issue.objects.filter(equipment__room=r)
    return render(request, "floor.html", dict(rooms=rooms))

from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from django.db import transaction
from django.utils.timezone import now
from datetime import timedelta
from accounts.models import User
from campus.models import Building, Floor, Room, Equipment, Category, ProblemType
from issues.services import Issue, Status, report, confirm, change

ACCOUNTS = [
    ("student1", "DemoStudent1!", "Murad", "Əliyev"),
    ("student2", "DemoStudent2!", "Leyla", "Məmmədova"),
    ("staff1", "DemoStaff1!", "Elvin", "Hüseynov"),
]
CATEGORIES = [
    "Texniki avadanlıq",
    "Elektrik və işıqlandırma",
    "İnternet və şəbəkə",
    "Mebel",
    "İstilik və kondisioner",
    "Digər",
]
FAULTS = [
    "İşə düşmür",
    "Görüntü yoxdur",
    "Səs yoxdur",
    "Zədələnib",
    "Bağlantı yoxdur",
    "Düzgün işləmir",
]
ITEMS = [
    ("Proyektor", 0, "01235"),
    *[(f"Kompüter №{i}", 0, "012345") for i in range(1, 4)],
    ("Kondisioner", 4, "035"),
    ("Lampa", 1, "035"),
    ("Masa", 3, "35"),
    ("Stul", 3, "35"),
    ("Wi-Fi", 2, "45"),
    ("Elektrik rozetkası", 1, "35"),
    ("Lövhə", 5, "35"),
]
DATA = [
    (2, 8, 4, "Wi-Fi bağlantısı yoxdur", "Şəbəkə görünür, lakin qoşulmaq olmur."),
    (5, 4, 5, "Kondisioner soyutmur", "Soyutma rejimində isti hava gəlir."),
    (1, 2, 1, "Monitor görüntü vermir", "İkinci kompüterin ekranı qaranlıq qalır."),
    (6, 5, 5, "Lampa yanıb-sönür", "Lövhənin üstündəki lampa tez-tez sönür."),
    (3, 0, 2, "Proyektordan səs gəlmir", "Videonun səsi eşidilmir."),
    (1, 7, 3, "Stulun ayağı sınıb", "Ön sıradakı stul dayanıqlı deyil."),
    (5, 9, 3, "Rozetka boşalıb", "Pəncərə yanındakı rozetka divardan ayrılıb."),
    (
        4,
        6,
        3,
        "Masanın səthi zədələnib",
        "Arxa sırada masanın kənarı qopub.",
        "Masanın örtüyü yeniləndi.",
    ),
    (
        3,
        1,
        0,
        "Kompüter açılmır",
        "Düyməni basdıqda işə düşmür.",
        "Qida bloku dəyişdirildi və sistem yoxlanıldı.",
    ),
    (
        2,
        10,
        3,
        "Lövhə çatlayıb",
        "Sol küncdə dərin çat var.",
        "Yeni lövhə quraşdırıldı.",
    ),
    (
        6,
        8,
        5,
        "İnternet zəifdir",
        "Dərs zamanı bağlantı kəsilir.",
        "Router yenidən sazlandı.",
    ),
    (
        1,
        0,
        1,
        "Proyektorda görüntü yoxdur",
        "Ekranda siqnal görünmür.",
        "HDMI kabeli dəyişdirildi.",
    ),
]


class Command(BaseCommand):
    reset = False

    @transaction.atomic
    def handle(self, *args, **kwargs):
        if not settings.DEMO_MODE:
            raise CommandError("DEMO_MODE=1 tələb olunur")
        users = []
        for name, password, first, last in ACCOUNTS:
            u, new = User.objects.get_or_create(
                username=name,
                defaults=dict(
                    first_name=first,
                    last_name=last,
                    is_staff=name == "staff1",
                    demo=True,
                ),
            )
            if not u.demo:
                raise CommandError(name)
            if new or self.reset:
                u.set_password(password)
                u.save()
            users.append(u)
        if self.reset:
            Issue.objects.filter(demo=True).exclude(votes__user__demo=False).exclude(
                history__user__demo=False
            ).delete()
        floor = Floor.objects.get_or_create(
            building=Building.objects.get_or_create(name="Əsas korpus")[0], number=2
        )[0]
        faults = [ProblemType.objects.get_or_create(name=n)[0] for n in FAULTS]
        items = {}
        for r in range(1, 7):
            room = Room.objects.get_or_create(floor=floor, number=200 + r)[0]
            for i, (name, c, valid) in enumerate(ITEMS):
                item, new = Equipment.objects.get_or_create(
                    room=room,
                    name=name,
                    defaults=dict(
                        category=Category.objects.get_or_create(name=CATEGORIES[c])[0]
                    ),
                )
                if new:
                    item.faults.set(faults[int(v)] for v in valid)
                items[r, i] = item
        for i, (r, e, f, title, desc, *note) in enumerate(DATA):
            if Issue.objects.filter(demo=True, title=title).exists():
                continue
            issue, new = report(users[i % 2], items[r, e], faults[f], title, desc)
            if not new:
                continue
            if i % 3 == 1:
                confirm(users[1 - i % 2], issue.pk)
            if i in (1, 3, 6) or note:
                change(users[2], issue.pk, Status.WORK)
            if note:
                change(users[2], issue.pk, Status.DONE, note[0])
            start = now() - timedelta(hours=2 + 19 * i)
            for j, h in enumerate(issue.history.all()):
                date = start + timedelta(hours=j * 3)
                issue.history.filter(pk=h.pk).update(date=date)
            Issue.objects.filter(pk=issue.pk).update(
                created=start, updated=date, resolved=date if note else None
            )
        self.stdout.write("Demo hazırdır")

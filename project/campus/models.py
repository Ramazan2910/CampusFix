from django.db import models as m


class Named(m.Model):
    name = m.CharField(max_length=100, unique=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.name


class Building(Named):
    pass


class Floor(m.Model):
    building = m.ForeignKey(Building, on_delete=m.PROTECT)
    number = m.PositiveSmallIntegerField()

    class Meta:
        unique_together = ("building", "number")

    def __str__(self):
        return f"{self.number}-ci mərtəbə"


class Room(m.Model):
    floor = m.ForeignKey(Floor, on_delete=m.PROTECT)
    number = m.PositiveIntegerField()

    class Meta:
        unique_together = ("floor", "number")

    def __str__(self):
        return str(self.number)


class Category(Named):
    pass


class ProblemType(Named):
    pass


class Equipment(m.Model):
    room = m.ForeignKey(Room, on_delete=m.PROTECT)
    category = m.ForeignKey(Category, on_delete=m.PROTECT)
    name = m.CharField(max_length=100)
    faults = m.ManyToManyField(ProblemType)

    class Meta:
        unique_together = ("room", "name")

    def __str__(self):
        return self.name

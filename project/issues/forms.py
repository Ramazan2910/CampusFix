from django import forms
from campus.models import Category, Room, Equipment, ProblemType, Floor


class ReportForm(forms.Form):
    floor = forms.ModelChoiceField(
        Floor.objects.all(), label="Mərtəbə", empty_label=None
    )
    room = forms.ModelChoiceField(
        Room.objects.all(), label="Auditoriya", empty_label="Seçin"
    )
    category = forms.ModelChoiceField(
        Category.objects.all(), label="Kateqoriya", empty_label="Seçin"
    )
    equipment = forms.ModelChoiceField(
        Equipment.objects.all(), label="Obyekt", empty_label="Seçin"
    )
    fault = forms.ModelChoiceField(
        ProblemType.objects.all(), label="Nasazlıq növü", empty_label="Seçin"
    )
    title = forms.CharField(
        max_length=120,
        label="Başlıq",
        widget=forms.TextInput(attrs={"placeholder": "Məsələn, proyektor işə düşmür"}),
    )
    description = forms.CharField(
        max_length=2000,
        label="Təsvir",
        widget=forms.Textarea(
            attrs={"rows": 4, "placeholder": "Problemi ətraflı təsvir edin…"}
        ),
    )

    def clean(self):
        data = super().clean()
        e = data.get("equipment")
        if e and (
            e.room != data.get("room")
            or e.room.floor != data.get("floor")
            or e.category != data.get("category")
            or data.get("fault") not in e.faults.all()
        ):
            raise forms.ValidationError(
                "Auditoriya, kateqoriya, obyekt və nasazlıq növünü yoxlayın."
            )
        return data


class ResolutionForm(forms.Form):
    note = forms.CharField(
        max_length=2000,
        label="Həll qeydi",
        widget=forms.Textarea(
            attrs={"rows": 3, "placeholder": "Görülmüş işi təsvir edin…"}
        ),
    )

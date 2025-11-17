from django import forms
from .models import Study, Sponsor

class StudyForm(forms.ModelForm):
    new_sponsor = forms.CharField(
        required=False, 
        label="Or enter new sponsor"
    )

    class Meta:
        model = Study
        fields = ['study_name', 'study_description', 'study_phase', 'sponsor', 'new_sponsor']
        widgets = {
            'study_description': forms.Textarea(attrs={'rows': 3})
        }

    def clean(self):
        cleaned = super().clean()
        sponsor = cleaned.get("sponsor")
        new_sponsor = (cleaned.get("new_sponsor") or "").strip()

        if not sponsor and not new_sponsor:
            raise forms.ValidationError("Please select a sponsor or enter a new one.")

        return cleaned

    def save(self, commit=True):
        sponsor = self.cleaned_data.get("sponsor")
        new_sponsor = (self.cleaned_data.get("new_sponsor") or "").strip()

        if not sponsor and new_sponsor:
            sponsor, created = Sponsor.objects.get_or_create(name=new_sponsor)

        self.instance.sponsor = sponsor

        return super().save(commit=commit)

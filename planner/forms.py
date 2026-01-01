from django import forms


class SubjectForm(forms.Form):
    name = forms.CharField(label="Subject", max_length=40)
    held = forms.IntegerField(label="Classes held so far", min_value=1, max_value=300)
    attended = forms.IntegerField(label="Classes you attended", min_value=0, max_value=300)
    target = forms.IntegerField(label="Required attendance (%)", min_value=1, max_value=100, initial=75)

    def clean(self):
        """Check the two numbers together, after each has passed its own checks."""
        data = super().clean()
        held, attended = data.get("held"), data.get("attended")
        if held is not None and attended is not None and attended > held:
            self.add_error("attended", f"Only {held} classes were held, so this can't be more than {held}.")
        return data

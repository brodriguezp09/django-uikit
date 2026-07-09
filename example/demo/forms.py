from django import forms

ROLE_CHOICES = [
    ("", "Select a role…"),
    ("admin", "Admin"),
    ("editor", "Editor"),
    ("viewer", "Viewer"),
]

PLAN_CHOICES = [
    ("", "Select a plan…"),
    ("free", "Free"),
    ("pro", "Pro"),
    ("enterprise", "Enterprise"),
]


class ContactForm(forms.Form):
    first_name = forms.CharField(max_length=60, label="First name")
    last_name  = forms.CharField(max_length=60, label="Last name")
    email      = forms.EmailField(label="Email address")
    role       = forms.ChoiceField(choices=ROLE_CHOICES, label="Role")
    message    = forms.CharField(widget=forms.Textarea(attrs={"rows": 4}),
                                 label="Message", required=False,
                                 help_text="Optional — tell us more.")
    subscribe  = forms.BooleanField(required=False, label="Subscribe to newsletter")


class RegistrationForm(forms.Form):
    username  = forms.CharField(max_length=40, label="Username",
                                help_text="Lowercase letters, numbers and underscores.")
    email     = forms.EmailField(label="Email address")
    password  = forms.CharField(widget=forms.PasswordInput, label="Password",
                                help_text="At least 8 characters.")
    password2 = forms.CharField(widget=forms.PasswordInput, label="Confirm password")
    role      = forms.ChoiceField(choices=ROLE_CHOICES, label="Role")
    plan      = forms.ChoiceField(choices=PLAN_CHOICES, label="Plan")
    bio       = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}),
                                label="Short bio", required=False)
    avatar    = forms.FileField(label="Profile picture", required=False)
    terms     = forms.BooleanField(label="I agree to the terms & conditions")

    def clean(self):
        cd = super().clean()
        p1, p2 = cd.get("password"), cd.get("password2")
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Passwords do not match.")
        return cd

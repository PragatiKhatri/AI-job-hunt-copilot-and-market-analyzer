import re

from django import forms

from .models import User


COUNTRY_CODE_CHOICES = (
    ("+91", "🇮🇳 India (+91)"),
    ("+1", "🇺🇸 United States / Canada (+1)"),
    ("+44", "🇬🇧 United Kingdom (+44)"),
    ("+61", "🇦🇺 Australia (+61)"),
    ("+971", "🇦🇪 UAE (+971)"),
    ("+966", "🇸🇦 Saudi Arabia (+966)"),
    ("+974", "🇶🇦 Qatar (+974)"),
    ("+965", "🇰🇼 Kuwait (+965)"),
    ("+968", "🇴🇲 Oman (+968)"),
    ("+973", "🇧🇭 Bahrain (+973)"),
    ("+65", "🇸🇬 Singapore (+65)"),
    ("+60", "🇲🇾 Malaysia (+60)"),
    ("+64", "🇳🇿 New Zealand (+64)"),
    ("+49", "🇩🇪 Germany (+49)"),
    ("+33", "🇫🇷 France (+33)"),
    ("+39", "🇮🇹 Italy (+39)"),
    ("+34", "🇪🇸 Spain (+34)"),
    ("+81", "🇯🇵 Japan (+81)"),
    ("+82", "🇰🇷 South Korea (+82)"),
    ("+86", "🇨🇳 China (+86)"),
)


class RegistrationForm(forms.ModelForm):

    country_code = forms.ChoiceField(
        choices=COUNTRY_CODE_CHOICES,
        initial="+91",
        widget=forms.Select(
            attrs={
                "class": "form-select",
            }
        ),
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Password",
            }
        )
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Confirm Password",
            }
        )
    )

    class Meta:
        model = User

        fields = [
            "full_name",
            "email",
            "country_code",
            "phone_number",
        ]

        widgets = {
            "full_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Full Name",
                }
            ),

            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Email Address",
                }
            ),

            "phone_number": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Enter Mobile Number",
                    "inputmode": "numeric",
                    "autocomplete": "tel-national",
                }
            ),
        }

    def clean_email(self):

        email = self.cleaned_data.get(
            "email"
        )

        if User.objects.filter(
            email=email
        ).exists():

            raise forms.ValidationError(
                "Email already exists."
            )

        return email


    def clean_phone_number(self):

        phone_number = (
            self.cleaned_data
            .get("phone_number", "")
            .strip()
        )

        phone_number = re.sub(
            r"\D",
            "",
            phone_number,
        )

        if not phone_number:
            return ""

        if len(phone_number) < 7:
            raise forms.ValidationError(
                "Enter a valid phone number."
            )

        if len(phone_number) > 12:
            raise forms.ValidationError(
                "Phone number is too long."
            )

        return phone_number


    def clean(self):

        cleaned_data = super().clean()

        password = cleaned_data.get(
            "password"
        )

        confirm_password = cleaned_data.get(
            "confirm_password"
        )

        if password and len(password) < 8:

            self.add_error(
                "password",
                "Password must be at least 8 characters long.",
            )

        if password != confirm_password:

            self.add_error(
                "confirm_password",
                "Passwords do not match.",
            )

        return cleaned_data


class LoginForm(forms.Form):

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Email",
            }
        )
    )

    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={
                "class": "form-control",
                "placeholder": "Enter Password",
            }
        )
    )


class ProfileUpdateForm(forms.ModelForm):

    country_code = forms.ChoiceField(
        choices=COUNTRY_CODE_CHOICES,
        widget=forms.Select(
            attrs={
                "class": "form-select profile-input",
            }
        ),
    )

    class Meta:

        model = User

        fields = [
            "full_name",
            "country_code",
            "phone_number",
        ]

        widgets = {

            "full_name": forms.TextInput(
                attrs={
                    "class": "form-control profile-input",
                    "placeholder": "Enter your full name",
                    "autocomplete": "name",
                }
            ),

            "phone_number": forms.TextInput(
                attrs={
                    "class": "form-control profile-input",
                    "placeholder": "Enter phone number",
                    "inputmode": "numeric",
                    "autocomplete": "tel-national",
                }
            ),
        }


    def clean_full_name(self):

        full_name = (
            self.cleaned_data
            .get("full_name", "")
            .strip()
        )

        if len(full_name) < 2:

            raise forms.ValidationError(
                "Please enter your full name."
            )

        return full_name


    def clean_phone_number(self):

        phone_number = (
            self.cleaned_data
            .get("phone_number", "")
            .strip()
        )

        phone_number = re.sub(
            r"\D",
            "",
            phone_number,
        )

        if not phone_number:
            return ""

        if len(phone_number) < 7:

            raise forms.ValidationError(
                "Enter a valid phone number."
            )

        if len(phone_number) > 12:

            raise forms.ValidationError(
                "Phone number is too long."
            )

        return phone_number
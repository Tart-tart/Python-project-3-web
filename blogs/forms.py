from django import forms

from .models import BlogPost, GuestbookEntry, Project


class NewPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "field-input",
                    "placeholder": "Give your post a title",
                }
            ),
            "text": forms.Textarea(
                attrs={
                    "class": "field-input field-textarea",
                    "rows": 10,
                    "placeholder": "Write the whole thing here...",
                }
            ),
        }


class EditPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "field-input"}),
            "text": forms.Textarea(
                attrs={"class": "field-input field-textarea", "rows": 10}
            ),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["title", "description", "image", "link"]
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "field-input", "placeholder": "What is this project?"}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "field-input field-textarea field-textarea-sm",
                    "rows": 4,
                    "placeholder": "A few lines about what you made.",
                }
            ),
            "link": forms.URLInput(
                attrs={"class": "field-input", "placeholder": "https:// (optional)"}
            ),
        }


class GuestbookForm(forms.ModelForm):
    class Meta:
        model = GuestbookEntry
        fields = ["text"]
        widgets = {
            "text": forms.Textarea(
                attrs={
                    "class": "field-input field-textarea field-textarea-sm",
                    "rows": 3,
                    "maxlength": 500,
                    "placeholder": "Leave a little note for Tartart...",
                }
            ),
        }
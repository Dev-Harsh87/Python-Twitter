from django import forms
from .models import *

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ["title", "topic", "content",  "image"]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "w-full px-4 py-3 rounded-xl bg-gray-700 text-gray-200 "
                         "focus:outline-none focus:ring-2 focus:ring-indigo-500",
                "placeholder": "Enter tweet title..."
            }),
            "topic": forms.TextInput(attrs={
                "class": "w-full px-4 py-3 rounded-xl bg-gray-700 text-gray-200 "
                         "focus:outline-none focus:ring-2 focus:ring-indigo-500",
                "placeholder": "Enter tweet topic..."
            }),
            "content": forms.Textarea(attrs={
                "rows": 5,
                "class": "w-full px-4 py-3 rounded-xl bg-gray-700 text-gray-200 "
                         "focus:outline-none focus:ring-2 focus:ring-indigo-500",
                "placeholder": "Write your tweet content..."
            }),
    
            "image": forms.FileInput(attrs={
                "class": "w-full text-gray-200"
            }),
        }
    
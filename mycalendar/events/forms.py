from abc import ABC, abstractmethod

from django import forms


class ICleanForm(ABC):
    @abstractmethod
    def validate_required_fields(self, fields):
        pass


class BaseCleanForm(forms.ModelForm, ICleanForm):
    def validate_required_fields(self, fields):
        for field in fields:
            if not self.cleaned_data.get(field):
                self.add_error(field, "Введите данные")


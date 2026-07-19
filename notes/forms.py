from django import forms


class NoteSearchForm(forms.Form):
    # Обычное текстовое поле для ввода поискового запроса
    query = forms.CharField(
        label="Поиск по названию",
        max_length=200,
        required=True,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Введите название заметки...",
                "style": "width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 4px; font-size: 16px;",
            }
        ),
    )

# blogs/forms.py
from django import forms
from .models import BlogPost

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': '请输入文章标题',
                'id': 'id_title'
            }),
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': '请输入文章内容...',
                'rows': 15,
                'id': 'id_text'
            }),
        }
        labels = {
            'title': '文章标题',
            'text': '文章内容',
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 可以为字段添加额外的属性或验证
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = field.widget.attrs.get('class', '') + ' form-control'

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from .models import BlogPost
from .forms import BlogPostForm
from django.http import HttpResponseForbidden

def home(request):
    """显示所有博客文章 - 公开访问（19-5要求）"""
    posts = BlogPost.objects.all()
    return render(request, 'blogs/home.html', {'posts': posts})

@login_required
def new_post(request):
    """创建新文章 - 只有登录用户可以访问（19-5要求）"""
    if request.method != 'POST':
        form = BlogPostForm()
    else:
        form = BlogPostForm(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.owner = request.user  # 关联到当前用户
            new_post.save()
            return redirect('home')
    
    return render(request, 'blogs/new_post.html', {'form': form})

class EditPostView(LoginRequiredMixin, UpdateView):
    """编辑文章视图 - 只有登录用户可以访问"""
    model = BlogPost
    form_class = BlogPostForm
    template_name = 'blogs/edit_post.html'
    success_url = reverse_lazy('home')
    
    def get_queryset(self):
        """确保用户只能编辑自己的文章（19-5要求）"""
        qs = super().get_queryset()
        return qs.filter(owner=self.request.user)
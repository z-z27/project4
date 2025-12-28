# 📝 Django 博客项目

一个功能完整的 Django 博客系统，支持用户认证、文章发布、编辑和浏览功能。

## 📁 项目结构

```
PROJECT4/
├── Blog/                          # Django 项目主目录
│   ├── __pycache__/
│   ├── __init__.py
│   ├── asgi.py                    # ASGI 配置
│   ├── settings.py                # 项目设置
│   ├── urls.py                    # 主 URL 配置
│   └── wsgi.py                    # WSGI 配置
│
├── blogs/                         # 博客应用
│   ├── __pycache__/
│   ├── migrations/                # 数据库迁移文件
│   ├── __init__.py
│   ├── admin.py                   # 管理员配置
│   ├── apps.py                    # 应用配置
│   ├── forms.py                   # 表单定义
│   ├── models.py                  # 数据模型
│   ├── tests.py                   # 测试文件
│   ├── urls.py                    # 应用 URL 配置
│   └── views.py                   # 视图函数
│
├── templates/                     # 模板目录
│   ├── blogs/
│   │   ├── base.html              # 基础模板
│   │   ├── edit_post.html         # 编辑文章模板
│   │   ├── home.html              # 首页模板
│   │   └── new_post.html          # 新建文章模板
│   └── registration/
│       ├── logged_out.html        # 登出页面模板
│       └── login.html             # 登录页面模板
│
├── db.sqlite3                     # SQLite 数据库文件
└── manage.py                      # Django 管理脚本
```

## 🚀 功能特性

✅ 用户认证系统 - 注册、登录、登出功能

✅ 文章管理 - 创建、编辑、删除文章

✅ 响应式设计 - 适配不同设备的模板

✅ Django Admin - 内置管理后台

✅ 表单验证 - 使用 Django Forms 进行数据验证

✅ SQLite 数据库 - 轻量级数据库，开箱即用

## 🛠️ 安装与运行

### 1.创建虚拟环境（推荐）

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate


```

### 2.安装 Django

```bash
pip install django
```

### 3.应用数据库迁移

```bash
python manage.py migrate
```

### 4.创建超级用户（用于访问管理后台）

```bash
python manage.py createsuperuser
# 按照提示输入用户名、邮箱和密码
```

### 5.运行开发服务器

```bash
python manage.py runserver
```

### 6.访问应用

网站首页：http://127.0.0.1:8000/  

博客文章：http://127.0.0.1:8000/blogs/  

管理后台：http://127.0.0.1:8000/admin/  

## 📋 主要功能说明

## 🔐 用户认证

- 登录页面：`/accounts/login/`
- 登出页面：`/accounts/logout/`
- 使用 Django 内置的认证系统

## 📝 文章管理

- 查看所有文章：`/blogs/`
- 创建新文章：`/blogs/new/`
- 编辑文章：`/blogs/<id>/edit/`

## ⚙️ 管理后台

- 访问地址：`/admin/`
- 管理用户、组、文章等数据
- 使用 `createsuperuser` 命令创建的管理员账号登录

## 🗄️ 数据库模型

根据项目结构，博客应用可能包含以下模型（请检查 blogs/models.py 确认）：

```python
# 可能的模型结构
from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
```

## 🔧 自定义配置

### 修改设置

- `DEBUG`：开发/生产模式切换
- `ALLOWED_HOSTS`：允许访问的主机
- `DATABASES`：数据库配置（默认为 SQLite）

### 添加静态文件

如需添加 CSS/JS 文件，可创建：

```
static/
├── css/
├── js/
└── images/
```

并在 settings.py 中配置：

```python
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
```

## 🚨 常见问题解决

### 1.管理员界面没有"发表文章"选项
确保在 blogs/admin.py 中注册了文章模型：

```python
from django.contrib import admin
from .models import Post  # 或你的文章模型名

admin.site.register(Post)
```

### 2.数据库迁移问题

```bash
# 创建新的迁移文件
python manage.py makemigrations blogs

# 应用迁移
python manage.py migrate
```

### 3.静态文件无法加载

在开发环境中，确保 DEBUG = True，并在 urls.py 中添加：

```python
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

## 📖 使用指南

### 创建新文章

1. 登录网站
2. 点击"新建文章"按钮
3. 填写标题和内容
4. 点击"发布"按钮

### 编辑文章

1. 在文章列表中找到要编辑的文章
2. 点击"编辑"按钮
3. 修改内容后保存

### 管理文章（管理员）

1. 访问 `/admin/`
2. 使用超级用户账号登录
3. 在管理界面中管理所有文章

## 开始使用：

```python
python manage.py runserver
```

打开浏览器访问 http://127.0.0.1:8000/   开始您的博客之旅！
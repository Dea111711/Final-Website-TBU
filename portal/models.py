from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='articles'
    )

    image = models.ImageField(
        upload_to='articles/'
    )

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    featured = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.title


class Comment(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    name = models.CharField(max_length=100)

    email = models.EmailField()

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)

    subscribed_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.email


class Application(models.Model):
    full_name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=30)

    major = models.CharField(max_length=100)

    motivation = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.full_name
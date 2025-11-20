from django.db import models

class HeroSection(models.Model):
    MEDIA_CHOICES = [
        ('image', 'Image'),
        ('video', 'Video'),
        ('gif', 'GIF'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    button_text = models.CharField(max_length=50, blank=True, null=True)
    button_link = models.URLField(blank=True, null=True)

    media_type = models.CharField(max_length=10, choices=MEDIA_CHOICES, default='image')
    media_file = models.FileField(upload_to='hero_media/', blank=True, null=True)

    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Section"

    def __str__(self):
        return self.title



class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Subcategories"

    def __str__(self):
        return f"{self.category.name} → {self.name}"
    

class GameMode(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "GameMode"

    def __str__(self):
        return self.name



class Video(models.Model):
    title = models.CharField(max_length=200)
    youtube_url = models.URLField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='videos')
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='videos')
    gamemode = models.ForeignKey(GameMode, on_delete=models.CASCADE, related_name='videos')
    description = models.TextField(blank=True, null=True)
    thumbnail = models.URLField(blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def youtube_embed_url(self):
        """
        Converts normal YouTube link into embeddable format for iframe display.
        Example: https://www.youtube.com/watch?v=abc123 → https://www.youtube.com/embed/abc123
        """
        if "watch?v=" in self.youtube_url:
            return self.youtube_url.replace("watch?v=", "embed/")
        return self.youtube_url


class NewsPost(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='news_images/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "News Post"
        verbose_name_plural = "News Posts"
        ordering = ['-created_at']

    def __str__(self):
        return self.title
    


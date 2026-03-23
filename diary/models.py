from django.db import models

class Diary(models.Model):
    title = models.CharField("タイトル", max_length=100)
    content = models.TextField("本文")
    created_at = models.DateTimeField("投稿日", auto_now_add=True)

    def __str__(self):
        return self.title
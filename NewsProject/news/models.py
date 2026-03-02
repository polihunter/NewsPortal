from django.db import models
from django.conf import settings


class Author(models.Model):
    rating = models.IntegerField(default=0)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='author'
    )

    def update_rating(self):
        posts_rating = 0
        for post in self.post_set.all():
            posts_rating += post.rating
        posts_rating *= 3

        comments_rating = 0
        for comment in self.user.comments.all():
            comments_rating += comment.rating

        posts_comments_rating = 0
        for post in self.post_set.all():
            for comment in post.comment_set.all():
                posts_comments_rating += comment.rating

        self.rating = posts_rating + comments_rating + posts_comments_rating
        self.save()


class Post(models.Model):
    TYPE_CHOICES = [('article', 'статья'), ('news', 'новости')]
    post_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    datetime_did = models.DateTimeField(auto_now_add=True)
    heading_choice = models.TextField(max_length=50)
    text_choice = models.TextField(max_length=225)
    rating = models.IntegerField(default=0)
    author = models.ForeignKey('Author', on_delete=models.CASCADE)
    category = models.ManyToManyField('Category', through = 'PostCategory')

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()

    def preview(self):
        if len(self.text_choice) >= 124:
            return self.text_choice[:124] + '...'
        return self.text_choice


class Category(models.Model):
    category_name = models.CharField(max_length=20, unique=True)

class PostCategory(models.Model):
    category = models.ForeignKey('Category', on_delete=models.CASCADE)
    post = models.ForeignKey('Post', on_delete=models.CASCADE)

class Comment(models.Model):
    text = models.TextField()
    datetime_did = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)
    post = models.ForeignKey('Post', on_delete=models.CASCADE)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()







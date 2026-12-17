from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

STATUS_CHOICES = (
    ('pro', 'pro'),
    ('simple', 'simple'),
)


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)],
                                           null=True,blank=True)
    phone_number = PhoneNumberField()
    avatar = models.ImageField(null=True, blank=True, upload_to='director_photo/')
    status = models.CharField(max_length=12,choices=STATUS_CHOICES,default='simple')
    date_register = models.DateField(auto_now_add=True)

    def str(self):
        return f'{self.first_name} - {self.last_name}'

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)

    def __str__(self):
        return self.category_name

class Country(models.Model):
    country_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.country_name

class Director(models.Model):
    director_name = models.CharField(max_length=50)
    bio = models.TextField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),MaxValueValidator(100)],
                                           null=True,blank=True)
    birthday = models.DateField()
    director_image = models.ImageField(upload_to='director_photo/')

    def __str__(self):
        return self.director_name

class Actor(models.Model):
    actor_name = models.CharField(max_length=50)
    bio = models.TextField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(100)],
                                           null=True,blank=True)
    birthday = models.DateField()
    actor_image = models.ImageField(upload_to='actor_photo/')

    def __str__(self):
        return self.actor_name

class Genre(models.Model):
    genre_name = models.CharField(max_length=32,)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='genre_category')

    def __str__(self):
        return self.genre_name


class Movie(models.Model):
    TYPES_CHOICES = (
    ('360p', '360p'),
    ('480p', '480p'),
    ('720p', '720p'),
    ('1080p', '1080p'),
    ('1080p Ultra', '1080p Ultra'),
    )
    movie_name = models.CharField(max_length=100)
    slogan = models.CharField(max_length=200)
    year = models.DateField()
    country = models.ManyToManyField(Country, related_name='country_movie')
    director = models.ManyToManyField(Director, related_name='director_movie')
    genre = models.ManyToManyField(Genre,related_name='genre_movie')
    actor =  models.ManyToManyField(Actor, related_name='actor_movie')
    types = models.CharField(max_length=32, choices= TYPES_CHOICES, default='720p')
    movie_time = models.PositiveSmallIntegerField()
    description = models.TextField()
    movie_trailer = models.URLField()
    movie_image = models.ImageField(upload_to='movie_photo')
    status_movie = models.CharField(max_length=10, choices= STATUS_CHOICES)

    def __str__(self):
        return self.movie_name

    def get_average_rating(self):
        ratings = self.rating_movie.all()
        if ratings.exists():
            return sum(i.star for i in ratings) / ratings.count()
        return 0

    def get_count_people(self):
        return self.rating_movie.count()


class MovieLanguage(models.Model):
    language = models.CharField(max_length=64)
    video = models.FileField(upload_to='movie_video/')
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='movie_language')

    def __str__(self):
        return self.language

class Rating(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='rating_movie')
    star = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1,11)],
                                            null=True,blank=True)

    def __str__(self):
        return f'{self.movie.movie_name} - {self.user.username}'

class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='movie_review')
    parent = models.ForeignKey('self', on_delete=models.CASCADE,null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
    creat_date = models.DateField(auto_now_add=True)

    def get_count_like(self):
        return self.review_like.count()

    def __str__(self):
        return f'{self.comment} - {self.user.username}'

class ReviewLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='review_like')
    like = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.user.username} - {self.like }'

class Favorite(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)


class FavoriteMovie(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='favorite_movie')

class History(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    viewed = models.DateTimeField(auto_now_add=True )
























from rest_framework import serializers
from .models import (UserProfile,Category,Country,Director,Actor,Genre,Movie,
                     MovieLanguage,Rating,Review,ReviewLike,Favorite,FavoriteMovie,History,)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'phone_number')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','first_name', 'last_name', 'avatar']

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileNameReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'avatar']

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']

class GenreNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']

class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id','genre_name']


class CategoryDetailSerializer(serializers.ModelSerializer):
    genre_category=GenreListSerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields = ['category_name', 'genre_category']

class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']


class CountryNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name',]


class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']

class MovieListSerializer(serializers.ModelSerializer):
    country=CountryNameSerializer (many=True)
    genre=GenreNameSerializer (many=True)
    class Meta:
        model = Movie
        fields = ['id', 'movie_name', 'movie_image', 'year', 'country', 'genre', 'status_movie']

class MovieNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'movie_name']

class DirectorDetailSerializer(serializers.ModelSerializer):
    director_movie= MovieListSerializer(many=True,read_only=True)
    class Meta:
        model = Director
        fields = ['director_name','director_image', 'bio', 'age', 'birthday','director_movie']

class ActorDetailSerializer(serializers.ModelSerializer):
    actor_movie=MovieListSerializer(many=True,read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_name','actor_image', 'bio', 'age', 'birthday', 'actor_movie' ]

class GenreDetailSerializer(serializers.ModelSerializer):
    genre_movie=MovieListSerializer(many=True,read_only=True)
    class Meta:
        model = Genre
        fields = ['genre_name', 'genre_movie']

class CountryDetailSerializer(serializers.ModelSerializer):
    country_movie=MovieListSerializer(many=True,read_only=True)
    class Meta:
        model = Country
        fields = ['country_name', 'country_movie']

class MovieLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ['id', 'language', 'video']

class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = '__all__'

class ReviewSerializer(serializers.ModelSerializer):
    user=UserProfileNameReviewSerializer()
    creat_date=serializers.DateField(format='%d-%m-%Y %H:%M ')
    count_like=serializers.SerializerMethodField()
    class Meta:
        model = Review
        fields = ['user','creat_date', 'comment', 'parent','count_like']

    def get_count_like(self, obj):
        return obj.get_count_like()


class ReviewLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'

class MovieDetailSerializer(serializers.ModelSerializer):
    country=CountryNameSerializer (many=True)
    genre=GenreNameSerializer (many=True)
    director=DirectorListSerializer (many=True)
    actor=ActorListSerializer (many=True)
    movie_language=MovieLanguageSerializer(many=True)
    movie_review=ReviewSerializer(many=True, read_only=True)
    year=serializers.DateField(format='%d-%m-%Y')
    average_rating=serializers.SerializerMethodField()
    count_people=serializers.SerializerMethodField()
    class Meta:
        model = Movie
        fields = ['movie_name', 'movie_image', 'movie_trailer', 'status_movie', 'slogan', 'year','movie_review',
                  'country','director', 'genre', 'types', 'movie_time','actor','description','movie_language',
                  'average_rating', 'count_people',]

    def get_average_rating(self, obj):
        return obj.get_average_rating()

    def get_count_people(self, obj):
        return obj.get_count_people()

class FavoriteMovieSerializer(serializers.ModelSerializer):
    movie = MovieListSerializer(read_only=True)
    movie_id = serializers.PrimaryKeyRelatedField(queryset=Movie.objects.all(),
                                                  write_only=True, source='movie')
    class Meta:
        model = FavoriteMovie
        fields = ['id', 'movie', 'movie_id']

class FavoriteSerializer(serializers.ModelSerializer):
    favorite_movie = FavoriteMovieSerializer(many=True, read_only=True)
    class Meta:
        model = Favorite
        fields = ['id', 'favorite_movie']

class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class HistorySerializer(serializers.ModelSerializer):
    movie=MovieNameSerializer()
    viewed=serializers.DateTimeField(format='%d-%m-%Y %H:%M ')
    class Meta:
        model = History
        fields = ['id','movie','viewed']



























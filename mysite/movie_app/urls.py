from rest_framework import routers
from django.urls import path, include
from .views import (UserProfileListAPIView,UserProfileDetailAPIView, CategoryListAPIView,CategoryDetailAPIView,
                    CountryListView,CountryDetailView,ReviewCreateAPIView,
                    DirectorListView,DirectorDetailView, ActorListAPIView,ActorDetailAPIView,GenreListAPIView,
                    GenreDetailAPIView,MovieListAPIView,MovieDetailAPIView,
                    FavoriteViewSet,FavoriteMovieViewSet,HistoryAPIView,RegisterView,LoginView,LogoutView )

router = routers.SimpleRouter()


urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='user_register'),
    path('login/', LoginView.as_view(), name='user_login'),
    path('logout/', LogoutView.as_view(), name='user_logout'),

    path('users/', UserProfileListAPIView.as_view(), name='users-list'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='users-detail'),
    path('categories/', CategoryListAPIView.as_view(), name='categories-list'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='categories-detail'),
    path('genries/', GenreListAPIView.as_view(), name='genre-list'),
    path('genries/<int:pk>/', GenreDetailAPIView.as_view(), name='genre-detail'),
    path('countries/', CountryListView.as_view(), name='countries-list'),
    path('countries/<int:pk>/', CountryDetailView.as_view(), name='countries-detail'),
    path('directors/', DirectorListView.as_view(), name='directors-list'),
    path('directors/<int:pk>/', DirectorDetailView.as_view(), name='directors-detail'),
    path('actors/', ActorListAPIView.as_view(), name='actors-list'),
    path('actors/<int:pk>/', ActorDetailAPIView.as_view(), name='actors-detail'),
    path('movies/', MovieListAPIView.as_view(), name='movie-list'),
    path('movies/<int:pk>/', MovieDetailAPIView.as_view(), name='movie-detail'),
    path('history/', HistoryAPIView.as_view(), name='history-list'),
    path('comment/create/', ReviewCreateAPIView.as_view(), name='comment-create'),
    path('favorite/',FavoriteViewSet.as_view({'get': 'retrieve'}),name='favorite_detail'),
    path('favorite_movie/', FavoriteMovieViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('favorite_movie/<int:pk>/', FavoriteMovieViewSet.as_view({'delete': 'destroy'})),
]
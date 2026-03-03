from django.urls import path
from .views import(
    loginpage,
    super,
    regular,
    articleshow,
    edit,
    ajaxfetch,
    ajaxdelete,
    new,
    ajaxnew
)

urlpatterns = [
    path('loginpage/', loginpage),
    path('superuser/', super, name='superuser'),
    path('regularuser/', regular, name='regularuser'),
    path('article/<int:id>/', articleshow),
    path('edit/<int:id>', edit),
    path('ajax/edit/', ajaxfetch),
    path('ajax/delete/', ajaxdelete),
    path('new/', new),
    path('ajax/new/', ajaxnew)
]
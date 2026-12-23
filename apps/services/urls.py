from django.urls import path
from . import views
app_name = 'services'
urlpatterns = [path('<int:pk>/excluir/', views.service_delete, name='delete'), path('', views.service_list, name='list'), path('novo/', views.service_form, name='create'), path('<int:pk>/editar/', views.service_form, name='update')]

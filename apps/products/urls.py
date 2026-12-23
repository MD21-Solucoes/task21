from django.urls import path
from . import views
app_name = 'products'
urlpatterns = [path('<int:pk>/excluir/', views.product_delete, name='delete'), path('', views.product_list, name='list'), path('novo/', views.product_form, name='create'), path('<int:pk>/editar/', views.product_form, name='update')]

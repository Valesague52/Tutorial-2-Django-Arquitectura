from django.urls import path
from . import views

urlpatterns = [
    path("products", views.ProductIndexView.as_view(), name="products"),
    path("products/<int:id>", views.ProductShowView.as_view(), name="show"),
    path("products/list", views.ProductListView.as_view(), name="product-list"),
    path("products/create", views.ProductCreateView.as_view(), name="product-create"),
]

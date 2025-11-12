from django.urls import path, include
from rest_framework.routers import DefaultRouter
from django.conf import settings
from .views import OrderViewSet, ProductViewSet


router = DefaultRouter()
router.register('orders', OrderViewSet, basename='order')
router.register('product', ProductViewSet, basename='product')

urlpatterns = [
    path('', include(router.urls)),
]
if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path('__debug__/', include(debug_toolbar.urls)),
    ] + urlpatterns

urlpatterns += [
    path('silk/', include('silk.urls', namespace='silk'))
]

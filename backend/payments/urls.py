
from django.urls import path
from .views import CreateCheckoutSessionView, StripeWebhookView, CreatePortalSessionView

urlpatterns = [
    path('create-checkout-session/', CreateCheckoutSessionView.as_view(), name='checkout'),
    path('create-portal-session/', CreatePortalSessionView.as_view(), name='portal'),
    path('webhook/', StripeWebhookView.as_view(), name='webhook'),
]

from django.urls import path

from . import views

urlpatterns = [
    path("predict/", views.PredictView.as_view(), name="predict"),
    path("get_prec/", views.PrecautionsView.as_view(), name="precautions"),
    path("get_related_syms/", views.RelatedSymptomsView.as_view(), name="related_symptoms"),
    path("get_all_syms/", views.AllSymptomsView.as_view(), name="all_symptoms")
]
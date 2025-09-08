from django.views import View
from django.shortcuts import HttpResponse
from django.http import JsonResponse

from .ml.ml import predict_disease, precautionDictionary, get_related_symptoms, get_all_symptoms


class PredictView(View):
    def post(self, request):
        try:
            predicted = predict_disease(list(request.body.decode("UTF-8").replace("[", "").replace("]", "").replace(" ", "").replace('"', '').split(",")))
            return HttpResponse(predicted)

        except KeyError:
            return HttpResponse("[key error]", status=201)


class PrecautionsView(View):
    def post(self, request):
        precautions = []

        for disease in (list(request.body.decode("UTF-8").replace("[", "").replace("]", "").replace('"', '').split(","))):
            precautions.append(precautionDictionary[disease])

        return HttpResponse(precautions)


class RelatedSymptomsView(View):
    def get(self, request):
        target_symptom = request.GET.get("s")
        if (target_symptom is None):
            return JsonResponse([], safe=False)

        related_symptoms = get_related_symptoms(target_symptom)

        return JsonResponse(list(related_symptoms), safe=False)
    

class AllSymptomsView(View):
    def get(self, request):
        all_symptoms = get_all_symptoms()
        return JsonResponse(list(all_symptoms), safe=False)

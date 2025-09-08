from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import HttpResponse
from django.http import JsonResponse

import json

from .ml.ml import predict_disease, precautionDictionary, get_related_symptoms, get_all_symptoms

@method_decorator(csrf_exempt, name="dispatch")
class PredictView(View):
    def post(self, request):
        try:
            data = json.loads(request.body)
            symptoms = data.get("symptoms", [])
            predicted = predict_disease(symptoms)
            return JsonResponse(predicted, safe=False)

        except KeyError:
            return HttpResponse("[key error]", status=201)

@method_decorator(csrf_exempt, name="dispatch")
class PrecautionsView(View):
    def post(self, request):
        precautions = []
        data = json.loads(request.body)
        diseases = data.get("diseases", [])

        for disease in diseases:
            precautions.extend(precautionDictionary[disease])

        return JsonResponse({
            "precautions": precautions
        }, safe=False)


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

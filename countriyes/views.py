from django.shortcuts import render
from django.views.generic import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

from json import loads

from countriyes.models import Countries

@method_decorator(csrf_exempt, name="dispatch")
class CountryListCreateView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        Countries.objects.create(**data)

        return JsonResponse({"data" : data})
    
    def get(self, request, *args, **kwargs):

        data_object = Countries.objects.all()

        if "region" in request.GET:
             
            region_val = request.GET.get("region")

            data_object = data_object.filter(region = region_val)

        if "population_lt" in request.GET:
             
            population_val = int(request.GET.get("population_lt"))

            data_object = data_object.filter(population__lt = population_val)

        if "population_gt" in request.GET:
             
            population_val = int(request.GET.get("population_gt"))

            data_object = data_object.filter(population__gt= population_val)

        if "is_independent" in request.GET:
             
            indepent_val = request.GET.get("is_independent")

            data_object = data_object.filter(is_independent = indepent_val)


        res = list(data_object.values())

        return JsonResponse({"data" : res, "status" : "200 ok"})
        
@method_decorator(csrf_exempt, name = "dispatch")
class CountryUpdateRrtriveDeleteView(View):

        def get(self, request, *args, **kwargs):

            id = kwargs.get("pk")

            qs = Countries.objects.get(id = id)

            res = {
                 "name" : qs.name,
                 "capital" : qs.capital,
                 "region" : qs.region,
                 "subregion" : qs.subregion,
                 "population" : qs.population,
                 "area" : qs.area,
                 "currency" : qs.currency,
                 "language" : qs.language,
                 "is_independent" : qs.is_independent
            }

            return JsonResponse({"data" : res, "status" : "200 OK"})
        
        def put(self, request, *args, **kwargs):

            id = kwargs.get("pk")

            data = loads(request.body)

            Countries.objects.filter(id = id).update(**data)

            data_object = Countries.objects.filter(id = id)

            res = list(data_object.values())

            return JsonResponse({"data" : res, "status" : "200 Ok"})


        def delete(self, request, *args, **kwargs):

            id = kwargs.get("pk")

            data_object = Countries.objects.filter(id = id)

            res = list(data_object.values())

            Countries.objects.get(id = id).delete()

            return JsonResponse({"data" : res, "status" : "ok"})



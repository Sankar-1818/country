from django.shortcuts import render
import requests

# Create your views here.
def index(request):
    form=True
    data=""
    l=[]
    if request.method =='POST':
        country = request.POST.get('country')
        # print(country)
        form = False
        data = requests.get(f"https://restcountries.com/v3.1/name/{country}").json()
        for i in data:
            d={}
            d.setdefault("name",i["name"]["common"])
            d.setdefault("official",i["name"]["official"])
            d.setdefault("independent",i["independent"])
            d.setdefault("currency",i["currencies"])
            d.setdefault("capital",i["capital"])
            d.setdefault("altspell",i["altSpellings"])
            d.setdefault("region",i["region"])
            d.setdefault("subregion",i["subregion"])
            d.setdefault("latlang",i["latlng"])
            d.setdefault("borders",i["borders"])
            d.setdefault("area",i["area"])
            d.setdefault("maps",i["maps"]["googleMaps"])
            d.setdefault("population",i["population"])
            d.setdefault("time zone",i["timezones"])
            d.setdefault("continents",i["continents"])
            d.setdefault("flags",i["flags"]["png"])
            d.setdefault("coatOfArms",i["coatOfArms"]["png"])
            d.setdefault("startOfWeek",i["startOfWeek"])
            d.setdefault("languages",i["languages"])
            a=str(i["idd"]["root"])

            z=i["maps"]["googleMaps"]
            print(z)
            
            b=str(i["idd"]["suffixes"][0])
            c=a+b
            d.setdefault("callingcode",c)
            f=[i["ccn3"]]
            d.setdefault("code",f)
           
           



        l.append(d)
    context={
            'data':data,
            'form':form,
            'l':l
        }
    return render(request,"index.html",context)
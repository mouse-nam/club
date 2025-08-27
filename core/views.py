from django.shortcuts import render



# Create your views here.

def home(request):
    pass
#     breeds = Breed.objects.all()
#     breed1=breeds[0]
#     breed2=breeds[1]
#     breed3=breeds[2]
#     breed4=breeds[3]

#     context = {
#     "breeds": breeds,
#     "breed1":breed1.name,
#     "breed2":breed2.name,
#     "breed3":breed3.name,
#     "breed4":breed4.name,

       
#     }
    # return render(request,"core/home.html", context=context)

def about(request):
    return render(request,"core/about.html", context={})

def comittee(request):
    return render(request,"core/comittee.html", context={})

# def breeds(request):
   
#     breeds = Breed.objects.all()

#     context = {
#         "breeds": breeds,
       
#     }
#     return render(request, "core/breeds.html", context=context)
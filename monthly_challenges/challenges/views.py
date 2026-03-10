

from django.http import HttpResponse , HttpResponseNotFound , HttpResponseRedirect
from django.shortcuts import render , redirect
from django.urls import reverse


monthly_challenges = {
    "january": "consume no sugar!",
    "february" : " walk for atleast 20 miles ",
    "march" : "laern django" ,
    "april" : "bhai ka bday",
    "may" : "chutti nhi hai",
    "june" : "bhayankar garmi",
    "july" : "gaandfaad garmi",
    "august" : "baarish hi baarish",
    "september" : "chi chi baarish",
    "october" : "acha mausam",
    "november" : "old monk ",
    "december" : None

}
# Create your views here.

def index(request):
     list_items = ""
     months = list(monthly_challenges.keys())

     return render(request, "challenges/index.html",{
           "months":months
     })

 #    for month in months:
  #        capitalized_month = month.capitalize()
   #       month_path = reverse("month-challenge", args=[month])
    #      list_items  += f"<li><a href=\"{month_path}\">{capitalized_month}</a></li>"
  # "<li><a href ="... ">January</a></li><li><a href="..." >February</a></li>..." 
     
   #  response_data = f"<ul><h1>{list_items}</h1></ul>"
    # return HttpResponse(response_data)

def monthly_challenge_by_number(request ,month):
    months = list(monthly_challenges.keys())
   
    if month > len(months):
         return HttpResponseNotFound("invalid month")
    
    redirect_month = months[month-1]
    redirect_path = reverse("month-challenge", args=[redirect_month])# /challenge/january
    #return HttpResponseRedirect(redirect_path)
    return redirect(redirect_path)

def monthly_challenge(request, month):
    try:
        challenge_text = monthly_challenges[month]
        return render(request, "challenges/challenge.html", {
             "text": challenge_text,
             "month_name": month.capitalize()
        })
       
    except:
           return HttpResponseNotFound("<h1>enter a valid month</h1>")
  

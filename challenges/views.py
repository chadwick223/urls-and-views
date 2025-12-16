from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseNotFound,Http404
from django.urls import reverse
from django.template.loader import render_to_string
# Create your views here.
challenges={
    "january":"No meat",
    "february":"Run 20 miles",
    "march":"learn webdev",
    "april":"No meat",
    "may":"Run 20 miles",
    "june":"learn webdev",
    "august":"No meat",
    "september":"Run 20 miles",
    "october":"learn webdev",
    "december":"No meat",
}

def index(request):

    months=list(challenges.keys())
    response=render(request,"challenges/home.html",{"months":months})
   
    return HttpResponse(response)




def month_challenge_numbers(request,month):
    months=list(challenges.keys())
    if month<1 or month>len(months):
        raise Http404()
    redirect_month=months[month-1]
    return redirect("month",month=redirect_month)

def monthly_challenges(request,month):
    try:

        challenge_text=challenges.get(month)
        response_data=render(request,"challenges/index.html",{"text":challenge_text,"curr_month":month})
        return(HttpResponse(response_data))
    except KeyError:
         raise Http404()
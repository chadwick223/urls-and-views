from django.shortcuts import render,redirect
from django.http import HttpResponse,HttpResponseNotFound
from django.urls import reverse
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
    listitems=""
    months=list(challenges.keys())
    for month in months:
        reversed_link=reverse("month",args=[month])
        listitems += f'<li><a href="{reversed_link}">{month.capitalize()} </a></li>'

    listing=f"<ul>{listitems}</ul>"
    return HttpResponse(listing)




def month_challenge_numbers(request,month):
    months=list(challenges.keys())
    if month<1 or month>len(months):
        return HttpResponseNotFound("month does not exist")
    redirect_month=months[month-1]
    return redirect("month",month=redirect_month)

def monthly_challenges(request,month):
    try:

        challenge_text=challenges.get(month)
        return(HttpResponse(challenge_text))
    except KeyError:
        return(HttpResponseNotFound("Response not found"))
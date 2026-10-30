from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template import loader
from .models import Achievement
from django.db.models import Q

def home(request):
    achievement=Achievement.objects.all().order_by('-created_at')
    #We wanna be able to search through our Sectors and achievements 
    search_query=request.GET.get('search', "").strip()

    featured_achievements = Achievement.objects.filter(
    pk__in=[2, 27, 62, 98, 101]
    ).order_by("id")

    #Don't retrieve achievements whose image_url field is empty.

# "" means the field contains an empty string.
# NULL means the field has no database value.

    #Q lets us search multiple fields using OR
    if search_query:
        achievement=achievement.filter(Q(title__icontains=search_query)|
        Q(summary__icontains=search_query))

        #icontains searches without worrying about uppercase or lowercase.
    category=request.GET.get('category', "").strip()
    if category:
        achievement=achievement.filter(category=category)

    status=request.GET.get('status', "").strip()
    if status:
        achievement=achievement.filter(status=status)
    context={
        "achievements": achievement,
        "category": category,
        "status": status,
        "search_query": search_query,
        "category_choices": Achievement.CATEGORY_CHOICES,
        "status_choices": Achievement.STATUS_CHOICES,
        "featured_achievements": featured_achievements,

    }
    template=loader.get_template("home.html")
    return HttpResponse(template.render(context,request))

def achievement_details(request, pk):
    achievement = get_object_or_404(Achievement, pk=pk)
    #get_object_or_404() fetches it from the database or returns a 404 page if it doesn't exist.

    context = {
        "achievement": achievement
    }
    template = loader.get_template("achievement_details.html")
    return HttpResponse(template.render(context, request))

def achievement(request):
    achievements = Achievement.objects.all().order_by("-date")

    context={
       "achievements" : achievements
    }
    template=loader.get_template('achievement_list.html')

    return HttpResponse(template.render(context, request))



def sector_view(request,category):
    achievements = Achievement.objects.filter(
        category=category
    ).order_by("-created_at")

#This shii returns everything in that particular category

    category_label = dict(Achievement.CATEGORY_CHOICES).get(
        category, category
    )
    #category=category fetches only achievements in the selected sector.
    context = {
        "achievements": achievements,
        "category": category,
        "category_label": category_label,
    }

    template = loader.get_template("sector.html")
    return HttpResponse(template.render(context, request))
    

from django.shortcuts import render
import feedparser


# Create your views here.

def index(request):
    return render(request , "index.html" ,{})

def fanaposts(request):

    rss_url = f"https://rsshub.rssforever.com/telegram/channel/fanatelevision" 

    feed = feedparser.parse(rss_url)

    posts = []

    for entry in feed.entries:

        posts.append({
            "title":entry.title,
            "link":entry.link,
            "published":entry.published,
            "summary":entry.summary,
        })

    return render(request , "fana.html" , {"posts":posts})
    

def ebsposts(request):

    rss_url = f"https://rsshub.rssforever.com/telegram/channel/EBS_TV_NEWS" 

    feed = feedparser.parse(rss_url)

    posts = []

    for entry in feed.entries:

        posts.append({
            "title":entry.title,
            "link":entry.link,
            "published":entry.published,
            "summary":entry.summary,
        })

    return render(request , "ebs.html" ,{"posts":posts})    


def abayposts(request):

    rss_url = f"https://rsshub.rssforever.com/telegram/channel/Abbay_TV1" 

    feed = feedparser.parse(rss_url)

    posts = []

    for entry in feed.entries:

        posts.append({
            "title":entry.title,
            "link":entry.link,
            "published":entry.published,
            "summary":entry.summary,
        })

    return render(request , "abay.html" ,{"posts":posts})    


def etvposts(request):

    rss_url = f"https://rsshub.rssforever.com/telegram/channel/etvnews24" 

    feed = feedparser.parse(rss_url)

    posts = []

    for entry in feed.entries:

        posts.append({
            "title":entry.title,
            "link":entry.link,
            "published":entry.published,
            "summary":entry.summary,
        })

    return render(request , "etv.html" ,{"posts":posts})    



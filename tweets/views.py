from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Tweet

class TweetListView(ListView):
    queryset = Tweet.objects.all().order_by('createdAt')
    template_name = "tweets/list_view.html"

class TweetDetailView(DetailView):
    queryset = Tweet.objects.all()
    template_name = "tweets/detail_view.html"

class TweetCreateView(LoginRequiredMixin, CreateView):
    model = Tweet
    fields = ['title', 'content']
    template_name = "tweets/tweet.html"
    success_url = reverse_lazy('list_view')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

def tweets_home(request):
    return render(request, "tweets/home.html")

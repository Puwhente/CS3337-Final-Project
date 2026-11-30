from .models import MainMenu


def navigation(request):
    return {
        "navigation_items": MainMenu.objects.all(),
    }
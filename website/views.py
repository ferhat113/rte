from django.shortcuts import render

PRESTATIONS = [
    {"icon": "⚡", "title": "Transport express",
     "text": "Enlèvement et livraison urgents, en direct, de vos colis et marchandises (véhicule de 4 m³, charge utile jusqu’à 650 kg)."},
    {"icon": "🔁", "title": "Tournée régulière",
     "text": "Des tournées organisées selon vos besoins : ponctuelles, récurrentes ou quotidiennes, pour les professionnels."},
    {"icon": "📦", "title": "Messagerie et distribution",
     "text": "Enlèvement et livraison de colis et de petites marchandises d'un point A à un point B, chez le client ou sur le chantier, à la date et à l'adresse de votre choix."},
    {"icon": "🏠", "title": "Petit déménagement",
     "text": "Pour vos petits volumes (studio, quelques meubles, cartons...) : transport de vos affaires d'une adresse à une autre."},
    {"icon": "🚐", "title": "Location avec chauffeur",
     "text": "Un véhicule utilitaire avec chauffeur, pour vos livraisons, vos remplacements ou pour faire face à vos pics d’activité."},
]


def home(request):
    return render(request, "website/home.html", {"prestations": PRESTATIONS})


def about(request):
    return render(request, "website/about.html")


def services(request):
    return render(request, "website/services.html", {"prestations": PRESTATIONS})


def legal(request):
    return render(request, "website/legal.html")

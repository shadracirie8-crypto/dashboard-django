from django.shortcuts import render
from .models import Statistique

def dashboard(request):
    stats = Statistique.objects.all().order_by('mois')

    # Line chart
    line_labels = [s.mois for s in stats]
    line_data = [s.visiteurs for s in stats]

    # Bar chart
    bar_labels = [s.mois for s in stats]
    bar_data = [s.ventes for s in stats]

    # Radar chart
    radar_labels = [s.mois for s in stats]
    radar_data = [s.satisfaction for s in stats]

    # Donut chart
    categories = {}
    for stat in stats:
        categories[stat.categorie] = categories.get(stat.categorie, 0) + 1
    donut_labels = list(categories.keys())
    donut_data = list(categories.values())

    # ✅ Totaux pour les cards
    total_ventes = sum(bar_data)
    total_visiteurs = sum(line_data)
    moyenne_satisfaction = round(sum(radar_data)/len(radar_data), 2) if radar_data else 0
    nombre_categories = len(donut_labels)

    context = {
        'line_labels': line_labels,
        'line_data': line_data,
        'bar_labels': bar_labels,
        'bar_data': bar_data,
        'radar_labels': radar_labels,
        'radar_data': radar_data,
        'donut_labels': donut_labels,
        'donut_data': donut_data,
        'total_ventes': total_ventes,
        'total_visiteurs': total_visiteurs,
        'moyenne_satisfaction': moyenne_satisfaction,
        'nombre_categories': nombre_categories,
    }

    return render(request, 'index.html', context)

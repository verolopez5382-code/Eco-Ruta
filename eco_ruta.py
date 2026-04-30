import itertools
from geopy.distance import geodesic

# Destinos populares en Granada, Nicaragua con sus coordenadas
DESTINATIONS = {
    "Parque Central / Catedral": (11.9300, -85.9536),
    "Calle La Calzada": (11.9298, -85.9515),
    "Fortaleza La Pólvora": (11.9333, -85.9611),
    "Iglesia La Merced": (11.9314, -85.9567),
    "Iglesia de Guadalupe": (11.9288, -85.9463),
    "Malecón / Lago Cocibolca": (11.9275, -85.9389),
    "Convento San Francisco": (11.9320, -85.9520),
    "Xalteva": (11.9310, -85.9590)
}

def calculate_distance(coord1, coord2):
    """Calcula la distancia en kilómetros entre dos coordenadas."""
    return geodesic(coord1, coord2).kilometers

def optimize_route(start_node, selected_names):
    """
    Encuentra la ruta más corta que visita todos los destinos seleccionados
    empezando desde un punto de inicio.
    """
    if not selected_names:
        return [], 0

    # Obtener coordenadas de los nombres seleccionados
    points = [(name, DESTINATIONS[name]) for name in selected_names]

    best_route = None
    min_distance = float('inf')

    # Generar todas las permutaciones posibles de los destinos
    for permutation in itertools.permutations(points):
        current_distance = 0
        current_point = start_node[1]

        for name, coord in permutation:
            current_distance += calculate_distance(current_point, coord)
            current_point = coord

        if current_distance < min_distance:
            min_distance = current_distance
            best_route = [start_node[0]] + [p[0] for p in permutation]

    return best_route, min_distance

def estimate_fuel(distance_km, km_per_liter=12):
    """Estima el consumo de combustible en litros."""
    return distance_km / km_per_liter

def estimate_time(distance_km, avg_speed_kmh=30):
    """Estima el tiempo de viaje en minutos."""
    return (distance_km / avg_speed_kmh) * 60

def main():
    print("==========================================")
    print("      BIENVENIDO A ECO RUTA GRANADA       ")
    print("==========================================")
    print("Optimiza tu viaje, ahorra combustible y tiempo.\n")
    print("Destinos disponibles en Granada:")

    dest_list = list(DESTINATIONS.keys())
    for i, name in enumerate(dest_list):
        print(f"  [{i + 1}] {name}")

    try:
        choices = input("\nIngrese los números de los destinos a visitar, separados por comas\n(El primero será su punto de partida): ")
        if not choices.strip():
            print("No ingresó ninguna opción.")
            return

        indices = []
        for x in choices.split(","):
            if x.strip().isdigit():
                indices.append(int(x.strip()) - 1)

        selected_names = [dest_list[i] for i in indices if 0 <= i < len(dest_list)]

        # Eliminar duplicados manteniendo el orden
        seen = set()
        selected_names = [x for x in selected_names if not (x in seen or seen.add(x))]

        if not selected_names:
            print("No se seleccionaron destinos válidos de la lista.")
            return

        start_name = selected_names[0]
        other_destinations = selected_names[1:]

        if not other_destinations:
            print(f"\nSolo seleccionó un destino: {start_name}. Necesita al menos dos para calcular una ruta.")
            return

        print("\nCalculando la ruta más eficiente...")
        route, total_distance = optimize_route((start_name, DESTINATIONS[start_name]), other_destinations)

        # Opcional: preguntar por eficiencia del vehículo
        fuel_eff_input = input("Eficiencia de combustible (km por litro) [Default 12]: ")
        fuel_eff = float(fuel_eff_input) if fuel_eff_input.strip() else 12

        fuel = estimate_fuel(total_distance, km_per_liter=fuel_eff)
        time = estimate_time(total_distance)

        print("\n==========================================")
        print("         RESULTADOS DE TU ECO RUTA        ")
        print("==========================================")
        print(f"Punto de Partida: {route[0]}")
        print(f"Destinos a seguir: {' -> '.join(route[1:])}")
        print("-" * 42)
        print(f"Distancia total: {total_distance:.2f} km")
        print(f"Consumo de combustible: {fuel:.2f} litros")
        print(f"Tiempo estimado: {time:.1f} minutos")
        print("==========================================")
        print("¡Disfruta tu viaje por la Gran Sultana!")

    except ValueError:
        print("Error: Entrada inválida. Asegúrese de usar números correctamente.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    main()

import pytest
from eco_ruta import calculate_distance, optimize_route, estimate_fuel, estimate_time, DESTINATIONS

def test_calculate_distance():
    # Coordenadas de Parque Central y Calle La Calzada (muy cerca)
    coord1 = DESTINATIONS["Parque Central / Catedral"]
    coord2 = DESTINATIONS["Calle La Calzada"]
    dist = calculate_distance(coord1, coord2)
    assert dist > 0
    assert dist < 1.0  # Menos de 1km

def test_optimize_route_two_points():
    start = ("Parque Central / Catedral", DESTINATIONS["Parque Central / Catedral"])
    selected = ["Calle La Calzada"]
    route, dist = optimize_route(start, selected)
    assert route == ["Parque Central / Catedral", "Calle La Calzada"]
    assert dist > 0

def test_optimize_route_efficiency():
    # Caso simple: A -> B -> C debería ser más corto que A -> C -> B si B está en medio
    # Usamos puntos reales: Pólvora (Oeste), Xalteva (Centro-Oeste), Catedral (Centro)
    start = ("Fortaleza La Pólvora", DESTINATIONS["Fortaleza La Pólvora"])
    selected = ["Parque Central / Catedral", "Xalteva"]

    # La ruta lógica debería ser Pólvora -> Xalteva -> Catedral
    route, dist = optimize_route(start, selected)
    assert route == ["Fortaleza La Pólvora", "Xalteva", "Parque Central / Catedral"]

def test_estimate_fuel():
    assert estimate_fuel(12, 12) == 1.0
    assert estimate_fuel(24, 12) == 2.0

def test_estimate_time():
    # 30 km/h = 0.5 km/min. 15 km debería tomar 30 min.
    assert estimate_time(15, 30) == 30.0

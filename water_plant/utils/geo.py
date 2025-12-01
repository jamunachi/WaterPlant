
import math

def check_geofence_on_visit(doc, method):
    """Set geofence_status based on check_in_lat/lng and Route config."""
    if not (doc.check_in_lat and doc.check_in_lng and doc.route):
        doc.geofence_status = "Not Checked"
        return

    route = doc.get_linked_doctype("Route", doc.route) if hasattr(doc, "get_linked_doctype") else None
    # Fallback to frappe.get_doc to avoid dependency in standalone util
    try:
        import frappe
        route = frappe.get_doc("Route", doc.route)
    except Exception:
        route = None

    if not route:
        doc.geofence_status = "Not Checked"
        return

    if getattr(route, "geofence_type", None) == "Radius" and route.center_latitude and route.center_longitude and route.radius_in_meters:
        distance = haversine_distance(route.center_latitude, route.center_longitude,
                                      doc.check_in_lat, doc.check_in_lng)
        doc.distance_from_geofence = distance
        doc.geofence_status = "Inside" if distance <= route.radius_in_meters else "Outside"
    else:
        doc.geofence_status = "Not Checked"


def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371000  # meters
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)

    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

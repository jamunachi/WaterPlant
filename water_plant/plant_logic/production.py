
import frappe

def calculate_recovery(doc, method):
    """Calculate recovery % before submit."""
    try:
        if doc.total_raw_inlet_liters:
            doc.recovery_percentage_actual = (doc.total_permeate_liters or 0) / float(doc.total_raw_inlet_liters) * 100
    except Exception:
        pass


def create_stock_entry_for_production(doc, method):
    """On submit of Production Shift – create Stock Entry (Manufacture)."""
    if getattr(doc, "stock_entry", None):
        return
    if not doc.get("production_output_items"):
        return

    plant = frappe.get_doc("Water Treatment Plant", doc.plant)
    se = frappe.new_doc("Stock Entry")
    se.purpose = "Manufacture"
    se.company = plant.company
    se.from_warehouse = plant.raw_water_warehouse

    # Consumptions
    for row in doc.get("consumption_items", []):
        se.append("items", {
            "item_code": row.item,
            "qty": row.qty,
            "uom": row.uom,
            "s_warehouse": row.warehouse or plant.raw_water_warehouse
        })

    # Outputs
    for row in doc.get("production_output_items", []):
        se.append("items", {
            "item_code": row.item,
            "qty": row.qty,
            "uom": row.uom,
            "t_warehouse": row.warehouse or plant.warehouse,
            "is_finished_item": 1
        })

    se.insert(ignore_permissions=True)
    se.submit()

    doc.stock_entry = se.name
    doc.db_update()

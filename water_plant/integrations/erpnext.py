
import frappe

def create_sales_document_from_visit(doc, method):
    """On submit of Market Visit – create Sales Order based on visit_items."""
    if getattr(doc, "order_created", None):
        return
    if not doc.outlet:
        return

    outlet = frappe.get_doc("Outlet", doc.outlet)
    customer = outlet.customer

    company = frappe.db.get_single_value("Global Defaults", "default_company")
    price_list = frappe.db.get_default("selling_price_list")

    so = frappe.new_doc("Sales Order")
    so.customer = customer
    so.company = company
    so.delivery_date = doc.visit_datetime.date() if doc.visit_datetime else frappe.utils.nowdate()
    if price_list:
        so.selling_price_list = price_list

    for row in doc.get("visit_items", []):
        so.append("items", {
            "item_code": row.item,
            "qty": row.qty,
            "uom": row.uom,
            "rate": row.rate or 0
        })

    apply_offers_to_sales_order(so, outlet, doc)
    so.insert(ignore_permissions=True)
    so.submit()

    doc.erpnext_sales_order = so.name
    doc.order_created = 1
    doc.db_update()


def apply_offers_to_sales_order(so, outlet, visit_doc):
    """Very simple offer logic – extend as needed."""
    offers = frappe.get_all(
        "Offer",
        filters={
            "is_active": 1,
            "from_date": ["<=", so.transaction_date],
            "to_date": [">=", so.transaction_date],
            "sales_area": ["in", ["", outlet.sales_area]],
            "route": ["in", ["", outlet.route]],
        },
        fields=["name", "offer_type", "discount_percentage", "discount_amount"]
    )

    if not offers:
        return

    offer = offers[0]
    if offer.offer_type in ("Discount %", "Discount Percentage") and offer.discount_percentage:
        so.apply_discount_on = "Grand Total"
        so.additional_discount_percentage = offer.discount_percentage
    elif offer.offer_type == "Discount Amount" and offer.discount_amount:
        so.apply_discount_on = "Grand Total"
        so.discount_amount = offer.discount_amount

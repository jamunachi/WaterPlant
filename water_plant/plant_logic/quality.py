
import frappe

def set_quality_status(doc, method):
    """Set parameter and overall status for Water Quality Test Result."""
    for row in doc.parameters:
        param = frappe.get_doc("Water Quality Parameter", row.parameter)
        row.uom = param.uom
        status = "Within Limit"
        if param.min_acceptable is not None and row.value is not None and row.value < param.min_acceptable:
            status = "Out of Range"
        if param.max_acceptable is not None and row.value is not None and row.value > param.max_acceptable:
            status = "Out of Range"
        row.status = status

    if any(r.status == "Out of Range" for r in doc.parameters):
        doc.overall_status = "Fail"
    else:
        doc.overall_status = "Pass"


app_name = "water_plant"
app_title = "Water Plant Management"
app_publisher = "Your Company"
app_description = "Integrated water distribution and treatment plant app for ERPNext v15"
app_email = "you@example.com"
app_license = "MIT"
required_apps = ["erpnext"]

# Include fixtures for custom fields (if any later)
fixtures = []

scheduler_events = {
    "cron": {
        "0 2 * * *": [
            "water_plant.water_plant.doctype.beat_plan.beat_plan.generate_daily_beat_plans"
        ]
    }
}

doc_events = {
    "Market Visit": {
        "before_insert": "water_plant.utils.geo.check_geofence_on_visit",
        "on_submit": "water_plant.integrations.erpnext.create_sales_document_from_visit",
    },
    "Production Shift": {
        "validate": "water_plant.plant_logic.production.calculate_recovery",
        "on_submit": "water_plant.plant_logic.production.create_stock_entry_for_production",
    },
    "Water Quality Test Result": {
        "validate": "water_plant.plant_logic.quality.set_quality_status"
    }
}

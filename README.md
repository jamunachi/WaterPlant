
# Water Plant Management (ERPNext v15 App)

This is a Frappe/ERPNext v15 app providing:

- Sales & distribution for water delivery (routes, geofencing, salesman, beat plans, market visits, offers)
- Water treatment plant operations (plants, lines, production shifts/batches, stock integration, water quality, readings, downtime)

## Installation on self-hosted bench

```bash
cd frappe-bench/apps
git clone https://github.com/your-org/water_plant.git
cd ..
bench --site yoursite.local install-app water_plant
bench migrate
```

On Frappe Cloud, push this app to a Git repository (GitHub, GitLab, etc.), connect it to your site,
and install the app from the **App Installer**.

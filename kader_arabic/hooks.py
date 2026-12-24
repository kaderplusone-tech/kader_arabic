app_name = "kader_arabic"
app_title = "Kader Arabic"
app_publisher = "KADER +"
app_description = "Arabic font fix for the Frappe HR employee app"
app_email = "info@kaderplusone.com"
app_license = "MIT"

required_apps = ["frappe/hrms"]

# Adds the stylesheet to the employee app pages; nothing in hrms is modified.
after_request = ["kader_arabic.inject.add_arabic_font"]

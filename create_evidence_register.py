import csv
from pathlib import Path

root = Path("screenshots")
output = Path("QA_Screenshot_Evidence_Register.csv")

descriptions = {
    "tc003_animation_completion.png": "Contact form entrance animation behaviour",
    "tc003_complete_container.png": "Contact form container inspection",
    "tc003_contact_fields.png": "Contact form field visibility and inspection",
    "tc003_horizontal_position.png": "Contact form horizontal positioning",
    "tc003_contact_form_entry.png": "Contact form test data entry without submission",
    "tc004_faq_expand_collapse.png": "FAQ questions expand and collapse functionality",
    "tc005_app_store_links.png": "App Store download link inspection",
    "tc005_consumer_google_play.png": "Consumer Google Play destination verification",
    "tc005_download_modal.png": "Download modal opening and visibility",
    "tc005_google_play_diagnostic.png": "Google Play link interaction diagnostic",
    "tc005_professional_app_store.png": "Professional App Store destination verification",
    "tc005_professional_google_play.png": "Professional Google Play destination verification",
    "tc006_desktop.png": "Desktop viewport and responsive layout",
    "tc006_tablet.png": "Tablet viewport and responsive layout",
    "tc006_mobile_diagnostic.png": "Mobile viewport diagnostic",
    "tc006_mobile_emulation.png": "Mobile device emulation and viewport verification",
    "tc006_mobile_navigation.png": "Mobile navigation inspection",
    "tc006_mobile_navigation_inspection.png": "Mobile navigation element inspection",
    "tc006_mobile_menu_open.png": "Mobile hamburger menu open state",
    "tc006_mobile_menu_closed.png": "Mobile hamburger menu closed state",
    "tc006_menu_open_diagnostic.png": "Mobile menu open diagnostic",
    "tc006_menu_closed_diagnostic.png": "Mobile menu closed diagnostic",
    "tc006_mobile_about_navigation.png": "Mobile ABOUT navigation",
    "tc006_mobile_features_navigation.png": "Mobile FEATURES navigation",
    "tc006_mobile_contact_navigation.png": "Mobile CONTACT navigation",
    "tc006_mobile_text_layout.png": "Mobile heading and text layout",
    "tc006_mobile_image_layout.png": "Mobile visible image layout",
    "tc006_mobile_button_layout.png": "Mobile button layout",
    "tc006_mobile_contact_form.png": "Mobile contact form layout",
    "tc006_tablet_heading_layout.png": "Tablet heading layout",
    "tc006_tablet_image_layout.png": "Tablet visible image layout",
    "tc006_tablet_button_layout.png": "Tablet button layout",
    "tc006_tablet_contact_form.png": "Tablet contact form layout",
    "tc006_desktop_contact_form.png": "Desktop contact form layout",
    "tc006_desktop_heading_layout.png": "Desktop heading layout",
    "tc006_desktop_image_layout.png": "Desktop visible image layout",
    "tc006_desktop_button_layout.png": "Desktop button layout",
    "tc006_desktop_navigation_layout.png": "Desktop navigation layout",
    "tc006_desktop_contact_button.png": "Desktop contact submit button visibility and enabled state",
}

def test_case(path):
    name = path.name
    if name.startswith("tc003_"):
        return "TC003 - Contact Form"
    if name.startswith("tc004_"):
        return "TC004 - FAQ"
    if name.startswith("tc005_"):
        return "TC005 - App Downloads"
    if name.startswith("tc006_"):
        return "TC006 - Responsive Testing"
    return "Unclassified"

files = sorted(root.rglob("*.png"))

with output.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Evidence ID",
        "Test Case",
        "Screenshot Filename",
        "Folder Location",
        "Testing Purpose",
        "Evidence Status"
    ])

    for number, path in enumerate(files, start=1):
        writer.writerow([
            f"EV-{number:03d}",
            test_case(path),
            path.name,
            str(path),
            descriptions.get(path.name, "Purpose to be reviewed"),
            "Captured"
        ])

print("EVIDENCE REGISTER CREATED")
print("Screenshots registered:", len(files))
print("Output:", output)

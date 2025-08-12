# campaign.py
from db import get_contacts, get_template, log_email
from mailer import send_email

def personalize_text(text, contact):
    """Replace placeholders in the template with actual contact info."""
    return (
        text.replace("{first_name}", contact['first_name'])
            .replace("{last_name}", contact['last_name'] if contact['last_name'] else "")
    )

def run_campaign(template_name):
    """Run an email campaign with a given template."""
    contacts = get_contacts(limit=10)  # adjust limit as needed
    template = get_template(template_name)

    if not template:
        print(f"❌ Template '{template_name}' not found.")
        return

    for contact in contacts:
        subject = personalize_text(template['subject_template'], contact)
        body = personalize_text(template['body_template'], contact)

        success = send_email(contact['email'], subject, body)
        status = "SENT" if success else "FAILED"

        log_email(contact['contact_id'], template['template_id'], status=status)

if __name__ == "__main__":
    run_campaign("Initial Outreach")  # Change to your template name

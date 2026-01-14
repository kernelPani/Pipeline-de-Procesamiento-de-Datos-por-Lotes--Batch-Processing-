import logging

def send_email_notification(subject, body, attachment_path=None):
    """
    Simulates sending an email notification.
    
    Args:
        subject (str): Email subject.
        body (str): Email body.
        attachment_path (str): Path to attachment.
    """
    print(f"--- [EMAIL SIMULATION] ---")
    print(f"To: reports@financial-pipeline.com")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    if attachment_path:
        print(f"Attachment: {attachment_path}")
    print(f"--------------------------")
    logging.info(f"Email sent: {subject} | Attachment: {attachment_path}")

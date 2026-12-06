"""The emails sent when the admin proposes a match: one to the student and one to the mentor.
Each email also leaves an in-app notification (send_email does both). The other person's email address is NOT included,
because it is shown only after the match is confirmed."""
from models import names_of
from services.emailer import send_email


def slots_text(mentor):
    """The mentor's weekly slots as one line, for example "Saturday 18:00-20:00, Sunday 10:00-11:00"."""
    parts = []
    for slot in mentor.slots:
        parts.append(f"{slot.day_of_week} {slot.start_time}-{slot.end_time}")
    if len(parts) == 0:
        return "no slots added yet"
    return ", ".join(parts)


def topics_text(topics):
    names = names_of(topics)
    if len(names) == 0:
        return "not given"
    return ", ".join(names)


def email_the_mentor(match):
    student = match.student
    subject = "A new student is proposed to you"
    body = (f"Hello {match.mentor.user.full_name}, the admin proposed {student.user.full_name} as your mentee. "
            f"Topics: {topics_text(student.topics)}. Preferred format: {student.mentoring_format}. "
            f"Your match is waiting for your response: please log in to Mentor Connect and accept or decline.")
    send_email(match.mentor.user, subject, body, match.id)


def email_the_student(match):
    mentor = match.mentor
    subject = "A mentor has been proposed for you"
    body = (f"Hello {match.student.user.full_name}, the admin proposed {mentor.user.full_name} as your mentor. "
            f"Topics: {topics_text(mentor.topics)}. Experience: {mentor.experience_years} years. "
            f"Available: {slots_text(mentor)}. "
            f"Please log in to Mentor Connect and accept or decline.")
    send_email(match.student.user, subject, body, match.id)


def email_both_about_proposal(match):
    """The caller commits afterwards."""
    email_the_mentor(match)
    email_the_student(match)

def create_task(title: str, assignee: str) -> str:
    """Creates a new task."""
    return f"Task '{title}' created and assigned to {assignee}."

def get_task(task_id: str) -> dict:
    """Retrieves a task by ID."""
    return {"id": task_id, "title": "Sample Task", "assignee": "system", "status": "open"}

def update_task(task_id: str, status: str) -> str:
    """Updates a task status."""
    return f"Task {task_id} updated to {status}."

def query_db(query: str) -> list:
    """Queries the enterprise database."""
    return [{"result": "sample row 1"}, {"result": "sample row 2"}]

def retrieve_doc(doc_id: str) -> str:
    """Retrieves a document."""
    return "This is the content of the requested document."

def schedule_meeting(participants: list, time: str) -> str:
    """Schedules a meeting."""
    return f"Meeting scheduled at {time} with {', '.join(participants)}."

def send_email_stub(to: str, subject: str, body: str) -> str:
    """Sends an email stub."""
    return f"Email sent to {to} with subject '{subject}'."

TOOLS = [create_task, get_task, update_task, query_db, retrieve_doc, schedule_meeting, send_email_stub]

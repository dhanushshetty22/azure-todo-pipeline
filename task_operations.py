
def delete_task(tasks, completed_tasks, task_number):
    """Delete a task using its displayed number."""

    index = task_number - 1

    if index < 0 or index >= len(tasks):
        return "Invalid task number"

    removed_task = tasks.pop(index)

    # Update completed task indexes after deletion
    updated_completed = set()

    for completed_index in completed_tasks:
        if completed_index < index:
            updated_completed.add(completed_index)
        elif completed_index > index:
            updated_completed.add(completed_index - 1)

    completed_tasks.clear()
    completed_tasks.update(updated_completed)

    return f"Deleted task: {removed_task}"


def mark_completed(tasks, completed_tasks, task_number):
    """Mark a task as completed using its displayed number."""

    index = task_number - 1

    if index < 0 or index >= len(tasks):
        return "Invalid task number"

    if index in completed_tasks:
        return "Task is already completed"

    completed_tasks.add(index)

    return f"Task completed: {tasks[index]}"
